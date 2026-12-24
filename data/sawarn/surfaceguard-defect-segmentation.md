# Sawarn/surfaceguard-defect-segmentation

## Resumen

SurfaceGuard es un modelo de segmentacion de defectos superficiales en tiras de imagen en escala de grises de 128x800 pixeles, desarrollado por el usuario Sawarn (Atul Kumar, 24f2003045) en el marco del proyecto de Deep Learning y GenAI del IIT Madras BS. Su tarea es la segmentacion semantica multietiqueta (cuatro tipos de defecto) sobre imagenes industriales de inspeccion, con soporte adicional para deteccion de piezas vacias (sin defecto).

El modelo combina dos arquitecturas de segmentacion (U-Net con backbone ResNet-34 y FPN con backbone EfficientNet-B3) en un ensemble, con TTA de flip y post-procesado por clase ajustado sobre una particion de validacion reservada. El ensemble U-Net ResNet-34 + FPN EfficientNet-B3 obtiene una puntuacion de validacion de 0,7405 (0,7220 con umbral 0,5) y 36,9 millones de parametros.

Su relevancia radica en ser un ejemplo reproducible de automatizacion de control de calidad industrial en formato ONNX y PyTorch, con pesos abiertos bajo licencia MIT y una demo publica en Hugging Face Spaces. Sin embargo, el modelo no ha recibido traccion (0 descargas, 0 likes) y la informacion publicada sobre datos de entrenamiento y benchmarks es limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble U-Net (ResNet-34) + FPN (EfficientNet-B3); tambien disponible U-Net scratch |
| Parametros totales | 36,9086 M (ensemble U-Net ResNet-34 + FPN EfficientNet-B3); 44,7598 M con U-Net scratch adicional; 7,85 M U-Net scratch |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision); entrada 1x1x128x800 normalizada en [0, 1] |
| Tipos de cuantizacion | No disponible (se distribuyen pesos PyTorch y exportacion ONNX) |
| Idiomas soportados | No aplica (modelo de vision) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`weights/*.pt`, state dict + config) y ONNX |

## Arquitectura y entrenamiento

SurfaceGuard se compone de dos ramas de segmentacion semantica combinadas en ensemble. La primera es una U-Net con backbone ResNet-34 (24,43 M de parametros en solitario); la segunda es una Feature Pyramid Network con backbone EfficientNet-B3 (12,48 M en solitario). El autor tambien evalua variantes con una U-Net entrenada desde cero (7,85 M), y un ensemble de tres modelos que alcanza 0,7414 de score con 44,76 M de parametros.

El preprocesado de entrada es una imagen en escala de grises de 128x800 con valores en [0, 1]. La inferencia aplica test-time augmentation (flip) y post-procesado por clase con parametros ajustados en un fold de validacion reservado (`pp_params.json`). No se detallan en la model card el numero de tokens de entrenamiento, la composicion del dataset, ni si se empleo RLHF o DPO, dado que se trata de un modelo de vision supervisado.

El proyecto aparece vinculado a la asignatura de Deep Learning y GenAI del IIT Madras BS (trabajo de Atul Kumar, identificador 24f2003045).

## Capacidades

- Segmentacion semantica de cuatro tipos de defecto superficial sobre tiras de imagen de 128x800 en escala de grises.
- Deteccion de piezas vacias (sin defecto) mediante la metrica empty_acc reportada.
- Inferencia en PyTorch (state dict) y exportacion a ONNX para despliegue ligero.
- Ensemble de modelos y TTA de flip para mejorar la robustez del la segmentacion.
- Post-procesado por clase configurable via `pp_params.json`.
- No estan documentadas capacidades de generacion de texto, tool calling, agentes, vision general o audio.

## Casos de uso

- Control de calidad en linea de produccion metalica: el modelo segmenta cuatro tipos de defecto sobre tiras en escala de grises, lo que permite integrarlo en camaras line-scan industriales con resolucion 128x800 y descartar piezas defectuosas automaticamente.
- Inspeccion de superficies textiles o de papel: la entrada en escala de grises y la resolucion reducida son compatibles con sensores lineales de bajo coste, y el formato ONNX permite desplegar en CPU/GPU de borde.
- Deteccion de piezas vacias en lineas de montaje: la metrica empty_acc (0,9181 en el ensemble principal) permite clasificar piezas correctas sin necesidad de un clasificador adicional.
- Prototipado academico y comparativa de arquitecturas de segmentacion: el modelo sirve como baseline reproducible para comparar U-Net scratch, U-Net ResNet-34, FPN EfficientNet-B3 y combinaciones, con puntuaciones documentadas.
- Auditoria de calidad en lotes historicos de imagenes: el bajo coste computacional (36,9 M de parametros) permite procesar retrospectivamente archivos de imagenes en servidores sin GPU dedicada.
- Integracion en pipelines de vision embebida: la exportacion ONNX facilita el despliegue via ONNX Runtime en dispositivos edge o en cadenas de inspeccion con latencia controlada.

