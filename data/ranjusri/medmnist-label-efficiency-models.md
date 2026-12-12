# Ranjusri/medmnist-label-efficiency-models

## Resumen

`Ranjusri/medmnist-label-efficiency-models` es un repositorio de checkpoints de vision por computador para clasificacion de imagenes medicas en 2D y 3D, publicado por Ranjith Chodavarapu (Kent State University) como material suplementario del articulo "Few Labels, New Hospitals: Pretraining, Generalization and Calibration in Label-Scarce 2D and 3D Medical Image Classification", enviado a MELBA. No es un modelo unico, sino una coleccion de 81 checkpoints entrenados con distintos regimenes de inicializacion (desde cero, ImageNet, ImageNet con aumento de datos, Kinetics-400) y distintas fracciones de etiquetas disponibles (1 %, 5 %, 10 % y 100 %).

El objetivo del trabajo es estudiar la eficiencia en el uso de etiquetas, la generalizacion entre dominios (hospitales) y la calibracion de modelos de clasificacion medica cuando hay pocas anotaciones. Para ello se emplean arquitecturas estandar de vision: ResNet-18 en 2D y R3D-18 e inflated ResNet-18 en 3D, sobre los conjuntos de referencia MedMNIST v2 (PathMNIST, OCTMNIST, TissueMNIST, BloodMNIST, VesselMNIST3D, SynapseMNIST3D y OrganMNIST3D).

Es relevante para investigadores que trabajen en aprendizaje con pocas etiquetas, transferencia desde dominios naturales a medicos y evaluacion de calibracion, ya que publica no solo los pesos sino tambien las configuraciones, metricas y logits de validacion y test de cada ejecucion, lo que facilita la reproducibilidad. El repositorio ocupa 6,3 GB y esta bajo licencia MIT, con la advertencia explicita de uso exclusivamente investigador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN: ResNet-18 (2D), R3D-18 e inflated ResNet-18 (3D) |
| Parametros totales | no disponible (ResNet-18 estandar, ~11,7 M en 2D; no confirmado en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen 64x64 o 224x224 px) |
| Tipos de cuantizacion | no disponible (checkpoints en punto flotante PyTorch) |
| Idiomas soportados | no aplica (clasificacion de imagenes) |
| Licencia | MIT (pesos iniciales de torchvision conservan sus licencias originales) |
| Formato de pesos | state dict de PyTorch (`.pt`), con `.json` de metricas y `.npz` de logits |

## Arquitectura y entrenamiento

El repositorio contiene dos familias de checkpoints. La carpeta `results/` incluye 54 modelos entrenados a 64 px (64³ en 3D) con el 5 % y el 100 % de las etiquetas, usando ResNet-18 (desde cero, ImageNet y ImageNet con aumento de datos) sobre PathMNIST, OCTMNIST, TissueMNIST y BloodMNIST, y R3D-18 (desde cero y Kinetics-400) e inflated ResNet-18 (desde cero, ImageNet e ImageNet con aumento) sobre VesselMNIST3D, SynapseMNIST3D y OrganMNIST3D. La carpeta `results_res224/` contiene 27 modelos adicionales a 224 px con el 1 %, 10 % y 100 % de las etiquetas sobre PathMNIST, OCTMNIST y BloodMNIST.

Todos los entrenamientos usan semilla 0 y siguen la convencion de nombres `<dataset>_<model>_<init>_aug<0|1>_f<fraccion>_s<semilla>`. Los datos de entrenamiento provienen de MedMNIST v2 (Yang et al., *Scientific Data*, 2023, CC BY 4.0), un benchmark estandarizado de imagenes medicas 2D y 3D de baja resolucion. Los pesos de inicializacion proceden de torchvision (ImageNet y Kinetics-400). No se menciona en la informacion disponible el uso de RLHF, DPO ni tecnicas de alineacion, algo esperable en un modelo de clasificacion.

## Capacidades

- Clasificacion de imagenes medicas 2D en patologia (PathMNIST), oftalmologia (OCTMNIST), histologia multitejido (TissueMNIST) y hematologia (BloodMNIST).
- Clasificacion de volumenes medicos 3D en angiografia vascular (VesselMNIST3D), sinapsis (SynapseMNIST3D) y organos abdominales (OrganMNIST3D).
- Evaluacion de eficiencia en el uso de etiquetas: checkpoints entrenados con fracciones de 1 %, 5 %, 10 % y 100 %.
- Estudio de calibracion: se publican logits de validacion y test (`.npz`) para analisis de calibracion post hoc.
- Comparacion de estrategias de inicializacion: desde cero, transferencia desde ImageNet y desde Kinetics-400, con y sin aumento de datos.
- No soporta generacion de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.

