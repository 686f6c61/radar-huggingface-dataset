# shebxyd/gemma-3-270m-it-cybersec-sft

## Resumen

`shebxyd/gemma-3-270m-it-cybersec-sft` es un ajuste fino supervisado completo (Full SFT) del modelo `google/gemma-3-270m-it` de Google, realizado por el usuario shebxyd. Cubre el 100 % de los 268.098.176 parámetros del modelo base y está orientado a ciberseguridad defensiva, auditoría de código seguro y conversación bilingüe inglés-español. Se distribuye en formato safetensors con librería transformers y una versión cuantizada en GGUF para llama.cpp y Ollama.

El objetivo declarado es especializar un modelo muy pequeño (270 M de parámetros, arquitectura transformer Gemma 3) en tareas de código seguro sin perder estabilidad conversacional en español. Para ello se entrenó sobre una mezcla equilibrada y aleatorizada de tres conjuntos públicos: `scthornton/securecode-v2` (600 ejemplos de auditoría defensiva en inglés), `mlabonne/FineTome-100k` (600 ejemplos de razonamiento general en inglés) y `bertin-project/alpaca-spanish` (600 ejemplos de instrucciones generales en español).

Es relevante como ejemplo reciente de especialización de modelos edge de menos de 300 M de parámetros para casos de uso en dispositivos con recursos muy limitados, con licencia Gemma y despliegue sencillo mediante Ollama. El tamaño del repositorio es de 2,2 GB y las descargas registradas en el Hub son 130.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Gemma 3, variante `gemma3_text`) |
| Parametros totales | 268.098.176 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | `max_length=1024` durante el entrenamiento; longitud nativa del base no especificada en la informacion disponible |
| Tipos de cuantizacion | Se ofrece una version GGUF aparte (recomendada `Q8_0` por el autor); pesos originales en safetensors |
| Idiomas soportados | Ingles y espanol (`en`, `es`) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors (transformers) y GGUF (repo separado `shebxyd/gemma-3-270m-it-cybersec-sft-GGUF`) |

## Arquitectura y entrenamiento

Modelo derivado de `google/gemma-3-270m-it`, un transformer denso de 268 M de parámetros con tokenizador multilingüe. El ajuste se aplicó como Full SFT (100 % de parámetros entrenables) usando `trl` con `SFTTrainer`, `assistant_only_loss=True`, precisión `fp32`, `attn_implementation="eager"`, `adamw_torch_fused` y activation checkpointing. El entrenamiento se realizó en una NVIDIA Tesla T4 durante 913,4 segundos.

Hiperparámetros: 1 epoch, batch efectivo de 16 (2 × 8), tasa de aprendizaje 2e-5 con scheduler coseno y 5 % de warmup, `max_length=1024`. El dataset total es de 1.800 ejemplos, dividido en 1.710 de entrenamiento y 90 de evaluación, procedente de tres fuentes ya citadas y mezclado de forma equilibrada y aleatorizada para reducir el sobreajuste al formato. La innovación técnica más destacable es precisamente esa mezcla estratégica para preservar capacidades generales y estabilidad en español al tiempo que se especializa en seguridad defensiva.

## Capacidades

- Generación de texto conversacional en inglés y español.
- Razonamiento general e instrucciones, heredados del base y reforzados con `FineTome-100k`.
- Auditoría de código y asistencia en código seguro (orientación defensiva, datos de `securecode-v2`).
- Respuestas en español, con cobertura de instrucciones generales vía `alpaca-spanish`.
- Formato conversacional compatible con `transformers` y `text-generation-inference`.
- No consta soporte explícito de tool calling, agentes, visión, audio ni modo "thinking" en la información disponible.
- No consta cuantización integrada en el repo principal más allá del GGUF separado.

## Casos de uso

- Revisión de código en pipelines de CI: el modelo puede señalar patrones inseguros en fragmentos cortos de código (hasta ~1024 tokens de contexto) y sugerir alternativas defensivas, integrándose en un chequeo automatizado de pre-commit o merge request.
- Asistente de formación en seguridad: respuestas didácticas bilingües sobre conceptos de auditoría de código y prácticas seguras recom是吧}endadas para desarrolladores junior.
- Soporte en español para consultas técnicas genéricas: gracias al componente `alpaca-spanish`, puede resolver dudas básicas de programación y seguridad en español sin degradar el idioma.
- Despliegue local en dispositivos con GPU consumer muy modesta: al pesar ~270 M de parámetros, el modelo cabe en RAM/VRAM limitada con GGUF `Q8_0` y puede ejecutarse con Ollama o llama.cpp en portátiles sin GPU dedicada.
- Generación de explicaciones de código con foco en riesgos: dada la mezcla con `FineTome-100k`, puede resumir fragmentos de código e indicar posibles vulnerabilidades de forma razonada.
- Prototipado de asistentes conversacionales temáticos: por su tamaño reducido sirve como base para experimentos de ajuste adicional en nichos concretos sin necesidad de infraestructura grande.
- Clasificación y etiquetado rápido de mensajes con temática de seguridad: el modelo puede usarse para generar descripciones breves de hallazgos en un conjunto de auditorías.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta métricas de entrenamiento y evaluación interna:

