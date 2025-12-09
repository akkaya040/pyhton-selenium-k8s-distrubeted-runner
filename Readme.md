# Python - Selenium - K8s Distributed Test Runner

Kubernetes üzerinde çalışan dağıtık Selenium test çalıştırma mimarisi.

Bu sistem iki temel pod'dan oluşur:

1.  **Test Controller Pod**\
    -- PyTest testlerini çalıştırır\
    -- Chrome Node pod'una istek göndererek testleri tarayıcıda yürütür

2.  **Chrome Node Pod**\
    -- Headless Chrome (Selenium) çalıştırır\
    -- Controller pod'dan gelen WebDriver komutlarını alır

## 📦 Repository İçeriği
/
- Dockerfile
- k8s/
  - namespace.yaml
  - chrome-node-deployment.yaml
  - chrome-node-service.yaml
  - test-controller-deployment.yaml
  - test-controller-service.yaml
- tests/
- pages/
- helpers/
- requirements.txt
- run_tests.py
- README.md


# Sistem Mimarisi

Aşağıdaki akış geçerlidir:

1.  **Test Controller Pod** başlar.
2.  `run_tests.py`, PyTest'i tetikler.
3.  Selenium, Remote WebDriver ile şu adrese bağlanır:

```{=html}
<!-- -->
```
    http://chrome-node:4444/wd/hub

→ Bu adres Kubernetes Service sayesinde **Chrome Node Pod**'a yönlenir.

4.  Chrome Node, testleri yürütür ve sonuçlar Controller Pod'a döner.

# Docker Yapısı

## 1. Test Controller Dockerfile

→ Python + PyTest + Selenium + Remote WebDriver içerir.\
→ Test dosyalarını image içine kopyalar.

## 2. Chrome Node Dockerfile

→ Genelde SeleniumHQ'nun resmi Chrome Node imajı kullanılacak:

    selenium/standalone-chrome

#  Kubernetes Yapısı

  Dosya                               Açıklama
  ----------------------------------- ------------------------------------
  `namespace.yaml`                    selenium-tests namespace oluşturur
  `chrome-node-deployment.yaml`       Chrome Node pod'unu oluşturur
  `chrome-node-service.yaml`          Chrome Node erişim servisi
  `test-controller-deployment.yaml`   Test Controller Pod
  `test-controller-service.yaml`      Controller pod'un servisi

# Pod'lar Arasındaki İletişim

Kubernetes Service sayesinde:

    chrome-node.default.svc.cluster.local:4444

DNS adresi otomatik oluşur.

Test Controller Pod şu kodla bağlanır:

``` python
driver = webdriver.Remote(
    command_executor="http://chrome-node:4444/wd/hub",
    options=options
)
```

Bu sayede iki pod aynı namespace içindeyse direkt haberleşir.

# Kubernetes'e Deploy Adımları

## * 1. Namespace Oluştur

``` bash
kubectl apply -f k8s/namespace.yaml
```

## * 2. Chrome Node Pod ve Servisini Deploy Et

``` bash
kubectl apply -f k8s/chrome-node-deployment.yaml
kubectl apply -f k8s/chrome-node-service.yaml
```

## * 3. Test Controller Pod ve Servisini Deploy Et

``` bash
kubectl apply -f k8s/test-controller-deployment.yaml
kubectl apply -f k8s/test-controller-service.yaml
```

#  Testleri Çalıştırma

Test Controller Pod başlar başlamaz:

    python3 run_tests.py

çalışır ve testler otomatik olarak tetiklenir.

Pod loglarını görmek için:

``` bash
kubectl logs -n selenium-tests <test-controller-pod-name> -f
```

#  AWS EKS Üzerine Deploy

## 1) EKS Cluster Oluştur

``` bash
eksctl create cluster --name selenium-cluster --region eu-central-1
```

## 2) Docker image'larını ECR'e gönder

``` bash
docker build -t controller .
docker tag controller:latest <account>.dkr.ecr.<region>.amazonaws.com/selenium-controller:latest
docker push <account>.dkr.ecr.<region>.amazonaws.com/selenium-controller:latest
```

## 3) Manifest içinde image güncelle

``` yaml
image: <account>.dkr.ecr.<region>.amazonaws.com/selenium-controller:latest
```

## 4) Deploy et

``` bash
kubectl apply -f k8s/
```
