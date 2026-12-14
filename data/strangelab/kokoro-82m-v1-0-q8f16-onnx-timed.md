# strangelab/kokoro-82m-v1.0-q8f16-onnx-timed

## Resumen

Kokoro-82M v1.0 Q8F16 con marcas de tiempo de fonemas es una variante cuantizada del modelo de síntesis de voz Kokoro-82M, publicada por el usuario strangelab sobre el grafo ONNX original de onnx-community. El modelo base, Kokoro-82M, es un TTS ligero de 82 millones de parámetros conocido por su calidad de voz natural con un coste computacional muy bajo. Esta variante concreta añade una capacidad que el grafo original no expone de forma directa: marcas de tiempo ordenadas de inicio y fin para cada fonema generado, lo que permite sincronizar audio con texto a nivel de fonema.

El problema que resuelve es doble. Por un lado, reduce el tamano del grafo respecto al INT8 oficial con timestamps (86,03 MB frente a 114,12 MB, un 24,6% menos). Por otro, expone los recuentos enteros de tramas que Kokoro usa para generar la onda, de modo que el lector Python `kokoro-onnx` 0.6.1 puede unir ventanas de un pasaje largo en modo continuo sin cortes y devolver las marcas temporales correspondientes. Es relevante para quienes despliegan TTS offline en dispositivos con almacenamiento limitado y necesitan alineación temporal del audio.

La licencia es Apache 2.0 y el modelo solo soporta inglés. El repo ocupa 0,1 GB y el pipeline declarado es text-to-speech. La variante está pensada para usarse con el banco de voces estándar de Kokoro v1.0, que se mantiene sin cambios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Kokoro (TTS neuronal, grafo ONNX exportado) |
| Parametros totales | 82 M (modelo base Kokoro-82M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (TTS por pasaje; el lector continuo trocea en ventanas) |
| Tipos de cuantizacion | Q8F16 (cuantizacion mixta int8/float16) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (grafo `kokoro-v1.0-q8f16-timed.onnx`) + banco de voces `voices-v1.0.bin` |
| Tamano del grafo | 86,03 MB (frente a 114,12 MB del INT8 oficial con timestamps) |
| Tamano con banco de voces estandar | 114,25 MB (frente a 142,33 MB del oficial) |
| Frecuencia de muestreo de salida | 24 kHz |
| Runtime | onnxruntime 1.32.0, libreria `kokoro-onnx` 0.6.1 |

## Arquitectura y entrenamiento

El modelo base Kokoro-82M es un sistema de sintesis de voz neuronal de 82 millones de parametros. Esta variante no reentrena el modelo: es una cuantizacion Q8F16 del grafo ONNX oficial de onnx-community, modificada para exponer los recuentos enteros de tramas que el modelo usa internamente al generar la forma de onda. Esos recuentos permiten al lector Python calcular marcas de tiempo de fonemas ordenadas y unir ventanas de un pasaje largo en modo continuo.

La model card indica que, sobre 19 ventanas, el nuevo grafo reprodujo todas las muestras de su fuente q8f16 con entradas identicas, lo que confirma que la cuantizacion no altera la salida de audio respecto al grafo de origen. No se documentan en la informacion disponible los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF/DPO), por lo que esos datos deben consultarse en la model card de Kokoro-82M original.

## Capacidades

- Sintesis de voz en ingles a 24 kHz a partir de texto.
- Generacion de marcas de tiempo ordenadas de inicio y fin por fonema (5.084 tramos sobre ocho lecturas en las pruebas del autor).
- Modo de lectura continua de pasajes largos mediante union de ventanas en `kokoro-onnx` 0.6.1.
- Compatibilidad con el banco de voces estandar de Kokoro v1.0 (28,21 MB) y con un banco compacto de 54 voces publicado por el mismo autor.
- Ejecucion completamente offline sobre CPU (probado con el execution provider de CPU en Apple M4).
- Integracion con el servicio HTTP Elvenspeak sin modificar, configurando `KOKORO_MODELS_DIR`.
- No soporta tool calling, agentes ni razonamiento multi-paso: es exclusivamente un modelo TTS.

## Casos de uso

- Lectura de articulos o libros en voz alta con resaltado sincronizado: las marcas de tiempo por fonema permiten iluminar el texto a medida que se reproduce el audio, util en lectores y aplicaciones de accesibilidad.
- Subtitulado y alineacion forzada: los tramos de fonemas ordenados sirven para generar subtitulos a nivel de palabra o fonema en pipelines de video sin depender de un alineador externo.
- Asistentes de voz offline en dispositivos embebidos: el grafo de 86 MB mas el banco de voces cabe en almacenamiento muy limitado y se ejecuta en CPU, sin GPU ni conexion a red.
- Generacion de audiolibros por lotes: el modo continuo del lector Python une ventanas de pasajes largos sin cortes audibles, adecuado para procesar capitulos completos.
- Sistemas de navegacion por voz o anuncios dinamicos: la latencia medida (0,181 s de computo por segundo de audio en el peor caso sobre M4) permite generar frases cortas en tiempo casi real en CPU.
- Pruebas de accesibilidad y prototipado de interfaces habladas: al ser Apache 2.0 y offline, se puede integrar en entornos de desarrollo y CI sin coste de API ni dependencia de servicios externos.
- Servicios HTTP de TTS autoalojados: se integra en Elvenspeak cambiando solo el directorio de modelos, lo que facilita desplegar un endpoint de sintesis con marcas temporales.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (no verificados de forma independiente). Medidos en CPU Apple M4, cuatro pasajes y dos voces, con lectura de vuelta mediante Whisper para contar errores de transcripcion.

