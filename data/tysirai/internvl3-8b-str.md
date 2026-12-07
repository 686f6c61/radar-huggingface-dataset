# tysirai/InternVL3-8B-STR

## Resumen

InternVL3-8B-STR es un modelo de visión-lenguaje (VLM) especializado en reconocimiento de texto en escena (scene text recognition, STR), publicado por el usuario tysirai en Hugging Face. Se construye sobre la arquitectura InternVL3 de 8B parámetros y se ajusta específicamente para la tarea de transcribir texto presente en imágenes, un problema clásico de visión por computador con aplicaciones directas en digitalización documental, lectura de matrículas, cartelería y accesibilidad.

El modelo se distribuye como un artefacto "hosted" con versionado propio (v2) y una licencia mixta: el código se publica bajo Apache-2.0 mientras que los pesos heredan la licencia Qwen (etiquetada como "other-qwen-license"). Los datos de entrenamiento no se hacen públicos. La model card declara resultados en un conjunto amplio de benchmarks estándar de STR (IIIT5K, SVT, IC03, IC13, IC15, SVTP, CUTE80, SVHN, COCO-Text-V2, TextZoom y los subconjuntos de Union14M-L), lo que permite situar su rendimiento con cierta precisión.

Es relevante ahora porque los VLM de propósito general suelen tener un rendimiento mediocre en STR fino y en texto deformado o artístico; un ajuste específico sobre una base de 8B ofrece una alternativa práctica frente a pipelines OCR tradicionales (Tesseract, PaddleOCR) o frente a modelos de reconocimiento dedicados, manteniendo la flexibilidad conversacional de un VLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje basada en InternVL3 (transformer multimodal) |
| Parametros totales | 8B (según denominación del modelo) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other-qwen-license (código Apache-2.0, pesos con licencia Qwen, datos de entrenamiento no revelados) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de InternVL3, una familia de VLM que combina un codificador visual con un modelo de lenguaje de gran tamaño mediante un proyector multimodal. La variante de 8B emplea un backbone de lenguaje de aproximadamente 8.000 millones de parámetros y un encoder visual tipo ViT, siguiendo el esquema habitual de InternVL. El ajuste específico del autor (tysirai) se orienta a la tarea STR y se distribuye como versión v2 del artefacto.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset de ajuste ni si se aplicaron técnicas de RLHF o DPO. La model card declara explícitamente que los datos de entrenamiento son "undisclosed". Tampoco se documentan innovaciones técnicas específicas del ajuste (decodificación especulativa, atención lineal, etc.) más allá de las propias de la arquitectura InternVL3 subyacente.

## Capacidades

- Reconocimiento de texto en escena (STR): transcripción de texto presente en imágenes, incluyendo texto regular, curvado, multi-orientado y artístico.
- Procesamiento imagen-a-texto en formato conversacional, heredado de la base InternVL3.
- Evaluación sobre benchmarks estándar de STR (IIIT5K, SVT, IC03, IC13, IC15, SVTP, CUTE80, SVHN, COCO-Text-V2, TextZoom, Union14M-L).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (los benchmarks declarados son en inglés).
- Modo thinking, visión adicional o audio: no disponible.

## Casos de uso

