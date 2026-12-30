# ttsfree/mirror-sahillatif0-sindhi-tts

## Resumen

Mirror sin modificaciones del modelo de síntesis de voz en sindhi (escritura perso-arábiga) `sahillatif0/sindhi-tts`, publicado por el usuario `ttsfree` para garantizar la continuidad de las voces que consume la aplicacion TTSFree4U. El modelo original es un sistema de text-to-speech basado en StyleTTS2 con decodificador HiFi-GAN de 24 kHz, exportado a ONNX en cuantizacion INT8 para inferencia local tanto en CPU como en GPU sin dependencia de PyTorch.

El modelo cubre el alfabeto sindhi completo de 52 letras, incluyendo implosivas, retroflejas y aspiradas, y se entreno sobre 12.000 clips de estudio (aproximadamente 18 horas) del corpus AI4Bharat Rasa, con 6.000 muestras femeninas y 6.000 masculinas. Incluye un lexico de 8.158 entradas perso-arabigo a IPA y dos vectores de estilo de hablante (femenino y masculino) de 256 dimensiones.

Su relevancia radica en ser uno de los pocos modelos TTS abiertos para sindhi con licencia Apache-2.0, empaquetado en un unico fichero ONNX de unos 144,5 MB que funciona en maquinas sin GPU. El repositorio mirror no anade licencia nueva: todos los derechos permanecen en los autores originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | StyleTTS2 con decodificador HiFi-GAN a 24 kHz |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de lenguaje) |
| Tipos de cuantizacion | INT8 (ONNX) |
| Idiomas soportados | Sindhi (perso-arabigo, codigo `sd`) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`sindhi_styletts2_int8.onnx`), vectores `.npy`, lexico `lexicon.json` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura StyleTTS2, inicializada (warm-start) desde `yl4579/StyleTTS2-LibriTTS` con decodificador HiFi-GAN de 24 kHz. La salida es PCM mono a 24.000 Hz. El sistema incluye un alineador de texto especifico para sindhi (`AuxiliaryASR`) con un CTC de evaluacion de 0,0155 y una precision del 90,58 %. El frontend G2P combina un lexico de 8.158 entradas perso-arabigo a IPA con reglas contextuales para palabras fuera del lexico, sobre una tabla IPA bloqueada de 178 tokens. El checkpoint seleccionado es la epoca 2, con valores de validacion Mel 0,261, Dur 0,633 y F0 1,546, elegido mediante prueba de escucha humana.

Los datos de entrenamiento proceden del corpus AI4Bharat Rasa sindhi (CC BY 4.0): 12.000 clips de estudio de calidad, aproximadamente 18 horas, repartidos a partes iguales entre voz femenina y masculina. El codigo de StyleTTS2 es MIT y el corpus LibriTTS usado para el warm-start es CC BY 4.0. No se indica en la informacion disponible si hubo etapas de RLHF o DPO.

## Capacidades

- Sintesis de voz (text-to-speech) en sindhi con escritura perso-arabiga, cobertura completa de las 52 letras, incluidas implosivas (`ٻ ڄ ڏ ڳ`), retroflejas (`ٽ ٺ ڊ ڍ ڻ ڙ`) y aspiradas (`ڀ ٿ ڇ ڌ ڦ ک` y digrafos aspirados).
- Dos voces predefinidas: `sindhi_female` y `sindhi_male`, cada una representada por un vector de estilo de 256 dimensiones.
- Conversion grafema-fonema (G2P) con lexico de 8.158 entradas y respaldo por reglas contextuales.
- Inferencia en CPU sin PyTorch, mediante ONNX Runtime; tambien soporta CUDA, DirectML y CoreML.
- Salida de audio PCM mono a 24 kHz, guardable en WAV con `soundfile`.
- No soporta tool calling, agentes, vision, audio de entrada ni generacion de texto: es exclusivamente un modelo TTS.

## Casos de uso

