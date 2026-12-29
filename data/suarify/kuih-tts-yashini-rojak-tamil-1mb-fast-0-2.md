# Suarify/kuih-tts-yashini-rojak-tamil-1mb-fast-0.2

## Resumen

Kuih TTS Yashini Rojak Tamil 1 MB Fast 0.2 es un modelo de sintesis de voz (text-to-speech) publicado por Suarify, derivado de la voz Yashini 1 MB v0.2. Su particularidad principal es el rendimiento: emplea exactamente los mismos pesos que la version v0.2, pero realiza la parte acustica con menos aritmetica (una formula cerrada en lugar de 64 ondas senoidales y una transformada de Fourier en dos pasos), lo que lo hace aproximadamente el doble de rapido en un solo hilo de CPU, según el autor.

El modelo genera audio a 24 kHz mono con una voz femenina de registro "rojak" malasio, es decir, mezclando ingles local, malayo, mandarin y mezclas entre ellos, con tamil experimental. Toda la red se empaqueta en un unico fichero ONNX de 992 KB, con pesos cuantizados a 8 bits en la parte acustica y mayoritariamente a 4 bits en la parte de texto.

Es relevante para desarrollo embebido, sintesis de bajo coste y aplicaciones multilingue en el sudeste asiatico, ya que puede ejecutarse en CPU sin GPU a velocidad superior al tiempo real. El repo aparece sin descargas ni likes en el momento de la consulta, y la fecha de creacion es el 29 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo TTS con vocabulario Kokoro v1.1; dos submodulos: parte de texto de 0.52M pesos y parte acustica de 0.57M pesos) |
| Parametros totales | 1.09 millones (0.57M acustica + 0.52M texto) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (los `input_ids` de entrada son de longitud variable `T`; la longitud maxima no se especifica) |
| Tipos de cuantizacion | 8 bits en la parte acustica, mayoritariamente 4 bits en la parte de texto; los pesos se desempaquetan al cargar el fichero |
| Idiomas soportados | Ingles (ingles local malasio), malayo (`ms`), chino mandarin (`zh`), tamil (`ta`, experimental) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (un unico fichero de 992 KB) |

## Arquitectura y entrenamiento

El modelo se compone de dos submodulos: una parte de texto de 0.52M pesos y una parte acustica de 0.57M pesos. La parte acustica proviene sin cambios de la voz relacionada Yamini 1 MB v0.2 (`Suarify/kuih-tts-yamini-rojak-1mb-v0.2`); solo la parte de texto se entreno especificamente para Yashini, sobre 1.200 lineas que incluyen tamil, para reproducir la duracion, el tono y las caracteristicas de la voz Yashini de 9 MB.

Los pesos se almacenan cuantizados (8 bits en la acustica, mayoritariamente 4 bits en el texto) y se desempaquetan una sola vez al cargar el fichero. La variante "Fast" no implica reentrenamiento: aplica exactamente los mismos pesos y realiza el mismo calculo acustico con menos operaciones, sustituyendo las 64 ondas senoidales por una formula cerrada y usando una transformada de Fourier en dos pasos. El frontend usa el vocabulario de Kokoro v1.1 y las dependencias indicadas en la model card son `onnxruntime`, `soundfile`, `numpy`, `misaki==0.9.4`, `jieba` y `pypinyin`.

## Capacidades

- Sintesis de voz a 24 kHz mono con una voz femenina y control de velocidad (`speed`), tono (`pitch`, en semitonos) e intension de la entonacion (`range`).
- Generacion de voz en ingles local malasio, malayo, mandarin y mezclas "rojak" entre estos idiomas.
- Soporte experimental de tamil: el script tamil se romaniza y se pronuncia con sonidos al estilo malayo.
- Entrada de texto variable (`input_ids` int64 de forma `[1, T]`) generados con el vocabulario Kokoro v1.1 del frontend.
- Ejecucion en CPU en un solo hilo, sin GPU, dentro de un unico fichero ONNX.
- No incluye capacidades de razonamiento, codigo, vision ni tool calling, al no ser un modelo de lenguaje generativo.

## Casos de uso

- Avisos y locuciones en tiendas o servicios publicos de Malasia: sintetizar frases mixtas en malayo e ingles local con velocidad configurable mediante el parametro `speed`, ejecutandose en CPU a 50x tiempo real segun el autor.
- Sistemas de megafonia o atencion por voz sin GPU en dispositivos de bajo coste: un unico fichero ONNX de 992 KB cabe en memoria de microcontroladores con ONNX Runtime o entornos embebidos con suficiente RAM.
- Sintesis de voz en aplicaciones moviles multilingue para usuarios que alternan malayo, ingles y mandarin en una misma frase.
- Generacion de audio para pruebas o prototipos de asistentes con mezcla de idiomas localizada para el mercado malasio.
- Prototipado de voces tamil para verificar manualmente con un hablante nativo, dado el caracter experimental de esta lengua.
- Generacion de narraciones o avisos en un backend de CPU con hilos limitados, aprovechando su velocidad de 50x tiempo real y el control de tono para variar registros.
- Control de la prosodia para avisos de alerta o mensajes amables ajustando `pitch` y `range` sin reentrenar el modelo.

