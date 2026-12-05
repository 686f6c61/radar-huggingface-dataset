# stanisaur/capture-studio-models

## Resumen

Capture Studio inference weights es un repositorio espejo publicado por el usuario stanisaur que agrupa copias y derivados de inferencia de varios modelos de NVIDIA, empaquetados en formato ONNX y checkpoints PyTorch, con el objetivo de que la aplicacion de escritorio Capture Studio pueda descargarlos directamente. No se trata de un modelo unico entrenado por el autor, sino de una coleccion de pesos de terceros (GEM-X, EgoHand-v1 y RT-DETR-Hand-Detector-v1) redistribuidos con ligeras modificaciones de formato.

Los componentes incluyen GEM-X (cuerpo y modulo de movimiento en FP16), EgoHand-v1 (estimacion de manos egocentrica en FP16) y un detector de manos basado en RT-DETR exportado a ONNX. El repositorio pesa 7,1 GB y esta etiquetado con licencias mixtas: NVIDIA Open Model License para GEM-X y OpenMDW 1.1 para EgoHand y el detector.

Es relevante como ejemplo de practica de redistribucion de pesos para aplicaciones de captura de movimiento y vision por computador, pero no constituye un modelo de lenguaje ni un modelo generativo de proposito general. La model card advierte explicitamente de que NVIDIA no respalda este espejo y de que los ficheros se ofrecen tal cual, sin garantia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (coleccion de modelos: GEM-X, EgoHand-v1, RT-DETR-Hand-Detector-v1) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | FP16 para checkpoints; ONNX sin cuantizar indicada |
| Idiomas soportados | no disponible |
| Licencia | NVIDIA Open Model License (GEM-X) y OpenMDW 1.1 (EgoHand, hand-detector) |
| Formato de pesos | `.ckpt` (PyTorch), `.pth`, `.onnx`, `.npz` |

## Arquitectura y entrenamiento

El repositorio no entrena ningun modelo propio: agrega pesos ya entrenados por NVIDIA. La carpeta `gemx/` contiene `body_s240000_infer_fp16.ckpt` y `motion_native77_e774_s292175_infer_fp16.ckpt`, derivados de nvidia/GEM-X, convertidos a media precision (FP16) y con el estado del optimizador eliminado; tambien incluye `vitpose.pth` y `motion_stats_raw.npz` sin modificar. La carpeta `egohand/` contiene `egohand_s060000_infer_fp16.ckpt`, derivado de nvidia/EgoHand-v1 con el mismo proceso de conversion. La carpeta `hand-detector/` incluye `hand_detector.onnx`, exportacion sin cambios de nvidia/RT-DETR-Hand-Detector-v1.

La unica transformacion documentada es la conversion a FP16 y la eliminacion del estado de entrenamiento, segun el manifiesto de cada carpeta. No se detallan datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de alineacion (RLHF/DPO), ya que esa informacion corresponderia a las model cards originales de NVIDIA, no incluidas en este repositorio.

## Capacidades

- Estimacion de pose corporal y de movimiento a partir de los checkpoints de GEM-X.
- Estimacion de manos en primera persona (egocentrica) mediante EgoHand-v1.
- Deteccion de manos en imagenes mediante el modelo ONNX basado en RT-DETR.
- Integracion en una aplicacion de escritorio (Capture Studio) para captura de movimiento y vision por computador.
- Ejecucion de inferencia en FP16 para reducir huella de memoria respecto a los pesos originales.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, tool calling ni agentes.

## Casos de uso

- Captura de movimiento en escritorio: la app Capture Studio descarga los checkpoints de GEM-X para reconstruir pose corporal y movimiento en tiempo real o por lotes.
- Analisis de video egocentrico: EgoHand-v1 permite detectar y seguir manos en grabaciones en primera persona, util para estudiar interacciones manuales.
- Preprocesado de deteccion de manos: el detector ONNX se puede ejecutar como etapa previa para recortar regiones de interes antes de la estimacion de pose.
- Prototipado de pipelines de vision: al estar en ONNX y FP16, los pesos se integran facilmente en entornos con ONNX Runtime o TensorRT.
- Investigacion en interaccion persona-objeto: la combinacion de pose corporal y manos egocentricas facilita anotar manipulaciones en datasets.
- Pruebas de integracion y distribucion: el repositorio sirve como espejo para validar la descarga y el empaquetado de pesos en la aplicacion, sin depender de los repositorios originales de NVIDIA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; depende de cada submodelo y del lote de inferencia.
- GPU recomendadas: no disponible en la informacion proporcionada; al ser pesos FP16 y ONNX, se pueden usar GPUs con soporte CUDA o TensorRT.
- Compatibilidad con GPU de consumo: no confirmada; el repositorio total pesa 7,1 GB, pero el requisito real depende del submodelo cargado.
- Opciones de despliegue: ONNX Runtime o TensorRT para `hand_detector.onnx`; PyTorch para los checkpoints `.ckpt` y `.pth`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|
| Capture Studio inference weights (este repo) | Espejo de pesos de vision | ckpt, pth, onnx, npz | NVIDIA Open Model License / OpenMDW 1.1 | Hugging Face (espejo no oficial) |
| nvidia/GEM-X | Modelo original de pose y movimiento | no disponible | NVIDIA Open Model License | Hugging Face (oficial) |
| nvidia/EgoHand-v1 | Modelo original de manos egocentricas | no disponible | OpenMDW 1.1 | Hugging Face (oficial) |
| nvidia/RT-DETR-Hand-Detector-v1 | Detector de manos | no disponible | OpenMDW 1.1 | Hugging Face (oficial) |

No se dispone de datos de rendimiento para comparar cuantitativamente con alternativas.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no soporta generacion de texto, razonamiento, codigo ni tool calling.
- Los pesos son derivados (FP16, sin estado de optimizador) y no las releases originales; pueden diferir en comportamiento numerico.
- NVIDIA no respalda este espejo y los ficheros se ofrecen tal cual, sin garantia.
- Las licencias son mixtas y restrictivas: NVIDIA Open Model License para GEM-X y OpenMDW 1.1 para EgoHand y el detector; es necesario revisar cada `LICENSE` antes de uso comercial.
- No se documentan idiomas, sesgos ni tasas de alucinacion, por tratarse de modelos de vision.
- El repositorio no incluye model cards originales ni detalles de entrenamiento, lo que limita la evaluacion tecnica.
- Riesgo de obsolescencia: el espejo puede no actualizarse con las versiones oficiales de NVIDIA.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/stanisaur/capture-studio-models
- Modelo original GEM-X: https://huggingface.co/nvidia/GEM-X
- Modelo original EgoHand-v1: https://huggingface.co/nvidia/EgoHand-v1
- Modelo original RT-DETR-Hand-Detector-v1: https://huggingface.co/nvidia/RT-DETR-Hand-Detector-v1
