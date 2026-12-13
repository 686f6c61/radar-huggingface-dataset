# Thox-ai/ThoxRole-9M-B

## Resumen

ThoxRole-9M-B es un modelo de lenguaje de generación de texto publicado por THOX.ai, pensado como modelo de rol de dispositivo para la persona ThoxClip. Se trata de un ajuste fino (fine-tune) del modelo base Thox-ai/ThoxMicro-1bit-9M, que según el autor fue entrenado desde cero sin partir de un modelo externo. El modelo resuelve un problema muy concreto y acotado: gestionar comandos locales, responder preguntas sobre su propia identidad y derivar cualquier otra petición en lugar de inventar respuestas.

Técnicamente es un modelo BitNet b1.58 de tipo ternario, con 8.917.248 parámetros y el 76,4 % de los pesos restringidos al conjunto {-1, 0, +1}. Se distribuye en formato GGUF con cuantización TQ1_0 (5,9 MB) y en un artefacto propio de runtime de dispositivo denominado TERN1 (4,4 MB). Su relevancia actual radica en el nicho de IA local en el borde (edge): un modelo de menos de 10 MB que cabe en presupuestos de memoria muy reducidos y que se ejecuta en el host emparejado, no en el dispositivo ThoxClip.

Es un modelo de investigación, no un asistente general. La propia model card lo etiqueta como RESEARCH MODEL y limita su alcance a conversación de persona de dispositivo, con idioma declarado únicamente inglés y sin resultados de evaluación publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BitNet b1.58 ternaria (transformer con pesos en {-1, 0, +1}); detalles de capas y atención no disponibles |
| Parametros totales | 8.917.248 (9M); 76,4 % de pesos ternarios |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | TQ1_0 (GGUF ternario); artefacto TERN1 para runtime de dispositivo |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (thoxrole-9m-b-TQ1_0.gguf, 5.933.152 B) y TERN1 (thoxrole-9m-b.tern1, 4.420.028 B) |

## Arquitectura y entrenamiento

El modelo es un transformer de arquitectura BitNet b1.58, en la que la mayor parte de los pesos se cuantiza de forma ternaria a {-1, 0, +1}. Esta elección reduce drásticamente el espacio de almacenamiento (el GGUF ocupa 5,9 MB y el artefacto TERN1 4,4 MB) y está orientada a inferencia en dispositivos con presupuestos de memoria muy ajustados. No se dispone de información sobre número de capas, dimensión oculta, mecanismo de atención ni longitud de contexto en la documentación publicada.