| Metrica | INT8 oficial con timestamps | Este grafo |
|---|---:|---:|
| Tamano del grafo (MB) | 114,12 | 86,03 |
| Grafo + banco de voces estandar (MB) | 142,33 | 114,25 |
| Errores de palabra en lectura de vuelta sobre 880 palabras de referencia | 52 | 54 |
| Tramos de fonema ordenados (ocho lecturas) | no disponible | 5.084 |
| Tiempo mediano de sintesis por segundo de audio | referencia | +5,1% |

El peor caso de sintesis registrado fue de 0,181 s de computo por segundo de audio. El autor senala que la exactitud de las marcas temporales frente a anotaciones humanas no se ha medido.

## Requisitos de hardware

- Inferencia en CPU: probado con onnxruntime 1.32.0 y execution provider de CPU en Apple M4; no requiere GPU.
- VRAM: no aplica en el modo probado; en GPU el grafo de 86 MB ocupa una fraccion minima de memoria, pero no se documentan requisitos de VRAM en la informacion disponible.
- GPU recomendadas: no disponible; el autor solo valida CPU.
- Cabe en cualquier equipo consumer: el paquete completo (grafo + banco de voces) son 114,25 MB, o 103,72 MB con el banco compacto de 54 voces.
- Despliegue: `kokoro-onnx` 0.6.1 con onnxruntime, o el servicio HTTP Elvenspeak configurando `KOKORO_MODELS_DIR`. No se mencionan vLLM, llama.cpp ni Ollama, que no aplican a este tipo de modelo.
- Latencia: mediana de sintesis por segundo de audio un 5,1% superior al INT8 oficial; peor caso de 0,181 s por segundo de audio. Depende del host y del runtime.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Este modelo (Kokoro-82M Q8F16 timed) | 82 M | no disponible | en | Apache 2.0 | ONNX | Grafo de 86 MB con marcas de fonema |
| Kokoro-82M v1.0 ONNX oficial (INT8 con timestamps) | 82 M | no disponible | en | Apache 2.0 | ONNX | Grafo de 114,12 MB; referencia de comparacion del autor |
| Kokoro-82M q8f16 publico (sin timestamps) | 82 M | no disponible | en | Apache 2.0 | ONNX | Mismo tamano que este grafo, sin marcas temporales |
| Modelos TTS comerciales via API (p. ej. DeepL Voice) | no disponible | no disponible | multiidioma | propietaria | API | Requiere conexion; no offline |

La comparacion directa solo es posible con las variantes de Kokoro, ya que no se han publicado en la informacion disponible resultados frente a otros modelos TTS de la misma categoria.

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues documentadas.
- La exactitud de las marcas temporales frente a anotaciones humanas y las preferencias de oyentes no se han medido.
- Los errores de lectura de vuelta (54 frente a 52 del oficial sobre 880 palabras) indican una calidad de audio practicamente identica, pero ligeramente inferior en la metrica del autor.
- El tiempo de sintesis mediano aumenta un 5,1% respecto al INT8 oficial con timestamps.
- Los benchmarks son mediciones del autor, no verificadas de forma independiente, y dependen del host y del runtime.
- Riesgo de alucinacion acustica o pronunciacion incorrecta en palabras poco frecuentes, nombres propios o terminos tecnicos, comun en modelos TTS.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Kokoro-82M y del banco de voces utilizado.
- El modo continuo depende de `kokoro-onnx` 0.6.1 y de onnxruntime 1.32.0; versiones distintas pueden no exponer las mismas marcas.
- No es un modelo de lenguaje: no soporta instrucciones complejas, tool calling ni razonamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/strangelab/kokoro-82m-v1.0-q8f16-onnx-timed
- Model card y mediciones: https://huggingface.co/strangelab/kokoro-82m-v1.0-q8f16-onnx-timed/blob/8f57e0c59bc002acb15c89783aef34497811b300/README.md
- Modelo base: https://huggingface.co/onnx-community/Kokoro-82M-v1.0-ONNX
- Grafo fuente (revision): https://huggingface.co/onnx-community/Kokoro-82M-v1.0-ONNX/tree/1939ad2a8e416c0acfeecc08a694d14ef25f2231/onnx
- Banco de voces compacto: https://huggingface.co/strangelab/kokoro-82m-voices-v1.0-lossless
- Modelos oficiales Python de kokoro-onnx: https://github.com/thewh1teagle/kokoro-onnx/releases/tag/model-files-v1.1
- Fuente de Elvenspeak probada: https://github.com/promptctl/elvenspeak/tree/6925a7809413f5000ec470a600de64016be97ec5
