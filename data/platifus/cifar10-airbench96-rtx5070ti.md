# platifus/cifar10-airbench96-rtx5070ti

## Resumen

`cifar10-airbench96-rtx5070ti` es un modelo de clasificacion de imagenes para CIFAR-10 publicado por el usuario platifus en Hugging Face. No es un modelo fundacional ni un LLM: es una reproduccion en hardware de consumo del script `airbench96_faster.py` de Keller Jordan (repositorio `KellerJordan/cifar10-airbench`, licencia MIT), un benchmark de velocidad de entrenamiento que entrena una red pequena desde cero sobre las 50.000 imagenes de entrenamiento de CIFAR-10, sin preentrenamiento ni datos externos.

El resultado declarado es 95,87 % ± 0,11 de top-1 en el split de test oficial con 2x TTA (media de n=3 ejecuciones), con un tiempo de 83,6 s por ejecucion en estado estacionario sobre una NVIDIA RTX 5070 Ti de 16 GB. El autor lo presenta como una superacion del numero de ResNet-110 de 2016 (93,57 % mejor / 93,39 % medio) en la misma metrica, no como un estado del arte.

Su relevancia es metodologica: documenta con detalle el entorno, las desviaciones respecto al script original, los logs y la comparacion en protocolo identico, lo que lo convierte en una referencia reproducible de eficiencia de entrenamiento en GPU de consumo. La arquitectura concreta es la definida por el diccionario `hyp['net']` del script upstream, cuyos detalles (profundidad, canales, parametros exactos) no se especifican en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red convolucional pequena definida en `hyp['net']` del script `airbench96_faster.py` (upstream); detalles de capas no disponibles |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (clasificacion de imagenes; entrada 32x32x3 de CIFAR-10) |
| Tipos de cuantizacion | No disponible (pesos en `state_dict` PyTorch, sin variantes cuantizadas publicadas) |
| Idiomas soportados | No disponible (tarea de vision, sin componente de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`weights_airbench96_run0.pt`, `state_dict` de una ejecucion guardada, claves sin prefijo del wrapper compilado) |

## Arquitectura y entrenamiento

La arquitectura es la red `net` definida en el diccionario de hiperparametros `hyp` del script `airbench96_faster.py` de Keller Jordan. El procedimiento upstream tiene tres rasgos distintivos: entrena primero una red proxy pequena, usa una forma de filtrado de datos para seleccionar ejemplos de entrenamiento y despues entrena el modelo principal con los sesgos congelados. El entrenamiento es desde cero sobre el split oficial de 50.000 imagenes de CIFAR-10, sin preentrenamiento ni datos externos, y la evaluacion usa la funcion `evaluate(..., tta_level=hyp['net']['tta_level'])` del propio script.

El autor declara dos desviaciones respecto al codigo original: reduce `range(200)` a `range(3)` ejecuciones y desactiva la captura de CUDA graphs (`torch._inductor.config.triton.cudagraphs = False`) porque la captura fallaba con torch 2.14.1+cu130 en sm_120 (`cudaErrorStreamCaptureInvalidated`); los kernels compilados son los mismos, solo sin graphs. El entorno documentado es Python 3.14.10, torch 2.15.0+cu132, torchvision 0.29.2+cu132, `torch.compile(mode="max-autotune")`, GPU RTX 5070 Ti de 16 GB y CPU AMD Ryzen 7 5700X3D. El tiempo de 83,6 s por ejecucion frente a los 27,3 s en A100 del upstream (3,1x) es coherente con la relacion de pico dense-bf16 (A100 312 TFLOP/s frente a ~94 TFLOP/s de la 5070 Ti, ~3,3x).

## Capacidades

- Clasificacion de imagenes de 32x32 en las 10 clases de CIFAR-10 (avion, automovil, pajaro, gato, ciervo, perro, rana, caballo, barco, camion).
- Evaluacion con test-time augmentation 2x (TTA), que aporta aproximadamente +0,5 puntos frente a la evaluacion sin TTA en las ejecuciones publicadas.
- Entrenamiento completo desde cero en menos de 90 s en estado estacionario sobre una GPU de consumo, util como benchmark de velocidad de entrenamiento.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision general, tool calling, agentes ni capacidades multilingues: es un clasificador de dominio fijo.

