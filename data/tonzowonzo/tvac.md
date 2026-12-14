# tonzowonzo/TVAC

## Resumen

TVAC (Thermal Video Animal Classifier) es un conjunto de tres modelos de clasificación de vídeo diseñados para identificar fauna salvaje de Nueva Zelanda en clips térmicos LWIR radiométricos capturados por cámaras FLIR Lepton 3 y 3.5 (160×120 píxeles, ~9 fps) del proyecto Cacophony. Lo desarrolla Tim Iles (`tonzowonzo`) en el contexto del programa Predator Free 2050, cuyo objetivo es erradicar depredadores invasores del país. El modelo resuelve un problema concreto de conservación: clasificar automáticamente tracks de animales a partir de vídeo térmico bruto, sin GPS ni detector YOLO intermedio.

La suite `v0.8.1` incluye un teacher V-JEPA 2.1 ViT-L de 304M parámetros (FP16, 612 MB), un student ConvNeXt-Nano 2.5D de 9,16M parámetros (ONNX 36 MB / INT8 10 MB) y un student ConvNeXt-Atto 2.5D de 2,12M parámetros (ONNX 8,6 MB / INT8 2,4 MB) pensado para Raspberry Pi. Los tres comparten el mismo preprocesado (tubes radiométricos de 48×48 con 3 canales más 76 características cinemáticas y de física térmica sin fuga de datos) y un espacio de salida de 19 clases (las 18 clases de producción de Cacophony más `insect`).

La relevancia actual reside en que demuestra que es posible llevar clasificación de vídeo térmico a hardware de borde (9,5 ms por track en CPU de 4 hilos con el modelo Atto) manteniendo una precisión global del 91,7% en un test de 38.308 tracks procedentes de 140 cámaras no vistas durante el entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Teacher: V-JEPA 2.1 ViT-L; Students: ConvNeXt-Nano 2.5D (T=32) y ConvNeXt-Atto 2.5D (T=16) |
| Parametros totales | Teacher 304M; Nano 9,16M; Atto 2,12M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (clasificación de vídeo; tracks de T=32 o T=16 frames) |
| Tipos de cuantizacion | FP16 (teacher), ONNX FP32 e INT8 (students) |
| Idiomas soportados | No disponible (modelo no lingüístico) |
| Licencia | CC BY-SA 4.0 (pesos); código MIT; backbone V-JEPA 2.1 MIT |
| Formato de pesos | safetensors (teacher y students), ONNX y ONNX INT8 (students) |

## Arquitectura y entrenamiento

El teacher es un V-JEPA 2.1 ViT-L de 304M parámetros afinado (`ft2`) sobre el archivo térmico de Cacophony. Los students son ConvNeXt en configuración 2.5D, es decir, convoluciones 2D aplicadas sobre tubes temporales de 32 frames (Nano) o 16 frames (Atto), lo que reduce drásticamente el coste computacional frente a un transformer de vídeo completo. Todos los modelos comparten el mismo pipeline de preprocesado: tubes radiométricos de 48×48 con 3 canales más 76 características de cinemática y física térmica, sin usar GPS ni un detector YOLO previo, lo que elimina fugas de información entre entrenamiento y test.

El conjunto de evaluación es el Cacophony 2026 Official Test, con 38.308 tracks y 140 unidades de cámara no vistas durante el entrenamiento, evaluado con una prior de entrenamiento Bayes sin ajuste (`τ = 1.0`). El autor reporta además un ensemble `v8_L + 0.35·nano` con `clip_pool` que alcanza 81,0 de F1 en 18 clases, 82,6 en 16 clases, 91,2 de F1 PF2050 y 93,7% de accuracy. No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO (no aplicable en clasificación).

## Capacidades

- Clasificación de vídeo térmico en 19 clases (18 de producción de Cacophony más `insect`, plegada en `false-positive` al puntuar en 18 clases).
- Identificación de depredadores objetivo de Predator Free 2050 (F1 macro de 90,8 en el teacher con `clip_pool`).
- Procesamiento de clips crudos `.cptv` y `.hdf5` de cámaras FLIR Lepton 3 y 3.5.
- Inferencia sin PyTorch mediante ONNX Runtime (solo `onnxruntime` y `numpy` en Raspberry Pi).
- Extracción de características cinemáticas y de física térmica integrada en el preprocesado (76 features).
- Soporte de ensemble entre teacher y student para mejorar F1.
- Detección automática de endianness en frames CPTV de 16 bits (firmware TC2 de finales de 2024 y 2025).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un clasificador de vídeo, no un modelo generativo.

## Casos de uso

- Monitorización de depredadores en trampas automáticas: el modelo Atto (2,12M parámetros, 9,5 ms en CPU de 4 hilos) puede ejecutarse en la propia Raspberry Pi conectada a la cámara térmica para clasificar tracks en tiempo real y activar una trampa o alerta solo cuando detecta una especie objetivo.
- Despliegue en campo sin conectividad: al no requerir PyTorch ni GPU, el modelo ONNX INT8 de 2,4 MB cabe en dispositivos de bajo consumo y permite clasificación offline en reservas remotas de Nueva Zelanda.
- Triaje de archivos térmicos históricos: el teacher V-JEPA 2.1 ViT-L procesa lotes de clips `.cptv` en servidor para etiquetar grandes volúmenes del archivo de Cacophony con una F1 macro de 80,0 en 18 clases.
- Investigación ecológica y estimación de poblaciones: la clasificación por track con características cinemáticas permite agregar conteos por especie y cámara para estudios de abundancia relativa.
- Validación de falsos positivos: la clase `insect` plegada en `false-positive` ayuda a filtrar detecciones espurias provocadas por insectos u oclusiones en la lente térmica.
- Sistemas de alerta temprana en conservación: integrado en pipelines de Cacophony, el ensemble teacher + student (81,0 F1 en 18 clases) puede priorizar revisiones humanas sobre los tracks con mayor incertidumbre.
- Docencia y prototipado en visión térmica: los tres modelos con preprocesado idéntico permiten comparar arquitecturas transformer vs. convolucional y técnicas de destilación en un caso real de conservación.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre Cacophony 2026 Official Test (38.308 tracks, 140 cámaras no vistas):

