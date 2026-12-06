# stellars/velvet-voice-small-onnx

## Resumen

VelvetVoice Small ONNX es la conversión a formato ONNX del modelo de síntesis de voz YatharthS/VelvetVoice (bundle small, 18 millones de parámetros), desarrollada por el usuario stellars. Se trata de un modelo text-to-speech de flow matching de un solo paso que permite generar audio a partir de texto con tres modos de voz: 27 voces predefinidas, clonación a partir de un WAV de referencia de cualquier frecuencia de muestreo, o descripción textual de la voz mediante embeddings de Granite. El resultado es audio mono float32 a 24 kHz desde el decodificador, o 48 kHz tras aplicar el enhancer LavaSR v2.

La relevancia de esta conversión radica en que elimina la dependencia de PyTorch: el runtime funciona únicamente con onnxruntime, numpy, sentencepiece, tokenizers y pedalboard sobre Python 3.11 o superior, lo que facilita el despliegue en CPU y en entornos donde instalar el stack de PyTorch no es viable. El modelo base está pensado para dictado y modelado de TTS según indica la model card, y esta versión ONNX reproduce el comportamiento del original con correlaciones de Pearson superiores a 0,9998 en las pruebas de verificación publicadas.

El paquete completo ocupa 671,5 MB repartidos en siete grafos y ficheros de datos (flow LM, encoder y decoder mimi, enhancer, embeddings de Granite, presets y librería de voces descritas). La licencia de los pesos es CC-BY-4.0 y la del código de conversión y runtime es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Flow matching de un solo paso (drifting flow matching), 8 capas, anchura 512, dimensión latente 32; codec mimi a 24 kHz; enhancer LavaSR v2 con backbone ConvNeXt |
| Parametros totales | 18 millones (bundle small) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Capacidad KV de 512 frames latentes; decoder con caché de 2048 frames de encoder; chunks de 16 frames latentes |
| Tipos de cuantizacion | No disponible (los grafos se distribuyen en precisión original; no se documentan variantes cuantizadas) |
| Idiomas soportados | No disponible |
| Licencia | Pesos CC-BY-4.0; código de conversión y runtime Apache-2.0 |
| Formato de pesos | ONNX (opset 17 para flow, mimi y enhancer; opset 18 para el embedding de Granite), más ficheros NPZ, sentencepiece y JSON |

## Arquitectura y entrenamiento

El modelo base es un sistema TTS basado en flow matching de un solo paso ("one-step drifting flow matching") con 8 capas y anchura 512, que opera sobre un espacio latente de dimensión 32. La generación avanza un paso de flow por cada frame latente y utiliza una capacidad KV de 512 frames. El codec es mimi a 24 kHz con 12,5 frames latentes por segundo; el decodificador procesa chunks de 16 frames latentes con una caché de 2048 frames de encoder, y el encoder mimi convierte la forma de onda de 24 kHz en latentes de forma [frames, 32]. El enhancer opcional LavaSR v2 realiza extensión de ancho de banda de 24 kHz a 48 kHz mediante un backbone ConvNeXt con cabeza que devuelve señal, magnitud y fase.

La conversión a ONNX mantiene los grafos separados: flow_lm_step.onnx (80,6 MB), mimi_decoder.onnx (137,2 MB), mimi_encoder.onnx (39,1 MB), enhancer.onnx (56,5 MB) y granite_embedding.onnx (192,3 MB), además de presets.npz (102,3 MB) con los 27 estados de voz predefinidos y library.npz (56,7 MB) con 6063 vectores de voz descrita de 384 dimensiones y sus latentes mimi precalculados. El muestreo usa temperatura 0,3, umbral EOS de -1,0, un mínimo de 6 frames antes de EOS y semilla 101 en todas las ejecuciones de verificación. No se documentan en la información disponible los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO).

## Capacidades

- Síntesis de voz a partir de texto con salida mono float32 a 24 kHz (decodificador) o 48 kHz (con enhancer, activado por defecto en el runtime).
- 27 voces predefinidas incluidas como estados en presets.npz.
- Clonación de voz a partir de un WAV de referencia de cualquier frecuencia de muestreo mediante el encoder mimi.
- Generación de voz descrita en lenguaje natural: 6063 entradas de voz descrita con embeddings de Granite de 384 dimensiones.
- Extensión de ancho de banda de 24 kHz a 48 kHz mediante el enhancer LavaSR v2, opcional en tiempo de ejecución.
- Inferencia sin PyTorch sobre CPU con onnxruntime.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio de entrada más allá de la referencia de clonación.

## Casos de uso

- Dictado y lectura de texto en aplicaciones de accesibilidad: el modelo genera voz a partir de texto con 27 voces predefinidas y salida a 48 kHz, adecuado para lectores de pantalla y herramientas de dictado en CPU sin GPU.
- Clonación de voz para locuciones personalizadas: a partir de un WAV de referencia de cualquier frecuencia de muestreo, el encoder mimi extrae los latentes y el modelo sintetiza nuevas frases con esa voz, útil para audiolibros o contenido formativo.
- Generación de voz por descripción en pipelines de contenido: las 6063 entradas de la librería permiten seleccionar una voz a partir de una descripción textual ("voz femenina cálida y amigable") sin necesidad de muestras de audio.
- Despliegue en entornos sin PyTorch: el runtime torch-free con onnxruntime facilita integrar TTS en servicios ligeros, contenedores mínimos o dispositivos donde el stack de PyTorch no está disponible.
- Síntesis por lotes en CPU para preproducción de audio: el modelo de 18M parámetros y los grafos ONNX permiten generar locuciones en servidores sin GPU, con control de semilla para reproducibilidad.
- Prototipado de asistentes conversacionales: la API de generación (generate, clone, describe) permite iterar rápidamente sobre distintas voces y estilos antes de fijar una configuración de producción.
- Investigación en TTS y flow matching: la separación en grafos (flow, encoder, decoder, enhancer) y la verificación numérica publicada facilitan experimentos reproducibles sobre cada componente.

