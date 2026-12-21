# onat-inak/Onat-Bilge-9B-GPTQ-INT4-G256

## Resumen

Onat-Bilge-9B-GPTQ-INT4-G256 es una cuantización GPTQ a INT4 de 4 bits del modelo base Bilge-9B-base, desarrollado por TÜBİTAK BİLGEM (Turquía) y publicado en un repositorio comunitario independiente bajo la cuenta personal de onat-inak. El modelo base emplea una arquitectura tipo Qwen3 con aproximadamente 9.000 millones de parámetros y está orientado a generación de texto en turco e inglés, con soporte para arquitecturas Transformer densas.

La relevancia de esta ficha radica en que reduce el peso de los pesos lineales a INT4 con grupos de 256, lo que permite ejecutar un modelo de 9B en GPUs de consumo con menos de 6 GB de almacenamiento, manteniendo una degradación de perplejidad moderada (de 16,49 a 17,05 en turco y de 11,36 a 11,82 en inglés). Es un ejemplo práctico de cuantización post-entrenamiento con `compressed-tensors` y `LLM Compressor`, útil para desarrolladores que necesitan desplegar modelos de razonamiento y generación en entornos con VRAM limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3) |
| Parametros totales | ~9B (según nombre del modelo; no verificado en la información) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GPTQ INT4 simétrico, grupos de 256, block size 128, damping 0.01; activaciones estáticas |
| Idiomas soportados | Turco (tr) e inglés (en) |
| Licencia | Bilge Community License 1.0 (con restricciones de uso, atribución y nomenclatura) |
| Formato de pesos | safetensors (INT4 empaquetado con escalas y formas; embeddings y normalización en BF16) |

## Arquitectura y entrenamiento

El modelo base Bilge-9B-base es un transformer denso de la familia Qwen3 con unos 9.000 millones de parámetros, entrenado por TÜBİTAK BİLGEM para generación de texto en turco e inglés. La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La cuantización se realizó con LLM Compressor 0.15.0 aplicando GPTQ a grupos de 256 pesos con ordenación estática de activaciones, block size de 128 y damping de 0.01. Se reemplazaron 253 matrices lineales BF16 (incluida la cabeza de salida) por pesos INT4 empaquetados con escalas y formas; los embeddings y parámetros de normalización se mantienen en BF16. La calibración usó 96 prefijos de artículos en turco y 32 en inglés de 1.024 tokens cada uno, extraídos del primer shard de entrenamiento de Wikimedia Wikipedia (configuraciones `20231101.tr` y `20231101.en`, semilla 42). El tokenizador y la configuración de generación no se modificaron; el tokenizador añade automáticamente el token de inicio de secuencia.

## Capacidades

- Generación de texto en turco e inglés con continuación de prompts.
- Razonamiento y respuesta a preguntas de opción múltiple (evaluado en ARC-Challenge-TR, PIQA-TR y HellaSwag-TR).
- Capacidad de generar listas de respuestas posibles ante una pregunta.
- Soporte de cuantización INT4 con `compressed-tensors` para despliegue eficiente.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Atención al cliente en turco: el modelo puede gestionar conversaciones multi-turno en turco con un coste de memoria reducido gracias a la cuantización INT4, adecuado para despliegues en servidores con GPUs modestas.
- Generación de contenido editorial en turco e inglés: continuación de artículos, resúmenes y borradores aprovechando su entrenamiento en Wikipedia y su soporte bilingüe.
- Evaluación académica de opción múltiple: uso como modelo de referencia en tareas de ARC, PIQA y HellaSwag en turco, con la ventaja de ejecutarse en hardware de consumo.
- Prototipado de asistentes conversacionales: integración en pipelines de Transformers con `device_map` para pruebas rápidas en una sola GPU.
- Despliegue en entornos con VRAM limitada: el checkpoint de 5,47 GB permite cargar el modelo en GPUs de 8-12 GB, útil para demos y entornos de desarrollo.
- Investigación en cuantización: comparación de perplejidad y precisión entre BF16 e INT4 sobre el mismo modelo base, con recetas reproducibles mediante `recipe.yaml`.
- Generación de texto con control de longitud: el autor recomienda limitar `max_new_tokens` para evitar repeticiones en continuaciones greedy largas.

