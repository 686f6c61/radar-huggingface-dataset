# onashia/moonshine-streaming-small-webgpu

## Resumen

Moonshine Streaming Small for WebGPU es una compilación ONNX del modelo de reconocimiento automático del habla (ASR) moonshine-ai/moonshine-streaming-small, publicada por el usuario onashia. Su objetivo no es ofrecer un modelo nuevo, sino empaquetar el modelo original de aproximadamente 140 millones de parámetros en dos grafos ONNX cuantizados (encoder en 8 bits y decoder en 4 bits) para ejecutarlo directamente en el navegador mediante ONNX Runtime Web sobre el backend WebGPU. El resultado es un paquete de 0,2 GB que permite transcripción de audio en inglés sin salir del cliente.

El modelo base pertenece a la familia Moonshine Streaming de moonshine-ai, diseñada para ASR en streaming con latencia baja y ventanas de audio cortas. Esta build conserva la licencia MIT del original y el soporte exclusivo del inglés, y está pensada para desarrolladores que quieren integrar dictado o subtitulado en aplicaciones web sin depender de un servidor de inferencia.

La relevancia de esta ficha es doble: documenta una alternativa de despliegue edge para ASR y sirve como referencia de cómo se puede cuantizar y trocear un modelo de audio para WebGPU. La precisión declarada por el autor es prácticamente idéntica a la del modelo original en fp32 (9,09 % de WER frente a 9,15 % sobre 150 clips de FLEURS en inglés), lo que indica que la cuantización no degrada de forma apreciable la calidad en ese conjunto de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder transformer para ASR en streaming (modelo base Moonshine Streaming Small) |
| Parametros totales | Aproximadamente 140 M (según la model card del autor) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; el decoder genera un token por ejecución y el encoder procesa ventanas de audio de 16 kHz (múltiplos de 80 muestras) |
| Tipos de cuantizacion | Encoder en 8 bits (primera capa en fp32); decoder en 4 bits con embeddings de tokens en 8 bits y una escala por fila |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | ONNX (encoder.q8.onnx, decoder.q4.onnx) más vocab.json |

## Arquitectura y entrenamiento

El modelo subyacente es un encoder-decoder de tipo transformer orientado a ASR en streaming. El encoder recibe audio crudo a 16 kHz en forma de tensor `[1, samples]` (con un número de muestras múltiplo de 80 y sin normalizar) y produce las claves y valores de atención cruzada `cross_k` y `cross_v` con forma `[10, 8, frames, 64]`, es decir, 10 capas, 8 cabezas y dimensión de cabeza 64. El decoder es autorregresivo y se ejecuta token a token: recibe `input_ids [1, 1]`, el estado `past_k`/`past_v` y las claves y valores cruzados, y devuelve `logits [1, 32768]` junto con el nuevo estado `present_k`/`present_v`.

La decodificación es greedy, arranca en el token 1 y se detiene en el token 2 o al alcanzar una tasa de 6,5 tokens por segundo de audio. El vocabulario se distribuye como un array JSON de 32 768 piezas, donde `▁` representa un espacio y las piezas `<0xNN>` corresponden a bytes UTF-8 individuales. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original; la model card de esta build solo documenta el proceso de conversión, cuyos scripts se encuentran en `tools/convert-moonshine-streaming` del repositorio Baa.

## Capacidades

- Reconocimiento automático del habla en inglés sobre audio a 16 kHz, con salida de texto token a token.
- Funcionamiento en streaming: el decoder mantiene estado `past_k`/`past_v` entre pasos, lo que permite transcripción incremental.
- Ejecución en navegador mediante ONNX Runtime Web con backend WebGPU, sin servidor de inferencia.
- Cuantización agresiva (8 bits en encoder, 4 bits en decoder) que reduce el paquete a 0,2 GB manteniendo la precisión del original en la evaluación publicada.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo especializado exclusivamente en ASR.
- No dispone de capacidades de visión, audio generativo ni modo de razonamiento explícito (etiquetas think).
- Cobertura multilingüe limitada al inglés.

## Casos de uso

