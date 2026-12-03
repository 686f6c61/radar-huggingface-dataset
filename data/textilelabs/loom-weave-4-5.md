# textilelabs/Loom-Weave-4.5

## Resumen

Loom Weave 4.5 es un modelo de lenguaje de 69 millones de parámetros desarrollado por Textile Labs, entrenado desde cero (inicialización aleatoria de pesos, sin fine-tuning sobre checkpoints de terceros) sobre 2 GPU T4. Forma parte de la familia Loom 4.5 y se obtiene tomando las primeras 16 capas de Loom Crucible 4.5 (130M, 32 capas), pulidas de forma independiente para que el modelo conozca su propia identidad y conserve las habilidades cotidianas del modelo padre.

El modelo está diseñado para ejecutarse en local, en portátiles y teléfonos móviles, con un fichero cuantizado Q4 de solo 44 MB. Su enfoque no es competir en benchmarks generales, sino ofrecer un asistente conversacional pequeño con soporte de tool calling mediante un arnés de agente (calculadora y búsqueda), lectura de texto pegado y honestidad explícita sobre lo que no puede saber del usuario.

Es relevante ahora porque demuestra que un modelo de menos de 70M de parámetros, entrenado desde cero con un presupuesto de cómputo mínimo, puede gestionar conversaciones multi-turno, invocar herramientas de forma fiable y admitir sus limitaciones, todo ello con licencia MIT y despliegue offline en dispositivos de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (16 capas), entrenado desde cero |
| Parametros totales | 69.222.912 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | GGUF Q4 (fichero para movil de 44 MB); otras cuantizaciones no disponibles |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

Loom Weave 4.5 es un transformer decoder-only de estilo Llama con 16 capas y 69M de parámetros, inicializado con pesos aleatorios y entrenado desde cero sobre 2 GPU NVIDIA T4. No parte de ningún checkpoint de terceros. Se deriva de Loom Crucible 4.5 (130M, 32 capas) tomando sus primeras 16 capas y aplicando un pulido posterior para que el modelo reconozca su propia identidad y mantenga las habilidades prácticas del padre.

El tag `muon` de la model card sugiere el uso del optimizador Muon durante el entrenamiento, aunque la model card no detalla la composición del dataset, el número de tokens ni si hubo fases de RLHF o DPO. El modelo emplea un formato de chat propio con etiquetas `<user>`, `<loom>` y `<|eot|>`, además de modificadores `<tools:on>` y `<tools:off>` para habilitar o deshabilitar el uso de herramientas. El soporte de herramientas se implementa mediante un arnés de agente que expone una calculadora (`<tool>calc ...</tool>`) y una búsqueda (`<lookup>...</lookup>`).

## Capacidades

- Generación de texto conversacional en inglés con mantenimiento del hilo a lo largo de 5 turnos.
- Conocimiento de su propia identidad: se identifica como Loom Weave 4.5 de Textile Labs, incluso con escritura descuidada ("Who R u").
- Tool calling mediante arnés de agente: invocación de calculadora para sumas, porcentajes y divisiones (39/40 en pruebas retenidas).
- Búsqueda web vía etiqueta `<lookup>` cuando las herramientas están activadas.
- Lectura de texto pegado por el usuario, con cita de la frase utilizada antes de responder.
- Honestidad epistémica: admite lo que no puede saber sobre el usuario (8/8 en la batería de aceptación).
- No filtra etiquetas de búsqueda cuando las herramientas están desactivadas (28/28).
- Detención autónoma de la generación (12/12).
- Redacción de textos cortos, como correos electrónicos breves.
- No soporta visión, audio ni modo de razonamiento extendido (thinking).

## Casos de uso

- Asistente conversacional embebido en aplicaciones móviles: con 44 MB en Q4 y 2K de contexto, puede ejecutarse offline en un teléfono para gestionar conversaciones cotidianas de varios turnos sin conexión ni coste de API.
- Calculadora conversacional en lenguaje natural: el arnés invoca `<tool>calc</tool>` de forma fiable (39/40) para resolver sumas, porcentajes y divisiones, útil en asistentes de finanzas personales o interfaces de voz.
- Redacción de correos y mensajes breves: genera correos cortos y directos a partir de una instrucción en una frase, adecuado para integraciones en clientes de correo con autocompletado.
- Enrutador de intenciones con búsqueda: cuando se activa `<tools:on>`, decide cuándo buscar y cuándo no (19/20 en la batería), lo que permite usarlo como primera capa de un pipeline de agentes más grande.
- Demostración educativa de entrenamiento desde cero: al estar entrenado con inicialización aleatoria en 2 T4, sirve como caso de estudio reproducible de pipelines de entrenamiento de modelos pequeños.
- Prototipado de agentes con arnés propio: su formato de etiquetas simple (`<tool>`, `<lookup>`, `<tools:on/off>`) facilita experimentar con bucles de agente sin depender de APIs propietarias.
- Filtro de privacidad en asistentes: su capacidad de no buscar información privada del usuario (19/20) lo hace apto como capa de contención en asistentes que no deben salir a la red para datos personales.

