# quangduc/fas_casopad

## Resumen

CASO-PAD es un método de detección de ataques de presentación facial (face anti-spoofing, FAS) orientado a entornos de entrenamiento aislados de internet. El repositorio `quangduc/fas_casopad` no contiene un modelo entrenado listo para inferencia, sino un paquete offline de código, scripts y pesos preentrenados de ImageNet (17 ficheros `.pth`, 1,42 GB) para 13 backbones de torchvision, que permite ejecutar el pipeline completo de entrenamiento de CASO-PAD en clústeres GPU sin conexión externa.

La propuesta técnica combina backbones convolucionales estándar (`mobilenet_v3_large`, `resnet50`, `efficientnet_b0`, `convnext_tiny`, entre otros) con módulos de involution parametrizados por `--inv_kernel`, `--inv_groups` e `--inv_reduce`, entrenados sobre datasets de anti-spoofing como CVPR2023 Wild, OULU-NPU, SiW-Mv2, MSU-MFSD, CASIA-FASD, Replay-Attack y ROSE-Youtu. El paquete incluye soporte para entrenamiento distribuido (DDP con `torchrun`), precisión mixta `bf16` y scripts de verificación previa (`preflight.sh`, `check_weights.py`) que bloquean cualquier descarga en tiempo de ejecución.

Su relevancia actual radica en el escenario de despliegue air-gapped: muchos equipos de biometría y seguridad necesitan reproducir experimentos de investigación sin acceso a PyPI ni a los servidores de pesos de torchvision. El bundle resuelve esa fricción empaquetando código, dependencias y checkpoints en un único ZIP de aproximadamente 1,3 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone CNN de torchvision (MobileNetV3, MobileNetV2, ResNet, EfficientNet-B0/B1/B2, ConvNeXt-Tiny/Small, VGG16, ShuffleNetV2) con módulos de involution para CASO-PAD |
| Parametros totales | No disponible (depende del backbone seleccionado; el repo no publica cifras) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de clasificación de imagen) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (tarea de visión, sin componente textual) |
| Licencia | other (sin términos especificados en la información disponible) |
| Formato de pesos | `.pth` (checkpoints de torchvision para los 13 backbones); código Python y scripts shell en el bundle |
| Tamano del repo | 6,6 GB |
| Pipeline | image-classification |
| Libreria | pytorch |
| Requisitos de entorno | Python 3.9-3.12, PyTorch >= 2.0, torchvision, numpy, opencv-headless, scikit-learn, pillow, tqdm, tensorboard |

## Arquitectura y entrenamiento

El sistema se apoya en backbones convolucionales preentrenados en ImageNet, cacheados en el bundle en dos variantes de API de torchvision (`weights="DEFAULT"` y `pretrained=True`) para evitar descargas en tiempo de ejecución. Sobre esos backbones, el método CASO-PAD introduce capas de involution configurables mediante tres hiperparámetros: `--inv_kernel` (tamaño de kernel, valor de paper 5), `--inv_groups` (120) y `--inv_reduce` (4). La model card advierte explícitamente de que `--inv_kernel` afecta a la arquitectura y no solo al entrenamiento, por lo que cambiar su valor produce un modelo distinto.

El entrenamiento se ejecuta con `train.py` (una GPU) o `train_node1.py` (DDP con `torchrun`, 4 u 8 GPU), con precisión mixta `bf16` y escalado de learning rate según el batch global: `1e-4` para 1 GPU con batch 32, `3e-4` para 4 GPU × 64, `4e-4` para 8 GPU × 64, siguiendo la regla `1e-4 × sqrt(global/32)`. Los loaders incluidos cubren CVPR2023 Wild (estructura `living/` y `spoof/<type>/<subject>/`), OULU-NPU, SiW-Mv2, MSU-MFSD, CASIA-FASD, Replay-Attack/Mobile y ROSE-Youtu. No se documentan en la información disponible el número de tokens, la composición exacta del dataset ni si se aplicó RLHF o DPO (no aplica a una tarea de clasificación de imagen).

## Capacidades

- Clasificación binaria de imágenes faciales para distinguir caras reales de intentos de suplantación (presentation attack detection).
- Detección de ataques de presentación en múltiples datasets de referencia: CVPR2023 Wild, OULU-NPU, SiW-Mv2, MSU-MFSD, CASIA-FASD, Replay-Attack y ROSE-Youtu.
- Entrenamiento reproducible en modo offline y air-gapped, con verificación de integridad de pesos (`check_weights.py`) y preflight de entorno (`preflight.sh`).
- Entrenamiento distribuido en un nodo con 4 u 8 GPU mediante `torchrun` y DDP.
- Precisión mixta `bf16` para reducir huella de memoria y acelerar el entrenamiento en GPU modernas.
- Selección de backbone entre 13 arquitecturas convolucionales de torchvision.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión generativa, audio ni modo de pensamiento (etiquetas think).

## Casos de uso