## Benchmarks y rendimiento

Perplejidad de siguiente token en 128 pasajes de Wikipedia por idioma (512 tokens cada uno):

| Idioma | BF16 | INT4 |
|---|---:|---:|
| Turco | 16,49 | 17,05 |
| Inglés | 11,36 | 11,82 |

Tareas de opción múltiple en turco (zero-shot, ranking por log-probabilidad normalizada por longitud en caracteres):

| Tarea | Preguntas | Precisión BF16 | Precisión INT4 |
|---|---:|---:|---:|
| ARC Challenge TR | 1.172 | 45,31% | 43,43% |
| PIQA-TR | 1.838 | 72,63% | 72,47% |
| HellaSwag-TR | 1.554 | 66,60% | 66,80% |
| Todas | 4.564 | 63,56% | 63,08% |

Los resultados describen el checkpoint antes de compilación en hardware; otros prompts y métodos de scoring pueden dar resultados distintos.

## Requisitos de hardware

- Almacenamiento: el archivo `model.safetensors` ocupa 5,47 GB (tamaño del repo: 5,5 GB).
- VRAM estimada para inferencia: al cargar el checkpoint empaquetado, los pesos pueden expandirse a BF16, por lo que se recomienda reservar más memoria que el tamaño del archivo (orientativamente 10-12 GB en BF16 tras expansión; no disponible un dato exacto).
- GPU recomendadas: no disponible información específica del autor; por tamaño, cabría en GPUs de consumo como RTX 3090/4090 (24 GB) y en GPUs de datacenter como A100/H100.
- Cabe en GPU de consumo: sí, previsiblemente en GPUs de 12 GB o más si se mantiene la cuantización; no confirmado por el autor.
- Opciones de despliegue: Transformers 5.16.1 con `compressed-tensors` 0.20.1; compatible con text-generation-inference y endpoints compatible según los tags. No se menciona soporte de llama.cpp, Ollama ni vLLM en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Onat-Bilge-9B-GPTQ-INT4-G256 | ~9B (INT4) | no disponible | Bilge Community License 1.0 | Hugging Face (cuenta personal) |
| BILGEM-AI/Bilge-9B-base | ~9B (BF16) | no disponible | Bilge Community License 1.0 | Hugging Face (oficial) |
| Modelos Qwen3 de ~9B | ~9B | no disponible | según variante | Hugging Face |

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- El modelo puede inventar hechos; el autor advierte explícitamente de riesgo de alucinación.
- Continuaciones greedy largas pueden repetir frases; se recomienda limitar `max_new_tokens`.
- Una pregunta puede derivar en otra pregunta o en una lista de respuestas posibles en lugar de una respuesta directa.
- Idiomas limitados a turco e inglés; no se documenta soporte multilingüe adicional.
- Longitud de contexto no disponible en la información proporcionada.
- Licencia Bilge Community License 1.0 con restricciones de uso, requisitos de atribución y nomenclatura; es obligatorio leer el aviso original, la política de marcas y los términos de uso antes de usar o redistribuir.
- El checkpoint es una publicación comunitaria en cuenta personal y no implica el respaldo de SiMa.ai, TÜBİTAK ni TÜBİTAK BİLGEM.
- Al cargar el checkpoint empaquetado, los pesos pueden expandirse a BF16, lo que incrementa el uso de memoria respecto al tamaño del archivo.
- Los benchmarks se obtuvieron antes de compilación en hardware y con prompts específicos; otros métodos de evaluación pueden variar los resultados.

## Enlaces

- Hugging Face: https://huggingface.co/onat-inak/Onat-Bilge-9B-GPTQ-INT4-G256
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia Bilge: https://bilge.gov.tr/license
- Términos de uso: https://www.bilge.gov.tr/terms-of-use/
- LLM Compressor: https://github.com/vllm-project/llm-compressor
- Dataset Wikipedia (turco): https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset ARC-Challenge-TR: https://huggingface.co/datasets/BILGEM-AI/ARC-Challenge-TR
- Dataset PIQA-TR: https://huggingface.co/datasets/BILGEM-AI/PIQA-TR
- Dataset HellaSwag-TR: https://huggingface.co/datasets/BILGEM-AI/Hellaswag-TR