## Casos de uso

- Benchmark de velocidad de entrenamiento en GPU de consumo: ejecutar el script y comparar el tiempo por ejecucion y la precision con los numeros publicados para validar el rendimiento de una RTX 5070 Ti u otra GPU sm_120 en cargas de `torch.compile`.
- Prueba de regresion de la pila de compilacion: el script ejercita `torch.compile(mode="max-autotune")` y kernels Triton; sirve para detectar fallos de captura de CUDA graphs o cambios de comportamiento entre versiones de torch, como el `cudaErrorStreamCaptureInvalidated` documentado.
- Docencia e investigacion en eficiencia: caso de estudio reproducible de entrenamiento from-scratch con filtrado de datos y sesgos congelados, con logs y metricas crudas incluidas en el repositorio.
- Clasificacion rapida de imagenes 32x32 de bajo coste: el `state_dict` guardado puede cargarse en PyTorch para inferencia sobre recortes de 32x32 en tareas de prototipado o pruebas de pipeline, sin garantias de generalizacion fuera de la distribucion de CIFAR-10.
- Comparacion en protocolo identico con baselines historicos: el autor incluye una tabla de comparacion con ResNet-20, ResNet-56 y ResNet-110 de He et al. (2016) usando la misma metrica de top-1 en el test oficial.
- Validacion de reproducibilidad de resultados publicados: el repositorio incluye `results/results.json`, `results/run96.log` y el script exacto, lo que permite auditar la cifra de 95,87 % de forma independiente.

## Benchmarks y rendimiento

Datos declarados por el autor (model-index y model card; `verified: false`):

| Metrica | Valor |
|---|---|
| Top-1 accuracy, test split, 2x TTA (media de n=3) | 0,9587 (95,87 % ± 0,11) |
| Run 0: val acc sin TTA / TTA top-1 / tiempo total | 0,9535 / 0,9599 / 340,4 s (incluye ~4 min de compilacion) |
| Run 1: val acc sin TTA / TTA top-1 / tiempo total | 0,9540 / 0,9585 / 83,5 s |
| Run 2: val acc sin TTA / TTA top-1 / tiempo total | 0,9520 / 0,9578 / 83,6 s |

Comparacion en la misma metrica (CIFAR-10 test top-1) segun la beat sheet del autor:

| Modelo | Test top-1 | Fuente |
|---|---|---|
| ResNet-20 (2016) | 91,25 % | arXiv:1512.03385, Table 6 |
| ResNet-56 (2016) | 93,03 % | arXiv:1512.03385, Table 6 |
| ResNet-110 (2016) | 93,57 % mejor / 93,39 % medio | arXiv:1512.03385, Table 6 |
| airbench94_muon re-run (2026, misma cuenta) | 94,13 % ± 0,10 | huggingface.co/platifus/cifar10-airbench94-rtx5070ti |
| Este modelo (2026) | 95,87 % ± 0,11 (n=3) | `results/results.json` |

El upstream `airbench96_faster` reporta 96,00 % (n=200) a 27,3 s por ejecucion en A100 (arXiv:2404.00498).

## Requisitos de hardware