- **Investigación en anti-spoofing facial en entornos aislados**: equipos con clústeres sin salida a internet pueden reproducir el pipeline CASO-PAD sin depender de PyPI ni de los servidores de torchvision, gracias a los 17 checkpoints cacheados y al `wheelhouse` opcional.
- **Desarrollo de sistemas de verificación de identidad**: usar el modelo entrenado como clasificador de segundo factor en pipelines de reconocimiento facial para rechazar ataques de presentación (fotos impresas, pantallas, máscaras) antes de la comparación biométrica.
- **Auditoría de sesgos y robustez en biometría**: los loaders para siete datasets permiten entrenar y evaluar el mismo método en dominios distintos (CVPR2023, OULU-NPU, SiW-Mv2, MSU-MFSD, CASIA-FASD, Replay-Attack, ROSE-Youtu) y comparar tasas de error por tipo de ataque.
- **Investigación académica reproducible**: el bundle fija versiones (torch 2.4.1+cu124, torchvision 0.19.1, numpy 2.1.1, opencv-headless 4.10, scikit-learn 1.5.2) y publica `MANIFEST.sha256` y `SHA256SUMS.txt`, lo que facilita la reproducibilidad de resultados en papers.
- **Integración en pipelines de control de acceso**: un modelo entrenado con CASO-PAD puede desplegarse como clasificador de imagen en un servicio de verificación de acceso físico, siempre que se valide la licencia antes de uso comercial.
- **Formación y transferencia a nuevos backbones**: el código permite sustituir el backbone entre 13 opciones cacheadas y comparar coste computacional frente a precisión, útil para equipos que necesitan ajustar el modelo a GPU de gama media.
- **Preparación de datos y control de calidad**: los scripts `check_cvpr_dataset.py` y `check_dataset_integrity.py` permiten validar la estructura de directorios y detectar imágenes corruptas antes de lanzar entrenamientos largos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card describe el bundle de entrenamiento y los comandos de ejecución, pero no incluye métricas como APCER, BPCER, ACER, HTER ni comparaciones numéricas con otros métodos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Depende del backbone elegido (MobileNetV3-Small es el más ligero; ConvNeXt-Small y VGG16 los más pesados) y de la resolución de entrada (`--img_size` por defecto 224, valor de paper 256).
- GPU recomendadas: la model card menciona explícitamente un nodo H100 como ejemplo de despliegue y comandos para 1, 4 y 8 GPU por nodo; no se detallan modelos concretos adicionales.
- Cabe en GPU de consumo: no se confirma en la información disponible, aunque los backbones MobileNet y ShuffleNet son ligeros y podrían ejecutarse en GPU de consumo; el repositorio no publica mediciones.
- Opciones de despliegue: entrenamiento nativo con Python y PyTorch (`train.py`, `train_node1.py` con `torchrun`); imagen Docker disponible en Docker Hub (`quangducc/caso-pad-face-spoofing`); instalación offline mediante `make_wheelhouse.sh` y `pip install --no-index --find-links wheelhouse`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador de imagen).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros métodos de face anti-spoofing (por ejemplo, DeepPixBiS, CDCN, PatchNet o métodos basados en transformers) ni cifras de rendimiento que permitan establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- El repositorio no contiene un modelo entrenado listo para inferencia: es un bundle de código, scripts y pesos de ImageNet para entrenar CASO-PAD desde cero.
- La licencia es `other` sin términos detallados en la información disponible; debe revisarse antes de cualquier uso comercial o redistribución.
- Cinco flags tienen valores por defecto distintos a la configuración del paper (`--img_size` 224 frente a 256, `--num_frames`/`--num_frames_val` 3 frente a 1, `--scheduler` cosine frente a none, `--early_stop_patience` 30 frente a 5, `--inv_kernel` 7 frente a 5). Cambiar `--inv_kernel` altera la arquitectura, no solo el entrenamiento.
- El bundle depende de versiones concretas de librerías (torch 2.4.1+cu124, torchvision 0.19.1, numpy 2.1.1, opencv-headless 4.10, scikit-learn 1.5.2); discrepancias pueden romper la reproducibilidad.
- Los datasets no se incluyen en el ZIP y deben estar disponibles en la máquina destino; los loaders asumen layouts específicos (por ejemplo, CVPR2023 Wild con `living/` y `spoof/<type>/<subject>/`).
- No se documentan sesgos conocidos, tasas de alucinación (no aplica a clasificación de imagen) ni limitaciones de idioma.
- El tamaño del repo (6,6 GB) y del ZIP principal (~1,3 GB) implican requisitos de disco y ancho de banda considerables para la transferencia inicial.
- El paquete está orientado a entrenamiento; no se documenta un proceso de exportación a formatos de inferencia optimizados (ONNX, TensorRT, etc.).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/quangduc/fas_casopad
- Código upstream en GitHub: https://github.com/Shujaat123/CASO-PAD
- Imagen Docker en Docker Hub: `quangducc/caso-pad-face-spoofing`
- Repositorio relacionado mencionado en la model card: `cvpr2024-face-anti-spoofing-challenge` (parche offline `cvpr2024-cvpr2023-offline-patch-2026-12-01.zip`, 68 MB, con guía `CVPR2023_TRAIN.md`)