## Benchmarks y rendimiento

La model card no incluye benchmarks estándar (MMLU, HumanEval, GSM8K u otros), pero sí publica mediciones de verificación que comparan este runtime ONNX con el VelvetVoice original en PyTorch, sobre el mismo texto y semilla:

| Prueba | Pearson | Max abs |
|---|---:|---:|
| Voz predefinida anna, 48 kHz | 0,9999981 | 3,0e-3 |
| Voz clonada, 48 kHz | 0,9999980 | 2,1e-3 |
| Voz descrita, peor de 5, 48 kHz | 0,9998713 | 1,1e-2 |
| Párrafo de dos chunks, 48 kHz | 0,9999354 | 5,4e-2 |
| Enhancer solo, peor de 3 clips | 0,9999999999996 | 2,5e-6 |

Otras mediciones publicadas: paso de flow con max abs latente de 1,65e-5 en offsets KV 155, 156 y 160 con EOS exacto; decoder con max abs de audio de 7,87e-6 entre chunks y estado de caché con max abs de 1,67e-4; encoder con max abs latente de 1,43e-5 en tres longitudes y 0 frames desalineados; embedding de Granite con coseno 1,0 en diez descripciones y 1,0000002 en un texto de 106 tokens; factor de velocidad 1,5 con ratio de duración 0,666665 y un tono de 440 Hz dentro de un bin de frecuencia; WER de Bark 0,0 en la línea base predefinida y en las salidas de las cinco descripciones de prueba.

## Requisitos de hardware

- VRAM estimada: no aplica en el modo documentado, que es inferencia en CPU con onnxruntime (CPUExecutionProvider).
- El conjunto de ficheros del modelo suma 671,5 MB; el grafo mayor es granite_embedding.onnx con 192,3 MB y el decoder mimi con 137,2 MB.
- GPU recomendadas: no disponibles en la información proporcionada; la model card solo documenta ejecución en CPU.
- Cabe en cualquier equipo con CPU moderna y al menos ~1 GB de RAM libre para cargar los grafos; no requiere GPU de consumo.
- Opciones de despliegue: onnxruntime con Python 3.11 o superior, más numpy, sentencepiece, tokenizers y pedalboard. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; solo se publica el factor de velocidad 1,5 → ratio de duración 0,666665 como prueba de control de velocidad.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de parámetros, contexto ni rendimiento de modelos alternativos comparables (por ejemplo, otros TTS ONNX de tamaño similar), por lo que la comparativa cuantitativa no está disponible. Como referencia cualitativa, el propio modelo base YatharthS/VelvetVoice en PyTorch sería la alternativa directa, con la diferencia de requerir PyTorch frente al runtime torch-free de esta conversión.

| Modelo | Parámetros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| VelvetVoice Small ONNX (este) | 18M | 512 frames latentes KV | CC-BY-4.0 (pesos) | ONNX |
| YatharthS/VelvetVoice (base) | 18M | No disponible | CC-BY-4.0 (pesos) | PyTorch |
| Otros TTS comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo base; al ser un TTS entrenado con datos de voz, existe riesgo de reproducir sesgos de acento, género o prosodia presentes en los datos de entrenamiento.
- Riesgo de alucinación en el sentido de artefactos de audio o prosodia incorrecta en textos largos; la verificación publicada cubre párrafos de dos chunks, no textos arbitrariamente largos.
- La ventana efectiva está limitada por la capacidad KV de 512 frames latentes y por el procesado en chunks de 16 frames con caché de 2048 frames de encoder; textos muy largos requieren troceado.
- No se documentan los idiomas soportados; la información disponible no permite afirmar cobertura multilingüe.
- La licencia CC-BY-4.0 exige atribución a VelvetVoice y al proyecto original; el código de conversión y runtime es Apache-2.0. Es necesario conservar los ficheros de licencia incluidos.
- El enhancer está activado por defecto en el runtime; para obtener 24 kHz hay que desactivarlo explícitamente (enhance=False).
- La clonación de voz plantea riesgos de suplantación y uso indebido; conviene aplicar controles de consentimiento en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026; no hay evidencia de adopción comunitaria.
- No se documentan variantes cuantizadas ni soporte de GPU, por lo que el rendimiento en aceleradores no está garantizado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/stellars/velvet-voice-small-onnx
- Modelo base: https://huggingface.co/YatharthS/VelvetVoice
- Embedding de Granite: https://huggingface.co/ibm-granite/granite-embedding-small-english-r2
- Proyecto pocket-tts (Kyutai): no disponible en la información proporcionada
- LavaSR / Vocos: no disponible en la información proporcionada
- Paper o blog del modelo base: no disponible en la información proporcionada
