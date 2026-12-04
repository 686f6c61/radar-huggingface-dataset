# quangduc/casopad3

## Resumen

CASO-PAD es un paquete offline (bundle) publicado en Hugging Face por el usuario `quangduc` que contiene el codigo de entrenamiento completo del sistema CASO-PAD para deteccion de ataques de presentacion facial (face anti-spoofing, PAD). No se trata de un modelo preentrenado listo para inferencia, sino de un entorno reproducible que incluye 16 scripts Python, 17 ficheros de pesos ImageNet (1,42 GB) para 13 backbones de torchvision y utilidades de verificacion, disenado para entrenar en clusters GPU sin conexion a internet (air-gapped).

El sistema combina backbones clasicos de vision (MobileNetV3, ResNet, EfficientNet, ConvNeXt, VGG, ShuffleNet) con un modulo de involucion configurable (`--inv_kernel`, `--inv_groups`, `--inv_reduce`), orientado a la deteccion de ataques de presentacion en imagenes faciales. El bundle esta pensado para el dataset CVPR2023 Wild y otros corpus de PAD (OULU-NPU, SiW-Mv2, MSU-MFSD, CASIA-FASD, Replay-Attack, ROSE-Youtu).

Es relevante para equipos que necesitan reproducir experimentos de PAD en entornos sin salida a internet, ya que elimina toda dependencia de descargas en tiempo de ejecucion (verificado con `check_weights.py`, que bloquea cualquier descarga). El repositorio pesa 6,6 GB y se distribuye bajo licencia "other" (no estandar). No se proporcionan pesos entrenados del modelo final ni resultados de benchmarks en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN con modulo de involucion (backbones torchvision: MobileNetV3, ResNet, EfficientNet, ConvNeXt, VGG, ShuffleNet) |
| Parametros totales | no disponible (depende del backbone seleccionado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de clasificacion de imagen) |
| Tipos de cuantizacion | no disponible (solo pesos FP32 de ImageNet en formato .pth) |
| Idiomas soportados | no aplica (clasificacion de imagen) |
| Licencia | other |
| Formato de pesos | .pth (PyTorch), bundle .zip |

## Arquitectura y entrenamiento

CASO-PAD se construye sobre backbones convolucionales de torchvision (13 variantes cacheadas: `mobilenet_v3_large`, `mobilenet_v3_small`, `mobilenet_v2`, `resnet18/34/50`, `efficientnet_b0/b1/b2`, `convnext_tiny/small`, `vgg16`, `shufflenet_v2_x1_0`). Sobre el backbone se anade un modulo de involucion con kernel, grupos y factor de reduccion configurables, que constituye parte de la arquitectura del metodo y no solo un hiperparametro. El entrenamiento admite imagenes de 224 o 256 px, uno o varios frames por muestra, AMP en bf16, optimizador Adam, scheduler opcional (cosine por defecto) y parada temprana configurable.

El bundle incluye scripts de entrenamiento single-GPU (`train.py`) y multi-GPU con DDP (`train_node1.py`, `train_node2.py`, `ddp_common.py`), ademas de evaluacion (`evaluate.py`, `evaluate_fn.py`), construccion de datos (`build_data.py` con loader CVPR2023) y verificacion de integridad de dataset. Se documenta un escalado de learning rate por batch global (`1e-4 × sqrt(global/32)`). No se detalla en la informacion disponible el volumen de tokens, la composicion exacta del dataset ni si se empleo RLHF/DPO (no aplica a clasificacion de imagen).

## Capacidades

- Clasificacion binaria de imagenes faciales como reales o ataques de presentacion (spoof).
- Deteccion de ataques de presentacion (PAD) sobre datasets estandar de face anti-spoofing.
- Entrenamiento reproducible en entornos offline y air-gapped sin descargas en runtime.
- Soporte de entrenamiento single-GPU y multi-GPU con DDP (1 nodo x 4 u 8 GPU documentado).
- Compatibilidad con multiples datasets: CVPR2023 Wild, OULU-NPU, SiW-Mv2, MSU-MFSD, CASIA-FASD, Replay-Attack/Mobile, ROSE-Youtu.
- Utilidades de verificacion: `check_env.py`, `check_weights.py`, `preflight.sh`, `check_dataset_integrity.py` (deteccion de imagenes corruptas).
- Patch adicional para el repositorio `cvpr2024-face-anti-spoofing-challenge` (protocolo p2.1 sobre CVPR2023, 2 GPU, offline).
- No soporta generacion de texto, tool calling, agentes ni capacidades multilingues (no es un modelo de lenguaje).

## Casos de uso

