# reflaxess/ParilkaBayan-Nano-56M

## Resumen

ParilkaBayan-Nano-56M (v2) es un clasificador multimodal compacto de 56 millones de parámetros, desarrollado por el usuario reflaxess, diseñado para la detección de duplicados y reposts ("bayan") en redes sociales como X y Telegram. El modelo combina dos encoders preentrenados: deepvk/USER2-small (encoder de texto basado en ModernBERT, especializado en ruso) y facebook/dinov2-small (encoder de visión), fusionados mediante una cabeza de clasificación denominada BayanFusionHead v2 de 136.261 parámetros en FP32.

El problema que resuelve es la identificación en dispositivo (on-device) de contenido duplicado o reaprovechado entre publicaciones multimodales, un caso habitual en moderación de comunidades, detección de spam o análisis de difusión. Es relevante porque distribuye todo el modelo en un único binario `.byan` de 76,87 MiB en cuantización Q8_0 que se puede mapear en memoria con `mmap` y ejecutar en C++20 puro sobre ARM64 con NEON, sin depender de Python, PyTorch ni ONNX Runtime. El contexto de los encoders y la longitud máxima de secuencia no están indicados en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal híbrida: encoder de texto ModernBERT (deepvk/USER2-small) + encoder de visión DINOv2-small + cabeza de fusión BayanFusionHead v2 |
| Parametros totales | 56M (cabeza de fusión: 136.261 parámetros FP32) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 y FP16 (bundles `.byan`); pesos de la cabeza de fusión en FP32 |
| Idiomas soportados | ru, en |
| Licencia | Apache 2.0 |
| Formato de pesos | `.byan` (binario mmap-able zero-copy para C++20), `bayan_fusion_head.pt` (PyTorch FP32), `config.json` |

## Arquitectura y entrenamiento

El modelo es una arquitectura híbrida multimodal compuesta por dos encoders preentrenados de aproximadamente 56M de parámetros en total (deepvk/USER2-small para texto y facebook/dinov2-small para imagen) y una cabeza de fusión propia, BayanFusionHead v2, con temperatura `T = 0.8036` y 136.261 parámetros en FP32. La fusión separa tres canales de información multimodal: `vis` (visual), `cap` (caption o texto del usuario) y `ocr` (texto extraído de la imagen). El OCR se obtiene mediante TSV sin archivos temporales y se filtra con un LSTM de confianza a nivel de palabra (OcrQualityTier). Además, el pipeline elimina el chrome de interfaz de X y Telegram y aplica un veto asimétrico de contención de palabras y trigramas.

El reentrenamiento de BayanFusionHead v2 es anti-leakage: excluye explícitamente los 200 casos del benchmark Gold independiente, filtra duplicados semánticos cercanos con similitud coseno mayor o igual a 0.90, corrige la inflación de anisotropía de fondo de USER2-small y añade pares difíciles de entrenamiento como hard-crops (25–45%), citas parciales reales, pares cross-lingual (EN ↔ RU), doodles, espejos, inversiones y tweets con misma plantilla pero contenido distinto. No se indica en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO. El motor cuenta con una etapa Stage-0.5 de recuperación de orientación e inversión guiada por D4 y pHash. El modelo se empaqueta en un binario `.byan` que se puede ejecutar con C++20 como único runtime.

## Capacidades

- Detección binaria de duplicado/repost ("bayan") sobre pares de publicaciones con texto e imagen.
- Clasificación en 4 clases (macro-F1 0.7945 en el benchmark Gold-200; precisión exacta 82,0% y ajustada 94,0%).
- Comprensión multimodal: combinación de texto del usuario, caption e imagen/OCR en tres canales separados.
- Detección cross-lingual entre inglés y ruso (recall 83,3% y 87,5% en las dos direcciones en Gold-200).
- Robustez ante manipulación adversarial: 21/21 casos superados en el conjunto adversarial C++20 (espejo, doodle, rotación 90/180, inversión, homóglifos, URLs).
- Recuperación de orientación e inversión de imágenes mediante D4 y pHash.
- Inferencia on-device: motor C++20 puro, sin Python, sin PyTorch y sin ONNX Runtime.
- Soporte de cuantización Q8_0 (recomendada) y FP16 en formato `.byan`.
- No hay información disponible sobre tool calling, agentes o capacidades de generación: el modelo es exclusivamente un clasificador.

## Casos de uso

- Moderación de comunidades en Telegram: el bot `bayan-checker` puede analizar publicaciones entrantes contra un ring buffer de 7 días (2.000 posts escaneados en 1,12 ms en Snapdragon 860) para marcar reposts o contenido duplicado antes de publicarse.
- Detección de spam en redes sociales: identifica publicaciones que reutilizan imágenes, captions o texto OCR aunque cambien la plantilla o el idioma (cross-lingual EN ↔ RU), un patrón habitual de cuentas automatizadas.
- Filtrado de reposts en agregadores de noticias: el clasificador compara nuevas entradas con el histórico mediante el pipeline de fusión vis/cap/ocr y evita duplicados en el feed.
- Análisis forense de campañas coordinadas: el modelo puede etiquetar pares de publicaciones con la misma imagen (aunque esté espejada, invertida o recortada) o texto parcial reutilizado, útil para trazar la difusión de un contenido.
- Aplicaciones móviles o embebidas sin Python: el binario `.byan` mapeado con `mmap` ocupa 79,35 MiB de RSS máximo en Snapdragon 860 y permite integrar el clasificador en apps Android o Linux ARM64 sin añadir un runtime de deep learning.
- Investigación sobre clasificación multimodal de bajo coste: sirve como base para estudiar la fusión de encoders pequeños (ModernBERT + DINOv2) con separación de canales OCR/caption y las estrategias anti-leakage descritas.
- Clasificación de pares en pipelines de C++20 de producción: el motor está pensado para ejecutarse con ARM64 NEON o x86_64 sin dependencias de terceros, lo que simplifica el despliegue en CI/CD.

