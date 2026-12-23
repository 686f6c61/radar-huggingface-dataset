# xtools-at/Dragan-4B-Croatian-Qwen3.5-GGUF

## Resumen
Dragan 4B Croatian Qwen3.5 GGUF es la distribucion en formato GGUF de cuantizacion estatica del modelo Dragan 4B Croatian Qwen3.5, un ajuste fino supervisado (SFT) desarrollado por xtools-at sobre la arquitectura Qwen3.5 de 4B parametros. El modelo esta especializado en croata nativo (hrvatski) para razonamiento, generacion de codigo y uso de herramientas, y parte de un modelo base fusionado (Wukong-4B-Qwen3.5-Claude-Opus-DeepSeek-SLERP-2xMerge-heretic) que combina trazas de razonamiento de modelos como Claude Opus y DeepSeek.

El problema principal que aborda es la degradacion de calidad de los modelos Qwen al razonar en croata: calcos rigidos del ingles, orden de cliticos incorrecto, deriva hacia vocabulario ekaviano/serbio y caida de rendimiento en tareas de razonamiento cuando se usa croata. Dragan se entrena con trazas de pensamiento en croata estandar (etiquetas think) para que el modelo razone directamente en ese idioma en lugar de traducir al vuelo.

Esta version GGUF es relevante porque permite desplegar el modelo en entornos con recursos limitados (GPU de consumo, CPU, Apple Silicon) mediante llama.cpp, Ollama o LM Studio, y porque el pipeline declarado es image-text-to-text, lo que indica soporte multimodal heredado de Qwen3.5. El repositorio ocupa 20,3 GB y acumula 1736 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3.5 (familia Qwen3.5-4B), multimodal image-text-to-text |
| Parametros totales | 4.326.350.848 (~4,3B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la ficha; max_seq_len de entrenamiento: 8192 tokens |
| Tipos de cuantizacion | GGUF estatico (variantes concretas no disponibles en la informacion) |
| Idiomas soportados | hr, en, zh, es, ru, ja |
| Licencia | other (licencia personalizada; ver limitaciones) |
| Formato de pesos | GGUF (repo derivado); el modelo base usa safetensors en transformers |
| Modelo base | xtools-at/Dragan-4B-Croatian-Qwen3.5 |
| Libreria | transformers (pipeline image-text-to-text) |
| Tamano del repositorio | 20,3 GB |

## Arquitectura y entrenamiento
El modelo se construye sobre la arquitectura Qwen3.5 de 4B parametros, que en su variante original es un transformer denso con capacidades multimodales (image-text-to-text). Sobre el modelo base fusionado Wukong-4B-Qwen3.5-Claude-Opus-DeepSeek-SLERP-2xMerge-heretic se aplico un ajuste fino LoRA en bf16 con enmascaramiento de perdida solo en turnos del asistente. Los hiperparametros documentados son r=16, alpha=32, learning rate 2e-4, 1,3 epocas y longitud maxima de secuencia de 8192 tokens. La perdida de entrenamiento final fue 0,699 y la de evaluacion 0,787 sobre un holdout proporcional del 5%.

El conjunto de datos de SFT combina 7.500 entradas: 2.100 de un dataset sintetico propio en croata con trazas de razonamiento (escritura practica, lektura, extraccion, STEM, RAG, dialectos kajkavski y cakavski, localizacion de UI, anti-sycophancy y uso de herramientas), 850 entradas de cada uno de cuatro datasets croatas de croguana (chat sintetico, wiki instruct, NER y aritmetica) y 500 entradas de cada uno de cuatro datasets de replay en ingles (destilados de DeepSeek-V4, trazas reconstruidas de Claude Opus 4.6 y 4.7, y trazas de agentes Hermes). Esta mezcla busca preservar el razonamiento y la calidad de escritura en ingles mientras se adapta el modelo al croata estandar.

## Capacidades
- Razonamiento paso a paso en croata nativo mediante trazas de pensamiento (etiquetas think) y campo `reasoning_content`.
- Generacion de texto conversacional multi-turno en croata estandar, con entrenamiento explicito en lektura, declinaciones, uso de c/ć e ije/je y colocacion de cliticos.
- Comprension de entradas ruidosas: prompts sin diacriticos, dialectos regionales (kajkavski, cakavski) y code-switching croata-ingles propio del sector IT.
- Generacion y depuracion de codigo, con enfasis en flujos agenticos de varios pasos.
- Uso de herramientas y function calling, incluyendo busqueda web multi-paso, depuracion en terminal y recuperacion tras fallos.
- RAG con respuestas fundamentadas y dialogos anti-sycophancy (el modelo esta entrenado para no adular al usuario).
- Extraccion estructurada y reconocimiento de entidades nombradas en croata.
- Razonamiento matematico y cuantitativo paso a paso en croata.
- Capacidad multimodal image-text-to-text heredada de la arquitectura Qwen3.5 (pipeline declarado en el Hub).
- Capacidades multilingues en hr, en, zh, es, ru y ja, aunque el foco de calidad es el croata.
- Modelo descensurado ("uncensored", "decensored", "heretic" en los tags): se ha reducido el filtrado de rechazo del modelo base.

## Casos de uso
- Atencion al cliente en croata: el modelo gestiona conversaciones multi-turno en croata estandar, entiende entradas sin diacriticos o con dialectos y responde con registro correcto, lo que lo hace adecuado para soporte de usuarios croatas en canales de chat o correo.
- Lektura y correccion de textos: entrenado explicitamente en proofreading, declinaciones y uso de c/ć e ije/je, puede integrarse en herramientas de edicion para revisar textos administrativos, periodisticos o legales en croata.
- Generacion de codigo en pipelines CI/CD: con soporte de tool calling y flujos agenticos, puede invocarse desde agentes que ejecuten comandos, lean errores de terminal y propongan correcciones en repositorios con documentacion o comentarios en croata.
- Agentes de busqueda y recuperacion: las trazas de `web_search` multi-paso y recuperacion tras fallos permiten construir agentes que consulten fuentes externas y sinteticen respuestas fundamentadas en croata.
- Extraccion de informacion estructurada: el entrenamiento en NER y extraccion permite procesar documentos croatas (facturas, contratos, formularios) y devolver JSON con entidades y campos normalizados.
- Tutoria y educacion en croata: el modelo esta entrenado en STEM, aritmetica paso a paso y dialogos de tutoria, adecuado para asistentes educativos que expliquen conceptos en croata sin caer en calcos del ingles.
- Localizacion de interfaces: el dataset incluye localizacion de UI, por lo que puede traducir y adaptar cadenas de producto al croata estandar manteniendo terminologia tecnica coherente.
- Despliegue en hardware modesto: al estar en GGUF, puede ejecutarse en portatiles con GPU de consumo o en CPU mediante llama.cpp u Ollama para prototipos y aplicaciones locales de privacidad.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta perdidas de entrenamiento (0,699) y evaluacion (0,787) sobre un holdout del 5%, sin metricas estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita; para un modelo de ~4,3B parametros en GGUF, las cuantizaciones de 4 bits suelen requerir del orden de 3-4 GB de VRAM y las de 8 bits en torno a 5-6 GB, aunque la ficha no publica cifras concretas por variante.
- GPU recomendadas: no disponible en la informacion; por tamano, el modelo es apto para GPU de consumo como RTX 3060, RTX 4070 o RTX 4090, y para GPU de datacenter (A100, H100) si se busca mayor throughput.
- Cabe en GPU de consumo: si, previsiblemente en la mayoria de GPU con 8 GB o mas en cuantizaciones de 4 bits; no se especifican variantes ni requisitos exactos.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y servidores compatibles con GGUF; el modelo base tambien puede cargarse con transformers (AutoModelForCausalLM) en bf16.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dragan 4B Croatian Qwen3.5 GGUF (este) | ~4,3B | no disponible (entrenamiento a 8192) | Croata nativo, razonamiento, codigo, tool use, multimodal | other | Hugging Face (GGUF) |
| xtools-at/Dragan-4B-Croatian-Qwen3.5 (base) | ~4,3B | no disponible | Mismo modelo en safetensors | other | Hugging Face |
| xtools-at/Wukong-4B-Qwen3.5-Claude-Opus-DeepSeek-SLERP-2xMerge-heretic | ~4,3B | no disponible | Merge multilingue con razonamiento destilado | no disponible | Hugging Face |
| Qwen3.5-4B (familia original) | ~4B | no disponible | Modelo generalista multilingue con vision | no disponible | Hugging Face |

La comparativa se limita a los modelos citados en la informacion proporcionada; no hay datos de rendimiento comparativo publicados.

## Limitaciones y advertencias
- Version experimental de pre-lanzamiento: la model card indica que esta bajo evaluacion interna, por lo que no debe asumirse estabilidad de produccion.
- Licencia "other": no se detallan los terminos; es necesario revisar la licencia del modelo base y de los datasets (algunos con licencias Tencent Hy License 1.0, CC BY-SA 4.0, CC BY 4.0, Apache-2.0 y MIT) antes de uso comercial.
- Riesgo de alucinacion: como todo modelo de 4B sin benchmarks publicados, puede inventar hechos, citas o APIs; conviene validar salidas en tareas factuales y de codigo.
- Sesgos: el entrenamiento se centra en croata estandar y puede penalizar variedades dialectales o regionales en la salida, aunque comprenda entradas dialectales; el resto de idiomas (en, zh, es, ru, ja) no tiene evaluacion especifica.
- Modelo descensurado: los tags "uncensored", "decensored" y "heretic" indican que se ha reducido el filtrado de rechazo, lo que aumenta el riesgo de generar contenido inapropiado y requiere moderacion adicional en produccion.
- Contexto: la longitud de contexto efectiva no esta documentada; el entrenamiento se realizo con max_seq_len de 8192, por lo que contextos mayores pueden degradar la calidad.
- Capacidad multimodal: el pipeline declarado es image-text-to-text, pero no se documenta el rendimiento en tareas de vision ni si las cuantizaciones GGUF conservan el proyector multimodal.
- Sin benchmarks: no hay datos publicados de MMLU, HumanEval, GSM8K ni evaluaciones en croata, lo que impide comparar objetivamente con alternativas.

## Enlaces
- Repositorio GGUF: https://huggingface.co/xtools-at/Dragan-4B-Croatian-Qwen3.5-GGUF
- Modelo base (safetensors): https://huggingface.co/xtools-at/Dragan-4B-Croatian-Qwen3.5
- Modelo fusionado de partida: https://huggingface.co/xtools-at/Wukong-4B-Qwen3.5-Claude-Opus-DeepSeek-SLERP-2xMerge-heretic
- Perfil del autor: https://huggingface.co/xtools-at
- Dataset sintetico propio: https://huggingface.co/datasets/xtools-at/Dragan-HR-Croatian-Synthetic-Reasoning-Gemini4-Neon-2200x
- Coleccion croguana: https://huggingface.co/croguana
- Dataset croguana hy4: https://huggingface.co/datasets/croguana/hy4-croatian-synthetic-v1
- Dataset croguana wiki instruct: https://huggingface.co/datasets/croguana/hr-wiki-instruct
- Dataset croguana NER chat: https://huggingface.co/datasets/croguana/hr-ner-chat
- Dataset croguana aritmetica: https://huggingface.co/datasets/croguana/hr-arithmetic
- Dataset DeepSeek-V4 distill: https://huggingface.co/datasets/Jackrong/DeepSeek-V4-Distill-8000x
- Dataset Claude Opus 4.6 TraceInversion: https://huggingface.co/datasets/Jackrong/Claude-opus-4.6-TraceInversion-9000x
- Dataset Claude Opus 4.7 TraceInversion: https://huggingface.co/datasets/Jackrong/Claude-opus-4.7-TraceInversion-5000x
- Dataset Hermes agent reasoning traces: https://huggingface.co/datasets/lambda/hermes-agent-reasoning-traces
