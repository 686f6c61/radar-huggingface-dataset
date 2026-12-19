# wayneworkman2012/peacebell-v1-148M

## Resumen

Peacebell-v1-148M es un modelo de lenguaje causal decoder-only de 148,5 millones de parametros, desarrollado por el usuario wayneworkman2012 y publicado en Hugging Face. Se trata de un modelo entrenado desde cero (from-scratch) y especializado en un dominio muy concreto: historia de la Segunda Guerra Mundial, con enfasis en datos sinteticos generados para el proyecto y en conocimiento cerrado (closed-book) sobre el conflicto.

El modelo emplea una arquitectura transformer decoder-only con RoPE y tokenizador SentencePiece, y esta orientado a generacion de texto conversacional en formato ChatML, con soporte declarado para preguntas y respuestas, chat y asistencia conversacional en ingles. Su relevancia actual es limitada pero ilustrativa: representa el caso de un small language model de nicho, entrenado por un autor individual, que prioriza especializacion tematica sobre capacidades generales.

El acceso al repositorio esta restringido (gated) y la licencia es `anti-thropic-1.0`, una licencia personalizada de tipo "other" cuyos terminos deben revisarse antes de cualquier uso. El modelo solo soporta ingles y su contexto, cuantizaciones y datos de entrenamiento detallados no estan disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only causal (GPT), con RoPE y tokenizador SentencePiece |
| Parametros totales | 148.553.302 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | anti-thropic-1.0 (categoria "other", acceso restringido/gated) |
| Formato de pesos | safetensors (libreria transformers, con custom_code) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only causal de 148,5 millones de parametros, entrenado desde cero, con embeddings posicionales rotatorios (RoPE) y tokenizacion SentencePiece. La model card indica el uso de `custom_code`, lo que implica que la inferencia requiere `trust_remote_code=True` o la carga de codigo personalizado del repositorio. El formato conversacional declarado es ChatML.

Los datasets referenciados en los metadatos son `wayneworkman2012/ww2-synthetic-corpus` y `wayneworkman2012/ww2-temporal-reasoning`, ambos de caracter sintetico y centrados en la Segunda Guerra Mundial, junto con `Anthropic/hh-rlhf`, lo que sugiere una fase de ajuste por preferencias humanas (RLHF/DPO) sobre el corpus de dominio. No se dispone del numero de tokens de entrenamiento, la composicion exacta del dataset ni detalles del procedimiento de alineamiento. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto en ingles con formato conversacional ChatML.
- Respuesta a preguntas (question answering) de conocimiento cerrado sobre la Segunda Guerra Mundial.
- Razonamiento temporal sobre eventos historicos del conflicto (segun el dataset `ww2-temporal-reasoning` referenciado).
- Soporte de chat multi-turno y rol de asistente conversacional.
- Especializacion de dominio en historia militar y WWII.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido (etiquetas think).
- Capacidades multilingues: solo ingles.

## Casos de uso

- Asistente educativo de historia: el modelo puede responder preguntas de estudiantes sobre batallas, cronologia y figuras de la Segunda Guerra Mundial en formato conversacional, aprovechando su entrenamiento especifico en el dominio.
- Chatbot tematico para museos o exposiciones: integrado como backend de un asistente en una exhibicion sobre la WWII, con respuestas acotadas al dominio para reducir divagaciones fuera de tema.
- Generacion de material divulgativo: redaccion de resumenes y fichas breves sobre eventos historicos a partir de prompts en ChatML, con revision humana posterior dado el riesgo de alucinacion.
- Prototipado de pipelines de QA historico: banco de pruebas de bajo coste para evaluar tecnicas de retrieval o prompting antes de escalar a modelos mayores.
- Investigacion sobre small language models de dominio: caso de estudio reproducible de entrenamiento from-scratch con datos sinteticos y ajuste con hh-rlhf, util para analizar el efecto de la especializacion en modelos de ~150M.
- Demostraciones locales de inferencia: al ser un modelo pequeno, puede ejecutarse en entornos con recursos limitados para pruebas de concepto de generacion de texto en ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 0,3 GB para los pesos (148,5M parametros), mas overhead de activaciones y KV cache; en la practica cabe holgadamente en cualquier GPU consumer.
- En cuantizacion de 8 bits o 4 bits el consumo de pesos baja a ~0,15 GB y ~0,08 GB respectivamente (estimacion teorica; no se documentan cuantizaciones oficiales).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) o incluso CPU; tambien A100/H100 sin aprovechamiento relevante por el tamano.
- Opciones de despliegue: transformers con `trust_remote_code=True` (requerido por `custom_code`); compatibilidad con llama.cpp, Ollama, vLLM o TGI no disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Peacebell-v1-148M | 148,5M | no disponible | WWII / historia militar | anti-thropic-1.0 (gated) | Hugging Face, acceso restringido |
| GPT-2 (124M) | 124M | 1024 | General (ingles) | MIT | Abierto |
| SmolLM-135M | 135M | 8192 | General (multilingue parcial) | Apache 2.0 | Abierto |
| Qwen2.5-0.5B | 494M | 32768 | General (multilingue) | Apache 2.0 | Abierto |

Peacebell-v1-148M se situa en la misma franja de tamano que GPT-2 y SmolLM-135M, pero con una especializacion tematica estrecha y una licencia restrictiva con acceso gated, frente a licencias permisivas y contextos documentados de los modelos generalistas. No hay datos de rendimiento comparativo disponibles.

## Limitaciones y advertencias

- Riesgo alto de alucinacion en datos historicos concretos (fechas, cifras, nombres) al ser un modelo pequeno entrenado sobre corpus sintetico; requiere verificacion factual en cualquier uso real.
- Solo soporta ingles; no hay capacidades multilingues.
- Longitud de contexto no documentada; no debe asumirse ventana larga.
- Licencia `anti-thropic-1.0` de tipo "other": es imprescindible revisar los terminos antes de cualquier uso comercial o redistribucion.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face y el uso de `custom_code` implica ejecutar codigo del repositorio con `trust_remote_code=True`, con el riesgo de seguridad asociado.
- Entrenado con datos sinteticos y `hh-rlhf`: posibles sesgos heredados del corpus y del ajuste de preferencias; no se documentan evaluaciones de sesgo.
- Capacidades limitadas fuera del dominio WWII; no se recomienda como modelo de proposito general.
- Sin benchmarks publicados que respalden su calidad.

## Enlaces

- Hugging Face: https://huggingface.co/wayneworkman2012/peacebell-v1-148M
- Dataset corpus sintetico WWII: https://huggingface.co/datasets/wayneworkman2012/ww2-synthetic-corpus
- Dataset razonamiento temporal WWII: https://huggingface.co/datasets/wayneworkman2012/ww2-temporal-reasoning
- Dataset hh-rlhf: https://huggingface.co/datasets/Anthropic/hh-rlhf
- Paper, blog o repositorio adicionales: no disponible
