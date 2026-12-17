# onat-inak/Onat-Bilge-9B-GPTQ-INT4-G256

## Resumen

Onat-Bilge-9B-GPTQ-INT4-G256 es una cuantizacion independiente en GPTQ INT4 del modelo base Bilge-9B-base, desarrollado por TÜBİTAK BİLGEM. Se trata de un modelo de generacion de texto de arquitectura Qwen3 (familia de transformers causales densos) con aproximadamente 9.000 millones de parametros, preparado para continuar texto en turco e ingles. La cuantizacion reduce las 253 matrices lineales BF16 a pesos INT4 empaquetados con escalas y formas, manteniendo embeddings y normalizacion en BF16.

El modelo resuelve el problema de desplegar un modelo de 9B en entornos con memoria limitada: el checkpoint pesa 5,47 GB frente a los aproximadamente 18 GB de la version BF16, con una perdida de perplejidad moderada (de 16,49 a 17,05 en turco y de 11,36 a 11,82 en ingles). Es relevante porque ofrece una alternativa cuantizada de un modelo soberano turco con licencia comunitaria especifica y soporte para transformers y text-generation-inference.

La cuantizacion se realizo con LLM Compressor 0.15.0 aplicando GPTQ en grupos de 256 pesos, con ordenacion estatica de activaciones, tamano de bloque 128 y damping de 0,01, calibrado con 96 prefijos de articulos en turco y 32 en ingles de 1.024 tokens cada uno procedentes de Wikipedia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 (transformer causal denso) |
| Parametros totales | aproximadamente 9B (segun nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GPTQ INT4 con grupos de 256 (G256), pesos simetricos empaquetados; embeddings y normalizacion en BF16 |
| Idiomas soportados | turco (tr), ingles (en) |
| Licencia | bilge-community-1.0 (Bilge Community License 1.0) |
| Formato de pesos | safetensors (compressed-tensors), 5,47 GB |

## Arquitectura y entrenamiento

El modelo subyacente es Bilge-9B-base, un transformer causal denso de la familia Qwen3 desarrollado por TÜBİTAK BİLGEM. La cuantizacion sustituye 253 matrices lineales BF16 por pesos INT4 empaquetados con escalas y formas, incluyendo la cabeza de salida; los embeddings de tokens y los parametros de normalizacion conservan sus valores BF16 originales. El tokenizador y la configuracion de generacion no se modificaron, salvo que el tokenizador anade automaticamente el token de inicio de secuencia.

El proceso de cuantizacion empleo LLM Compressor 0.15.0 con GPTQ sobre grupos de 256 pesos, ordenacion estatica de activaciones, tamano de bloque 128 y damping de 0,01. La calibracion utilizo 96 prefijos de articulos en turco y 32 en ingles de 1.024 tokens cada uno (incluyendo el token de inicio), extraidos del primer shard de entrenamiento de Wikimedia Wikipedia en las configuraciones `20231101.tr` y `20231101.en`, con semilla de seleccion 42. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base ni sobre si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto en turco e ingles mediante continuacion de prompts.
- Continuacion de texto libre: el modelo puede responder a una pregunta con otra pregunta o con una lista de posibles respuestas.
- Razonamiento y respuesta a preguntas de opcion multiple (evaluado en tareas ARC, PIQA y HellaSwag en turco).
- Capacidad multilingue limitada a turco e ingles.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Generacion de texto en turco para contenidos editoriales: el modelo puede continuar prompts y redactar borradores en turco con una ventana de contexto no especificada, adecuado para tareas de redaccion asistida donde se controla el numero de tokens generados.
- Respuesta a preguntas de opcion multiple en turco: su rendimiento evaluado en ARC-Challenge-TR (43,43% de precision en INT4), PIQA-TR (72,47%) y HellaSwag-TR (66,80%) lo hace utilizable en pipelines de evaluacion educativa o benchmarks en turco.
- Clasificacion y puntuacion de completaciones: el modelo puede puntuar opciones de respuesta por log-probabilidad normalizada por longitud, como se empleo en la evaluacion zero-shot del autor.
- Despliegue en entornos con VRAM limitada: al ocupar 5,47 GB en disco, puede servirse en GPUs de consumo para prototipado de aplicaciones en turco e ingles.
- Investigacion sobre cuantizacion: sirve como referencia para estudiar el impacto de GPTQ INT4 G256 en modelos Qwen3 de 9B, con datos comparativos de perplejidad y precision frente a BF16.
- Generacion de texto en ingles para tareas generales de continuacion, con perplejidad de 11,82 en INT4 sobre pasajes de Wikipedia.
- Integracion en transformers y text-generation-inference: el checkpoint es compatible con endpoints y puede cargarse con Transformers 5.16.1 y compressed-tensors 0.20.1.

## Benchmarks y rendimiento

Perplejidad de siguiente token sobre 128 pasajes de Wikipedia por idioma de 512 tokens cada uno, con computo BF16:

| Idioma | BF16 | INT4 |
|---|---:|---:|
| Turco | 16,49 | 17,05 |
| Ingles | 11,36 | 11,82 |

Precision en tareas de opcion multiple en turco (zero-shot, ranking por log-probabilidad dividida por longitud en caracteres):

| Tarea | Preguntas | Precision BF16 | Precision INT4 |
|---|---:|---:|---:|
| BILGEM-AI ARC Challenge TR | 1.172 | 45,31% | 43,43% |
| BILGEM-AI PIQA-TR | 1.838 | 72,63% | 72,47% |
| BILGEM-AI HellaSwag-TR | 1.554 | 66,60% | 66,80% |
| Todas las preguntas | 4.564 | 63,56% | 63,08% |

Los prompts empleados fueron `Soru: {question}\nCevap:` para ARC y PIQA, y el pasaje como contexto para HellaSwag, con cada opcion comenzando por un espacio. El agregado da el mismo peso a cada pregunta. Otros prompts y metodos de puntuacion pueden dar resultados distintos. Estas puntuaciones describen el checkpoint antes de la compilacion en hardware.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo de pesos ocupa 5,47 GB en INT4; al cargar el checkpoint empaquetado los pesos pueden expandirse a BF16, por lo que se necesita mas memoria de dispositivo que el tamano del archivo.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU de consumo: no disponible de forma explicita; el tamano de 5,47 GB en disco sugiere viabilidad en GPUs con al menos 8-12 GB de VRAM, pero el autor advierte de que la expansion a BF16 requiere mas memoria.
- Opciones de despliegue: transformers (probado con 5.16.1 y compressed-tensors 0.20.1), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Onat-Bilge-9B-GPTQ-INT4-G256 | aproximadamente 9B (INT4) | no disponible | Perplejidad TR 17,05 / EN 11,82; precision agregada TR 63,08% | bilge-community-1.0 | Hugging Face |
| Bilge-9B-base (BF16) | aproximadamente 9B | no disponible | Perplejidad TR 16,49 / EN 11,36; precision agregada TR 63,56% | bilge-community-1.0 | Hugging Face (BILGEM-AI) |
| Otros modelos Qwen3 de 9B | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa directa disponible es frente al modelo base BF16 del que deriva, con una perdida de 0,56 puntos de perplejidad en turco y 0,46 en ingles, y una caida de 0,48 puntos porcentuales en la precision agregada de opcion multiple en turco.

## Limitaciones y advertencias

- El modelo puede inventar hechos; el autor advierte explicitamente de este riesgo.
- Las continuaciones largas en modo greedy pueden repetir frases; se recomienda limitar el numero de tokens nuevos.
- Una pregunta puede derivar en otra pregunta o en una lista de posibles respuestas en lugar de una respuesta directa.
- Idiomas soportados limitados a turco e ingles.
- La licencia Bilge Community License 1.0 incluye restricciones de uso, requisitos de atribucion y requisitos de nombramiento; es necesario leer el aviso original, la politica de marcas y los terminos de uso antes de usar o redistribuir.
- Esta es una publicacion independiente y no implica el respaldo de TÜBİTAK ni de TÜBİTAK BİLGEM.
- Al cargar el checkpoint empaquetado los pesos pueden expandirse a BF16, por lo que hay que prever mas memoria de dispositivo que el tamano del archivo.
- Los resultados de evaluacion corresponden al checkpoint antes de la compilacion en hardware y dependen del prompt y del metodo de puntuacion.
- El recuento de parametros no esta verificado; no se debe inferir el tamano de los pesos ni la VRAM a partir de el.
- No se dispone de informacion sobre la longitud de contexto maxima.

## Enlaces

- Hugging Face: https://huggingface.co/onat-inak/Onat-Bilge-9B-GPTQ-INT4-G256
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia Bilge: https://bilge.gov.tr/license
- Terminos de uso: https://www.bilge.gov.tr/terms-of-use/
- LLM Compressor: https://github.com/vllm-project/llm-compressor
- Dataset Wikipedia (turco): https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset ARC-Challenge-TR: https://huggingface.co/datasets/BILGEM-AI/ARC-Challenge-TR
- Dataset PIQA-TR: https://huggingface.co/datasets/BILGEM-AI/PIQA-TR
- Dataset HellaSwag-TR: https://huggingface.co/datasets/BILGEM-AI/Hellaswag-TR
