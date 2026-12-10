# sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-dpo-r5

## Resumen

Este modelo es un ajuste fino por DPO (Direct Preference Optimization) del modelo base Qwen3.5 de 2B parámetros, identificado internamente como `qwen3_5_text`. Lo publica el usuario sanggusti en Hugging Face y su nombre sugiere que forma parte de una campaña de experimentación sobre GSM8K en indonesio, con variantes de prompt de dificultad media y distintas rondas de entrenamiento (r5). El repositorio tiene 0 descargas y 0 likes, y la model card es la plantilla automática de Hugging Face sin rellenar, por lo que la información fiable disponible es mínima.

El problema que aborda es el ajuste de preferencias sobre un modelo pequeño para tareas de razonamiento matemático en un idioma distinto del inglés. Al tratarse de un DPO sobre un modelo de 1.880 millones de parámetros, el interés práctico está en la reproducibilidad de pipelines de alineación a pequeña escala y en el estudio de cómo el DPO afecta al razonamiento aritmético en modelos compactos.

Es relevante ahora por su valor como artefacto de investigación reproducible: un checkpoint pequeño, en safetensors, compatible con transformers y con el stack de TRL, que permite inspeccionar el efecto del DPO sobre un modelo de 2B sin necesidad de infraestructura grande. No obstante, la ausencia de documentación, licencia e idiomas declarados limita seriamente su uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5, tag `qwen3_5_text`) |
| Parametros totales | 1.881.825.088 (aprox. 1,88B) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; admite cuantizacion a 8/4 bits con herramientas estándar) |
| Idiomas soportados | no disponible (el nombre sugiere indonesio, sin confirmar) |
| Licencia | no disponible |
| Formato de pesos | safetensors (repo de 3,9 GB) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer decoder-only de la familia Qwen3.5, según el tag `qwen3_5_text` del repositorio. El checkpoint tiene 1.881.825.088 parámetros, coherente con un modelo denso de aproximadamente 2B. No se dispone de información sobre número de capas, dimensión oculta, cabezas de atención ni longitud de contexto nativa, ya que la model card no aporta estos datos y no se ha publicado documentación adicional.

El entrenamiento consistente en un ajuste por DPO (Direct Preference Optimization) sobre el modelo base, ejecutado con la librería TRL, según los tags `trl` y `dpo`. El nombre del repositorio indica que se usó un conjunto de datos derivado de GSM8K en indonesio (`gsm8k-id`), con una configuración de prompt de dificultad media (`language_medium`) y la quinta ronda de entrenamiento (`r5`). No se especifican hiperparámetros, tamaño del dataset de preferencias, función de pérdida concreta (DPO estándar, IPO, KTO u otra variante) ni si hubo etapas previas de SFT. Tampoco se documenta el número de tokens de entrenamiento ni la composición del corpus.

## Capacidades

