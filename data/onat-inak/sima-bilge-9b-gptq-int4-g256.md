# onat-inak/SiMa-Bilge-9B-GPTQ-INT4-G256

## Resumen

SiMa-Bilge-9B-GPTQ-INT4-G256 es una cuantización GPTQ de tipo INT4 (grupos de 256 pesos) del modelo base Bilge-9B-base, desarrollado por TÜBİTAK BİLGEM, publicado por el usuario independiente onat-inak en Hugging Face. El checkpoint original tiene 9.000 millones de parámetros y arquitectura Qwen3, orientado a generación de texto en turco e inglés. Esta versión comprimida reduce el tamaño del repositorio a 5,5 GB mediante 253 matrices lineales empaquetadas en INT4 simétrico, manteniendo los embeddings y las capas de normalización en BF16.

El modelo está pensado para continuar prompts de texto en turco o inglés, con fines de investigación y evaluación. La cuantización permite ejecutar el modelo en hardware con menos memoria, a cambio de una pérdida de precisión moderada (perplejidad de 17,05 frente a 16,49 en turco). La licencia Bilge Community 1.0 incluye restricciones de uso, atribución y requisitos de denominación, por lo que no es un modelo de uso completamente libre.

La relevancia de esta ficha radica en que documenta un checkpoint comunitario de un modelo soberano turco, con datos de evaluación reproducibles y un método de cuantización detallado, útil para quienes necesitan desplegar modelos de 9B en entornos con VRAM limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 (transformer decoder-only) |
| Parametros totales | 9.000 millones (9B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GPTQ INT4 simétrico, grupos de 256, block size 128, damping 0,01; embeddings y normalización en BF16 |
| Idiomas soportados | turco (tr), inglés (en) |
| Licencia | Bilge Community License 1.0 (other) |
| Formato de pesos | safetensors (compressed-tensors), 5,47 GB |

## Arquitectura y entrenamiento

El modelo base Bilge-9B-base emplea la arquitectura Qwen3, un transformer decoder-only con atención estándar. No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo original.

La cuantización se realizó con LLM Compressor 0.15.0 aplicando GPTQ a grupos de 256 pesos con ordenación estática de activaciones, block size de 128 y damping de 0,01. El conjunto de calibración consistió en 96 prefijos de artículos en turco y 32 en inglés de 1.024 tokens cada uno, extraídos del primer shard de entrenamiento de Wikimedia Wikipedia (configuraciones `20231101.tr` y `20231101.en`), con semilla de selección 42. Se reemplazaron 253 matrices lineales BF16 por pesos INT4 empaquetados con escalas y formas, incluyendo la cabeza de salida; los embeddings de tokens y los parámetros de normalización conservan sus valores BF16 originales. El tokenizador añade automáticamente el token de inicio de secuencia.

## Capacidades

- Generación de texto en turco e inglés, orientada a continuación de prompts.
- Razonamiento básico y respuesta a preguntas de opción múltiple (evaluado en ARC Challenge TR, PIQA-TR y HellaSwag-TR).
- Capacidad multilingüe limitada a turco e inglés.
- No se documenta soporte de tool calling, function calling ni agentes multi-paso.
- No se documenta modo de razonamiento explícito (thinking mode), visión ni audio.
- El modelo puede generar preguntas o listas de respuestas posibles ante una pregunta, según la model card.

## Casos de uso

- Evaluación de modelos soberanos turcos: investigadores que necesitan comparar el rendimiento de Bilge-9B en tareas de opción múltiple en turco pueden usar este checkpoint cuantizado para pruebas rápidas en GPUs de consumo.
- Despliegue en entornos con VRAM limitada: al ocupar 5,47 GB en disco, el modelo puede cargarse en GPUs de 8-12 GB (con margen para la expansión a BF16 durante la carga), facilitando experimentos en estaciones de trabajo sin aceleradores de datacenter.
- Generación de texto en turco para prototipos: continuación de artículos, resúmenes o borradores en turco con control del número de tokens generados para evitar repeticiones.
- Investigación sobre cuantización: el checkpoint incluye receta (`recipe.yaml`) y datos de calibración reproducibles, útil para estudiar el impacto de GPTQ INT4 en modelos Qwen3 de 9B.
- Benchmarking de precisión: comparar perplejidad y precisión en tareas turcas entre BF16 e INT4 usando los mismos prompts y métricas documentados.
- Integración con pipelines de Transformers: el modelo es compatible con `text-generation-inference` y `endpoints_compatible`, lo que permite servirlo mediante infraestructura estándar de HF.

## Benchmarks y rendimiento

Perplejidad de siguiente token en 128 pasajes de Wikipedia por idioma (512 tokens cada uno, cómputo BF16):

| Idioma | BF16 | INT4 |
|---|---:|---:|
| Turco | 16,49 | 17,05 |
| Inglés | 11,36 | 11,82 |

Tareas de opción múltiple en turco (zero-shot, ranking por log-probabilidad dividida por longitud en caracteres):

| Tarea | Preguntas | Precisión BF16 | Precisión INT4 |
|---|---:|---:|---:|
| ARC Challenge TR | 1.172 | 45,31% | 43,43% |
| PIQA-TR | 1.838 | 72,63% | 72,47% |
| HellaSwag-TR | 1.554 | 66,60% | 66,80% |
| Total | 4.564 | 63,56% | 63,08% |

Los resultados corresponden al checkpoint antes de compilación en hardware; otros prompts y métodos de puntuación pueden dar resultados distintos.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo pesa 5,47 GB, pero al cargar el checkpoint empaquetado los pesos pueden expandirse a BF16, por lo que se recomienda más memoria de dispositivo que el tamaño del archivo (estimación orientativa: 10-12 GB en BF16, 6-8 GB si se mantiene INT4 en memoria).
- GPU recomendadas: no disponible de forma explícita; por tamaño, cabría en RTX 4090 (24 GB), RTX 3090 (24 GB) y GPUs de 12-16 GB con margen.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 4090, RTX 3090 y modelos con 12 GB o más, siempre que se gestione la expansión de pesos.
- Opciones de despliegue: Transformers 5.16.1 con compressed-tensors 0.20.1; compatible con text-generation-inference y endpoints de Hugging Face; no se documenta soporte de llama.cpp, Ollama ni vLLM en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| SiMa-Bilge-9B-GPTQ-INT4-G256 | 9B (INT4) | no disponible | Bilge Community 1.0 | Hugging Face (onat-inak) |
| BILGEM-AI/Bilge-9B-base | 9B (BF16) | no disponible | Bilge Community 1.0 | Hugging Face (BILGEM-AI) |
| Qwen3-8B (referencia de arquitectura) | 8B | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento de los modelos comparables en la información proporcionada, salvo la comparación BF16 frente a INT4 del propio Bilge-9B.

## Limitaciones y advertencias

- Riesgo de alucinación: la model card advierte explícitamente de que el modelo puede inventar hechos.
- Repeticiones: continuaciones greedy largas pueden repetir frases; se recomienda limitar el número de tokens nuevos.
- Sesgos conocidos: no documentados en la información disponible.
- Limitaciones de idioma: solo turco e inglés; no se garantiza calidad en otros idiomas.
- Restricciones de licencia: Bilge Community License 1.0 incluye restricciones de uso, requisitos de atribución y de denominación; es necesario leer el aviso original, la política de marcas y los términos de uso antes de usar o redistribuir.
- Checkpoint comunitario: publicado en una cuenta personal; no implica respaldo de SiMa.ai, TÜBİTAK ni TÜBİTAK BİLGEM.
- Evaluación limitada: las métricas se obtuvieron con prompts y métodos de puntuación concretos; otros enfoques pueden dar resultados diferentes.
- Memoria: la carga del checkpoint empaquetado puede expandir pesos a BF16, requiriendo más VRAM que el tamaño del archivo.

## Enlaces

- Hugging Face: https://huggingface.co/onat-inak/SiMa-Bilge-9B-GPTQ-INT4-G256
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia: https://huggingface.co/onat-inak/SiMa-Bilge-9B-GPTQ-INT4-G256/blob/main/LICENSE
- Built with Bilge: https://bilge.gov.tr/license
- Términos de uso: https://www.bilge.gov.tr/terms-of-use/
- LLM Compressor: https://github.com/vllm-project/llm-compressor
- Dataset Wikipedia (Wikimedia): https://huggingface.co/datasets/wikimedia/wikipedia
- ARC Challenge TR: https://huggingface.co/datasets/BILGEM-AI/ARC-Challenge-TR
- PIQA-TR: https://huggingface.co/datasets/BILGEM-AI/PIQA-TR
- HellaSwag-TR: https://huggingface.co/datasets/BILGEM-AI/Hellaswag-TR