- Digitalización de documentos y cartelería: el modelo puede transcribir texto en fotografías de señalética, posters o documentos escaneados, aprovechando su ajuste específico en STR y sus resultados en IC13 (91,05% de precisión por palabra) e IC03 (90,09%).
- Lectura de matrículas y texto en exteriores: adecuado para imágenes de vehículos y escenas callejeras, donde los benchmarks SVT (91,34%) y SVTP (84,03%) indican un rendimiento sólido en texto de escena natural.
- Accesibilidad visual: convertir el texto de imágenes en voz o texto para personas con discapacidad visual, usando el pipeline imagen-a-texto del modelo.
- Extracción de texto en aplicaciones móviles: integrable en apps de escaneo de recibos, tarjetas de visita o menús, con la ventaja de un modelo único que también puede mantener conversación sobre el contenido.
- Análisis de texto artístico o estilizado: útil en moderación de contenido gráfico, análisis de memes o lectura de rótulos con tipografías no estándar, donde los benchmarks de Union14M-L artistic (69,11%) y curve (83,26%) sitúan su capacidad.
- Procesamiento de texto en documentos históricos o degradados: el resultado en TextZoom (83,5%) sugiere utilidad en imágenes con distinta resolución y calidad.
- Preprocesado para pipelines de RAG multimodal: el modelo puede actuar como extractor de texto de imágenes antes de indexar el contenido en un sistema de recuperación.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre los conjuntos de test indicados:

| Dataset | Word accuracy (%) | 1 - NED (%) |
|---|---|---|
| IIIT5K | 92,07 | 94,52 |
| SVT | 91,34 | 95,92 |
| IC03 | 90,09 | 92,95 |
| IC13 | 91,05 | 94,21 |
| IC15 | 77,56 | 88,67 |
| SVTP | 84,03 | 91,27 |
| CUTE80 | 89,58 | 92,78 |
| SVHN | 29,92 | 30,99 |
| COCO-Text-V2 (valid) | 58,03 | 72,13 |
| TextZoom | 83,50 | 88,85 |
| Union14M-L curve | 83,26 | 94,18 |
| Union14M-L multi-oriented | 61,50 | 77,78 |
| Union14M-L artistic | 69,11 | no disponible en el extracto |

Fuente: TysirAI STR board 2026.3, run 20c8393557e4a384 (resultados no verificados).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; para un VLM de 8B en precisión completa se requiere habitualmente en torno a 16-20 GB, y menos con cuantización (no se documentan los formatos soportados).
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada por el autor; un modelo de 8B suele caber en GPUs de consumo de gama alta con cuantización, pero no hay datos oficiales.
- Opciones de despliegue: la librería declarada es `tysirai` (no estándar); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la información proporcionada. Como referencia cualitativa, la categoría incluye modelos VLM de 8B como InternVL3-8B base (del que deriva) y otros VLM de tamaño similar, pero no se aportan métricas comparables en la documentación disponible.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| InternVL3-8B-STR | 8B | no disponible | other-qwen-license | Hugging Face |
| InternVL3-8B (base) | 8B | no disponible | no disponible | Hugging Face |
| Alternativas STR dedicadas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al ser un ajuste sobre InternVL3, puede heredar sesgos del modelo base.
- Riesgo de alucinación: presente como en cualquier VLM; en tareas de transcripción puede generar texto plausible que no aparece en la imagen, especialmente en escenas complejas (IC15 al 77,56% y COCO-Text-V2 al 58,03% indican margen de error significativo).
- Limitaciones de contexto e idioma: no se documenta la ventana de contexto ni los idiomas soportados; los benchmarks son en inglés, por lo que el rendimiento en castellano u otros idiomas no está validado.
- Rendimiento bajo en SVHN (29,92%): el modelo no está optimizado para dígitos de matrículas ni texto numérico en escenas tipo SVHN.
- Restricciones de licencia: los pesos usan licencia Qwen ("other"), lo que puede imponer condiciones para uso comercial; conviene revisar los términos antes de desplegar en producción.
- Datos de entrenamiento no revelados, lo que dificulta evaluar riesgos de contaminación o sesgo.
- Resultados de benchmarks no verificados por un tercero (verified: false).
- Librería de despliegue no estándar (`tysirai`), lo que puede complicar la integración en stacks habituales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/InternVL3-8B-STR
- Resultados del leaderboard STR: https://huggingface.co/datasets/tysirai/STR-Leaderboard-results/tree/2026.3
- Paper de referencia (arXiv:2504.10479): https://arxiv.org/abs/2504.10479