- Despliegue de sistemas de verificacion de identidad: el modelo puede entrenarse para distinguir rostros reales de ataques de presentacion (fotos impresas, pantallas, mascaras) en procesos KYC, aprovechando el modulo de involucion para capturar patrones locales de textura.
- Control de acceso fisico: integracion en tornos o puertas con camara para validar que la persona presente es real y no una reproduccion, usando backbones ligeros como MobileNetV3 para inferencia en tiempo real.
- Reproduccion de experimentos academicos de PAD: el bundle permite replicar el protocolo del paper CASO-PAD en clusters sin internet, con paridad de configuracion documentada (kernel 5, 256 px, 1 frame).
- Auditoria de datasets de face anti-spoofing: `check_dataset_integrity.py` y `check_cvpr_dataset.py` permiten validar corpus antes de entrenar, detectando imagenes corruptas o layouts incorrectos.
- Entrenamiento en entornos regulados o aislados: bancos, defensa o sanidad que operan clusters GPU sin salida a internet pueden usar el bundle con `wheelhouse/` para instalar dependencias offline.
- Investigacion comparativa de backbones: los 13 backbones cacheados permiten evaluar el impacto del backbone en la deteccion de ataques sin descargar pesos en cada experimento.
- Integracion en pipelines de autenticacion biometrica: el modelo entrenado puede exportarse y servirse junto a modulos de deteccion facial y reconocimiento, aportando la capa de anti-spoofing.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (depende del backbone; MobileNetV3 y ShuffleNet caben en GPUs de 4-8 GB, ResNet50 y ConvNeXt requieren 8-16 GB en FP32 con batch moderado).
- GPU recomendadas para entrenamiento: H100 (documentado en el ejemplo de despliegue), A100, y en general GPUs con soporte CUDA y bf16.
- Cabe en GPU de consumo: si, con backbones ligeros (MobileNetV3, ShuffleNet, ResNet18) en RTX 3060/4060 o superiores; los backbones grandes requieren GPUs de mayor VRAM.
- Opciones de despliegue: PyTorch nativo (scripts incluidos), `torchrun` para DDP; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplica a clasificacion de imagen).
- Latencia y throughput estimados: no disponibles.
- Almacenamiento: el bundle ocupa 1,3 GB comprimido y el repositorio 6,6 GB; se recomienda espacio adicional para datasets.
- Requisitos de software: Python 3.9-3.12, PyTorch >= 2.0 con torchvision, numpy, opencv-headless, scikit-learn, pillow, tqdm, tensorboard; torch 2.4.1+cu124 y torchvision 0.19.1 en el entorno de referencia.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CASO-PAD (este bundle) | Codigo de entrenamiento PAD con backbones CNN | no disponible (depende del backbone) | no aplica | other | Hugging Face (bundle offline) |
| DeepPixBiS | Deteccion de PAD con pixeles y profundidad | no disponible | no aplica | no disponible | Implementaciones publicas en repos de investigacion |
| CDCN (Central Difference Convolutional Networks) | Deteccion de PAD con convoluciones de diferencia central | no disponible | no aplica | no disponible | Codigo publico en GitHub |
| FaceBagNet | Deteccion de PAD multi-modal | no disponible | no aplica | no disponible | Codigo publico en repos academicos |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada; la comparativa se limita a categoria y disponibilidad.

## Limitaciones y advertencias

- No es un modelo preentrenado: el bundle contiene codigo de entrenamiento y pesos ImageNet de inicializacion, no un checkpoint final de PAD listo para usar.
- No se incluyen datasets en el zip; el usuario debe disponer de CVPR2023 u otros corpus y declarar rutas en `dataset_paths.json`.
- La licencia "other" no especifica terminos de uso comercial; es necesario contactar con el autor o revisar el repositorio upstream antes de un despliegue en produccion.
- El autor advierte de cinco flags con valores por defecto distintos a la configuracion del paper (`--img_size`, `--num_frames`, `--num_frames_val`, `--scheduler`, `--early_stop_patience`, `--inv_kernel`); omitirlos produce un modelo distinto al publicado.
- El modelo card esta redactado en vietnamita; la documentacion en castellano o ingles no esta disponible.
- No se documentan sesgos conocidos ni tasas de alucinacion (no aplica a clasificacion de imagen), pero la deteccion de PAD es sensible a condiciones de iluminacion, calidad de camara y diversidad demografica del dataset de entrenamiento.
- El repositorio tiene 0 descargas y 0 likes, sin validacion externa de la comunidad.
- El ejemplo de despliegue asume un cluster con `scp`, `torchrun` y acceso a `dataset_paths.json`; no se cubre el caso de inferencia en produccion con servidores HTTP.
- Riesgo de sobreajuste al dataset CVPR2023 Wild si no se valida en corpus independientes (OULU-NPU, SiW-Mv2, etc.).

## Enlaces

- Hugging Face: https://huggingface.co/quangduc/casopad3
- Codigo upstream: https://github.com/Shujaat123/CASO-PAD
- Imagen Docker: `quangducc/caso-pad-face-spoofing` en Docker Hub
- Repositorio de referencia del challenge: `cvpr2024-face-anti-spoofing-challenge` (parche offline incluido en el bundle)
