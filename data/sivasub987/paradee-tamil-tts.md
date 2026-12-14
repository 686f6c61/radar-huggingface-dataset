# sivasub987/paradee-tamil-tts

## Resumen

Paradee Tamil TTS es un modelo de sintesis de voz (text-to-speech) para tamil, destilado del modelo Kokoro-82M-Tamil de ragunath-ravi mediante la receta de destilacion half-wise Paradee. El resultado es un estudiante de solo 7,88 millones de parametros que conserva la arquitectura de dos etapas de Kokoro (lado de texto y decodificador) pero con anchos reducidos, lo que permite inferencia en CPU sin PyTorch ni GPU. Lo desarrolla el usuario sivasub987 y se publica bajo licencia Apache 2.0.

El modelo resuelve el problema de desplegar TTS de calidad en tamil en entornos con recursos muy limitados: el artefacto int8 ONNX ocupa 8,49 MB y alcanza entre 28 y 32 veces tiempo real en un solo hilo de CPU. La salida es mono a 24 kHz y la entrada es texto en escritura tamil que se convierte a fonemas IPA mediante espeak-ng antes de la inferencia.

Es relevante ahora porque demuestra que la destilacion agresiva de un TTS neuronal puede producir artefactos por debajo de los 10 MB aptos para dispositivos moviles, navegadores o sistemas embebidos, manteniendo cuatro voces en la version multivotante actual (mv4). La version single-voice y la mv4 comparten grafo, con diferencias en el numero de estilos y en el checkpoint de pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Kokoro/Paradee 1.1: TextStudent (CustomAlbert + ProsodyPredictor + TextEncoder a anchos reducidos) + Decoder A + VDecoder con cabeza armonica v1.1 |
| Parametros totales | 7,88 M (text side 4.231.924 + decodificador y cabeza) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible; se recomienda mantener los fonemas por debajo de ~400 por llamada |
| Tipos de cuantizacion | int8 (pesos) + fp16 (vectores), fp32 |
| Idiomas soportados | tamil (ta) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (int8 y fp32), PyTorch `.pt` (checkpoints limpios y completos con estado de optimizador) |

## Arquitectura y entrenamiento

El modelo sigue la forma Paradee 1.1 aplicada a pesos tamil. El lado de texto agrupa las componentes CustomAlbert, ProsodyPredictor y TextEncoder de Kokoro con anchos reducidos (variante `s+mlp`, hidden 256), sumando 4.231.924 parametros. El decodificador se divide en Decoder A (3,85 M tras las etapas GAN) y un VDecoder con cabeza armonica v1.1 (3,65 M), que inicializa su tronco desde el checkpoint de Decoder A. La salida es waveform mono a 24 kHz.

El entrenamiento parte del profesor ragunath-ravi/Kokoro-82M-Tamil y aplica la receta de destilacion half-wise de Paradee: primero se entrena el lado de texto (8.000 pasos), despues Decoder A (50.000 pasos) y sus etapas GAN (5.000 pasos con discriminador), y finalmente la cabeza v1.1 (40.000 pasos) con su fase GAN (15.000 pasos). Los datasets citados son ai4bharat/Rasa y wickkiey/tamil-wikipedia-chunked. El G2P se realiza con espeak-ng en tamil, con convenciones de normalizacion del profesor (por ejemplo ɭ→l y ʉ→u). La version multivotante mv4 reentrena lado de texto y cabeza con estilos de forma (4,32) y (4,16) para cuatro voces.

Una innovacion practica destacable es la exportacion a ONNX Runtime puro: no requiere PyTorch en inferencia y el grafo int8 con vectores fp16 pesa 8,49 MB. El autor advierte que cargar el checkpoint del profesor con `pip install kokoro` produce ruido estatico por el cambio de API de parametrizacion (`original0/1` frente a `weight_g/weight_v`); el ONNX exportado no se ve afectado.

## Capacidades

- Sintesis de voz en tamil a partir de texto en escritura tamil, con conversion a fonemas IPA mediante espeak-ng.
- Salida de audio mono a 24 kHz.
- Cuatro voces seleccionables (indice `voice` de 0 a 3) en la version mv4; la version single-voice usa un unico estilo.
- Control de velocidad mediante el parametro `speed` de la entrada ONNX.
- Inferencia en CPU sin GPU y sin PyTorch, con ONNX Runtime.
- Rendimiento de aproximadamente 28 a 32 veces tiempo real en un solo hilo de CPU.
- Procesamiento por trozos: el texto largo debe dividirse para mantener los fonemas por debajo de ~400 por llamada.
- No soporta tool calling, agentes, vision, audio de entrada ni modo de razonamiento; es exclusivamente TTS.

## Casos de uso

