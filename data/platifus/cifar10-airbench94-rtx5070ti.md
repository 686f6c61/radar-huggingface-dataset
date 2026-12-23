# platifus/cifar10-airbench94-rtx5070ti

## Resumen

`cifar10-airbench94-rtx5070ti` es una reproduccion del script `airbench94_muon.py` de Keller Jordan (repositorio `cifar10-airbench`, commit `4c1b6d1`) ejecutada por el usuario platifus sobre una unica GPU de consumo NVIDIA RTX 5070 Ti de 16 GB. No es un modelo de lenguaje ni un modelo fundacional: es un clasificador de imagenes convolucional (arquitectura `CifarNet` definida en el propio script) entrenado desde cero sobre las 50 000 imagenes de entrenamiento de CIFAR-10, sin preentrenamiento ni datos externos.

El resultado declarado es un 94,13 % ± 0,10 de top-1 accuracy en el split de test oficial de CIFAR-10 (media de n=3 ejecuciones con 2x TTA), con un tiempo medio de 12,13 s por ejecucion una vez excluido el warmup de compilacion (~170 s). El autor compara este numero con el ResNet-110 de He et al. (2016), que reporta 93,57 % en su mejor ejecucion y 93,39 % de media, y reivindica una mejora de +0,56 puntos sobre el mejor resultado del paper en la misma metrica.

La relevancia es acotada y verificable: se trata de una reproduccion en hardware de consumo de un record de velocidad de entrenamiento (speedrun) publicado originalmente sobre A100, con las desviaciones respecto al script original explicitamente declaradas (3 trials en lugar de 200 y captura de CUDA graphs desactivada por un fallo en sm_120). El modelo no pretende ser estado del arte en CIFAR-10.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN `CifarNet` (definida en `airbench94_muon_n3_nocg.py`), entrenada desde cero |
| Parametros totales | No disponible en la informacion proporcionada (los pesos se distribuyen en `weights_airbench94_run0.pt` como `state_dict`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (clasificacion de imagenes; entrada 32x32x3) |
| Tipos de cuantizacion | No disponible (pesos en punto flotante PyTorch; no se documenta cuantizacion) |
| Idiomas soportados | No aplica (modelo de vision) |
| Licencia | MIT |
| Formato de pesos | PyTorch `state_dict` (`.pt`) |

## Arquitectura y entrenamiento

La arquitectura es una red convolucional (`CifarNet`) definida en el script `airbench94_muon_n3_nocg.py`, que es el script upstream de Keller Jordan con dos ediciones declaradas: se reduce `range(200)` a `range(3)` trials y se desactiva la captura de CUDA graphs (`torch._inductor.config.triton.cudagraphs = False`) porque con torch 2.14.1+cu130 sobre sm_120 el paso de captura fallaba con `cudaErrorStreamCaptureInvalidated`. El entrenamiento usa `model.compile(mode="max-autotune")` tal como se distribuye en el repositorio original.

El entrenamiento es completamente from-scratch sobre el split oficial de 50 000 imagenes de CIFAR-10, con las augmentaciones del script upstream: flip horizontal, traslacion de 2 pixeles y cutout de 16. El optimizador es Muon, segun indica el nombre del script y el paper de referencia (arXiv:2404.00498). No hay preentrenamiento, ni datos externos, ni fases de RLHF o DPO. La evaluacion emplea `evaluate(test_loader, tta_level=2)`, es decir, 2x test-time augmentation.

Entorno declarado: GPU NVIDIA GeForce RTX 5070 Ti de 16 GB (driver 620.85.02), CPU AMD Ryzen 7 5700X3D, Python 3.14.10, torch 2.15.0+cu132 y torchvision 0.29.2+cu132. El warmup de compilacion (~170 s) se excluye del tiempo reportado, con la misma contabilidad que el script upstream.

## Capacidades

- Clasificacion de imagenes de 32x32x3 en las 10 clases de CIFAR-10 (avion, automovil, pajaro, gato, ciervo, perro, rana, caballo, barco, camion).
- Entrenamiento reproducible en una sola GPU de consumo en aproximadamente 12 s por ejecucion tras la compilacion inicial.
- Evaluacion con test-time augmentation (2x TTA) integrada en el script.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision general fuera de 32x32, tool calling, agentes, capacidades multilingues, modo thinking, audio ni video.

## Casos de uso

- Reproduccion de experimentos de speedrun de entrenamiento: el paquete incluye el script exacto, el `state_dict` y los logs, lo que permite verificar de forma independiente el 94,13 % declarado en una RTX 5070 Ti con el mismo protocolo.
- Docencia e investigacion sobre optimizadores: sirve como banco de pruebas de bajo coste para comparar Muon frente a SGD/AdamW en un problema de clasificacion bien acotado y con tiempos de ejecucion de segundos.
- Benchmarking de hardware de consumo: el tiempo por ejecucion (~12,1 s) y la comparacion con el record en A100 (2,59 s) permiten calibrar el rendimiento relativo de una RTX 5070 Ti en cargas de entrenamiento pequenas con kernels compilados.
- Validacion de toolchains de PyTorch e Inductor: el caso documenta un fallo concreto de captura de CUDA graphs en sm_120 con torch 2.14.1+cu130, util como referencia para depurar problemas similares en GPUs Blackwell.
- Punto de partida para transferencia a datasets pequenos: el `state_dict` de `CifarNet` y el pipeline de augmentaciones pueden reutilizarse como baseline rapido en tareas de clasificacion de imagenes de baja resolucion.
- Referencia comparativa frente a ResNet: el beat sheet del autor permite contrastar arquitecturas historicas (ResNet-20, ResNet-56, ResNet-110) con un metodo moderno bajo la misma metrica de test top-1.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados por terceros):