## Benchmarks y rendimiento

La model card publica una tabla propia con 36 lineas no usadas en entrenamiento (10 de ingles local, 3 de malayo, 7 de mandarin, 6 mixtas, 10 de tamil o mezclas). Las cifras comparan versiones de la misma familia:

| Metrica | 1 MB Fast 0.2 | 1 MB v0.2 | 9 MB v0.1 | 1 MB v0.1 |
|---|---|---|---|---|
| UTMOS22 (naturalidad, 1-5) | 3.09 | 3.10 | 2.96 | 2.07 |
| UTMOS22, 10 lineas tamil | 2.85 | 2.83 | 2.81 | 1.89 |
| Error de caracter en reconocimiento, sin tamil (media) | 15.2% | 18.7% | 17.5% | 20.4% |
| Error de caracter en reconocimiento, lineas tamil (media) | 63% | 61% | 52% | 59% |
| Tamano de fichero | 992 KB | 985 KB | 9.3 MB | 986 KB |
| Velocidad, 1 hilo de CPU (Ryzen 7 7730U) | 50x tiempo real | 24x | 17x | 26x |

El propio autor advierte de que la muestra es pequena, que el reconocedor no es fiable en tamil y que las puntuaciones UTMOS miden calidad del sonido, no acento ni claridad. No se han publicado resultados de benchmarks externos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica para ejecucion en CPU; en GPU, el modelo (992 KB de pesos) ocupa una fraccion minima de VRAM, pero no se especifica consumo.
- GPU recomendadas: ninguna; el autor recomienda CPU (Ryzen 7 7730U como referencia) en un solo hilo.
- Cabe en GPU de consumo: si, en cualquier GPU consumer por el tamano del fichero, aunque no es el objetivo declarado.
- Opciones de despliegue: ONNX Runtime con un script de sintesis (`synth.py` incluido en el repo del autor), dependencias `onnxruntime`, `soundfile`, `numpy`, `misaki==0.9.4`, `jieba` y `pypinyin`.
- Latencia y throughput estimados: 50x tiempo real en un hilo de CPU (Ryzen 7 7730U con otros programas en ejecucion, segun el autor); la velocidad en navegador no esta medida.

## Comparativa con modelos similares

| Modelo | Tamano | Idiomas | Calidad reportada | Licencia |
|---|---|---|---|---|
| Kuih TTS Yashini 1 MB Fast 0.2 (este modelo) | 992 KB, 1.09M pesos | en, ms, zh, ta (experimental) | UTMOS22 3.09; error sin tamil 15.2%; 50x tiempo real | Apache-2.0 |
| Kuih TTS Yashini 1 MB v0.2 | 985 KB | en, ms, zh, ta | UTMOS22 3.10; error sin tamil 18.7%; 24x tiempo real | Apache-2.0 |
| Kuih TTS Yashini 9 MB v0.1 | 9.3 MB | en, ms, zh, ta | UTMOS22 2.96; error sin tamil 17.5%; 17x tiempo real | Apache-2.0 (segun el autor) |
| Kuih TTS Yamini 1 MB v0.2 | no disponible en esta ficha | en, ms, zh (rojak) | no disponible | Apache-2.0 (segun el autor) |

## Limitaciones y advertencias

- El tamil es experimental: el script se romaniza y se lee con sonidos al estilo malayo; el autor recomienda verificacion manual por un hablante nativo o usar la version de 9 MB.
- La parte acustica es compartida con Yamini, por lo que ambas voces pueden sonar parecidas.
- Las frases en mandarin y las mezclas pueden presentar palabras poco claras.
- Algunas expresiones coloquiales ("slang") pueden pronunciarse correctamente de forma irregular.
- La evaluacion publicada se apoya en 36 lineas, una muestra pequena, y en un reconocedor poco fiable para tamil; el autor pide interpretar las diferencias pequenas como ruido.
- No se han medido la velocidad ni otros indicadores en navegador.
- Licencia Apache-2.0 permite uso comercial y no comercial, salvo que exista una licencia de origen declarada en la model card; los terminos completos estan en `LICENSE` y `NOTICE` del repositorio GitHub del autor.
- Al tratarse de un modelo TTS, puede presentar sesgos de pronunciacion propios de la voz y los datos usados, no evaluados en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suarify/kuih-tts-yashini-rojak-tamil-1mb-fast-0.2
- Version base Yashini 1 MB v0.2: https://huggingface.co/Suarify/kuih-tts-yashini-rojak-tamil-1mb-v0.2
- Version 9 MB Yashini: https://huggingface.co/Suarify/kuih-tts-yashini-rojak-tamil-9mb-v0.1
- Voz relacionada Yamini 1 MB v0.2: https://huggingface.co/Suarify/kuih-tts-yamini-rojak-1mb-v0.2
- Repositorio GitHub del proyecto: https://github.com/suarify/kuih-tts
- Muestras de audio: https://huggingface.co/Suarify/kuih-tts-yashini-rojak-tamil-1mb-fast-0.2/resolve/main/samples/01.wav hasta `samples/10.wav`
