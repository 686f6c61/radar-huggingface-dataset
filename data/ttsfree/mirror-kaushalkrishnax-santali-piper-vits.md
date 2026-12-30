# ttsfree/mirror-kaushalkrishnax-santali-piper-vits

## Resumen

Mirror no modificado del repositorio `kaushalkrishnax/santali-piper-vits`, un modelo de texto a voz (TTS) de un solo hablante para el idioma santali (`sat`) escrito en el alfabeto ol chiki. Lo mantiene la organizacion `ttsfree` para que las voces que consume la aplicacion TTSFree4U sigan funcionando si el repositorio de origen se mueve o desaparece. El modelo original fue entrenado por Krishna Kaushal con el pipeline Piper VITS sobre el corpus femenino de santali de AI4Bharat Rasa.

Se trata de un modelo pequeno (el fichero ONNX ocupa 63 502 227 bytes, unos 60,6 MiB; el repositorio completo, 0,1 GB), pensado para inferencia offline en dispositivo, incluido Android mediante ONNX Runtime. La salida es audio a 22050 Hz generado a partir de tokens foneticos IPA que produce un fonemizador deterministico de santali, ya que el modelo no incluye logica de conversion texto-fonema.

Su relevancia es limitada pero concreta: cubre una lengua de bajos recursos (santali, hablada por unos 7 millones de personas segun datos externos al repositorio, no disponibles aqui) y ofrece un artefacto ligero, reproducible y verificable por SHA-256 para integrar sintesis de voz en aplicaciones sin conexion. El mirror no aporta licencia nueva y advierte de que el uso comercial esta restringido por la cadena de procedencia de los datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Piper VITS (texto a voz de extremo a extremo, VITS sobre pipeline piper1-gpl) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el modelo consume secuencias de tokens foneticos, no texto) |
| Tipos de cuantizacion | no disponible; se distribuye un unico export ONNX de precision no documentada en la informacion proporcionada |
| Idiomas soportados | santali (`sat`), escritura ol chiki |
| Licencia | apache-2.0 en la model card; el mirror advierte de que el uso real es no comercial por la procedencia del checkpoint base y del corpus |
| Formato de pesos | ONNX (`model/santali_piper_vits.onnx`), con configuracion JSON asociada (`model/santali_piper_vits.onnx.json`) |

Datos adicionales de la model card del origen: hablante unico (`sid = 0`, Rasa Santali Female), tasa de muestreo de 22050 Hz, vocabulario fonetico de 238 simbolos (inventario propio de santali), checkpoint de publicacion `training/best_mos.ckpt` (epoca 171) y tamaña de la ventana de entrada no documentada.

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Piper VITS: un generador adversario VITS de extremo a extremo que convierte una secuencia de tokens foneticos (IPA) en una onda de audio a 22050 Hz. La inferencia recibe cuatro entradas: `input` (identificadores de fonema), `input_lengths`, `scales` (tripleta `[noise_scale, length_scale, noise_w]`) y `sid` (identificador de hablante, 0 en este modelo de hablante unico). Los valores por defecto de los parametros de inferencia son `noise_scale = 0.0`, `length_scale = 1.0` y `noise_w = 0.0`, almacenados en `model/santali_piper_vits.onnx.json` para que la aplicacion los lea directamente.

El entrenamiento se realizo con 11 767 enunciados, aproximadamente 20,16 horas de audio, durante 175 epocas con tamano de lote 16 por GPU, en 2 x NVIDIA Tesla T4 con precision mixta FP16. La version publicada corresponde al mejor checkpoint por MOS (epoca 171), exportado a ONNX. El modelo se fine-tuno desde el checkpoint en ingles `en_US-lessac-medium` de Piper, cuyo origen es Lessac Blizzard 2013 con terminos de investigacion y no comercial.

La pieza critica del pipeline es el fonemizador: un modulo deterministico en Python (`santali_phonemizer.py`) y su port en Kotlin (`SantaliPhonemizer.kt`), que realizan normalizacion de ol chiki, conversion a IPA, gestion de codas y comportamiento de phaarkaa. No se usa eSpeak. El autor advierte de que fonemizador, tokenizacion y mapa de identificadores de fonema deben coincidir exactamente con los empleados en entrenamiento; alterar cualquiera de ellos produce entradas fuera de distribucion. No se documenta el uso de RLHF, DPO ni otras tecnicas de alineacion.

## Capacidades

- Sintesis de voz de hablante unico (voz femenina de santali, `sid = 0`) en un solo paso, convertida desde tokens IPA a audio a 22050 Hz.
- Conversion de texto en ol chiki a audio, condicionada a un fonemizador deterministico incluido en el repositorio.
- Control de velocidad del habla mediante `length_scale` (valores mayores ralentizan la locucion).
- Variacion de voz y de duracion mediante `noise_scale` y `noise_w`, con valores por defecto de 0.0 fijados en la configuracion.
- Inferencia offline en dispositivo con ONNX Runtime, incluido Android mediante el port Kotlin del fonemizador.
- Capacidades multilingues: solo santali (`sat`); el modelos base se entreno en ingles, pero la model card del origen declara unicamente santali.
- No dispone de tool calling, function calling, razonamiento multietapa ni generacion de texto: es un modelo puramente de TTS.

## Casos de uso

