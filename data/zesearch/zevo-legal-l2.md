# Zesearch/Zevo-Legal-L2

## Resumen

Zevo-Legal-L2 es un adaptador LoRA de tipo SFT (supervised fine-tuning) especializado en dominio legal, construido sobre el modelo base meta-llama/Llama-3.1-8B-Instruct. Lo desarrolla Zesearch mediante un proceso que el autor denomina "evolución autónoma de modelos" en nivel de autonomía L2, en el que el sistema selecciona los datos de entrenamiento y los detalles de ejecución mientras el usuario especifica el método de entrenamiento y el modelo base. El checkpoint publicado es el seleccionado por validación de la iteración 10, no necesariamente el último entrenado.

El modelo resuelve la adaptación de un LLM generalista de 8.000 millones de parámetros a tareas de razonamiento jurídico, en particular preguntas de opción múltiple sobre principios legales y resolución de casos (benchmarks MMLU-Law, MMLU-Pro-Law y CaseHOLD). Su relevancia radica en que documenta un experimento de evolución autónoma de modelos con journal público de la ejecución, y en que ofrece un adaptador ligero (0,7 GB) que se puede superponer al modelo base sin duplicar los pesos completos.

El repositorio contiene únicamente el adaptador, no una copia de los pesos base, por lo que su uso requiere descargar y aceptar los términos de Llama 3.1 en Hugging Face. El modelo está orientado a investigación y no sustituye el juicio legal profesional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1) con adaptador LoRA |
| Parametros totales | 8.030 millones (modelo base Llama-3.1-8B-Instruct); el adaptador LoRA añade un número no disponible de parámetros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128.000 tokens (heredada del modelo base Llama 3.1) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada; al ser un adaptador PEFT, la cuantizacion aplica al modelo base |
| Idiomas soportados | Ingles (en) |
| Licencia | Llama 3.1 (llama3.1), sujeta a los terminos del modelo base |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre Llama-3.1-8B-Instruct, un transformer decoder-only de 8.000 millones de parámetros con atención por grupos (GQA) y ventana de contexto de 128.000 tokens. El adaptador se entrena con SFT (supervised fine-tuning) en la iteración 10 de un proceso de evolución autónoma de nivel L2, donde el sistema Zevo elige los datos de entrenamiento y los detalles de ejecución. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO posteriores al SFT.

El checkpoint publicado es el retenido y seleccionado por validación de la ejecución, que puede no coincidir con la última iteración entrenada. Los resultados de test se evaluaron de forma independiente y no se usaron para la selección del checkpoint. El repositorio incluye los pesos de inferencia, el tokenizer, los ficheros de configuración y los metadatos de evaluación, pero excluye el estado del optimizador y los logs internos de ejecución. El journal público de la ejecución está disponible en la consola de Zevo.

## Capacidades

- Generación de texto y razonamiento jurídico en inglés, con especial énfasis en preguntas de opción múltiple sobre principios legales.
- Resolución de casos legales (CaseHOLD) y aplicación de principios jurídicos a hechos concretos.
- Formato de respuesta guiado: el prompt de sistema del ejemplo fuerza una línea final "Final Answer: X" tras una explicación breve.
- Conversación multi-turno mediante la plantilla de chat de Llama 3.1.
- Capacidades heredadas del modelo base: generación de código, matemáticas y tool calling, aunque no se documenta un ajuste específico para ellas en este adaptador.
- Capacidades multilingües limitadas: la model card declara únicamente inglés, pese a que Llama 3.1 soporta varios idiomas.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido (thinking mode) en la información disponible.

## Casos de uso

- Evaluación de razonamiento jurídico en investigación: el adaptador sirve para reproducir y comparar los benchmarks MMLU-Law, MMLU-Pro-Law y CaseHOLD con el protocolo de evaluación de la ejecución, útil para estudiar el efecto del SFT autónomo sobre un modelo base de 8B.
- Asistente de estudio para exámenes de derecho: con el prompt de sistema del ejemplo, el modelo identifica el principio legal aplicable, lo aplica a los hechos y elige la opción correcta, lo que encaja en herramientas de preparación de oposiciones y exámenes tipo test en inglés.
- Clasificación y etiquetado de casos: dado un supuesto de hecho, el modelo puede generar una explicación breve y una respuesta final estructurada, aprovechable en pipelines de anotación de datasets legales.
- Prototipado de chatbots legales de bajo coste: al ser un adaptador de 0,7 GB sobre un base de 8B, se puede desplegar en una sola GPU con cuantización del base, adecuado para demos y pruebas de concepto internas.
- Investigación sobre evolución autónoma de modelos: el journal público de la ejecución permite analizar cómo el sistema Zevo selecciona datos y checkpoints, comparando la suite de validación (59,08 %) con la de test (60,26 %).
- Generación de borradores de explicaciones jurídicas: el modelo puede redactar razonamientos breves que un profesional revise después, siempre como apoyo y no como sustituto del juicio legal.

