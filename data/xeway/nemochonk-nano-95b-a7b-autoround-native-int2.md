# XeWay/NemoChonk-Nano-95B-A7B-AutoRound-Native-INT2

## Resumen

NemoChonk-Nano-95B-A7B-AutoRound-Native-INT2 es un paquete de inferencia propietario en formato XeWay Native (arquitectura `nemochonk`) que empaqueta una cuantización agresiva a 2 bits de NemoChonk Nano, un modelo multimodal de Mistral de 95.000 millones de parámetros totales y unos 7.000 millones activos por token (MoE disperso). Lo distribuye el usuario XeWay como material preparado para su propio motor de inferencia local para GPUs Intel Arc (Alchemist y Battlemage), con API compatible con OpenAI y Anthropic.

El interés de esta ficha está en la estrategia de compresión: los 29 bloques de expertos enrutados (512 expertos por capa, 10 activos más 1 compartido) se almacenan con códigos afines de 2 bits en grupos de 128 (2,25 bits por peso), mientras que las parte densas y la torre de visión Pixtral permanecen en BF16/F32. El peso total es de 36,9 GB (34,4 GiB), lo que permite ejecutar un modelo de 95B en una o varias tarjetas Intel Arc apoyándose en memoria del sistema cuando los pesos no caben en VRAM.

Es relevante para desarrolladores que quieran correr modelos MoE grandes en hardware Arc con ventanas de contexto muy largas: la configuración generada arranca en 131.072 tokens y el autor indica soporte hasta 1.048.576 tokens, además de decodificación especulativa mediante el bloque MTP 40 integrado y visión nativa por imagen. No es un formato portable: exige XeWay, no llama.cpp ni vLLM.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso híbrido: 32 bloques gated-delta-product (`M`), 8 bloques NoPE MQA con indexador (`*`), 4 bloques FFN densos, 28 bloques latent-MoE y 1 bloque MTP (bloque 40); torre de visión Pixtral |
| Parámetros totales | 95B (denominación del modelo; el desglose exacto de parámetros efectivos no disponible) |
| Parámetros activos | ~7B (denominación A7B; 10 expertos enrutados + 1 compartido de 512 por capa) |
| Longitud de contexto | Hasta 1.048.576 tokens (`--max-context`); configuración generada inicial de 131.072 tokens; needle testilla superado con 117.668 tokens de prompt |
| Tipos de cuantización | Expertos enrutados: AutoRound2, 2 bits afines grupo 128 (2,25 bpw); 224 proyecciones gated-delta: AutoRoundG64Rot128 grupo 64 simétrico 4 bits pre-rotado (4,25 bpw); tensores densos, router, normas y embedding/head en BF16/F32 exacto |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia `other`) |
| Formato de pesos | XeWay Native (`xeway-native-nemochonk-v1`): `xeway_model.json`, `tensors.bin`, `vision.bin`/`vision.txt`, `tokenizer/`; sin shard GGUF ni metadatos GGUF |

## Arquitectura y entrenamiento

El modelo base es `mistralai/NemoChonk-Nano-95B-A7B-Preview`, sobre el cual `urakozz` produjo una versión AutoRound W4A16-g64 (revisión `0014ce4321ab80f8347e16149e6bddeae0a8c6de`). Este paquete de XeWay reconvierte los 29 bloques de expertos MoE a AutoRound2 derivado de los propios expertos MXFP4 del checkpoint, mantiene las proyecciones gated-delta en el layout pre-rotado grupo 64 de 4 bits y conserva en BF16/F32 el resto de tensores densos, router, sesgos de router, normas, gates, sinks y vectores de hiperconexión. No incluye tabla PLE/Engram.

La longitud de la mezcla de bloques (32 gated-delta-product, 8 NoPE MQA con indexador, 4 densos y 28 latent-MoE) indica un diseño híbrido de atención lineal y MoE latente orientado a contexto muy largo. Se añade un bloque MTP (multi-token prediction) en el bloque 40 que actúa como drafter integrado para decodificación especulativa verificada contra la salida del modelo; en configuración `--spec 3` está activo y los recuentos de borradores por slot se exponen en `/metrics`. La torre de visión es un Pixtral nativo con dim de proyección 3072 (277 tensores, 3.339.243.520 B). No constan datos del entrenamiento original (tokens, composición del dataset, RLHF/DPO); solo se sabe que el checkpoint base es un preview de Mistral y que fue refinado con AutoRound para cuantización.