- Sintesis de voz para aplicaciones Android sin conexion: el paquete `santali_piper_vits_onnx_android.tar.gz` incluye el modelo ONNX, la configuracion, `SantaliPhonemizer.kt`, `phoneme_id_map.json` y `config.json`, de modo que una app puede generar audio a partir de texto en ol chiki sin depender de Python ni de red.
- Accesibilidad y lectura de contenidos: convertir articulos, mensajes o notificaciones escritas en ol chiki a audio para usuarios con discapacidad visual o dificultades de lectura.
- Aplicaciones educativas de lengua santali: lectura de materiales escolares o ejercicios, aprovechando que el fonemizador de referencia reproduce las reglas de normalizacion y codas del autor.
- Investigacion en lenguas de bajos recursos: servir como linea base reproducible (SHA-256 de ambos ficheros verificados frente al origen, checkpoint de epoca fija) para experimentos de comparacion en TTS de santali.
- Sistemas de locucion para servicios publicos o institucionales con terminos no comerciales: avisos, tutoriales y mensajes breves en santali generados offline en kioscos o dispositivos sin conectividad.
- Uso como voz de respaldo en una infraestructura TTS: el mirror existe precisamente para sostener la voz de santali en TTSFree4U si el repositorio de origen se mueve; puede replicarse con la misma funcion en cualquier otro backend de TTS.
- Pruebas de integracion en CI sobre inferencia ONNX: el repositorio permite validar que la carga del modelo, la mapa de fonemas y la generacion de audio funcionan con `onnxruntime` y `soundfile` en entornos sin GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del origen solo indica que el checkpoint publicado es el mejor por MOS (`best_mos.ckpt`, epoca 171), sin facilitar la puntuacion obtenida ni comparaciones con otros sistemas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Por el tamano del fichero ONNX (60,6 MiB) y la arquitectura VITS, la inferencia es viable en CPU; en GPU el consumo de memoria seria de decenas de megabytes, aunque no hay mediciones documentadas.
- GPU recomendadas: no hay recomendacion explicita. El entrenamiento se realizo en 2 x NVIDIA Tesla T4 con FP16; para inferencia no es necesaria GPU.
- GPU de consumo: compatible con cualquier GPU de consumo moderna via ONNX Runtime, y tambien con CPU; no se documentan cifras de latencia.
- Opciones de despliegue: ONNX Runtime (`CPUExecutionProvider` en el ejemplo de la model card), integracion directa en Android con el port Kotlin del fonemizador. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo TTS VITS).
- Latencia y throughput: no disponibles. El ajuste de `length_scale` modifica la duracion del audio generado, no la velocidad de computo.

## Comparativa con modelos similares

| Modelo | Idioma | Arquitectura | Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mirror de `kaushalkrishnax/santali-piper-vits` (este) | Santali (ol chiki) | Piper VITS, ONNX, hablante unico | 60,6 MiB (ONNX) | apache-2.0 en card / uso no comercial segun el mirror | Hugging Face |
| `en_US-lessac-medium` (Piper) | Ingles | Piper VITS | no disponible en la informacion | Terminos de investigacion / no comercial (Lessac Blizzard 2013) | Checkpoint base del que se hizo el fine-tuning |
| Otros modelos Piper VITS en ONNX | No disponible | Piper VITS | No disponible | Variable segun repositorio | No disponible |

No se dispone de datos comparativos de rendimiento (MOS, latencia) entre este modelo y alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia en conflicto: la model card declara apache-2.0, pero el mirror advierte de que el modelo es no comercial por la combinacion del corpus AI4Bharat Rasa (CC BY 4.0, que exige atribucion) y el fine-tuning desde `en_US-lessac-medium` (terminos de investigacion y no comercial). Debe aclararse la situacion antes de anuncios, planes de pago o donaciones.
- Eleccion de fonemizador obligatoria: el modelo no contiene logica texto-fonema; si el fonemizador, la tokenizacion o el mapa de identificadores no coinciden con los de entrenamiento, la calidad del audio se degrada de forma impredecible.
- Cobertura linguistica estricta: solo santali en ol chiki, con un unico hablante; no soporta otros idiomas, otros hablantes ni variacion dialectal documentada.
- Pocos datos de entrenamiento: 20,16 horas y 11 767 enunciados pueden producir problemas en nombres propios, prestamos, numeros o dominios fuera de la distribucion del corpus.
- Sin cuantizaciones documentadas ni benchmarks: no hay mediciones publicas de MOS, latencia ni comparaciones, por lo que cualquier evaluacion en produccion debe hacerse por cuenta del usuario.
- Repositorio con 0 descargas y 0 likes y actualizado en la misma fecha de creacion: senal de un mirror reciente con poca validacion comunitaria.
- El nombre visible de la voz lo asigna el proyecto TTSFree4U, no el autor original; no debe interpretarse como identidad del hablante.

## Enlaces

- Modelo en Hugging Face (mirror): https://huggingface.co/ttsfree/mirror-kaushalkrishnax-santali-piper-vits
- Repositorio de origen: https://huggingface.co/kaushalkrishnax/santali-piper-vits
- Revision fijada del origen: `50da29423065a25393d58d48d83de21ad85c4d4d`
- Paquete Android: https://huggingface.co/kaushalkrishnax/santali-piper-vits/resolve/main/santali_piper_vits_onnx_android.tar.gz?download=true
- Corpus de entrenamiento: https://huggingface.co/datasets/ai4bharat/Rasa
- Pipeline Piper (piper1-gpl): https://github.com/OHF-Voice/piper1-gpl
- Aplicacion que consume el mirror: https://ttsfree4u.vercel.app