| Metrica | Valor |
|---|---|
| Top-1 accuracy, test split, 2x TTA (media de n=3) | 0,9413 |

Ejecuciones individuales reportadas en la model card:

| Run | Train acc (ultimo batch) | Val acc (sin TTA) | TTA top-1 | Tiempo (s) |
|---|---|---|---|---|
| 0 | 0,9730 | 0,9340 | 0,9403 | 12,07 |
| 1 | 0,9805 | 0,9306 | 0,9412 | 12,13 |
| 2 | 0,9795 | 0,9340 | 0,9423 | 12,20 |
| Media | - | - | 0,9413 (std 0,10) | 12,13 |

Comparacion con ResNet publicada por el autor (misma metrica, test top-1 de CIFAR-10):

| Modelo | Parametros | Test top-1 | Fuente |
|---|---|---|---|
| ResNet-20 (2016) | 0,27 M | 91,25 % | arXiv:1512.03385, Table 6 |
| ResNet-56 (2016) | 0,85 M | 93,03 % | arXiv:1512.03385, Table 6 |
| ResNet-110 (2016) | 1,7 M | 93,57 % mejor / 93,39 % media | arXiv:1512.03385, Table 6 |
| Esta ejecucion (2026) | no disponible | 94,13 % ± 0,10 (n=3) | `results/results.json` |