## Benchmarks y rendimiento

Benchmark Gold-200 independiente y sin leakage, medido end-to-end con el motor C++20 en Q8_0:

| Metrica | v1 Baseline | v2 Hardened | Delta |
|---|---:|---:|---:|
| Binary Bayan F1 | 0.6163 | 0.8515 | +23,5 pts |
| Precision / Recall (binario) | 0.7910 / 0.5048 | 0.8866 / 0.8190 | +9,6 / +31,4 pts |
| FPR hard negatives | 14,74% (14/95) | 11,58% (11/95) | -3,2 pts |
| 4-Class Macro-F1 | 0.6693 | 0.7945 | +12,5 pts |
| 4-Class Exact / Adj Accuracy | 67,5% / 85,5% | 82,0% / 94,0% | +14,5 / +8,5 pts |
| Same-Template Diff Tweet FPR | 80,0% (4/5) | 0,0% (0/5) | -80,0 pts |
| Visual Hard Negatives & Stub Traps FPR | 20,0% (2/10) | 0,0% (0/10) | -20,0 pts |
| Cross-Lingual EN screen → RU text Recall | 0,0% (0/12) | 83,3% (10/12) | +83,3 pts |
| Cross-Lingual RU text → EN screen Recall | 0,0% (0/8) | 87,5% (7/8) | +87,5 pts |
| Live C++20 Adversarial Evasion Suite | no disponible | 21/21 (100%) | no disponible |

Latencia on-device con Q8_0 y 4 hilos:

| Carga de trabajo | Snapdragon 860 (Cortex-A76) | Apple M5 Pro |
|---|---:|---:|
| Texto USER2-small (L=64 / 128 / 256) | 5,25 / 10,61 / 26,13 ms | 1,15 / 2,63 / 6,30 ms |
| Visión DINOv2-small (224×224) | 48,85 ms | 11,48 ms |
| Escaneo de ring buffer de 7 días (2.000 posts) | 1,12 ms | 0,07 ms |
| RSS pico | 79,35 MiB | 88,92 MiB |

No se han publicado resultados de benchmarks en la información disponible frente a modelos externos de la misma categoría.

## Requisitos de hardware

- Memoria: el bundle Q8_0 ocupa 76,87 MiB y el RSS pico medido es de 79,35 MiB en Snapdragon 860 y 88,92 MiB en Apple M5 Pro; el bundle FP16 ocupa 109,30 MiB.
- GPU recomendadas: no disponible; el motor está optimizado para ARM64 NEON en CPU y también se ejecuta en x86_64.
- Cabe en hardware de consumo: sí, en un smartphone de gama media (Snapdragon 860) y en un Apple M5 Pro; no requiere GPU dedicada.
- Opciones de despliegue: ejecutable C++20 del repositorio billyhargroveofficial/bayan-checker con binario `.byan` mapeado con `mmap`; el checkpoint de la cabeza de fusión se distribuye también en PyTorch FP32, aunque no hay información sobre un pipeline de despliegue con vLLM, llama.cpp, Ollama o TGI para este modelo.
- Latencia y throughput medidos: 5,25 ms (L=64), 10,61 ms (L=128) y 26,13 ms (L=256) por texto en Snapdragon 860; 48,85 ms por imagen 224×224; 1,12 ms para 2.000 posts en el ring buffer de 7 días.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ParilkaBayan-Nano-56M v2 | 56M (multimodal) | no disponible | F1 binario 0.8515; 4-class Macro-F1 0.7945 (Gold-200) | Apache 2.0 | Hugging Face + GitHub |
| v1 Baseline (misma familia) | 56M (multimodal) | no disponible | F1 binario 0.6163; 4-class Macro-F1 0.6693 (Gold-200) | Apache 2.0 | Mencionado en la model card |
| deepvk/USER2-small (encoder base) | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |
| facebook/dinov2-small (encoder base) | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |

No hay información sobre clasificadores multimodales de duplicados comparables en la documentación disponible.

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos concretos; el modelo está entrenado mayoritariamente para contenido y plantillas de X y Telegram, por lo que su rendimiento puede degradarse en otras plataformas o dominios visuales.
- Alucinación: al ser un clasificador no genera texto, pero puede producir falsos positivos o falsos negativos; el FPR en hard negatives es del 11,58% (11/95), no despreciable en producción.
- Limitaciones de idioma: solo se indica soporte de ruso e inglés; no hay datos para otros idiomas. El rendimiento cross-lingual EN ↔ RU en Gold-200 es del 83,3% y 87,5%, con margen de mejora en el recall.
- Contexto: la longitud máxima de secuencia y de contexto no está disponible, lo que dificulta acotar el tamaño de textos y captions en producción.
- Licencia: Apache 2.0, heredada de deepvk/USER2-small y facebook/dinov2-small; no se indican restricciones comerciales adicionales en la información disponible.
- Caveats de producción: el motor es C++20 puro (ARM64 NEON/x86_64) y no hay pipeline PyTorch completo para ejecutar el modelo multimodal extremo a extremo; el formato `.byan` es propietario y el OCR requiere una integración con el pipeline TSV descrito en la model card. La base de usuario y descargas es muy baja (47 descargas, 0 likes al momento de la ficha), lo que implica poca validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/reflaxess/ParilkaBayan-Nano-56M
- Repositorio del motor C++20 y bot de Telegram: https://github.com/billyhargroveofficial/bayan-checker
- Encoder base de texto: https://huggingface.co/deepvk/USER2-small
- Encoder base de visión: https://huggingface.co/facebook/dinov2-small
