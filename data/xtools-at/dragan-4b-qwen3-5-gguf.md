# xtools-at/Dragan-4B-Qwen3.5-GGUF

## Resumen

Dragan 4B es un ajuste fino supervisado (SFT) centrado en el croata, construido sobre la arquitectura Qwen3.5-4B. Lo publica el desarrollador xtools-at y deriva de un merge previo denominado Wukong-4B-Qwen3.5-Claude-Opus-DeepSeek-SLERP-2xMerge-heretic. El objetivo declarado es corregir los defectos tipicos de los modelos Qwen al operar en croata: calcos del ingles, orden de cliticos roto, deriva hacia vocabulario ekavico/serbio y perdida de calidad de razonamiento cuando se piensa en croata.

El modelo se entrena con trazas de razonamiento paso a paso en croata (etiquetas think y campo `reasoning_content`), de modo que el modelo no traduzca al vuelo desde el ingles. Ademas incorpora entrenamiento especifico en lektura (correccion de estilo), declinaciones, distincion c/ć e ije/je, colocacion de cliticos y eliminacion de anglicismos rigidos. Esta ficha corresponde a la version cuantizada estatica en formato GGUF del modelo original en bf16.

La relevancia actual radica en que se trata de un modelo pequeno (4.326.350.848 parametros) especializado en un idioma de recursos limitados, con soporte de tool calling, razonamiento multi-paso y pipeline image-text-to-text. Es una pre-release experimental, en evaluacion interna, con licencia "other" y sin descargas ni likes registrados en el Hub en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.5 (familia Qwen3.5-4B) |
| Parametros totales | 4.326.350.848 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible (max_seq_len de entrenamiento: 8192) |
| Tipos de cuantizacion | GGUF estatico (niveles concretos no disponibles) |
| Idiomas soportados | hr, en, zh, es, ru, ja |
| Licencia | other |
| Formato de pesos | GGUF (repo de 20,3 GB); modelo base en safetensors/bf16 |
| Pipeline | image-text-to-text |
| Libreria | transformers |
| Modelo base | xtools-at/Dragan-4B-Qwen3.5 (relacion: quantized) |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Qwen3.5-4B, un transformer denso de aproximadamente 4,3 mil millones de parametros. El ajuste se realizo mediante LoRA SFT en bf16 con enmascarado de perdida solo en el turno del asistente. Los hiperparametros declarados son r=16, alpha=32, learning rate 2e-4, 1,3 epocas y max_seq_len de 8192. La perdida de entrenamiento fue 0,699 y la de evaluacion 0,787 sobre un holdout proporcional del 5%.

El mix de entrenamiento combina 7.500 entradas de SFT: 2.100 de un dataset sintetico propio en croata con trazas de razonamiento (Apache-2.0), 850 de cada uno de cuatro datasets croatas de la coleccion croguana (chat multi-turno, wiki instruct, NER y aritmetica) y 500 de cada uno de cuatro datasets de replay en ingles (destilados de DeepSeek-V4, trazas reconstruidas de Claude Opus 4.6 y 4.7, y trazas agenticas de Hermes). El replay en ingles busca preservar las capacidades generales de razonamiento, codigo e instrucciones mientras se especializa en croata.

La innovacion tecnica destacable es el entrenamiento explicito de trazas de pensamiento en croata nativo, junto con datos de entradas "sucias" del mundo real: prompts sin diacriticos, dialectos regionales (kajkavski, cakavski) y code-switching Cro-English de entorno IT, con respuestas siempre en croata estandar claro. El modelo procede de una cadena de merges SLERP con etiquetas "heretic"/"decensored", lo que implica modificaciones de alineacion de seguridad respecto al modelo original.

## Capacidades

- Generacion de texto y conversacion multi-turno en croata estandar, con especial atencion a lektura, declinaciones, c/ć, ije/je y colocacion de cliticos.
- Razonamiento paso a paso con trazas en croata nativo (etiquetas think y `reasoning_content`), evitando el razonamiento en ingles traducido al vuelo.
- Generacion de codigo y depuracion en terminal, con flujos de recuperacion tras fallos.
- Tool calling y function calling, incluyendo busqueda web multi-paso (`web_search`).
- Flujos agenticos de varios pasos y razonamiento multi-step.
- RAG con respuestas fundamentadas y dialogos anti-sycophancy.
- Extraccion estructurada y reconocimiento de entidades nombradas (NER) en croata.
- Aritmetica y razonamiento cuantitativo paso a paso en croata.
- Comprension de entradas sin diacriticos, dialectos regionales y code-switching Cro-English.
- Capacidades multilingues declaradas en hr, en, zh, es, ru y ja (el foco de entrenamiento es el croata).
- Pipeline image-text-to-text declarado en metadatos (capacidad de vision; nivel de soporte no detallado).
- Modelo "uncensored"/"decensored" segun etiquetas del autor: menor rechazo a peticiones.

## Casos de uso

