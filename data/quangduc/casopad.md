# quangduc/casopad

## Resumen

CASO-PAD es un bundle offline publicado por el usuario quangduc en Hugging Face para entrenar el sistema CASO-PAD, orientado a la deteccion de ataques de presentacion facial (face anti-spoofing / presentation attack detection). No se trata de un modelo de lenguaje ni de un modelo preentrenado listo para inferencia, sino de un paquete de codigo de entrenamiento, scripts auxiliares y pesos de inicializacion de ImageNet para 13 backbones de vision (MobileNetV3, ResNet, EfficientNet, ConvNeXt, VGG16 y ShuffleNetV2). El pipeline declarado es image-classification y la libreria es PyTorch.

El objetivo del paquete es permitir ejecutar el pipeline completo de entrenamiento CASO-PAD en clusters GPU aislados de internet (air-gapped), sin descargar pesos ni dependencias en tiempo de ejecucion. Incluye 17 archivos de pesos ImageNet (1,42 GB) cacheados para ambas APIs de torchvision, un zip de aproximadamente 1,3 GB, sumas de verificacion SHA256, scripts de comprobacion de entorno y utilidades para generar un wheelhouse de dependencias Python.

La relevancia actual reside en la reproducibilidad en entornos de investigacion con restricciones de red y en la integracion de la tecnica de involution (operador alternativo a la convolucion) dentro de una arquitectura basada en MobileNetV3 para la tarea de anti-spoofing facial. No se dispone de informacion sobre parametros del modelo entrenado, contexto, idiomas ni resultados de benchmarks en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbones de vision torchvision (MobileNetV3 large/small, MobileNetV2, ResNet18/34/50, EfficientNet B0/B1/B2, ConvNeXt tiny/small, VGG16, ShuffleNetV2 x1.0) con modulo de involution en la variante CASO-PAD |
| Parametros totales | no disponible (depende del backbone seleccionado; el bundle no declara un modelo unico) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen; el script de entrenamiento usa `--img_size 256` y `--num_frames 1`) |
| Tipos de cuantizacion | no disponible (el bundle distribuye pesos `.pth` en precision original; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | other (licencia no estandar; requiere revision del autor antes de uso comercial) |
| Formato de pesos | `.pth` (checkpoints PyTorch de ImageNet); el bundle se distribuye como `.zip` de ~1,3 GB |

## Arquitectura y entrenamiento

El paquete contiene el codigo de entrenamiento CASO-PAD (16 archivos `.py`, incluyendo `train.py`, `train_node1.py`, `train_node2.py`, `ddp_common.py`, `build_data.py`, `build_model.py`, `evaluate.py` y `evaluate_fn.py`). La variante `caso_pad` del metodo combina un backbone de vision con un modulo de involution parametrizado por `--inv_kernel 5`, `--inv_groups 120` y `--inv_reduce 4`, segun los comandos de ejemplo de la model card. El entrenamiento soporta ejecucion en una GPU y en multiples nodos con `torchrun` y `--amp bf16`, con opciones de early stopping (`--early_stop_patience 5`).

Los datos de entrenamiento no se incluyen en el bundle: el usuario debe proporcionar los datasets en rutas locales declaradas en `dataset_paths.json`. El loader soporta los layouts de CVPR2023 Wild (`living/` y `spoof/<type>/<subject>/`), OULU-NPU, SiW-Mv2, MSU-MFSD, CASIA-FASD, Replay-Attack/Mobile y ROSE-Youtu. No se especifica en la informacion disponible el numero de tokens, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO (no aplicables a esta tarea). La innovacion tecnica destacable es el uso de involution como sustituto o complemento de la convolucion en el extractor de caracteristicas, junto con el empaquetado offline verificado mediante `check_weights.py` que bloquea cualquier descarga.

## Capacidades

- Clasificacion de imagenes de rostro para deteccion de ataques de presentacion (face anti-spoofing), incluyendo ataques de tipo print, replay y 3D segun los datasets soportados.
- Entrenamiento supervisado con backbones de vision de distinto coste computacional, desde MobileNetV3 small hasta VGG16.
- Entrenamiento distribuido multi-GPU y multi-nodo mediante `torchrun` y DDP (`train_node1.py`, `train_node2.py`, `ddp_common.py`).
- Soporte de precision mixta bf16 en el entrenamiento (`--amp bf16`).
- Evaluacion integrada mediante `evaluate.py` y `evaluate_fn.py`.
- Verificacion de integridad del bundle con `MANIFEST.sha256` (50 archivos) y `SHA256SUMS.txt`.
- Comprobacion de entorno y disponibilidad de pesos sin acceso a red (`check_env.py`, `check_weights.py`).
- Generacion de un wheelhouse de dependencias Python para instalacion offline (`make_wheelhouse.sh`).
- Soporte de multiples datasets de anti-spoofing facial mediante loaders dedicados y un script de validacion (`check_cvpr_dataset.py`).
- No dispone de tool calling, capacidades de agente, procesamiento de lenguaje natural ni vision multimodal.

## Casos de uso

- Entrenamiento en clusters air-gapped: el bundle permite lanzar el pipeline CASO-PAD completo en un nodo H100 sin acceso a internet, ya que los 17 pesos de ImageNet y las dependencias estan cacheados y verificados con `check_weights.py`.
- Reproduccion de experimentos academicos: un investigador puede replicar los resultados de CASO-PAD partiendo del commit `9fc5604` y de los comandos de entrenamiento documentados, con checksums que garantizan la integridad de los archivos.
- Evaluacion comparativa de backbones: al incluir 13 backbones de torchvision, permite entrenar y comparar MobileNetV3, ResNet, EfficientNet, ConvNeXt, VGG16 y ShuffleNetV2 bajo el mismo pipeline y con la misma configuracion de involution.
- Sistemas de verificacion de identidad con deteccion de spoofing: el modelo entrenado resultante puede integrarse en pipelines de autenticacion facial para rechazar imagenes impresas, reproducciones o ataques de presentacion, usando entradas de 256x256 y un solo frame (`--num_frames 1`).
- Despliegue en entornos con requisitos de seguridad estricta: la ausencia de descargas en tiempo de ejecucion y la verificacion SHA256 facilitan la auditoria y el cumplimiento en infraestructuras reguladas.
- Formacion de modelos ligeros para dispositivos de borde: la disponibilidad de backbones MobileNetV3 small/large y ShuffleNetV2 permite entrenar variantes de bajo coste computacional para camaras o terminales con recursos limitados.
- Preparacion de entornos sin internet: `make_wheelhouse.sh` permite generar paquetes `.whl` en una maquina con red y transferirlos al cluster, resolviendo la instalacion de PyTorch 2.4.1+cu124, torchvision 0.19.1, numpy 2.1.1, opencv-headless 4.10, scikit-learn 1.5.2, pillow, tqdm y tensorboard.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente documenta pruebas de verificacion del bundle (integridad SHA256 de 50 archivos, disponibilidad de los 13 backbones y 17 pesos sin red, un epoch de `train.py` sin peticiones de descarga y validez del zip), no metricas de precision del modelo en tareas de anti-spoofing.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Depende del backbone elegido; MobileNetV3 small y ShuffleNetV2 x1.0 son los de menor huella, mientras que VGG16 y ConvNeXt small son los mas exigentes.
- GPU recomendadas: la model card cita explicitamente un nodo H100 para el ejemplo de despliegue; el entrenamiento multi-GPU usa `--nproc_per_node=8`. No se detallan requisitos minimos ni configuraciones con RTX 4090 u otras GPU de consumo.
- Cabe en GPU de consumo: no confirmado en la informacion disponible; previsiblemente los backbones ligeros (MobileNetV3, ShuffleNetV2) si, pero no hay datos publicados.
- Opciones de despliegue: ejecucion nativa con Python 3.9-3.12 y PyTorch >= 2.0 + torchvision; entrenamiento con `torchrun`; alternativa mediante la imagen Docker `quangducc/caso-pad-face-spoofing` en Docker Hub. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.
- Almacenamiento: el zip ocupa aproximadamente 1,3 GB y los pesos ImageNet cacheados 1,42 GB (17 archivos `.pth`); se requiere espacio adicional para los datasets, que no se incluyen.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CASO-PAD (este bundle) | Bundle de entrenamiento + pesos ImageNet para anti-spoofing facial | no disponible (segun backbone) | no aplica | other | Hugging Face, Docker Hub, GitHub upstream |
| Modelos de face anti-spoofing de referencia (p. ej. DeepPixBiS, CDCN, segun literatura) | Modelos de deteccion de spoofing facial | no disponible en esta ficha | no aplica | variable | Repositorios academicos |
| Backbones torchvision sueltos (MobileNetV3, ResNet, etc.) | Clasificadores de imagen genericos | 2,5M-138M aprox. segun backbone | no aplica | BSD-3-Clause en torchvision | torchvision / PyTorch Hub |

No se dispone de datos comparativos de rendimiento entre CASO-PAD y alternativas en la informacion proporcionada. La comparativa se limita a categoria, licencia y disponibilidad.

## Limitaciones y advertencias

- No es un modelo listo para inferencia: es un bundle de codigo de entrenamiento con pesos de inicializacion ImageNet; requiere entrenamiento propio con datasets de anti-spoofing para producir un clasificador util.
- Los datasets no se incluyen en el zip; el usuario debe obtenerlos por separado y respetar sus propias licencias de uso.
- La licencia es `other` y no se detallan sus terminos; es imprescindible contactar con el autor antes de cualquier uso comercial.
- Riesgo de sesgo y generalizacion limitada: el rendimiento dependera de la composicion del dataset de entrenamiento y de la variabilidad demografica, de iluminacion y de dispositivo; la model card no documenta analisis de sesgo.
- Riesgo de alucinacion no aplica en el sentido de modelos generativos, pero si existe riesgo de falsos negativos y falsos positivos en la deteccion de ataques de presentacion, con implicaciones de seguridad en produccion.
- No hay informacion sobre calibracion, umbrales de decision ni metricas de error (APCER, BPCER) en la informacion disponible.
- El bundle esta verificado para el commit `9fc5604` (2026-08-04) y las versiones de dependencias indicadas; cambios de version de PyTorch o torchvision pueden romper la compatibilidad de los pesos cacheados.
- La documentacion original esta en vietnamita; la model card no ofrece traduccion oficial, lo que puede dificultar su adopcion por equipos no familiarizados con el idioma.
- El modelo no soporta texto, audio ni multiples idiomas; cualquier caso de uso linguistico queda fuera de su alcance.

## Enlaces

- Hugging Face: https://huggingface.co/quangduc/casopad
- Codigo upstream en GitHub: https://github.com/Shujaat123/CASO-PAD
- Imagen Docker en Docker Hub: `quangducc/caso-pad-face-spoofing`
