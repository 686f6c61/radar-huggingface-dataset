# xtools-at/Dragan-4B-Qwen3.5-GGUF

## Resumen
Dragan 4B es un ajuste fino supervisado (SFT) orientado al croata, desarrollado por xtools-at sobre la arquitectura Qwen3.5-4B. Su objetivo es corregir los problemas habituales de los modelos Qwen al razonar en croata: calcos del ingles, orden de cliticos incorrecto, deriva hacia vocabulario ekavico/serbio y perdida de calidad cuando se pide razonamiento en idioma local. Incorpora trazas de razonamiento nativo en croata (etiquetas think) ademas de capacidades de codigo y uso de herramientas. La version publicada aqui es la cuantizacion estatica en GGUF del modelo original en `bfloat16`, con 4.326.350.848 parametros de pesos completos y un repositorio de 20,3 GB que agrupa multiples niveles de cuantizacion. Se trata de una pre-release experimental bajo evaluacion interna y con licencia `other`, por lo que su uso en produccion requiere revisar los terminos antes de adoptarla.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de Qwen3.5-4B (base: xtools-at/Wukong-4B-Qwen3.5-Claude-Opus-DeepSeek-SLERP-2xMerge-heretic) |
| Parametros totales | 4.326.350.848 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 8.192 tokens (max_seq_len del entrenamiento; no se documenta extension posterior) |
| Tipos de cuantizacion | Estatica GGUF (niveles concretos no detallados en la informacion disponible; repo de 20,3 GB con varios quants) |
| Idiomas soportados | hr, en, zh, es, ru, ja |
| Licencia | other |
| Formato de pesos | GGUF (cuantizacion estatica); original en safetensors/bfloat16 |
| Pipeline | image-text-to-text |
| Libreria | transformers |
| Tamano del repositorio | 20,3 GB |
| Fecha de creacion | 2026-12-22 |
| Descargas / likes | 2.556 / 1 |

## Arquitectura y entrenamiento
Dragan 4B es un ajuste fino de `xtools-at/Wukong-4B-Qwen3.5-Claude-Opus-DeepSeek-SLERP-2xMerge-heretic`, un merge SLERP de base Qwen3.5-4B con arquitectura transformer. El entrenamiento se realizo con LoRA SFT en `bfloat16` con enmascaramiento de perdida solo sobre el asistente (assistant-only loss masking), con hiperparametros `r=16`, `alpha=32`, `lr=2e-4`, 1,3 epocas y `max_seq_len=8192`. La perdida final de entrenamiento fue 0,699 y la de evaluacion 0,787 sobre un holdout proporcional del 5 %.

El conjunto de datos combina 7.500 entradas SFT: 2.100 de un dataset sintetico propio en croata (razonamiento, lektura, extraccion, STEM, RAG, dialectos, decodificacion legal/administrativa, localizacion de UI, anti-sycophancy y uso de herramientas agenticas) y 850 de cada uno de los cinco subconjuntos de la coleccion `croguana` (chat multi-turno, wiki instruct, NER, aritmetica). Para mitigar el olvido catastrofico en ingles se anadieron 500 entradas por cada uno de cuatro datasets en ingles (DeepSeek-V4-Distill, dos TraceInversion de Claude Opus y hermes-agent-reasoning-traces). El foco tecnico es el razonamiento nativo en croata con etiquetas think y `reasoning_content`, el cuidado de la norma estandar (declinaciones, `c/ć`, `ije/je`, colocacion de cliticos) y la robustez ante entradas sin diacriticos, dialectos kajkavski/cakavski y code-switching Cro-English.

## Capacidades
- Generacion de texto conversacional en croata estandar con correccion gramatical y ortografica (lektura).
- Razonamiento paso a paso en croata mediante trazas internas con etiquetas think y campo `reasoning_content`.
- Generacion de codigo y depuracion en contexto de terminal, con flujos multi-paso.
- Uso de herramientas y function calling: `web_search`, ejecucion/debugging en terminal y recuperacion tras fallos.
- Razonamiento multi-paso y flujos agenticos, con datos de hermes-agent-reasoning-traces.
- RAG con respuestas fundamentadas y dialogos anti-sycophancy (wan "corregir" al usuario cuando procede).
- Reconocimiento de entidades nombradas y extraccion estructurada en croata.
- Razonamiento matematico cuantitativo paso a paso en croata.
- Comprension de entradas "sucias": sin diacriticos, dialectos regionales y mezcla Cro-English.
- Multilingue: hr, en, zh, es, ru, ja (entrenamiento dominante en croata e ingles).
- Entrada multimodal imagen-texto por pipeline declarado (`image-text-to-text`), si bien no se documenta el alcance de vision en el modelo card.
- Modelo "uncensored / decensored / heretic" segun etiquetas del autor (sin filtros de rechazo explicitos).

## Casos de uso
- Atencion al cliente en croata: el modelo gestiona conversaciones multi-turno en croata estandar y tolera entradas sin diacriticos o con mezcla de ingles, util para soporte tecnico local con hasta 8.192 tokens de contexto.
- Lektura y correccion editorial: ideal para revisar textos croatas (declinaciones, `c/ć`, `ije/je`, orden de cliticos) en flujos de CMS o pipelines de publicacion.
- Localizacion de interfaces y documentacion: traduccion y adaptacion de cadenas de UI y textos legales/administrativos evitando calcos del ingles.
- Asistentes agenticos con tool calling: integracion con `web_search` y herramientas de terminal para tareas de investigacion o depuracion multi-paso.
- RAG sobre normativa croata: respuestas fundamentadas en documentos legales o administrativos locales con baja tasa de invencion, apoyandose en el conjunto de wiki-instruct y datos legales.
- Extraccion estructurada y NER: procesamiento de contratos, facturas o textos administrativos croatas para poblar bases de datos o validar formularios.
- Tutoria y soporte educativo: explicaciones paso a paso de matematicas y STEM en croata, aprovechando las trazas de razonamiento nativo.
- Despliegue local en estaciones de trabajo: al ser un GGUF de ~4B se puede ejecutar con llama.cpp/Ollama en GPUs de consumo para privacidad de datos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos cuantitativos reportados por el autor son las perdidas de entrenamiento (0,699) y evaluacion (0,787) sobre un holdout del 5 %.