## Casos de uso

- Investigacion en aprendizaje con pocas etiquetas: usar los checkpoints con 1 % o 5 % de etiquetas como linea base reproducible para comparar nuevas tecnicas de semi-supervisado o few-shot en imagenes medicas.
- Estudio de transferencia entre dominios: comparar los modelos inicializados con ImageNet frente a los entrenados desde cero para cuantificar la ganancia del preentrenamiento natural en dominios medicos.
- Analisis de calibracion: cargar los `.npz` de logits de validacion y test y calcular ECE, curvas de fiabilidad o temperaturas optimas sin reentrenar.
- Prototipado de pipelines de clasificacion medica: servir uno de los checkpoints con `app.py` del repositorio como demo funcional de clasificacion 2D/3D en un entorno de investigacion.
- Docencia y reproduccion: usar las configuraciones `.json` para replicar experimentos en cursos de vision medica o de aprendizaje profundo.
- Benchmarking de nuevas arquitecturas: emplear los resultados publicados como referencia para evaluar modelos alternativos (ViT, ConvNeXt, Swin) en los mismos conjuntos MedMNIST.
- Validacion de tecnicas de aumento de datos: comparar los pares `aug0`/`aug1` para medir el impacto del aumento en regimenes de pocas etiquetas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que cada ejecucion incluye un archivo `.json` con metricas y un `.npz` con logits, pero no se transcriben cifras concretas (exactitud, AUC, ECE) en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB para ResNet-18 a 64 px en fp32; en torno a 1-2 GB a 224 px; los modelos 3D (R3D-18, inflated ResNet-18) requieren mas memoria por el volumen de entrada, estimacion no disponible en la informacion proporcionada.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente para inferencia; para reentrenar los 81 checkpoints se recomienda A100 o H100 por volumen agregado.
- Cabe en GPU consumer: si, en la mayoria de tarjetas con al menos 4 GB de VRAM para los modelos 2D.
- Opciones de despliegue: PyTorch nativo mediante `build_model` de `train.py` y `load_state_dict`; tambien es posible exportar a TorchScript u ONNX, aunque no se documenta en la model card. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Datos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| medmnist-label-efficiency-models | ResNet-18 / R3D-18 (no confirmado) | Imagen 64x64 o 224x224 px | MedMNIST v2 | MIT | Hugging Face |
| ResNet-18 preentrenado en ImageNet (torchvision) | ~11,7 M | Imagen 224x224 px | ImageNet-1k | BSD-3-Clause | torchvision |
| Modelos MedMNIST de referencia (Yang et al., 2023) | Varios (ResNet, autoencoder) | Imagen 28x28 a 224x224 px | MedMNIST v2 | CC BY 4.0 (datos) | GitHub MedMNIST |
| MONAI bundles (Medical Open Network for AI) | Varios | Multiples modalidades | Multiples | Apache 2.0 | MONAI Model Zoo |

## Limitaciones y advertencias

- Uso exclusivamente investigador: los propios autores indican que los modelos no estan destinados a uso clinico.
- Entrenados sobre MedMNIST v2, un benchmark de baja resolucion y dominios acotados; la generalizacion a imagenes clinicas reales de alta resolucion no esta validada.
- Solo se ha entrenado con semilla 0, lo que limita el analisis de varianza entre ejecuciones.
- Los sesgos demograficos, de adquisicion o de clase de los conjuntos MedMNIST se heredan en los checkpoints; no se documenta ningun analisis de equidad.
- Riesgo de alucinacion no aplica en sentido generativo, pero si de falsos positivos/negativos en clasificacion con posibles consecuencias si se usara fuera de investigacion.
- La licencia MIT cubre los pesos, pero los pesos iniciales de torchvision (ImageNet, Kinetics-400) conservan sus licencias originales, que deben respetarse en redistribuciones.
- El repositorio pesa 6,3 GB y contiene 81 checkpoints; la seleccion del adecuado requiere revisar los archivos `.json` de cada ejecucion.
- No se proporcionan metricas agregadas en la model card; cualquier comparacion requiere descargar y procesar los `.npz` de logits.

## Enlaces

- Hugging Face: https://huggingface.co/Ranjusri/medmnist-label-efficiency-models
- Codigo y instrucciones: https://github.com/ranjithchodavarapu/medmnist-label-efficiency
- MedMNIST v2 (dataset): https://medmnist.com/
- Paper de MedMNIST v2 (Yang et al., Scientific Data, 2023): https://doi.org/10.1038/s41597-022-01721-8
- Repositorio MedMNIST en GitHub: https://github.com/MedMNIST/MedMNIST
- torchvision (pesos iniciales): https://github.com/pytorch/vision