## Capacidades

- Generación de texto y razonamiento multi-paso con ventanas de contexto de hasta 1,048 M tokens en el motor.
- Entrada de imágenes mediante visor nativo Pixtral (pipeline `image-text-to-text`), con préstamo dinámico de visión (`vision.bin`).
- Codificación generativa y matemáticas: no hay benchmarks publicados en la información disponible, pero la arquitectura MoE de 95B en general es apta para tareas de código y razonamiento; confines asumibles por categoría, no confirmados para este paquete.
- Concurrencia de hasta 16 chats con reparto temporal de tiempo (`--batch N`), reutilización de prefijos y caché de conversación en RAM y disco.
- Decodificación especulativa nativa con el bloque MTP 40; desactivable con `--spec 0`.
- API compatible con OpenAI y Anthropic dentro del motor XeWay (no es una capacidad del modelo en sí, sino del runtime).
- No incluye entrada de vídeo ni generación de imágenes.

## Casos de uso

- Chat multimodal local en tarjetas Intel Arc: el paquete pesa 36,9 GB y puede repartirse en 1..N Arc con `NC_SPILL=1` para bajar a ~7,1–7,2 GiB por tarjeta; adecuado para estaciones con Arc Alchemist/Battlemage sin acceso a CUDA.
- Análisis de documentos e imágenes con contexto muy largo: los 1.048.576 tokens de ventana y el needle testilla verificado a 117.668 tokens lo hacen apto para ingesta de manuales, informes o transcripciones extensas junto con capturas o páginas escaneadas.
- Asistencia de código en local con la API compatible OpenAI: se integra como endpoint en el flujo del editor o del pipeline de CI sin salir de la red, aprovechando los 28 bloques latent-MoE para generación de código en el modelo base (rendimiento no medido en esta ficha).
- Atención al cliente multi-turno: hasta 16 chats concurrentes con reutilización de prefijos y caché de conversación permite atender varias sesiones simultáneas en un solo host.
- Análisis visual de capturas o diagramas: la torre Pixtral integrada (`vision.bin`) soporta preguntas sobre imágenes a través de la API sin un servidor de visión adicional.
- Prototipado de agentes multi-paso: el motor expone API compatible Anthropic/OpenAI y el bloque MTP reduce la latencia del turno, útil en bucles agenticos locales; no hay datos de tool calling en la información disponible.
- Investigación de cuantización de 2 bits: el paquete permite comparar la misma arquitectura en INT4 (58,8 GB), INT3 (48,6 GB) e INT2 (36,9 GB) midiendo la degradación de calidad y el ahorro de VRAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

| Métrica | Valor | Notas |
|---|---|---|
| Perplexidad / MMLU / HumanEval / GSM8K | No disponible | No constan en la model card ni en los metadatos |
| Needle testilla | 117.668 tokens de prompt respondido correctamente | Prueba de contexto largo indicada por el autor |
| Prefill con `NC_SPILL=1` | ~29,6× más lento que por defecto | Con ~7,1–7,2 GiB de VRAM por tarjeta a 131K |
| Benchmark cualificado | Ejecutado con `parallel 2` | No se detalla el hardware exacto |

## Requisitos de hardware

