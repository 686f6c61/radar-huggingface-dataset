# RolBolSystems/Katha-1.5B

## Resumen

Katha-1.5B es un modelo de lenguaje conversacional de 1.543.714.304 parametros desarrollado por RolBol Systems, orientado especificamente al hinglish: la mezcla cotidiana de hindi y ingles que se habla en la India, tanto en escritura latina (romanizada) como en devanagari. El modelo resuelve un problema poco cubierto por los LLM generalistas: mantener conversaciones naturales con cambio de idioma dentro de la misma frase, algo habitual en el uso real del hindi en contextos digitales.

Se trata de un transformer decoder-only con una ventana de contexto de 32.768 tokens, distribuido en formato safetensors y bfloat16, con plantilla de chat ChatML (etiquetas `im_start` / `im_end`). Su tamano de 1.5B lo situa en la categoria de modelos ligeros, desplegables en GPU de consumo.

Es relevante ahora por dos motivos: primero, porque los modelos especializados en lenguas indias y en code-mixing siguen siendo escasos frente a la oferta en ingles; segundo, porque su huella de ~3,1 GB en el repositorio permite ejecucion local y despliegue economico. No obstante, el modelo acaba de publicarse (diciembre de 2026), no tiene descargas registradas y su licencia aun no esta confirmada, por lo que debe tratarse como un lanzamiento preliminar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2, segun tags del Hub) |
| Parametros totales | 1.543.714.304 (~1,5B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | No disponible en la informacion oficial; el repo se distribuye en bfloat16 safetensors (cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | Hinglish, hindi (hi) e ingles (en) |
| Licencia | No disponible (la model card indica que esta por confirmar y pide contactar con los mantenedores antes de uso comercial) |
| Formato de pesos | Safetensors (bfloat16) |
| Plantilla de chat | ChatML (`im_start` / `im_end`) |
| Preambulo de configuracion | Transformers; compatible con text-generation-inference y endpoints |

## Arquitectura y entrenamiento

La model card describe un transformer decoder-only con ~1,5B de parametros y contexto de 32.768 tokens, en precision bfloat16. Los metadatos del Hub lo etiquetan como `qwen2`, lo que indica que el modelo se ha construido sobre la arquitectura Qwen2 (atencion con RoPE, GQA y capa de normalizacion RMSNorm), aunque el autor no lo detalla en el README.

No se ha publicado informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni sobre tecnicas de optimizacion como decodificacion especulativa. La unica informacion disponible es que el ajuste esta orientado a conversacion en hinglish con cambio de idioma intra-frase, y que la generacion recomienda los valores por defecto de `generation_config.json`: temperatura 0,7, top_p 0,8, top_k 20 y penalizacion de repeticion 1,05.

## Capacidades

- Generacion de texto conversacional en hinglish, hindi y ingles, con mezcla natural de idiomas dentro de una misma frase.
- Escritura en alfabeto latino (romanizado) y en devanagari.
- Respuesta a preguntas y asistencia cotidiana en hindi e ingles.
- Escritura creativa: relatos, dialogos y roleplay en hinglish.
- Traduccion y reformulacion entre hindi e ingles, y resumen de textos.
- Soporte de conversaciones multi-turno mediante plantilla ChatML y ventana de 32.768 tokens.
- No se documentan capacidades de tool calling, function calling, uso de agentes, vision, audio ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Atencion al cliente para usuarios indios: el modelo puede mantener conversaciones multi-turno en hinglish con hasta 32.768 tokens de contexto, lo que permite gestionar hilos largos sin perder el registro informal que usa el cliente.
- Chatbots de mensajeria (WhatsApp, Telegram) para empresas con clientela en hindi e ingles: el cambio de idioma intra-frase elimina la friccion de elegir un idioma de interfaz.
- Asistentes educativos para estudiantes indios: explicaciones de materias y apoyo en tareas en el idioma mezclado que usan los estudiantes, con la limitacion de que el modelo es pequeno para razonamiento complejo.
- Escritura creativa y roleplay en hinglish: generacion de relatos, guiones y dialogos para contenido de entretenimiento o juegos conversacionales con personajes indios.
- Traduccion y adaptacion Hindi-Ingles: traduccion de textos cortos y reformulacion de registros, util para contenidos de marketing y documentacion interna.
- Generacion de datos sinteticos de hinglish: produccion de corpus conversacionales para entrenar o evaluar otros sistemas de NLP orientados a code-mixing.
- Despliegue en entornos con recursos limitados: con 1,5B de parametros cabe en una GPU de consumo y permite prototipado local o inferencia en edge/on-premise.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye puntuaciones de MMLU, HumanEval, GSM8K ni evaluaciones especificas de hinglish, y el repositorio tiene cero descargas, por lo que no existe validacion externa publica.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: alrededor de 3-3,5 GB solo de pesos, aproximadamente 4-5 GB contando KV cache y overhead.
- VRAM estimada con cuantizacion de 8 bits (si se genera con herramientas de terceros): ~1,8-2,5 GB.
- VRAM estimada con cuantizacion de 4 bits (GGUF/AWQ no publicados por el autor, pero convertibles): ~1-1,5 GB.
- GPU recomendadas para produccion: NVIDIA A10, L4, L40S o A100, especialmente para ventanas de 32K donde el KV cache crece con el contexto.
- GPU de consumo: cabe comodamente en RTX 4090, RTX 3090, RTX 4080 e incluso GPUs de 8 GB con cuantizacion; en CPU tambien es viable con cuantizacion de 4 bits.
- Opciones de despliegue: Transformers (soporte nativo), text-generation-inference (el Hub marca `text-generation-inference` y `endpoints_compatible`), vLLM y llama.cpp/Ollama tras conversion a GGUF.
- Latencia y throughput: no disponibles; no hay mediciones publicadas del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Rendimiento |
|---|---|---|---|---|---|
| Katha-1.5B (RolBol Systems) | ~1,5B | 32.768 | Hinglish, hi, en | No disponible | No publicado |
| Qwen2-1.5B-Instruct (Alibaba) | ~1,5B | 32.768 | Multilingue (incluye en) | Apache 2.0 | Benchmarks publicos; hindi limitado |
| Gemma 2 2B (Google) | ~2,6B | 8.192 | Multilingue | Gemma License | Benchmarks publicos; no orientado a hinglish |
| Llama 3.2 1B (Meta) | ~1,2B | 128.000 | Multilingue (8 idiomas, sin hindi oficial) | Llama 3.2 Community License | Benchmarks publicos; no cubre hinglish |

La ventaja distintiva de Katha-1.5B es su enfoque explicito en hinglish y code-mixing hindi-ingles, un nicho que Qwen2-1.5B-Instruct, Gemma 2 2B y Llama 3.2 1B no abordan especificamente. En contrapartida, adolece de falta de benchmarks publicos, licencia sin confirmar y ausencia de verificacion comunitaria. Para tareas generales en hindi puro o ingles, Qwen2-1.5B-Instruct es la alternativa mas documentada; para despliegue largo con contexto muy extendido, Llama 3.2 1B ofrece 128K tokens, aunque sin soporte oficial de hindi.

## Limitaciones y advertencias

- Tamano pequeno (1,5B): errores factuales, alucinaciones y dificultad en razonamiento complejo, matematicas y documentos largos, como reconoce la propia model card.
- Sesgos potenciales heredados de los datos de entrenamiento; no se han publicado analisis de sesgo.
- Idiomas limitados a hindi, ingles y su mezcla; no hay soporte garantizado para otras lenguas indias ni para castellano.
- Licencia sin definir: la model card indica que debe confirmarse y desaconseja el uso comercial sin contactar con RolBol Systems.
- No apto para decisiones de alto impacto (medico, legal, financiero) sin revision humana.
- Modelo recien publicado (diciembre de 2026) con 0 descargas y 1 like: no existe evidencia comunitaria de calidad, estabilidad ni seguridad.
- No se documentan herramientas de seguridad, filtros de contenido ni evaluaciones de red teaming.
- Sin datos de entrenamiento publicados, no es posible auditar la procedencia de los datos ni las implicaciones de derechos de autor.

## Enlaces

- Hugging Face: https://huggingface.co/RolBolSystems/Katha-1.5B
- Perfil del autor en Hugging Face: https://huggingface.co/RolBolSystems
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion proporcionada.
