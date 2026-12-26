# SFRNai/Threads-Writer-1.7B

## Resumen

Threads-Writer-1.7B es un modelo de escritura de 1.7B parámetros desarrollado por SFRNai, derivado de SmolLM2-1.7B-Instruct de Hugging Face TB. Está especializado en tres tareas concretas de mensajería de texto: reescribir un mensaje en un estilo determinado, sugerir respuestas cortas a una conversación con un tono seleccionable y continuar un borrador a medio escribir. Su propósito inmediato es alimentar las funciones Spindle y Spindle Edit del teclado SFRN FreeBoard, funcionando íntegramente en el dispositivo sin conexión de red.

El modelo se distribuye en formato ONNX cuantizado a 4 bits, con un archivo de pesos de 1.43 GB, orientado a la inferencia en teléfonos móviles (arquitectura ARM, ONNX Runtime). La relevancia actual radica en su enfoque *on-device* para tareas acotadas de reescritura y sugerencia de respuestas, con licencia Apache 2.0 y un conjunto de estilos y tonos predefinidos (12 estilos de reescritura y 12 tonos de respuesta). El contexto de entrenamiento se limitó a ejemplos de unos 210 tokens de conversación según la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base: SmolLM2-1.7B-Instruct), adaptada con LoRA rank-32 fusionado y exportada a ONNX |
| Parametros totales | 1.7B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible explícitamente; los ejemplos de entrenamiento tenían hasta ~210 tokens de conversación |
| Tipos de cuantizacion | 4 bits en matrices de pesos, activaciones en media precisión (q4f16 ONNX) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`writer_q4f16.onnx_data` + `writer_q4f16.onnx`) |

## Arquitectura y entrenamiento

El modelo parte de SmolLM2-1.7B-Instruct, un transformer decoder-only de 1.7B parámetros de Hugging Face TB. Sobre esa base se entrenaron adaptadores LoRA de rango 32 para las tres tareas objetivo (reescritura, sugerencia de respuesta y continuación de borrador), que después se fusionaron en los pesos originales. Finalmente, el modelo fusionado se convirtió a ONNX con matrices de pesos cuantizadas a 4 bits y activaciones en media precisión, lo que reduce el tamaño del artefacto a 1.43 GB.

Los datos de entrenamiento se generaron internamente (*in-house*); la model card no detalla el número total de tokens ni la composición del dataset. Los ejemplos de entrenamiento contenían como máximo unos 210 tokens de conversación, por lo que entradas más largas quedan fuera de la distribución vista durante el ajuste. El formato de prompt es ChatML, heredado de SmolLM2-1.7B-Instruct, con plantillas específicas para cada tarea y listas cerradas de estilos y tonos.

## Capacidades

- Generación de texto en inglés orientada a mensajería: reescritura de mensajes, respuestas cortas y continuación de borradores.
- Reescribir en 12 estilos predefinidos: Professional, Formal, Confident, Firm, Persuasive, Polite, Friendly, Casual, Witty, Simpler, Shorter, Longer.
- Sugerencia de respuestas en 12 tonos: Agree, Decline, Not sure, Ask more, Thanks, Sorry, Warm, Funny, Excited, Formal, Casual, Brief.
- Continuación de borrador parcial con tono seleccionable, con o sin historial de conversación previo.
- Manejo de conversaciones con roles marcados mediante `Me: ` y `Them: `.
- Salida de varias líneas breves, una sugerencia por línea, para Reply y Continue.
- Inferencia local en el dispositivo sin acceso a red.
- No dispone de soporte documentado de tool calling, agentes, multilingüismo, visión ni audio.

## Casos de uso

- Teclado móvil SFRN FreeBoard (Spindle / Spindle Edit): uso principal previsto; el modelo se importa a la app mediante verificación de tamaño y SHA-256 y se ejecuta localmente sin red.
- Sugerencia de respuestas en aplicaciones de mensajería: generar varias respuestas cortas clasificadas por tono (Thanks, Decline, Ask more, etc.) para que el usuario elija, aprovechando la salida en formato de una línea por sugerencia.
- Reescribir mensajes antes de enviarlos: convertir un borrador en versión Professional o Formal para correos y comunicaciones profesionales.
- Acortar o simplificar textos: aplicar los estilos Shorter o Simpler para condensar mensajes largos antes de enviarlos.
- Continuar borradores en campo: con el historial de chat más el borrador, completar frases a medio escribir con el tono deseado.
- Automatización de respuestas en entornos sin red: despliegue en dispositivos aislados (kioskos, entornos privados, móviles corporativos) donde no se permite tráfico saliente.
- Procesamiento de chats en pruebas de UX: uso interno para generar variantes de mensajes y respuestas con el fin de validar flujos de conversación y tono.
- Documentación y mensajería etiquetada: aprovechar la convención `Me:`/`Them:` para anotar conversaciones y generar respuestas coherentes con el rol.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card presenta únicamente evaluaciones propias del autor:

| Prueba | Resultado |
|---|---|
| Pérdida en hold-out, 360 ejemplos (menor es mejor) | 1.160 global: rewrite 0.821, reply 1.262, continue 1.333 |
| Prueba aproximada, 40 prompts variados: respuestas que no entran en bucle ni con formato incorrecto | 39 / 40 |
| Continuación de borrador, 48 prompts en los 12 tonos: respuestas coherentes | 42 / 48 |
| Velocidad en Snapdragon 8 Gen 3, 4 hilos, ONNX Runtime 1.28 | ~23 tokens/s de escritura, ~150 tokens/s de lectura |

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 1.43 GB de pesos ONNX en cuantización 4 bits, más las activaciones en media precisión; tamaño de repo 1.4 GB.
- GPU no necesaria: orientado a CPU móvil ARM. Soporte de aceleración GPU no documentado.
- Cabe en cualquier NPU/CPU de teléfono moderno (demo medida en Snapdragon 8 Gen 3) y en GPUs de consumo (RTX 4060, RTX 4090) si se ejecuta ONNX Runtime en escritorio, aunque el uso previsto es móvil.
- Opciones de despliegue: ONNX Runtime (versión recomendada: 1.28 según la demo), importación directa en SFRN FreeBoard. No hay conversión documentada a GGUF, vLLM, TGI ni Ollama.
- Rendimiento medido: ~23 tokens/s generación y ~150 tokens/s lectura en Snapdragon 8 Gen 3 con 4 hilos. Latencia por prompt no reportada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Enfoque |
|---|---|---|---|---|---|
| Threads-Writer-1.7B | 1.7B | No disponible (~210 tokens en entrenamiento) | Apache 2.0 | ONNX 4-bit | Reescritura, sugerencia y continuación on-device |
| SmolLM2-1.7B-Instruct (base) | 1.7B | Hasta 8K (según la documentación pública de SmolLM2) | Apache 2.0 | safetensors, GGUF, ONNX (terceros) | Instrucciones generales, inglés |
| Otros modelos de escritura móvil de ~1.5B | No disponible | No disponible | No disponible | No disponible | No disponible |

No hay modelos comparables específicamente ajustados para las mismas tres tareas con evaluación pública. Frente a SmolLM2-1.7B-Instruct, Threads-Writer-1.7B restringe el comportamiento a tareas de mensajería con estilos y tonos cerrados y se distribuye empaquetado en ONNX 4-bit orientado a teclado.

## Limitaciones y advertencias

- Idioma limitado al inglés; no se ha entrenado ni evaluado en castellano.
- Ventana de contexto efectiva acotada: los ejemplos de entrenamiento tenían hasta ~210 tokens, por lo que conversaciones largas pueden quedar fuera de distribución.
- Rendimiento en continuación de borrador limitado: 42 de 48 respuestas coherentes en la prueba del autor.
- Riesgo de alucinación y bucles: la model card indica un 39/40 de respuestas correctas; el 1/40 restante refleja que pueden aparecer bucles o formatos incorrectos.
- Modelo ajustado para estilos y tonos predefinidos: no está verificado su comportamiento fuera de las listas cerradas de estilos y tonos.
- Evaluación no pública: las métricas presentadas son pruebas internas del autor sin comparación independiente.
- Reproducción/uso comercial: la licencia Apache 2.0 permite uso comercial, pero las redistribuciones y modelos derivados deben conservar el archivo `NOTICE` y acreditar "Threads Models by SFRNai", además de mantener la atribución a SmolLM2-1.7B-Instruct de Hugging Face TB.
- Verificación de integridad: el teclado solo acepta el archivo con el SHA-256 indicado (`0e9266c6eb7d0cced94daba62e05df67a2bcb611ba288e49dc5092e34d710e73`); cualquier modificación de los pesos impide su carga en la app.
- Licencia del dataset de entrenamiento no detallada en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/SFRNai/Threads-Writer-1.7B
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B-Instruct
- Repositorio y demás recursos del autor: no disponible en la información proporcionada.