## Benchmarks y rendimiento

Resultados de validacion reportados en la model card (no se especifican los benchmarks MMLU, HumanEval o GSM8K, que no aplican a un modelo de vision):

| Opcion | raw_score | score | fg_dice | fp_score | empty_acc | params (M) |
|---|---|---|---|---|---|---|
| Scratch U-Net + U-Net ResNet-34 + FPN EfficientNet-B3 | 0,7223 | 0,7414 | 0,6672 | 0,9147 | 0,9140 | 44,7598 |
| U-Net ResNet-34 + FPN EfficientNet-B3 | 0,7220 | 0,7405 | 0,6638 | 0,9201 | 0,9181 | 36,9086 |
| Scratch U-Net + FPN EfficientNet-B3 | 0,7130 | 0,7339 | 0,6573 | 0,9127 | 0,9124 | 20,3272 |
| FPN EfficientNet-B3 | 0,6993 | 0,7302 | 0,6604 | 0,8912 | 0,8969 | 12,4760 |
| Scratch U-Net + U-Net ResNet-34 | 0,7044 | 0,7221 | 0,6293 | 0,9428 | 0,9308 | 32,2838 |
| U-Net ResNet-34 | 0,6942 | 0,7177 | 0,6351 | 0,9113 | 0,9088 | 24,4326 |
| Scratch U-Net | 0,6496 | 0,6905 | 0,6049 | 0,8915 | 0,8875 | 7,8512 |

El ensemble principal reporta score 0,7405 con umbral 0,5 frente a 0,7220 con el umbral por defecto; la opcion de tres modelos sube a 0,7414.

## Requisitos de hardware

- VRAM estimada para inferencia: modelo de ~37 M de parametros; en FP32 aproximadamente 150 MB de pesos, mas activaciones de la U-Net/FPN a resolucion 128x800 (estimacion no publicada por el autor).
- GPU recomendadas: no especificadas por el autor; por tamano, cabe en cualquier GPU consumer (GTX 1060, RTX 3060, RTX 4090) y en GPU de centro de datos (T4, A10, A100).
- Cabe en GPU consumer: si, con amplio margen.
- Opciones de despliegue: PyTorch nativo (`weights/*.pt`), ONNX Runtime (exportacion ONNX incluida en el repo), y despliegue en Hugging Face Spaces (demo publica).
- Latencia y throughput estimados: no disponibles; el autor no publica mediciones de latencia o throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SurfaceGuard (ensemble U-Net ResNet-34 + FPN EfficientNet-B3) | 36,9 M | 1x1x128x800 grayscale | score 0,7405 en validacion interna | MIT | Hugging Face, demo Space |
| SurfaceGuard (FPN EfficientNet-B3) | 12,48 M | 1x1x128x800 grayscale | score 0,7302 | MIT | Incluido en el repo |
| SurfaceGuard (U-Net ResNet-34) | 24,43 M | 1x1x128x800 grayscale | score 0,7177 | MIT | Incluido en el repo |
| Modelos comparables de segmentacion de defectos | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos publicos en la informacion proporcionada sobre modelos comparables especificos de segmentacion de defectos entrenados bajo condiciones equivalentes.

## Limitaciones y advertencias

- La model card no documenta composicion del dataset, numero de imagenes ni procedencia de los datos, lo que impide evaluar sesgos y generalizacion fuera del dominio de las tiras 128x800 en escala de grises.
- Las metricas reportadas (score, fg_dice, fp_score, empty_acc) se midieron sobre una particion de validacion reservada del propio autor; no incluyen evaluacion en test externo ni comparacion con modelos de terceros.
- La resolucion fija de 128x800 limita la deteccion de defectos significativamente menores que unos pocos pixeles.
- El modelo es de dominio especifico (cuatro clases de defecto sobre tiras en escala de grises); no es transferible sin reentrenamiento a otros tipos de imagenes o de defectos.
- Riesgo de alucinacion: no aplica en sentido generativo, pero existe riesgo de falsos positivos y negativos en el mapa de segmentacion, reflejado en fg_dice de 0,6638 en el ensemble principal.
- La licencia MIT permite uso comercial y modificacion sin restricciones, siempre que se incluya el aviso de copyright.
- No hay datos de latencia ni throughput, por lo que la idoneidad para produccion en tiempo real debe validarse localmente.
- El repositorio tiene 0 descargas y 0 likes y fue creado el 2026-11-03; la ausencia de adopcion comunitaria implica soporte y mantenimiento inciertos.

## Enlaces

- Hugging Face: https://huggingface.co/Sawarn/surfaceguard-defect-segmentation
- Demo (Hugging Face Spaces): https://huggingface.co/spaces/Sawarn/surfaceguard-demo