- Lectura de articulos de Wikipedia en tamil: el modelo convierte texto de la enciclopedia en audio para aplicaciones de accesibilidad, troceando parrafos para respetar el limite de ~400 fonemas por llamada.
- Asistentes de voz en dispositivos moviles: con 8,49 MB int8 y sin dependencia de GPU, puede integrarse en apps Android o iOS para respuestas habladas en tamil con latencia baja.
- Sistemas de navegacion y avisos por voz en vehiculo: la inferencia en un solo hilo de CPU y el rendimiento de 28-32x tiempo real permiten generar avisos cortos en tiempo real sin consumir la GPU del sistema.
- Audiolibros y contenido educativo: la seleccion entre cuatro voces en mv4 permite alternar narradores en materiales docentes o cuentos, generando ficheros WAV a 24 kHz por lotes.
- Atencion al cliente automatizada en tamil: integrado en un pipeline de IVR o chatbot, el TTS sintetiza respuestas dinamicas en CPU junto al motor de dialogo, reduciendo coste de infraestructura frente a servicios en la nube.
- Sistemas embebidos y IoT con anuncios hablados: en dispositivos con CPU ARM y memoria limitada, el artefacto int8 de 8,49 MB cabe en almacenamiento flash y se ejecuta con ONNX Runtime.
- Pruebas de accesibilidad y prototipado: investigadores pueden generar muestras de voz tamil rapidamente en un portatil sin GPU para evaluar interfaces o datasets.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica de rendimiento proporcionada es la velocidad de inferencia: aproximadamente 28-32 veces tiempo real en un solo hilo de CPU con el modelo int8.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo corre en CPU. El artefacto int8 ocupa 8,49 MB en disco y el fp32 34,8 MB.
- GPU recomendadas: no aplica; el autor indica explicitamente inferencia sin GPU. Cualquier GPU compatible con ONNX Runtime podria usarse, pero no es el escenario previsto.
- CPU: cualquier CPU moderna de un solo hilo es suficiente; el rendimiento declarado es de 28-32x tiempo real en un hilo.
- Cabe en GPU consumer: si, aunque no es necesario; el modelo es tan pequeno que no aprovecha aceleracion por hardware.
- Opciones de despliegue: ONNX Runtime (`CPUExecutionProvider`), con dependencias `onnxruntime`, `numpy`, `soundfile` y `phonemizer`/espeak-ng para el G2P. No requiere vLLM, llama.cpp ni TGI, que no aplican a TTS.
- Latencia y throughput: aproximadamente 28-32 veces tiempo real en un hilo de CPU con int8; el throughput escala con el numero de hilos o procesos, aunque no se publican cifras de concurrencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Paradee Tamil TTS (este) | 7,88 M | fonemas por llamada < ~400 | tamil | Apache 2.0 | ONNX int8/fp32, PyTorch |
| ragunath-ravi/Kokoro-82M-Tamil (profesor) | 82 M | no disponible | tamil | no disponible en la informacion | PyTorch (Kokoro) |
| hexgrad/Kokoro-82M (base) | 82 M | no disponible | multilingue (segun version) | Apache 2.0 (segun model card base) | PyTorch, ONNX en variantes |

El modelo destilado reduce el tamano en mas de diez veces respecto al profesor (7,88 M frente a 82 M) y elimina la dependencia de PyTorch en inferencia, a costa de una calidad que el autor no cuantifica con benchmarks. No se dispone de datos de otros TTS tamil comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta tamil; no hay capacidades multilingues ni cambio de idioma dentro de una misma sintesis.
- El texto debe trocearse para mantener los fonemas por debajo de ~400 por llamada; textos largos requieren segmentacion manual y concatenacion de audio.
- El G2P depende de espeak-ng con convenciones especificas de normalizacion (ɭ→l, ʉ→u); un G2P distinto puede degradar la calidad.
- Riesgo de artefactos y prosodia imperfecta inherente a la destilacion agresiva; el autor no publica evaluaciones MOS ni comparativas objetivas con el profesor.
- Cargar el checkpoint del profesor con `pip install kokoro` produce ruido estatico por incompatibilidad de la API de parametrizacion; hay que remapear `original0→weight_g` y `original1→weight_v`.
- La licencia Apache 2.0 permite uso comercial, pero los datasets de entrenamiento (ai4bharat/Rasa, wickkiey/tamil-wikipedia-chunked) pueden tener sus propias condiciones que conviene revisar.
- El modelo tiene 0 likes y 288 descargas en el momento de la ficha; es un artefacto reciente con validacion comunitaria limitada.
- No hay garantias de calidad en dominios especializados (terminos tecnicos, nombres propios, numeros) sin pruebas propias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sivasub987/paradee-tamil-tts
- Modelo profesor: https://huggingface.co/ragunath-ravi/Kokoro-82M-Tamil
- Modelo base Kokoro: https://huggingface.co/hexgrad/Kokoro-82M
- Repositorio Paradee: https://github.com/sahilmahendrakar/paradee
- Dataset ai4bharat/Rasa: https://huggingface.co/datasets/ai4bharat/Rasa
- Dataset wickkiey/tamil-wikipedia-chunked: https://huggingface.co/datasets/wickkiey/tamil-wikipedia-chunked
- Paper de referencia (arxiv:2306.07691): https://arxiv.org/abs/2306.07691
