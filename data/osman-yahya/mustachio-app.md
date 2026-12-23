# osman-yahya/mustachio-app

## Resumen

mustachio-app es un ajuste fino (LoRA fusionado) de google/gemma-4-E2B-it, orientado exclusivamente a la aplicación móvil de restauración "feast". El modelo está entrenado sobre el contrato de asistente propio de la app: 16 herramientas (9 siempre activas y 7 adicionales cuando la memoria de la app está activada), referencias a restaurantes y amigos mediante códigos (`R1`, `F1`, `G1`, `L1`), y respuestas limitadas a un máximo de 3 llamadas a herramientas por mensaje y 3 frases por respuesta, con una ventana de contexto de 2.048 tokens.

El modelo se distribuye en formato LiteRT-LM para ejecución on-device en teléfonos, cuantizado en int4 por bloques de 32 con proyección de embeddings en int8. Incluye un vocabulario recortado a 189.436 filas (72,3 % del original) que mantiene las entradas usadas en turco e inglés. Es relevante porque demuestra un caso de uso muy específico de ajuste fino de un modelo pequeño para tool calling estructurado en dispositivo, con mejoras sustanciales frente al modelo base en la tarea concreta de la app. No es un modelo de chat general: solo funciona con el prompt, las declaraciones de herramientas, el formato de mensajes y el validador de la app.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de Gemma 4 (base: google/gemma-4-E2B-it, checkpoint móvil QAT) |
| Parametros totales | no disponible (mismo número que el modelo base tras fusionar LoRA) |
| Parametros activos | no disponible |
| Longitud de contexto | 2.048 tokens (bundle `mustachio-app-c2048.litertlm`); 4.096 tokens en el export original `mustachio-app.litertlm` |
| Tipos de cuantizacion | int4 por bloques (block size 32), int8 para la proyección de embeddings por capa, activaciones en float (`gemma4_mixed48_b32`) |
| Idiomas soportados | turco (tr), inglés (en), incluyendo mensajes mixtos turco/inglés y solo ASCII |
| Licencia | Apache 2.0 (enlace a Gemma 4 license) |
| Formato de pesos | LiteRT-LM (`.litertlm`), bundles de 2,37 GB cada uno |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E2B-it, un checkpoint móvil con cuantización consciente del entrenamiento (QAT). Sobre él se aplicó un LoRA de rango 16 en todas las proyecciones de atención y MLP, durante 1 época (12.431 pasos), que se fusionó antes de la exportación, de modo que el bundle tiene exactamente los parámetros del modelo base. Un segundo experimento que entrenó en completo las 10 capas superiores y congeló el resto perdió más precisión frente a la cuantización int4 (6 frente a 2 de 380 respuestas en dev).

Los datos de entrenamiento consisten en 14.509 conversaciones (61.886 mensajes supervisados, 30.611 llamadas sobre las 16 herramientas), construidas etiqueta-primero dentro de un vecindario generado aleatoriamente para que resultados, menús, horarios, distancias y seguimientos sean coherentes. Gemma 4 31B reescribió los mensajes de usuario (seis registros: casual, híbrido turco/inglés, limpio, ASCII, divagante, telegráfico) y las respuestas; se conservó una reescritura solo si mantenía todos los argumentos y no añadía nada, y una respuesta solo si pasaba las comprobaciones de la app. Además, el vocabulario se recortó a 189.436 filas (72,3 % de 262.144) copiando cada fila bit a bit, sin tocar pesos del transformer; en los conjuntos de evaluación, 456 de 456 respuestas coinciden con el bundle sin recortar (2,86 GB).

## Capacidades

- Generación de texto en turco e inglés, incluyendo mensajes mixtos turco/inglés y solo ASCII.
- Tool calling / function calling sobre 16 herramientas definidas por la app (9 siempre activas, 7 adicionales con la memoria de la app activada).
- Referencias a entidades mediante códigos de la app (`R1`, `F1`, `G1`, `L1`) para restaurantes y amigos.
- Borradores, compartición y guardado representados como tarjetas que el usuario confirma.
- Restricciones de formato integradas: máximo 3 llamadas a herramientas por mensaje y 3 frases por respuesta.
- Razonamiento multi-paso limitado al flujo de la app (selección de herramienta, argumentos, orden y validación).
- Capacidad multilingüe centrada en turco e inglés; otros alfabetos se aceptan pero se dividen en tokens byte-level y no se midieron.
- No soporta visión ni audio (bundle solo texto).

## Casos de uso

- Asistente de reservas y recomendaciones dentro de la app feast: el modelo selecciona entre las 16 herramientas, construye argumentos con los códigos de restaurante y amigo (`R1`, `F1`) y responde en menos de 3 frases, encajando en la ventana de 2.048 tokens del contrato de la app.
- Gestión de memoria de la app: con la memoria activada, el modelo puede usar las 7 herramientas adicionales para recuperar preferencias, historial o contactos del usuario y aplicarlas en la conversación.
- Borradores y tarjetas de confirmación: genera borradores de mensajes o comparticiones que se presentan como tarjetas que el usuario confirma, sin afirmar nunca que una tarjeta ya se ha enviado.
- Ejecución on-device en teléfonos: el bundle `mustachio-app-c2048.litertlm` reduce la memoria privada de 1.018–1.021 MB a 425–432 MB (LiteRT-LM 0.19.1) y mejora la velocidad de prefill/decode unas 1,2 veces, lo que permite inferencia local en dispositivos móviles.
- Atención al cliente en turco con mensajes informales o mixtos: el ajuste cubre seis registros de usuario (casual, híbrido, limpio, ASCII, divagante, telegráfico), adecuado para usuarios que escriben de forma coloquial o con caracteres ASCII.
- Filtrado de dietas y alérgenos en menús: el modelo maneja turnos de dieta (aunque con fallos conocidos al listar platos que las alergias del usuario descartan), útil como base para validación adicional en la app.
- Integración en pipelines de agentes con validación estricta: el validador de la app rechazó 0 llamadas en los conjuntos de evaluación, lo que lo hace apto para flujos donde cada llamada debe cumplir esquema, argumentos y orden.