- Dictado en aplicaciones web: el modelo puede transcribir la voz del usuario directamente en el navegador gracias a su ejecución sobre WebGPU, eliminando el envío de audio a un servidor y reduciendo la latencia percibida.
- Subtitulado en tiempo real de vídeos o videollamadas: la naturaleza streaming del decoder y la tasa de 6,5 tokens por segundo de audio permiten generar subtítulos incrementales en inglés mientras se reproduce el contenido.
- Herramientas de accesibilidad: transcripción local de audio para personas con dificultades auditivas en páginas web, sin depender de servicios externos ni de conectividad constante.
- Notas de voz en aplicaciones de productividad: conversión de grabaciones cortas en inglés a texto dentro del propio cliente, con un paquete de 0,2 GB que cabe en la caché del navegador.
- Prototipado y demos de ASR: al ser una build ONNX con scripts de conversión documentados, sirve para experimentar con cuantización y despliegue edge antes de pasar a producción.
- Búsqueda por voz en interfaces web: transcripción de consultas habladas en inglés para alimentar un buscador o un asistente ligero, aprovechando que no requiere backend.
- Evaluación comparativa de backends: útil para medir el rendimiento de WebGPU frente a WASM en tareas de ASR con un modelo de 140 M de parámetros.

## Benchmarks y rendimiento

| Version | WER (FLEURS English, 150 clips) |
|---|---|
| Modelo original (transformers, fp32) | 9,15 % |
| Esta build ONNX (WebGPU) | 9,09 % |

La evaluación se realizó sobre 150 clips del conjunto de test de FLEURS en inglés, con texto en minúsculas y sin puntuación. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo está especializado en ASR. Tampoco se documentan métricas de latencia o throughput en WebGPU.

## Requisitos de hardware

- VRAM estimada: el paquete ONNX ocupa 0,2 GB en disco (encoder 73 MB, decoder 52 MB, vocabulario 0,3 MB); en ejecución, el consumo de memoria gráfica depende del backend WebGPU y del navegador, pero debería mantenerse en el rango de cientos de megabytes.
- GPU recomendadas: cualquier GPU con soporte WebGPU estable en el navegador (por ejemplo, GPUs integradas modernas, Apple Silicon, NVIDIA RTX serie 30/40 y AMD RDNA 2 o superior). No se especifican modelos concretos en la información disponible.
- Cabe en GPU de consumo: sí, por el tamaño reducido del modelo y la cuantización aplicada; se espera que funcione en portátiles y equipos de sobremesa con WebGPU.
- Opciones de despliegue: ONNX Runtime Web con backend WebGPU en el navegador; los grafos ONNX también podrían ejecutarse con otros runtimes compatibles con ONNX, aunque no se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; la model card solo indica la tasa de decodificación de 6,5 tokens por segundo de audio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / modalidad | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| onashia/moonshine-streaming-small-webgpu | ~140 M | ASR streaming en inglés | MIT | Hugging Face (ONNX) | Build cuantizada para WebGPU; WER 9,09 % en FLEURS English |
| moonshine-ai/moonshine-streaming-small | ~140 M | ASR streaming en inglés | MIT | Hugging Face | Modelo original en fp32; WER 9,15 % en FLEURS English |
| Whisper small (OpenAI) | ~244 M | ASR multilingüe | MIT | Hugging Face, OpenAI | Más parámetros y multilingüe; no está optimizado para streaming en navegador |
| Whisper tiny (OpenAI) | ~39 M | ASR multilingüe | MIT | Hugging Face, OpenAI | Menor tamaño y mayor velocidad, pero precisión inferior en inglés según evaluaciones habituales |

La comparación con Whisper se ofrece como referencia de categoría; no se dispone de resultados de WER de Whisper en el mismo conjunto de 150 clips de FLEURS para una comparación directa.

## Limitaciones y advertencias

- Solo soporta inglés; no se debe usar para otros idiomas sin un modelo alternativo.
- Es un modelo especializado en ASR: no genera texto libre, no razona, no ejecuta código ni soporta tool calling.
- La cuantización a 4 bits del decoder puede introducir degradaciones en dominios distintos al conjunto de evaluación (FLEURS); la validación publicada se limita a 150 clips.
- Riesgo de errores en audio con ruido, acentos no representados en el entrenamiento o vocabulario técnico; no se documentan sesgos específicos.
- La decodificación greedy y el límite de 6,5 tokens por segundo de audio pueden truncar transcripciones densas o con habla rápida.
- La licencia MIT permite uso comercial, pero se debe conservar el aviso de copyright; conviene verificar la licencia del modelo base y de los scripts de conversión del repositorio Baa.
- El despliegue depende de la disponibilidad de WebGPU en el navegador del usuario; en entornos sin soporte habrá que recurrir a otro backend o a un servidor.
- No se documentan garantías de latencia ni de estabilidad en producción; el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/onashia/moonshine-streaming-small-webgpu
- Modelo base: https://huggingface.co/moonshine-ai/moonshine-streaming-small
- Repositorio Baa (scripts de conversión en `tools/convert-moonshine-streaming`): no disponible como URL en la información proporcionada
- Paper, blog o demo oficial: no disponible en la información proporcionada