- VRAM: no se publica el consumo de memoria del modelo. La ejecucion se realizo en una RTX 5070 Ti de 16 GB; el tamano reducido de la red y el batch del script sugieren que cabe holgadamente en tarjetas de consumo, aunque no hay cifra medida.
- GPU recomendadas: NVIDIA RTX 5070 Ti (16 GB) es el hardware de referencia documentado. El codigo usa `torch.compile` con Triton, por lo que requiere GPU NVIDIA con soporte CUDA reciente (sm_120 en el caso documentado).
- GPU de consumo: si, la ejecucion de referencia es una GPU de consumo; no se han probado otras tarjetas en la informacion disponible.
- Despliegue: no es un modelo para servidores de inferencia tipo vLLM, TGI, llama.cpp u Ollama. Se ejecuta directamente con PyTorch cargando `weights_airbench96_run0.pt` en el `net` del script, o mediante el script de entrenamiento/evaluacion incluido.
- Latencia y throughput: entrenamiento de 83,6 s por ejecucion en estado estacionario (340,4 s la primera por la compilacion de ~4 min). No se publican latencias de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento CIFAR-10 test top-1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (`cifar10-airbench96-rtx5070ti`) | No disponible | Imagen 32x32x3 | 95,87 % ± 0,11 (n=3, 2x TTA) | MIT | Pesos `.pt` y script en Hugging Face |
| `platifus/cifar10-airbench94-rtx5070ti` | No disponible | Imagen 32x32x3 | 94,13 % ± 0,10 | No disponible en la informacion | Hugging Face |
| ResNet-110 (He et al., 2016) | No disponible en la informacion | Imagen 32x32x3 | 93,57 % mejor / 93,39 % medio | No disponible en la informacion | Paper arXiv:1512.03385 |
| `airbench96_faster` upstream (A100) | No disponible en la informacion | Imagen 32x32x3 | 96,00 % (n=200) | MIT | Repositorio GitHub `KellerJordan/cifar10-airbench` |

La comparacion es en metrica y dataset identicos (top-1 en el test oficial de CIFAR-10). Este modelo supera en 2,30 puntos al mejor numero de ResNet-110 y en 1,74 puntos a la reproduccion de airbench94 de la misma cuenta, y queda 0,13 puntos por debajo del resultado upstream en A100 (96,00 % con n=200).

## Limitaciones y advertencias

- No es un estado del arte: en CIFAR-10 existen resultados por encima del 99 % con preentrenamiento a gran escala y mucho mas computo; la afirmacion del autor es estrecha y se limita a superar el numero de ResNet-110 de 2016.
- Dominio fijo: solo clasifica imagenes de 32x32 en las 10 clases de CIFAR-10; no es util para vision general, imagenes de mayor resolucion ni otras taxonomias.
- Metrica no verificada: el resultado de 0,9587 figura con `verified: false` en el model-index; procede de n=3 ejecuciones del propio autor, no de una evaluacion independiente.
- Sesgos y alucinacion: no se documentan sesgos especificos ni riesgo de alucinacion en el sentido de modelos generativos; al ser un clasificador, el riesgo equivalente es la clasificacion erronea fuera de la distribucion de CIFAR-10.
- Reproducibilidad dependiente del entorno: las cifras se obtuvieron con versiones concretas de Python, torch y torchvision y con CUDA graphs desactivados; otras versiones o GPU pueden variar el tiempo y la precision.
- Licencia MIT heredada del codigo upstream; el autor atribuye el algoritmo a Keller Jordan y el baseline a He et al. Cualquier uso comercial debe respetar la licencia MIT y las atribuciones.
- Pesos parciales: solo se publica el `state_dict` de una ejecucion (`weights_airbench96_run0.pt`), no el de las tres; no hay garantia de que ese checkpoint concreto alcance la media reportada.
- No se publican parametros, consumo de VRAM ni latencias de inferencia, lo que dificulta dimensionar despliegues.

## Enlaces

- Hugging Face: https://huggingface.co/platifus/cifar10-airbench96-rtx5070ti
- Repositorio upstream: https://github.com/KellerJordan/cifar10-airbench (commit `4c1b6d1`, MIT)
- Paper upstream: https://arxiv.org/abs/2404.00498 (Jordan, 94% on CIFAR-10 in 3.29 Seconds on a Single GPU)
- Paper baseline: https://arxiv.org/abs/1512.03385 (He et al., Deep Residual Learning for Image Recognition)
- Reproduccion relacionada: https://huggingface.co/platifus/cifar10-airbench94-rtx5070ti
- Dataset: https://huggingface.co/datasets/uoft-cs/cifar10