## Requisitos de hardware
- VRAM estimada para inferencia: alrededor de 3 GB en cuantizacion Q4_K_M, ~5 GB en Q5_K_M y ~8 GB en Q8_0 (estimaciones habituales para un transformer de ~4,3B en GGUF; el autor no publica cifras exactas).
- GPU recomendadas: A100, H100 o L40S para servido en produccion con `vLLM` o `TGI` (original en bfloat16, ~9 GB de pesos). Para uso en cuantizacion GGUF en GPU de consumo: RTX 4090, RTX 4080, RTX 3090 con holgura.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en cuantizacion Q4/Q5 (RTX 3060 Ti 8 GB, RTX 4060 Ti 16 GB, RTX 3080 10 GB, Mac con Apple Silicon 16 GB unificada).
- Opciones de despliegue: `transformers` con el modelo original, `llama.cpp`/`Ollama`/`LM Studio` con los GGUF, `vLLM` y `TGI` con el bfloat16; el repo tambien declara `endpoints_compatible` para Inference Endpoints.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Foco | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dragan 4B (este) | 4,3B | 8.192 | Croata nativo + coding + tool use | other | HF (GGUF y bfloat16) |
| xtools-at/Wukong-4B-Qwen3.5 (base) | ~4B | no disponible | Base merge sin ajuste croata | no disponible en los datos | HF |
| Qwen3.5-4B (base original) | ~4B | no disponible | Multilingue general | no disponible en los datos | HF |
| croguana SFT (modelos derivados) | variable | no disponible | Croata SFT | depende del modelo base | HF |

La comparativa cuantitativa con benchmarks no esta disponible porque el autor no publica resultados. Los modelos locales croatas de la coleccion `croguana` son alternativas directas para tareas SFT en croata, pero no hay datos comparativos publicados en la informacion consultada.

## Limitaciones y advertencias
- Version experimental pre-release: el autor indica que esta bajo evaluacion interna, por lo que la estabilidad y la calidad no estan garantizadas en produccion.
- Licencia `other`: no se especifica si permite uso comercial; revisar los terminos antes de desplegar en empresa.
- Etiquetas `uncensored`/`decensored`/`heretic`: el modelo no aplica filtros de rechazo; requiere politicas de moderacion externas si se expone a usuarios.
- Riesgo de alucinacion: propio de modelos de 4B sin RLHF explicito; el autor no reporta cifras de tasas de alucionacion.
- Contexto limitado a 8.192 tokens en entrenamiento; no se documenta extension a ventanas mayores.
- Capacidad de vision declarada por pipeline (`image-text-to-text`), pero el modelo card no describe entrenamiento multimodal: no es seguro que la entrada de imagen funcione de forma fiable.
- Idiomas distintos del croata e ingles (zh, es, ru, ja) no estan documentados con niveles de calidad; el entrenamiento dominante es hr/en.
- Entrenado con muy pocas entradas (7.500) para una tarea tan amplia; cobertura limitada en dominio legal/admin y STEM.
- No hay datos de benchmarks, por lo que no se puede comparar objetivamente con modelos de la misma categoria.
- La cuantizacion GGUF puede degradar el razonamiento nativo en croata si se usan niveles agresivos (Q2/Q3); preferir Q5/Q8 para calidad.

## Enlaces
- Modelo GGUF en Hugging Face: https://huggingface.co/xtools-at/Dragan-4B-Qwen3.5-GGUF
- Modelo original en bfloat16: https://huggingface.co/xtools-at/Dragan-4B-Croatian-Qwen3.5
- Base Wukong-4B: https://huggingface.co/xtools-at/Wukong-4B-Qwen3.5-Claude-Opus-DeepSeek-SLERP-2xMerge-heretic
- Dataset sintetico propio: https://huggingface.co/datasets/xtools-at/Dragan-HR-Croatian-Synthetic-Reasoning-Gemini4-Neon-2200x
- Coleccion croguana: https://huggingface.co/croguana
- Dataset croguana/hy4-croatian-synthetic-v1: https://huggingface.co/datasets/croguana/hy4-croatian-synthetic-v1
- Dataset croguana/hr-wiki-instruct: https://huggingface.co/datasets/croguana/hr-wiki-instruct
- Dataset croguana/hr-ner-chat: https://huggingface.co/datasets/croguana/hr-ner-chat
- Dataset croguana/hr-arithmetic: https://huggingface.co/datasets/croguana/hr-arithmetic
- Dataset DeepSeek-V4-Distill-8000x: https://huggingface.co/datasets/Jackrong/DeepSeek-V4-Distill-8000x
- Dataset Claude-opus-4.6-TraceInversion-9000x: https://huggingface.co/datasets/Jackrong/Claude-opus-4.6-TraceInversion-9000x
- Dataset Claude-opus-4.7-TraceInversion-5000x: https://huggingface.co/datasets/Jackrong/Claude-opus-4.7-TraceInversion-5000x
- Dataset hermes-agent-reasoning-traces: https://huggingface.co/datasets/lambda/hermes-agent-reasoning-traces
- Perfil del autor: https://huggingface.co/xtools-at