## Benchmarks y rendimiento

Evaluado sobre un conjunto reservado de 51 conversaciones (76 turnos) en un vecindario no presente en entrenamiento, y sobre 100 conversaciones dev reservadas (380 mensajes supervisados). Un turno pasa solo si todas las llamadas son correctas (herramienta, argumentos, códigos, orden), la respuesta pasa la comprobación de la app y contiene las palabras requeridas y ninguna prohibida. Bundle ejecutado en el backend CPU de LiteRT-LM.

| | App suite (76 turnos) | Dev (380 objetivos) | Llamadas dev | Frases dev |
| --- | --- | --- | --- | --- |
| Stock Gemma 4 E2B (bundle de Google, solo texto) | 40,8 % | 55,0 % | 33,7 % | 76,3 % |
| **mustachio-app** | **93,4 %** | **98,9 %** | **99,5 %** | **98,4 %** |

Fallos conocidos: listar un plato que las reglas de alergia del usuario descartan cuando se pide un menú (2 de los 3 turnos de dieta de la suite, 2 de 22 frases dev bajo dieta), y confundir un plato con un tipo de restaurante o viceversa.

Rendimiento del bundle de 2.048 tokens frente al original (CPU de escritorio Intel i5-14600KF, 4 hilos, LiteRT-LM CPU backend, prompt de 1.929 tokens):

| | `mustachio-app.litertlm` | `mustachio-app-c2048.litertlm` |
| --- | ---: | ---: |
| Memoria privada, LiteRT-LM 0.19.1 | 1.018–1.021 MB | **425–432 MB** |
| Working set, LiteRT-LM 0.19.1 | 2.443–2.446 MB | **1.850–1.857 MB** |
| Memoria privada, build LiteRT-LM 0.18.0 de la app | 1.014–1.017 MB | **423–425 MB** |
| Velocidad prefill / decode, ejecuciones emparejadas | 1× | ~1,2× más rápido |
| Caché de pesos empaquetada (XNNPack, escrita en la primera carga) | 1.247 MB | 1.247 MB |

En la suite y dev, el bundle de 2.048 tokens produce 76 de 76 respuestas idénticas en la suite (93,4 %) y 377 de 380 idénticas en dev (todas puntúan igual: 98,9 % ok, llamadas 99,5 %, frases 98,4 %); las 3 diferencias son prompts en el límite de 2.048 tokens.

## Requisitos de hardware

- VRAM/RAM estimada: el bundle `mustachio-app-c2048.litertlm` ocupa 2,37 GB en disco y unos 425–432 MB de memoria privada en CPU (LiteRT-LM 0.19.1) con prompt de 1.929 tokens; working set de 1.850–1.857 MB. La caché de pesos empaquetada XNNPack añade 1.247 MB escritos en la primera carga.
- GPU recomendadas: no disponible en la información proporcionada; el modelo está pensado para CPU móvil con LiteRT-LM. En GPU se indica usar activaciones float32.
- Cabe en GPU de consumo: no disponible; el bundle está orientado a teléfonos y ejecución en CPU.
- Opciones de despliegue: `pip install litert-lm`; backend CPU de LiteRT-LM; en GPU, activaciones float32. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican valores absolutos de tokens por segundo; solo la mejora relativa de ~1,2× en prefill/decode del bundle de 2.048 tokens frente al de 4.096.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
| --- | --- | --- | --- | --- | --- |
| mustachio-app | igual que Gemma 4 E2B (no disponible) | 2.048 tokens (bundle c2048); 4.096 en el original | 93,4 % suite / 98,9 % dev | Apache 2.0 | LiteRT-LM, 2,37 GB |
| google/gemma-4-E2B-it (stock, bundle de Google solo texto) | no disponible | no disponible | 40,8 % suite / 55,0 % dev | Apache 2.0 (Gemma 4 license) | LiteRT-LM |
| Gemma 4 31B (usado como reescritor en entrenamiento) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de comparativas con otras alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo funciona con el prompt, las declaraciones de herramientas, las líneas de mensaje y el validador de la app; no es un modelo de chat general.
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.
- Riesgo de alucinación: el validador de la app rechazó 0 llamadas en los conjuntos de evaluación y ninguna respuesta afirmó que se hubiera enviado una tarjeta; aun así, persisten fallos en turnos de dieta (listar platos que las alergias descartan) y confusiones entre plato y tipo de restaurante.
- Limitación de contexto: usar con 2.048 tokens o menos; un prompt más largo se trunca o se reenvía (la model card se corta en ese punto). El export original tiene caché de 4.096 tokens.
- Limitación de idioma: turco e inglés; otros alfabetos se aceptan pero se dividen en tokens byte-level y no se midieron.
- Restricciones de licencia: Apache 2.0, con enlace a la licencia de Gemma 4; verificar los términos de la licencia de Gemma 4 para uso comercial.
- Caveats de producción: no solicitar backend de visión ni audio (bundle solo texto); en GPU usar activaciones float32; el vocabulario recortado no afecta a las respuestas medidas (456 de 456 idénticas), pero el comportamiento en otros alfabetos no está medido.

## Enlaces

- Hugging Face: https://huggingface.co/osman-yahya/mustachio-app
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