- Narracion de contenidos en sindhi: sintetizar articulos, noticias o guiones con las voces femenina y masculina para publicar audio en portales informativos; el modelo esta entrenado sobre voz de estudio limpia, adecuada para locucion.
- Asistentes de voz locales: integrar el fichero ONNX en aplicaciones de escritorio o movil sin GPU, usando ONNX Runtime en CPU o CoreML/DirectML, para responder al usuario en sindhi sin depender de servicios en la nube.
- Material educativo: generar locuciones de lecciones, cuentos o ejercicios en sindhi para escuelas, aprovechando la cobertura completa del alfabeto perso-arabigo.
- Accesibilidad: convertir texto en audio para personas con discapacidad visual que leen en sindhi, ejecutandose en equipos modestos gracias a la cuantizacion INT8.
- Audiolibros y podcast automatizados: procesar textos largos por lotes con el CLI `sindhi-tts speak`, alternando voces masculina y femenina para dialogos.
- Prototipado de interfaces conversacionales: usar el motor `SindhiTTSOnnx` como componente TTS en pipelines de agentes de voz que ya dispongan de ASR y LLM, con la salida WAV a 24 kHz lista para reproducir.
- Preservacion linguistica: generar pronunciaciones de referencia para lexicos y diccionarios en sindhi empleando el G2P incluido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye unicamente metricas internas de entrenamiento y validacion: CTC `eval/ctc` 0,0155, `eval/acc` 90,58 %, y en la epoca 2 elegida, Val Mel 0,261, Val Dur 0,633 y Val F0 1,546.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el fichero ONNX INT8 ocupa aproximadamente 144,5 MB, por lo que la huella en memoria es muy reducida y cabe en GPU consumer de gama baja.
- GPU recomendadas: no especificadas; el modelo declara soporte para CUDA, DirectML y CoreML, ademas de CPU.
- Cabe en GPU consumer: si, al tratarse de un modelo de ~144,5 MB en INT8; funciona tambien sin GPU en CPU.
- Opciones de despliegue: ONNX Runtime (CPU, CUDA, DirectML, CoreML); paquete Python `sindhi-tts` (`SindhiTTSOnnx`) y su CLI `sindhi-tts speak`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo TTS.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos TTS comparables para sindhi en la informacion proporcionada. Como referencia de la propia familia, el modelo se inicializa desde `yl4579/StyleTTS2-LibriTTS` (StyleTTS2 en ingles, mismo decodificador HiFi-GAN 24 kHz), pero no hay cifras comparativas publicadas.

| Modelo | Arquitectura | Idioma | Formato | Licencia | Comparativa de rendimiento |
|---|---|---|---|---|---|
| `sahillatif0/sindhi-tts` (este mirror) | StyleTTS2 + HiFi-GAN 24 kHz | Sindhi | ONNX INT8 | Apache-2.0 | no disponible |
| `yl4579/StyleTTS2-LibriTTS` | StyleTTS2 + HiFi-GAN 24 kHz | Ingles | PyTorch | MIT (codigo) | no disponible |
| Otros TTS para sindhi | no disponible | Sindhi | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Entrenado sobre voz de estudio limpia (AI4Bharat Rasa); el rendimiento puede degradarse con textos informales, ruido o dominios muy alejados de narracion, asistencia, noticias y educacion.
- Las palabras perso-arabigas sin vocales fuera de `lexicon.json` recurren a G2P por reglas contextuales, lo que puede introducir errores de pronunciacion; anadir diacriticos (اِعراب) mejora la desambiguacion.
- Riesgo de alucinacion fonetica en palabras fuera de dominio o extranjerismos no cubiertos por el lexico.
- El mirror no anade licencia nueva: la licencia Apache-2.0 y los derechos pertenecen a los autores originales (`sahillatif0`); los datos subyacentes tienen condiciones propias (AI4Bharat Rasa CC BY 4.0, LibriTTS CC BY 4.0, codigo StyleTTS2 MIT).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un mirror de continuidad, no el repositorio canonico.
- No se dispone de informacion sobre sesgos de genero, acento o prosodia mas alla de las dos voces incluidas.
- No usar en produccion sin validar la pronunciacion en el dominio concreto: las metricas publicadas son internas y no hay benchmarks externos.

## Enlaces

- Hugging Face (mirror): https://huggingface.co/ttsfree/mirror-sahillatif0-sindhi-tts
- Repositorio original: https://huggingface.co/sahillatif0/sindhi-tts
- Aplicacion consumidora: https://ttsfree4u.vercel.app
- StyleTTS2 (repositorio de referencia): https://github.com/yl4579/StyleTTS2
- StyleTTS2-LibriTTS (warm-start): https://huggingface.co/yl4579/StyleTTS2-LibriTTS
- Corpus AI4Bharat Rasa: no disponible en la informacion proporcionada
- TTSFree (sitio relacionado): https://ttsfree.com/