| Modelo | 18-cls F1 (per-track) | 18-cls F1 (+clip_pool) | PF2050 F1 (+clip_pool) | Accuracy (+clip_pool) |
|---|---:|---:|---:|---:|
| TVAC v8_L (304M ViT-L teacher) | 78,0 | 80,0 | 90,8 | 93,3% |
| TVAC v8.1 convnext-nano (9,16M) | 76,2 | 77,9 | 88,8 | 92,6% |
| TVAC v8.1 convnext-atto (2,12M) | 74,3 | 76,7 | 86,7 | 91,7% |
| Ensemble v8_L + 0,35·nano (+clip_pool) | 81,0 | — | 91,2 | 93,7% |

Latencia declarada: Nano 52,8 ms en CPU de 4 hilos y 2,15 ms en MPS; Atto 9,5 ms en CPU de 4 hilos y 0,42 ms en MPS.

## Requisitos de hardware

- Teacher (304M, FP16, 612 MB): requiere GPU para inferencia práctica; cabe en GPUs de consumo con al menos 2 GB de VRAM libre (RTX 3060, RTX 4090, A100, H100). No se especifica latencia.
- Student Nano (9,16M, ONNX 36 MB / INT8 10 MB): ejecutable en CPU de 4 hilos a 52,8 ms por track; cabe en cualquier GPU de consumo y en servidores sin acelerador.
- Student Atto (2,12M, ONNX 8,6 MB / INT8 2,4 MB): diseñado para Raspberry Pi; 9,5 ms en CPU de 4 hilos, 0,42 ms en MPS. Cabe en cualquier GPU de consumo y en dispositivos de borde.
- Despliegue: ONNX Runtime (recomendado para students, sin PyTorch), paquete `tvac` con `uv` para el pipeline completo, `pi_infer.py` para Raspberry Pi. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a clasificación de vídeo).
- Throughput estimado: con Atto a 9,5 ms por track en CPU, ~105 tracks/s por núcleo efectivo en configuración de 4 hilos; con Nano, ~19 tracks/s en las mismas condiciones.

## Comparativa con modelos similares

No se han proporcionado comparativas con otros modelos de clasificación de fauna térmica en la información disponible. Como referencia interna de la propia suite:

| Modelo | Parametros | Formato | 18-cls F1 (+clip_pool) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| TVAC v8_L (teacher) | 304M | safetensors FP16 | 80,0 | CC BY-SA 4.0 | Hugging Face |
| TVAC v8.1 Nano | 9,16M | ONNX / INT8 / safetensors | 77,9 | CC BY-SA 4.0 | Hugging Face |
| TVAC v8.1 Atto | 2,12M | ONNX / INT8 / safetensors | 76,7 | CC BY-SA 4.0 | Hugging Face |

No disponible la comparación con alternativas externas (por ejemplo, clasificadores genéricos de vídeo o modelos de vida salvaje en RGB) porque no se aportan datos.

## Limitaciones y advertencias

- Ruido en la etiqueta `penguin` de una sola cámara (`site 2014`): el teacher logra 96,2% de recall (50/52) en pingüinos reales, pero 286 de 292 falsos positivos de pingüino provienen de esa cámara, donde aves costeras erguidas se etiquetan genéricamente como `bird` (afecta igual al baseline de producción de Cacophony).
- Conjunto de test de `deer` muy reducido: los 24 tracks oficiales provienen de una sola cámara (`site 571`, 7 clips en 2 visitas nocturnas); ciervos lejanos pastando con la cabeza baja son ambiguos frente a `sheep` en térmico de 160×120 sin GPS.
- Endianness en CPTV con `bit_width == 16`: el firmware TC2 de finales de 2024 y 2025 empaqueta frames delta de 16 bits como little-endian `<i2`; es obligatorio decodificar con `tvac.data.cptv.CPTVReader`, que autodetecta el endianness por frame.
- Fuera de alcance: cámaras RGB/IR sin calibrar, fauna no neozelandesa fuera de las 19 clases y detección de personas en contextos de seguridad sin revisión humana.
- Riesgo de alucinación no aplicable en el sentido generativo, pero sí de falsos positivos y falsos negativos en clases raras o cámaras con distribución distinta a la del entrenamiento.
- Licencia CC BY-SA 4.0 en los pesos: obliga a atribuir a The Cacophony Project y a compartir bajo la misma licencia cualquier obra derivada; el código es MIT y el backbone V-JEPA 2.1 es MIT.
- Resultados de benchmarks marcados como no verificados (`verified: false`) en el model-index; deben tomarse como declaraciones del autor.
- Sesgos conocidos: dominancia de cámaras y localizaciones concretas en el conjunto de entrenamiento (Nueva Zelanda), lo que puede degradar el rendimiento en otras geografías o especies.

## Enlaces

- Hugging Face: https://huggingface.co/tonzowonzo/TVAC
- Código (MIT): https://github.com/tonzowonzo/TVAC
- Página interactiva del proyecto: https://tonzowonzo.github.io/TVAC/
- The Cacophony Project: https://cacophony.org.nz
- Backbone V-JEPA 2.1 (MIT): https://github.com/facebookresearch/vjepa2