- Correccion y lektura de textos en croata: el modelo fue entrenado explicitamente en lektura, declinaciones y distincion c/ć e ije/je, por lo que puede usarse como revisor estilistico de contenidos editoriales, legales o administrativos en croata estandar.
- Atencion al cliente en croata: gestiona conversaciones multi-turno con entradas sin diacriticos o con code-switching Cro-English, respondiendo siempre en croata estandar claro, lo que encaja con usuarios reales que escriben rapido desde movil.
- Asistentes de codigo y agentes de terminal: soporta tool calling, depuracion en terminal y recuperacion tras fallos, adecuado para integrarse en pipelines de CI/CD o entornos de desarrollo con instrucciones en croata.
- Extraccion estructurada y NER sobre documentos croatas: entrenado con `hr-ner-chat` y datos de extraccion, util para procesar facturas, contratos o formularios y devolver campos estructurados.
- Localizacion de interfaces (UI): el dataset sintetico incluye localizacion de UI, de modo que el modelo puede traducir y adaptar cadenas de producto al croata evitando calcos del ingles.
- Tutoria y soporte educativo en croata: con datos de STEM, matematicas paso a paso (`hr-arithmetic`) y dialogos de tutoria, sirve para explicar conceptos y resolver ejercicios mostrando el razonamiento en croata.
- RAG sobre documentacion local: entrenado con QA fundamentado y wiki instruct, puede responder preguntas sobre corpus croatas citando el contexto proporcionado y resistiendo presion de sycophancy.
- Despliegue en entornos con recursos limitados: al ser un modelo de 4,3B en GGUF, cabe en GPU de consumo y en CPU via llama.cpp u Ollama, util para prototipos y aplicaciones locales en croata.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta perdidas de entrenamiento (0,699) y evaluacion (0,787), sin metricas estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; para un modelo de 4,3B en GGUF, las cuantizaciones de 4 bits suelen requerir del orden de 3-4 GB de VRAM y las de 8 bits en torno a 5-6 GB (estimacion orientativa, no confirmada en la informacion).
- GPU recomendadas: no disponible; por tamano, cabe en GPU de consumo como RTX 3060/4060/4090 y en GPU de datacenter como A100 o H100 sin problema.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas con 6-8 GB o mas segun cuantizacion.
- Opciones de despliegue: llama.cpp, Ollama y servidores compatibles con GGUF; el modelo base usa transformers. El repo esta marcado como `endpoints_compatible`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dragan 4B Qwen3.5 (GGUF) | 4,33B | no disponible (entrenado a 8192) | Croata nativo, razonamiento, tool use | other | GGUF en Hub, 0 descargas |
| Qwen3.5-4B (base de la familia) | ~4B | no disponible | Multilingue general | no disponible | Ampliamente disponible |
| Wukong-4B-Qwen3.5 (merge previo) | ~4B | no disponible | Merge SLERP con heretic | no disponible | Hub de xtools-at |
| Modelos croatas de la coleccion croguana | no disponible | no disponible | SFT croata | varian (CC BY, CC BY-SA, Tencent Hy) | Hub de croguana |

## Limitaciones y advertencias

- Es una pre-release experimental en evaluacion interna: no debe asumirse estabilidad de calidad en produccion.
- Licencia "other": las condiciones exactas de uso comercial no estan detalladas en la informacion disponible y deben verificarse en el repo antes de desplegar.
- Riesgo de alucinacion: como cualquier SFT de 4B, puede inventar hechos, citas o resultados de herramientas; el entrenamiento anti-sycophancy reduce pero no elimina el problema.
- La cadena de merges incluye etiquetas "heretic"/"decensored"/"uncensored": el filtrado de seguridad esta reducido, lo que exige controles propios en aplicaciones expuestas a usuarios.
- Herencia de licencias de los datasets: el mix incluye datos con Tencent Hy License 1.0, CC BY-SA 4.0, CC BY 4.0, Apache-2.0 y MIT, lo que puede condicionar la redistribucion.
- El foco es el croata: el rendimiento en es, ru, ja, zh y en es secundario y no esta medido en la informacion disponible.
- Longitud de contexto efectiva no confirmada: el entrenamiento uso 8192 tokens como max_seq_len; no hay datos de extension de contexto.
- Capacidad image-text-to-text declarada en metadatos pero no documentada en la model card; no asumir soporte de vision solido sin pruebas.
- Sin benchmarks publicados ni descargas registradas: no hay evidencia externa de rendimiento frente a alternativas.
- El repo GGUF ocupa 20,3 GB, lo que sugiere multiples cuantizaciones; conviene verificar el nivel de cuantizacion adecuado antes de descargar.

## Enlaces

- Modelo GGUF: https://huggingface.co/xtools-at/Dragan-4B-Qwen3.5-GGUF
- Modelo base (bf16): https://huggingface.co/xtools-at/Dragan-4B-Qwen3.5
- Merge previo: https://huggingface.co/xtools-at/Wukong-4B-Qwen3.5-Claude-Opus-DeepSeek-SLERP-2xMerge-heretic
- Perfil del autor: https://huggingface.co/xtools-at
- Coleccion croguana: https://huggingface.co/croguana
- Dataset sintetico propio: https://huggingface.co/datasets/xtools-at/Dragan-HR-Croatian-Synthetic-Reasoning-Gemini4-Neon-2200x
- Dataset croguana sintetico: https://huggingface.co/datasets/croguana/hy4-croatian-synthetic-v1
- Dataset wiki instruct: https://huggingface.co/datasets/croguana/hr-wiki-instruct
- Dataset NER: https://huggingface.co/datasets/croguana/hr-ner-chat
- Dataset aritmetica: https://huggingface.co/datasets/croguana/hr-arithmetic
- Dataset DeepSeek-V4 distill: https://huggingface.co/datasets/Jackrong/DeepSeek-V4-Distill-8000x
- Dataset Claude Opus 4.6 TraceInversion: https://huggingface.co/datasets/Jackrong/Claude-opus-4.6-TraceInversion-9000x
- Dataset Claude Opus 4.7 TraceInversion: https://huggingface.co/datasets/Jackrong/Claude-opus-4.7-TraceInversion-5000x
- Dataset trazas agenticas Hermes: https://huggingface.co/datasets/lambda/hermes-agent-reasoning-traces