## Benchmarks y rendimiento

Los resultados publicados son porcentajes sobre las suites de validación y test del autor. La validación y el test usan conjuntos de evaluación distintos y no son intercambiables.

| Benchmark | Validacion (%) | Test (%) |
|---|---:|---:|
| MMLU-Law | 58,24 | 61,35 |
| MMLU-Pro-Law | 31,15 | 31,50 |
| CaseHOLD | 87,84 | 87,93 |
| Media de la suite | 59,08 | 60,26 |

Comparaciones de referencia publicadas por el autor:

| Referencia | Test (%) |
|---|---:|
| Baseline inicial (comparación con paper) | 51,27 |
| Human Ref. (checkpoint de referencia humano, comparación con paper) | 48,63 |

El baseline y la referencia humana siguen las tablas del paper citado; las baselines del modelo inicial se promedian entre sus evaluaciones de referencia y se excluye la baseline marcada de Medicine L2. "Human Ref." denota un checkpoint de entrenamiento diseñado por humanos, no la precisión humana, y las comparaciones pueden involucrar modelos base distintos.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA ocupa 0,7 GB; el modelo base de 8B requiere aproximadamente 16 GB en FP16/BF16, unos 8-9 GB en cuantización de 8 bits y unos 5-6 GB en 4 bits (estimaciones estándar para un modelo de 8B, no publicadas por el autor).
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 para FP16; RTX 3090/4090 o GPUs con 8-12 GB para cuantización de 4-8 bits.
- Cabe en GPU de consumo: sí, con cuantización del modelo base en tarjetas de 8 GB o más; en FP16 requiere al menos 16 GB.
- Opciones de despliegue: transformers + peft (ejemplo oficial de carga), vLLM con soporte LoRA, TGI y llama.cpp/Ollama fusionando el adaptador con el base y convirtiendo a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zevo-Legal-L2 | 8B (base) + LoRA | 128k | Adaptador legal SFT sobre Llama 3.1 | Llama 3.1 | Hugging Face (adaptador) |
| meta-llama/Llama-3.1-8B-Instruct | 8B | 128k | Modelo generalista instruct | Llama 3.1 | Hugging Face |
| SaulLM-7B (Equall) | 7B | 4k-16k | LLM legal sobre Mistral | Mistral (investigación) | Hugging Face |
| Legal-Llama / variantes comunitarias | 7-8B | variable | Fine-tunes legales sobre Llama | Llama | Hugging Face |

No se dispone de resultados de benchmarks comparables de estos modelos en la información proporcionada para contrastar directamente con las cifras de Zevo-Legal-L2; los datos de la tabla de benchmarks solo son válidos dentro de la suite del autor.

## Limitaciones y advertencias

- El modelo se publica para investigación sobre evolución autónoma de modelos; las puntuaciones describen solo la suite evaluada y no garantizan fiabilidad en entradas arbitrarias.
- Los outputs pueden ser incorrectos o sesgados; no es sustituto del juicio legal profesional.
- Idiomas: la model card declara únicamente inglés, por lo que el rendimiento en castellano no está validado.
- Licencia Llama 3.1: el uso comercial está sujeto a los términos de Meta, incluida la política de uso aceptable y las obligaciones de atribución ("Built with Llama").
- El repositorio contiene solo el adaptador; es imprescindible cargar exactamente meta-llama/Llama-3.1-8B-Instruct y aceptar sus términos en Hugging Face.
- Sin descargas ni likes en el momento de la consulta, y creado en diciembre de 2026: no hay evidencia de uso en producción ni validación externa independiente.
- El checkpoint seleccionado es el de validación de la iteración 10, no necesariamente el último entrenado; los resultados de test no se usaron para seleccionarlo.
- Riesgo de alucinación en citas normativas y jurisprudencia: no se documenta ningún mecanismo de verificación o recuperación (RAG) integrado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Zesearch/Zevo-Legal-L2
- Ejecución pública en la consola de Zevo: https://console.zevoai.dev/runs/a691a4f9-3a17-4a74-9519-b56da9ff1f03?from=public
- Colección Zevo: https://huggingface.co/collections/Zesearch/zevo-6b14a9ed6ba099b8ab318b5f
- Colección Legal: https://huggingface.co/collections/Zesearch/zevo-legal-6b14a9ed55c6efc2c72165ff
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