## Benchmarks y rendimiento

Los datos publicados por el autor corresponden a baterías internas, no a benchmarks estándar (MMLU, HumanEval, GSM8K). No se han publicado resultados en benchmarks académicos en la información disponible.

| Prueba | Loom Weave 4.5 | Loom Weave 4 | Loom Crucible 4.5 |
|---|---:|---:|---:|
| Batería de aceptación (/133) | 123 | 127 | 123 |
| Calculadora vía arnés (40) | 39/40 | no disponible | 40/40 |
| Lectura de texto corto (2/5/12/45 frases) | 58% / 42% / 35% / 20% | no disponible | 68% / 35% / 45% / 40% |
| Lectura de prosa natural (60 preguntas) | 12/60 | no disponible | 11/60 |
| Preferencia de lo dicho por el usuario (30) | 18/30 | no disponible | 19/30 |
| Búsqueda en vivo (20 preguntas retenidas) | 6/20 | 10/20 | 9/20 |
| Comprobaciones cotidianas (12 conversaciones) | 12/12 | 5/12 | no disponible |

Desglose de la batería de aceptación: identidad 12/12, identidad con escritura descuidada 12/12, hilo en 5 turnos 5/5, respuesta desde resultado de búsqueda 4/5, seguimiento desde el mismo resultado 1/5, afirma haber buscado tras lookup 5/5, nunca reclama un lookup no realizado 16/16, admite lo que no puede saber 8/8, avisa cuando el resultado no contiene la respuesta 1/5, no filtra etiquetas con herramientas off 28/28, se detiene solo 12/12, busca cuando debe y no para datos privados 19/20.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (69M parámetros ≈ 277 MB de pesos); en Q4 el fichero para móvil ocupa 44 MB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobredimensionada; el modelo se entrenó en 2 × T4 y está pensado para CPU y dispositivos móviles.
- Cabe en cualquier GPU consumer e incluso en CPU y teléfonos; el autor lo describe como ejecutable en portátiles y móviles.
- Opciones de despliegue: transformers, llama.cpp (formato GGUF), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; Ollama y vLLM no están confirmados en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Capas | Contexto | Batería /133 | Búsqueda en vivo | Licencia | Móvil (Q4) |
|---|---:|---:|---:|---:|---|---|---|
| Loom Weave 4.5 | 69M | 16 | 2K | 123 | 6/20 | MIT | 44 MB |
| Loom Weave 4 | 55,6M | no disponible | no disponible | 127 | 10/20 | no disponible | sí |
| Loom Crucible 4.5 | 130M | 32 | no disponible | 123 | 9/20 | no disponible | 81 MB |
| Loom Tapestry 4.5 | 100M | 24 | no disponible | no disponible | no disponible | no disponible | 62 MB |
| Loom Spark 4.5 XL | 54M | 12 | no disponible | no disponible | no disponible | no disponible | 35 MB |

## Limitaciones y advertencias

- No es el mejor puntuación de la familia en la batería antigua: 123/133 frente a 127 de Loom Weave 4; pierde puntos en respuestas desde resultados de búsqueda y en seguimientos sobre el mismo resultado.
- La lectura es su punto débil: 12/60 en prosa natural; cita una frase antes de responder pero a menudo la equivocada, por lo que hay que verificar la cita.
- La búsqueda en vivo es más débil que la de Loom Weave 4 (6/20 frente a 10/20): busca siempre y suele encontrar el texto correcto, pero a menudo elige el fragmento equivocado.
- Solo soporta inglés; no hay capacidades multilingües.
- Contexto limitado a 2.048 tokens, insuficiente para documentos largos o conversaciones extensas.
- Riesgo de alucinación en tareas de lectura y búsqueda, como evidencian los resultados de las filas D, E e I de la batería.
- No dispone de visión, audio ni modo de razonamiento extendido.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantías sobre exactitud ni idoneidad para producción.
- El formato de chat y las etiquetas de herramienta son propios; requiere adaptar el pipeline al formato `<user>`, `<loom>`, `<|eot|>`, `<tools:on/off>`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/textilelabs/Loom-Weave-4.5
- Modelo base Loom Crucible 4.5: https://huggingface.co/textilelabs/Loom-Crucible-4.5
- Loom Tapestry 4.5: https://huggingface.co/textilelabs/Loom-Tapestry-4.5
- Loom Spark 4.5 XL: https://huggingface.co/textilelabs/Loom-Spark-4.5-XL
- Loom Spark 4.5: https://huggingface.co/textilelabs/Loom-Spark-4.5