- VRAM: el paquete necesita ~30–31,5 GiB por tarjeta en configuración por defecto a 131K según el autor; con `NC_SPILL=1` (offload de expertos a RAM del host) baja a ~7,1–7,2 GiB por tarjeta a costa de unos 29,6× más de tiempo de prefill.
- GPU: solo Intel Arc (Alchemist y Battlemage). Reparto generado: 21 capas en dos tarjetas y reparto par con más tarjetas. Configuraciones de 4, 6 y 8 tarjetas, y formas de VRAM pequeñas, no están medidas.
- No cabe en GPU de consumo NVIDIA: el motor requerido (XeWay) no soporta CUDA.
- Despliegue: exclusivamente con XeWay (https://github.com/WelcomeToTheWeb/XeWay). No es compatible con llama.cpp, Ollama, vLLM ni TGI porque el formato `xeway-native-nemochonk-v1` no tiene shard GGUF.
- Latencia y throughput: no disponible salvo la penalización de prefill con offload (~29,6×) y la métrica de borradores por slot expuesta en `/metrics`.
- Almacenamiento: 36,9 GB (34,4 GiB) para los archivos del paquete, más el overhead de la caché de conversación en RAM/disco.

## Comparativa con modelos similares

| Modelo | Params | Contexto | Cuantización | Licencia | Runtime |
|---|---|---|---|---|---|
| XeWay/NemoChonk-Nano-95B-A7B-AutoRound-Native-INT2 (este) | 95B / ~7B activos | hasta 1,048 M | AutoRound2 (2,25 bpw) + densos BF16/F32 | mistral-5-ecosystem-open-weight-license | XeWay (Intel Arc) |
| XeWay/NemoChonk-Nano-95B-A7B-AutoRound-Native-INT3 | 95B / ~7B activos | hasta 1,048 M | AutoRound3 (3,25 bpw), 48,6 GB | misma | XeWay |
| XeWay/NemoChonk-Nano-95B-A7B-AutoRound-Native-INT4 | 95B / ~7B activos | hasta 1,048 M | AutoRound4 (4,125 bpw), 58,8 GB | misma | XeWay |
| urakozz/NemoChonk-Nano-95B-A7B-Preview-W4A16-g64-AutoRound | 95B / ~7B activos | no disponible | AutoRound W4A16 grupo 64 | misma | no disponible en la información |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B / ~7B activos | no disponible | BF16 base | misma | no disponible en la información |

No se dispone de modelos de terceros comparables con datos de rendimiento en la información proporcionada.

## Limitaciones y advertencias

- Solo funciona con XeWay y hardware Intel Arc; no hay formato GGUF ni compatibilidad con llama.cpp, vLLM u Ollama, lo que limita la portabilidad.
- La cuantización a 2 bits de los expertos es la más agresiva del paquete y no consta evaluación de degradación de calidad frente a INT3/INT4.
- La longitud máxima válida verificada es de 117.668 tokens en un needle testilla; la cifra nominal de 1.048.576 tokens no está respaldada por pruebas públicas más allá de ese punto.
- El rendimiento con `NC_SPILL=1` penaliza el prefill ~29,6×, lo que puede hacer inviable la ingestión de prompts muy largos con offload a RAM.
- Configuraciones de más de dos tarjetas y formas de VRAM reducidas están sin medir; el reparto de capas generado (21 en dos tarjetas) es una heurística del motor, no un benchmark.
- No se especifican los idiomas soportados; no hay confirmación de calidad multilingüe para castellano.
- La licencia `mistral-5-ecosystem-open-weight-license` impone restricciones de uso comercial y atribución; hay que revisar el enlace de licencia antes de producción.
- No hay datos sobre soporte de tool calling, sesgos o tasa de alucinación en la información disponible.
- El repo tiene 0 descargas y 0 likes, y fue creado el 2026-12-28: es un paquete reciente y sin validación comunitaria.
- No incluye tabla PLE/Engram del modelo base en este empaquetado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/XeWay/NemoChonk-Nano-95B-A7B-AutoRound-Native-INT2
- Variante INT4: https://huggingface.co/XeWay/NemoChonk-Nano-95B-A7B-AutoRound-Native-INT4
- Variante INT3: https://huggingface.co/XeWay/NemoChonk-Nano-95B-A7B-AutoRound-Native-INT3
- Motor XeWay: https://github.com/WelcomeToTheWeb/XeWay
- Checkpoint base Mistral: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Checkpoint W4A16 de origen: https://huggingface.co/urakozz/NemoChonk-Nano-95B-A7B-Preview-W4A16-g64-AutoRound
- Licencia: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/blob/main/LICENSE.md