| Metrica | Valor |
|---|---|
| `train_loss` (1 epoch) | 1,5797 |
| `eval_loss` | 1,5049 |
| `eval_mean_token_accuracy` | 0,6741 |
| `eval_entropy` | 1,4829 |
| `train_runtime` (s) | 913,37 |
| `total_flos` | 7,87308 × 10^14 |
| `eval_num_tokens` | 921.276 |

No hay comparativas con MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: en `fp16` / `bf16`, aproximadamente 0,5–0,6 GB de pesos; en `fp32`, ~1,1 GB. En GGUF `Q8_0` baja a ~280 MB de pesos, con overhead de contexto añadido.
- GPU recomendadas: cabe con holgura en cualquier GPU consumer reciente (RTX 30/40/50, incluso iGPU modernas), así como en NVIDIA T4, A100, H100 o L4.
- Cabe en GPU consumer y también en CPU modesta; el cuello de botella será la latencia, no la memoria.
- Opciones de despliegue: `transformers`, `text-generation-inference` (tag `text-generation-inference` y `endpoints_compatible`), `llama.cpp` u `Ollama` usando el repositorio GGUF del autor; `vLLM` podría funcionar dado el soporte de Gemma 3, pero no está listado explícitamente en la model card.
- Latencia y throughput: no disponibles en la información proporcionada. La model card solo indica 1,86 muestras/s y 0,117 pasos/s durante el entrenamiento en T4 en `fp32`, que no es representativo de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `shebxyd/gemma-3-270m-it-cybersec-sft` | 268 M | `max_length=1024` en entrenamiento | Ciberseguridad defensiva y bilingue | Gemma Terms of Use | Hugging Face (130 descargas) |
| `google/gemma-3-270m-it` | 268 M | No especificado en la informacion | Modelo base generalista | Gemma Terms of Use | Hugging Face |
| `Qwen2.5-0.5B-Instruct` | ~500 M | No disponible en esta ficha | Instrucciones generales | Apache 2.0 | Hugging Face |
| `SmolLM2-360M-Instruct` | ~360 M | No disponible en esta ficha | Instrucciones generales | Apache 2.0 | Hugging Face |

No se dispone de comparativas de rendimiento medidas entre estos modelos en la información proporcionada; la comparación se limita a parámetros, contexto declarado y licencia.

## Limitaciones y advertencias

- Riesgo de alucinación: un modelo de 270 M de parámetros tiende a inventar APIs, vulnerabilidades y referencias de CVE; no debe usarse como única fuente en tareas de auditoría real.
- Ventana de contexto limitada por la configuración de entrenamiento (`max_length=1024`): es posible que el rendimiento se degrade más allá de ese límite aunque el base soporte más.
- Sesgos: heredados del modelo base Gemma y de los tres datasets utilizados, sin análisis específico publicado por el autor.
- Cobertura idiomática restringida a inglés y español, con calidad probablemente desigual fuera de esos idiomas.
- Licencia Gemma Terms of Use: restringe usos prohibidos (contenidos dañinos, ingeniería de malware, etc.) y exige el cumplimiento de la política de uso de Google; conviene revisarla antes de un despliegue comercial.
- En ciberseguridad, el modelo puede ofrecer orientación útil para defensa pero también generar contenido impreciso o potencialmente vulnerable; requiere filtros y revisión humana en producción.
- Uso predominantemente defensivo según la model card; no se recomienda su empleo en tareas de explotación ofensiva.
- El modelo es extremadamente pequeño: en tareas complejas de razonamiento o código largo será poco fiable, y debe combinarse con herramientas externas.
- No consta una versión `fp16` publicada en el repo principal; el tamaño del repositorio (2,2 GB) sugiere pesos en `fp32`.
- No consta ningún benchmark público de calidad; el autor solo proporciona `eval_loss` y una precisión media de token de 0,674, insuficiente para evaluar seguridad o corrección en código.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/shebxyd/gemma-3-270m-it-cybersec-sft
- Versiones GGUF y Ollama Modelfile: https://huggingface.co/shebxyd/gemma-3-270m-it-cybersec-sft-GGUF
- Modelo base: https://huggingface.co/google/gemma-3-270m-it
- Dataset `scthornton/securecode-v2`: https://huggingface.co/datasets/scthornton/securecode-v2
- Dataset `mlabonne/FineTome-100k`: https://huggingface.co/datasets/mlabonne/FineTome-100k
- Dataset `bertin-project/alpaca-spanish`: https://huggingface.co/datasets/bertin-project/alpaca-spanish
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