- Generación de texto conversacional, según el tag `conversational` y el pipeline `text-generation`.
- Razonamiento aritmético y resolución de problemas de matemáticas de primaria, presumiblemente el objetivo del ajuste con GSM8K en indonesio.
- Ajuste de preferencias orientado a mejorar la calidad de las respuestas según el criterio del dataset de DPO.
- Compatibilidad con endpoints (`endpoints_compatible`), lo que permite desplegarlo en la infraestructura de Inference Endpoints de Hugging Face.
- Soporte multilingüe: no confirmado; el nombre sugiere indonesio, pero no hay declaración oficial.
- Tool calling / function calling: no disponible.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Investigación sobre DPO en modelos pequeños: el checkpoint sirve para reproducir y analizar el efecto del ajuste por preferencias sobre un modelo de 1,88B, comparando la r5 con rondas anteriores del mismo autor.
- Evaluación de razonamiento matemático en indonesio: útil para medir la degradación o mejora en GSM8K-id tras el DPO frente al modelo base Qwen3.5-2B.
- Prototipado de asistentes educativos en indonesio: un modelo de 2B cabe en una GPU de consumo y puede desplegarse para demos de resolución de problemas paso a paso.
- Fine-tuning posterior como punto de partida: al estar en safetensors y en el ecosistema transformers/TRL, se puede continuar el entrenamiento con SFT o nuevas rondas de DPO.
- Despliegue en entornos con recursos limitados: con cuantización a 4 bits (aprox. 1,2 GB de pesos) puede ejecutarse en GPUs de 8 GB para pruebas de concepto.
- Estudio de alineación y sesgos: permite analizar cómo el DPO sobre un dataset específico altera el comportamiento del modelo en dominios fuera de las matemáticas.
- Integración en pipelines de evaluación automatizada: como checkpoint de referencia en comparativas de técnicas de alineación a pequeña escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 3,8 GB solo para pesos, más overhead de activaciones y KV cache (en torno a 5-6 GB en total para contextos moderados).
- VRAM estimada en cuantización de 8 bits: aproximadamente 2 GB de pesos.
- VRAM estimada en cuantización de 4 bits: aproximadamente 1,2 GB de pesos, con un total de 2-3 GB incluyendo overhead.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para fp16 (RTX 3060 Ti, RTX 4060 Ti, RTX 4070, L4); para 4 bits basta con 4-6 GB (RTX 3050, GTX 1660 Super con llama.cpp).
- Cabe en GPU de consumo: sí, en la mayoría de modelos con 8 GB o más en fp16, y en 4-6 GB con cuantización.
- Opciones de despliegue: transformers (nativo), vLLM, TGI, llama.cpp (previa conversión a GGUF), Ollama (previa conversión), Hugging Face Inference Endpoints (tag `endpoints_compatible`).
- Latencia y throughput: no disponibles; para un modelo de 1,88B en una RTX 4090 se puede esperar un throughput del orden de miles de tokens por segundo en batch, pero no hay mediciones publicadas para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| gsm8k-id-s01c_language_medium-qwen35-2b-dpo-r5 (este) | 1,88B | no disponible | no disponible | Hugging Face, 0 descargas |
| Qwen3.5-2B (base, referencia) | aprox. 2B | no disponible en esta ficha | según familia Qwen (no confirmada aquí) | Hugging Face |
| Qwen2.5-1.5B-Instruct | 1,54B | 32.768 tokens | Apache 2.0 | Hugging Face, ampliamente usado |
| SmolLM2-1.7B-Instruct | 1,71B | 8.192 tokens | Apache 2.0 | Hugging Face |

La comparación con Qwen2.5-1.5B-Instruct y SmolLM2-1.7B-Instruct es la más cercana en tamaño y propósito general, aunque este checkpoint está especializado en GSM8K-id y carece de documentación pública sobre rendimiento. No hay datos de benchmarks que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- La model card es la plantilla automática sin rellenar: no hay información sobre datos de entrenamiento, hiperparámetros, evaluación ni uso previsto.
- Licencia no declarada: no se puede asumir uso comercial; hay que contactar con el autor o consultar la licencia del modelo base Qwen3.5.
- Idiomas no declarados: el nombre sugiere indonesio, pero no hay confirmación oficial; el rendimiento en castellano es incierto.
- Riesgo de alucinación: como todo modelo de 2B, especialmente tras un DPO sobre un dominio estrecho (matemáticas en indonesio), puede degradarse en tareas generales.
- Sesgos: no documentados; el dataset GSM8K-id puede introducir sesgos de dominio y de estilo de prompt.
- Contexto: no disponible; no se debe asumir una ventana larga sin verificarla en el config.json del repositorio.
- Es un artefacto de investigación con 0 descargas y 0 likes: no hay evidencia de validación por la comunidad.
- El nombre incluye "r5", lo que sugiere que existen otras rondas; conviene revisar el perfil del autor para contexto.
- No se debe usar en producción sin una evaluación propia y sin aclarar la licencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-dpo-r5
- Perfil del autor: https://huggingface.co/sanggusti
- Paper de DPO (Rafailov et al., 2023): https://arxiv.org/abs/2305.18290
- Paper de TRL: https://arxiv.org/abs/2005.01643 (referencia del stack; el tag del repo apunta a arXiv:1910.09700, correspondiente a Lacoste et al. sobre impacto ambiental)
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Documentación de TRL: https://huggingface.co/docs/trl