El script upstream reporta 94,01 % (n=200) y 2,59 s por ejecucion en una A100. El autor senala que los tiempos no son comparables: 12,1 s frente a 2,59 s supone aproximadamente 4,7x, frente a una ratio de pico denso bf16 A100/5070 Ti de aproximadamente 3,3x, diferencia atribuida a la ausencia de CUDA graphs.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el modelo se entrena y ejecuta en una GPU de 16 GB junto con el resto del pipeline.
- GPU utilizada y recomendada: NVIDIA GeForce RTX 5070 Ti de 16 GB. El script upstream se ejecuto en A100.
- Cabe en GPU de consumo: si, la ejecucion de referencia se realizo integramente en una RTX 5070 Ti.
- Opciones de despliegue: ejecucion directa con PyTorch (`torch` 2.15.0+cu132 y `torchvision` 0.29.2+cu132 en el entorno declarado); no se documentan exportaciones a ONNX, TorchScript, vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se reportan metricas de inferencia; si se reporta el coste de entrenamiento, 12,13 s por ejecucion (media de n=3) tras un warmup de compilacion de aproximadamente 170 s.
- Requisitos de software: Python 3.14.10, torch 2.15.0+cu132, torchvision 0.29.2+cu132, driver 620.85.02; CPU AMD Ryzen 7 5700X3D en el entorno de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Test top-1 CIFAR-10 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Esta ejecucion (`cifar10-airbench94-rtx5070ti`) | no disponible | Imagen 32x32x3 | 94,13 % ± 0,10 (n=3, 2x TTA) | MIT | Pesos `.pt` y script en Hugging Face |
| `airbench94_muon.py` upstream (Keller Jordan) | no disponible | Imagen 32x32x3 | 94,01 % (n=200) | MIT | Repositorio GitHub `cifar10-airbench` |
| ResNet-110 (He et al., 2016) | 1,7 M | Imagen 32x32x3 | 93,57 % mejor / 93,39 % media | No disponible en la informacion proporcionada | Paper arXiv:1512.03385 |
| ResNet-56 (He et al., 2016) | 0,85 M | Imagen 32x32x3 | 93,03 % | No disponible en la informacion proporcionada | Paper arXiv:1512.03385 |

## Limitaciones y advertencias

- No es un modelo de estado del arte: el propio autor indica que en CIFAR-10 existen resultados por encima del 99 % con preentrenamiento a gran escala y mucho mas computo. La afirmacion se limita a superar el numero de ResNet-110 de 2016 en la misma metrica.
- Resultados no verificados: el model-index marca `verified: false` y la media procede de solo n=3 ejecuciones, frente a las n=200 del script upstream.
- Desviaciones respecto al protocolo original: se reduce el numero de trials de 200 a 3 y se desactiva la captura de CUDA graphs por un fallo en sm_120, por lo que los tiempos no son comparables con el record en A100.
- El warmup de compilacion (~170 s) queda excluido del tiempo reportado; en un despliegue real de una sola ejecucion el coste total es mucho mayor que los 12 s indicados.
- Dominio muy restringido: solo clasifica imagenes de 32x32 en las 10 clases de CIFAR-10; no admite entradas de mayor resolucion ni otras taxonomias sin reentrenamiento.
- Sin datos de sesgo, robustez ante distribuciones desplazadas ni calibracion; no se han publicado analisis de ese tipo.
- Licencia MIT, permisiva para uso comercial, pero el aviso de atribucion del autor y de los trabajos originales (He et al. 2016 y Jordan 2024) debe conservarse.
- El fallo documentado de captura de CUDA graphs en sm_120 con torch 2.14.1+cu130 puede reproducirse en entornos similares y afectar al rendimiento si se intenta reactivar.
- No se documentan requisitos de VRAM en inferencia ni opciones de despliegue en servidor, por lo que cualquier uso en produccion requeriria una evaluacion propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/platifus/cifar10-airbench94-rtx5070ti
- Repositorio upstream `cifar10-airbench` (MIT): https://github.com/KellerJordan/cifar10-airbench
- Paper del metodo: *94% on CIFAR-10 in 3.29 Seconds on a Single GPU*, arXiv:2404.00498 — https://arxiv.org/abs/2404.00498
- Paper de referencia ResNet: *Deep Residual Learning for Image Recognition*, arXiv:1512.03385 — https://arxiv.org/abs/1512.03385
- Dataset CIFAR-10 (uoft-cs/cifar10): https://huggingface.co/datasets/uoft-cs/cifar10
