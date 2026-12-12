# qqjz/TextPro-SLM-7B-Interleaving

## Resumen

TextPro-SLM-7B-Interleaving es un modelo de lenguaje de voz (speech LLM) desarrollado por qqjz que combina un backbone de texto Qwen2.5-7B-Instruct completamente afinado con un encoder de voz denominado WhisperPro, derivado de Whisper large-v3. El modelo resuelve la tarea audio-text-to-text: recibe un clip de audio en ingles y devuelve una respuesta textual, incorporando informacion de prosodia (entonacion, ritmo, energia) junto al contenido linguistico de la transcripcion.

La innovacion central es la factorizacion en la entrada: en lugar de prepender embeddings acusticos globales, el modelo intercala un marcador de prosodia cada cinco tokens de texto (fusion 5:1). Los tokens de transcripcion aportan el contenido linguistico y los embeddings compactos de prosodia aportan la informacion paralinguistica complementaria. El entrenamiento de la etapa de LLM emplea aproximadamente 1.000 horas de audio, segun la model card.

El checkpoint publicado es la etapa 2 (interleaving, step 1272) y acepta clips de hasta 30 segundos. Forma parte de una familia que incluye variantes Global, 3B y 30Plus para audio largo segmentado. Es relevante porque demuestra que un LLM de texto puede adquirir comprension paralinguistica manteniendo sus capacidades semanticas, con una licencia Apache-2.0 permisiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-7B-Instruct) + encoder de voz WhisperPro (derivado de Whisper large-v3) + proyector MLP |
| Parametros totales | 7B en el backbone de texto; parametros del encoder y proyector no disponibles |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (LLM); audio de entrada limitado a 30 segundos |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16/safetensors) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (llm/ y projector.safetensors), tokenizer incluido |

## Arquitectura y entrenamiento

El modelo sigue un esquema speech-LLM clasico de tres piezas: un encoder de voz (WhisperPro, que expone caracteristicas de prosodia de la capa 16 del decoder de Whisper large-v3), un proyector con dimensiones 1280 → 3584 → 3584 con activacion GELU en BF16, y un LLM de texto Qwen2.5-7B-Instruct completamente afinado. La fusion es la parte diferencial: cada grupo de cinco tokens de texto se precede de un marcador de prosodia (token ID 151663), y las caracteristicas de WhisperPro se dividen en el numero correspondiente de grupos y se agregan mediante mean pooling antes de la proyeccion. El audio se procesa en mono a 16 kHz con un maximo de 30 segundos.

El entrenamiento de la etapa de LLM utiliza aproximadamente 1.000 horas de audio, segun la model card. No se detalla en la informacion disponible la composicion exacta del dataset, el numero de tokens de texto, ni si se aplicaron tecnicas de RLHF o DPO. El paper asociado (NeurIPS 2026) estudia como esta factorizacion en la entrada preserva las capacidades semanticas del LLM mientras aprende comprension paralinguistica. La model card indica que se realizaron verificaciones de equivalencia de artefactos (hashes de parametros, proyecciones con entradas sinteticas, logits y generacion con semilla fija), pero no nuevas mediciones de benchmarks.

## Capacidades

- Generacion de texto condicionada por audio: responde en texto a partir de un clip de voz en ingles.
- Comprension paralinguistica: incorpora informacion de prosodia (entonacion, ritmo, energia) mediante los embeddings intercalados.
- Razonamiento y conocimiento general heredados del backbone Qwen2.5-7B-Instruct.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Soporte de tool calling / function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado en la informacion disponible.
- Capacidades especiales: fusion texto-prosodia 5:1 con marcador dedicado; salida exclusivamente textual (no sintetiza voz).

## Casos de uso