El entrenamiento parte del modelo Thox-ai/ThoxMicro-1bit-9M, que según el autor fue entrenado desde cero sin modelo base externo, y se completa con un ajuste fino sobre el corpus de rol propio de ThoxClip. La model card menciona que los datos de entrenamiento incluyeron TinyStories (licencia CDLA-Sharing-1.0) y que el corpus es mayoritariamente en inglés. No se especifican el número de tokens, la composición detallada del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Generación de texto conversacional acotada al rol de dispositivo ThoxClip.
- Ejecución de comandos locales del dispositivo.
- Respuesta a preguntas sobre su propia identidad (se nombra cuando se le pregunta).
- Derivación explícita de peticiones fuera de su rol en lugar de inventar respuestas.
- Soporte de tool calling / function calling: no disponible en la información publicada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el modelo está diseñado para derivar, no para razonar en varios pasos.
- Capacidades multilingües: limitadas al inglés; el rendimiento en otros idiomas es inferior según el autor.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Conversación de persona de dispositivo en un host emparejado: el modelo gestiona diálogos breves de identidad y comandos locales, adecuado por su tamaño mínimo y su rol acotado.
- Capa de enrutamiento de comandos locales: al conocer los comandos del dispositivo ThoxClip, puede interpretar órdenes sencillas y delegar el resto, lo que encaja con su diseño de derivación explícita.
- Respuesta de identidad en asistentes de hardware: útil para que un dispositivo explique qué es y qué puede hacer sin requerir un modelo mayor.
- Prototipado de IA en el borde: sirve para validar pipelines de inferencia ternaria en hardware con menos de 2 GB de presupuesto de modelo, como ThoxAir.
- Investigación en cuantización ternaria: el par GGUF/TQ1_0 y TERN1 permite estudiar el comportamiento de modelos b1.58 de muy bajo parámetro en llama.cpp.
- Filtro de derivación en asistentes locales: puede actuar como primera etapa que descarta peticiones fuera de dominio antes de escalar a un modelo mayor, reduciendo coste computacional.
- Demostraciones educativas de IA local-first: su tamaño (5,9 MB) facilita incluirlo en tutoriales y kits de desarrollo sin infraestructura de GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se publica ningún resultado THOX GATE49 para este modelo y que el rendimiento en el hardware objetivo no se ha medido, por lo que no se reclama ninguna cifra de throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 0,01 GB para el GGUF TQ1_0 (5,9 MB); el artefacto TERN1 ocupa 4,4 MB.
- GPU recomendadas: no se especifican; el modelo está pensado para ejecución en CPU en el host emparejado.
- Cabe en GPU de consumo: sí, con margen amplio en cualquier GPU con más de 1 GB de memoria; también en CPU.
- Opciones de despliegue: llama.cpp mediante `llama-cli` con el GGUF ternario; runtime TERN1 para dispositivo; Ollama mediante `ollama run Thox-ai/thoxrole-9m-b`. Ollama y LM Studio no pueden cargar GGUF ternario según la model card, por lo que se recomienda llama.cpp.
- Presupuesto de memoria por dispositivo (calculado, no medido): ThoxAir 4 GB con presupuesto de modelo de 2 GB, ThoxMini 12 GB y ThoxClip 12 GB con 7 GB, ThoxUltra 16 GB con 10 GB; ThoxKey ejecuta en el host con 4 GB o más de RAM.
- Latencia y throughput estimados: no disponibles; el autor no reclama cifras y no se han medido en hardware objetivo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| ThoxRole-9M-B | 9M (ternario b1.58) | No disponible | GGUF TQ1_0, TERN1 | Apache-2.0 | Rol de dispositivo, solo inglés, sin benchmarks |
| Thox-ai/ThoxMicro-1bit-9M | 9M (ternario) | No disponible | No disponible | Apache-2.0 | Modelo base del que deriva el ajuste fino |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No se dispone de datos de modelos comparables en la información proporcionada |

## Limitaciones y advertencias

- Modelo de investigación (RESEARCH MODEL) con alcance muy estrecho: solo rol de dispositivo y comandos locales.
- Deriva en lugar de responder ante peticiones fuera de su rol; no debe usarse como asistente general.
- Sesgos: refleja los datos de entrenamiento, mayoritariamente en inglés; el rendimiento en otros idiomas es inferior.
- Riesgo de alucinación: presente como en cualquier modelo de lenguaje, aunque su diseño de derivación lo mitiga en el dominio acotado.
- Longitud de contexto no documentada; no se recomienda para conversaciones de contexto largo.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el dataset TinyStories se rige por CDLA-Sharing-1.0, que afecta al propio dataset.
- Sin benchmarks publicados ni mediciones en hardware objetivo; no hay cifras de latencia ni throughput.
- Fuera de alcance: decisiones médicas, legales, financieras o de seguridad crítica sin revisión humana; control no supervisado de dispositivos físicos sin paso de confirmación.
- Ollama y LM Studio no cargan GGUF ternario; el despliegue debe hacerse con llama.cpp o con el runtime TERN1.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Thox-ai/ThoxRole-9M-B
- Modelo base: https://huggingface.co/Thox-ai/ThoxMicro-1bit-9M
- Whitepapers y datasets de THOX: https://huggingface.co/datasets/Thox-ai/thox-whitepapers
- Catálogo de modelos con evidencia: https://www.thox.ai/models
- Especificaciones de dispositivos: https://www.thox.ai
- Programa de desarrolladores ThoxDevs: https://www.thox.ai/developers