- Analisis de atencion al cliente con deteccion de emocion: el modelo puede procesar grabaciones de llamadas de hasta 30 segundos y responder preguntas sobre el tono del cliente, aprovechando los embeddings de prosodia para distinguir enfado, duda o satisfaccion mas alla de la transcripcion literal.
- Evaluacion de entrevistas o sesiones de coaching: dado un clip de audio, el modelo puede describir el ritmo, las pausas y la entonacion del hablante, util para herramientas de formacion en comunicacion.
- Moderacion de contenido en audio: clasificar clips cortos de audio generado por usuarios y responder si el tono es agresivo o inapropiado, combinando transcripcion y prosodia en una sola pasada.
- Investigacion en linguistica computacional: banco de pruebas para estudiar como un LLM de texto adquiere comprension paralinguistica con un presupuesto de entrenamiento reducido (unas 1.000 horas de audio).
- Asistentes de accesibilidad: responder preguntas sobre mensajes de voz cortos para usuarios con dificultades auditivas, describiendo no solo el contenido sino tambien el estado emocional del hablante.
- Prototipado de pipelines audio-texto en produccion: al estar bajo Apache-2.0 y basarse en Qwen2.5, puede integrarse en infraestructura existente de vLLM o TGI para el backbone de texto, anadiendo el encoder y el proyector como preprocesado.
- Analisis de reuniones cortas o notas de voz: extraer resumenes y senales de prosodia de fragmentos de hasta 30 segundos, encadenando segmentos para audios mas largos mediante la variante 30Plus.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las comprobaciones realizadas son de equivalencia de artefactos y no nuevas mediciones de benchmarks, y remite al paper para los resultados de evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 15,3 GB en safetensors; en BF16 el backbone de 7B requiere aproximadamente 14-16 GB, mas el encoder WhisperPro y el proyector. En cuantizacion de 8 bits se estima en torno a 8-10 GB, y en 4 bits en torno a 5-6 GB (estimaciones, no confirmadas en la model card).
- GPU recomendadas: A100 40/80 GB o H100 para despliegue en BF16 con contexto largo; RTX 4090 (24 GB) para BF16 con contexto moderado; RTX 3090/4080 para cuantizacion.
- Cabe en GPU de consumo: si, en GPUs con 16 GB o mas en cuantizacion, y en 24 GB en BF16.
- Opciones de despliegue: el backbone de texto puede servirse con vLLM, TGI o llama.cpp, pero la inferencia prosodica requiere el codigo del proyecto GitHub (no incluido en el repo de Hugging Face). Ollama no esta documentado.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Audio maximo | Idiomas | Licencia |
|---|---|---|---|---|---|
| TextPro-SLM-7B-Interleaving | 7B (texto) + encoder | 32.768 tokens | 30 s | en | Apache-2.0 |
| TextPro-SLM-7B-Global | 7B (texto) + encoder | 32.768 tokens | 30 s | en | Apache-2.0 |
| TextPro-SLM-3B-Global | 3B (texto) + encoder | no disponible | 30 s | en | Apache-2.0 |
| TextPro-SLM-7B-30Plus | 7B (texto) + encoder | no disponible | audio largo segmentado | en | Apache-2.0 |

Las variantes de la misma familia comparten encoder y backbone, diferenciandose en la estrategia de fusion (Global frente a interleaving), el tamano del LLM (3B frente a 7B) y el manejo de audio largo (30Plus). No se dispone de datos de benchmarks para comparar rendimiento entre ellas ni con modelos externos.

## Limitaciones y advertencias

- Los errores de transcripcion pueden propagarse a la respuesta final.
- El rendimiento varia segun idioma, condiciones de grabacion, caracteristicas del hablante y dominio; solo se ha entrenado en ingles.
- El pooling de prosodia comprime el detalle temporal, por lo que se pierde informacion fina de la evolucion acustica.
- Las respuestas generadas pueden contener alucinaciones.
- El modelo devuelve texto, no sintetiza voz.
- El audio de entrada esta limitado a 30 segundos en este checkpoint; la model card no reclama duracion ilimitada ni nuevas precisiones de benchmark.
- El repositorio contiene solo pesos, configuraciones y tokenizer; el codigo de inferencia esta en el proyecto GitHub y cargar solo el backbone de texto no realiza inferencia prosodica.
- Es necesario preservar el tokenizer proporcionado (marcador de prosodia ID 151663) y la configuracion de fusion en `textpro_config.json`.
- El encoder WhisperPro deriva de OpenAI Whisper large-v3 y tiene su propia licencia Apache-2.0; consultar `MODIFICATIONS.md` para los cambios de exportacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/qqjz/TextPro-SLM-7B-Interleaving
- Paper: https://huggingface.co/papers/2605.05927
- Paper en OpenReview: https://openreview.net/forum?id=Jsjmo8eX29
- Repositorio GitHub: https://github.com/dreamtheater123/TextPro-SLM
- Encoder WhisperPro: https://huggingface.co/qqjz/WhisperPro
- Variante Global 7B: https://huggingface.co/qqjz/TextPro-SLM-7B-Global
- Variante Global 3B: https://huggingface.co/qqjz/TextPro-SLM-3B-Global
- Variante 30Plus: https://huggingface.co/qqjz/TextPro-SLM-7B-30Plus
- Encoder WhisperPro-30Plus: https://huggingface.co/qqjz/WhisperPro-30Plus
