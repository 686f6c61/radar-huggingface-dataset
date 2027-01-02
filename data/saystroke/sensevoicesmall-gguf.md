# Saystroke/sensevoicesmall-gguf

## Resumen

SenseVoice Small (GGUF) es una redistribución cuantizada en formato GGUF del modelo de reconocimiento automático de voz FunAudioLLM/SenseVoiceSmall, publicada por el usuario Saystroke dentro de su catálogo de modelos de voz. El modelo original lo desarrolla FunAudioLLM, un proyecto de Alibaba, y resuelve la transcripción de audio a texto en cinco códigos de idioma (chino mandarín, cantonés, inglés, japonés y coreano) con detección automática del idioma.

Con 234 millones de parámetros, este paquete está pensado para ejecutarse localmente en el motor transcribe.cpp dentro de la aplicación Saystroke, con un fichero Q8_0 de 252,7 MB en disco. La relevancia práctica del paquete es que traslada un modelo ASR de calidad razonable a un formato ligero y portable, apto para transcripción posterior a la grabación en equipos sin GPU dedicada.

Se trata de una redistribución sin cambios respecto a la conversión GGUF publicada previamente por handy-computer, con verificación mediante SHA-256. No añade mejoras propias de Saystroke; el valor está en el empaquetado y la integración con su aplicación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en la informacion proporcionada (modelo de reconocimiento automatico del habla basado en SenseVoice Small de FunAudioLLM) |
| Parametros totales | 234.000.287 (234M) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (GGUF) |
| Idiomas soportados | zh, yue, en, ja, ko (deteccion automatica de idioma) |
| Licencia | model-specific ("other"), con enlace a LICENSE en el repositorio; el modelo tiene licencia propia, separada de la aplicacion Saystroke, que es MIT |
| Formato de pesos | GGUF (fichero SenseVoiceSmall-Q8_0.gguf) |

Datos adicionales del repositorio: tamano del repo 0,3 GB, pipeline `automatic-speech-recognition`, runtime `transcribe.cpp`, SHA-256 del fichero `6c759ee4c9748c9b3f7a5a60ca74f0f7e685fb9d45d1378fce7cfd62f59adf29`.

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base SenseVoiceSmall ni sus datos de entrenamiento (tokens de audio, composicion del dataset, uso de RLHF/DPO o tecnicas de ajuste). Lo que si indica la model card es que el modelo soporta deteccion automatica de idioma y transcripcion en cinco codigos linguisticos.

Este paquete concreto no modifica el modelo: se trata de una redistribucion sin cambios de la conversion GGUF de handy-computer del modelo FunAudioLLM/SenseVoiceSmall, en cuantizacion Q8_0. La unica innovacion tecnica destacable del empaquetado es el formato GGUF orientado a ejecucion local mediante transcribe.cpp, que permite inferencia en CPU sin dependencias de GPU.

## Capacidades

- Reconocimiento automatico del habla (ASR) con transcripcion de audio a texto.
- Deteccion automatica del idioma entre los cinco codigos soportados: zh, yue, en, ja, ko.
- Transcripcion despues de la grabacion ("transcription after recording"): el usuario graba y al detener la grabacion obtiene la transcripcion.
- Ejecucion local en el equipo del usuario mediante transcribe.cpp.
- Flujo de uso integrado en la aplicacion Saystroke: descargar el modelo desde la seccion Models, buscarlo como "SenseVoice Small" y pulsar Download y Use.
- Soporte de tool calling, agentes, razonamiento multi-paso, vision, audio de salida o modo de pensamiento: no disponible o no aplicable (es un modelo ASR, no un modelo generativo de texto).

## Casos de uso

- Transcripcion de notas de voz personales: el modelo procesa ficheros de audio grabados en el dispositivo y devuelve texto, con 252,7 MB de peso en disco, lo que permite tenerlo permanentemente en un portatil sin GPU dedicada.
- Subtitulado rapido de grabaciones en chino o ingles: la deteccion automatica de idioma evita tener que indicar manualmente zh, yue, en, ja o ko al procesar clips de origen mixto.
- Actas de reuniones en entornos sin conectividad: la inferencia local con transcribe.cpp evita enviar audio confidencial a servicios en la nube, adecuado para equipos con politicas de privacidad estrictas.
- Prototipado de asistentes de voz para aplicaciones de escritorio: el formato GGUF y el runtime transcribe.cpp simplifican la integracion en aplicaciones nativas orientadas a escritorio.
- Investigacion sobre ASR multilingue en cinco idiomas: el paquete sirve como punto de partida reproducible para comparar cuantizaciones, dado que la cuantizacion Q8_0 permite medir el impacto de la cuantizacion frente al modelo original.
- Evaluacion en hardware modesto: con 234M de parametros y 252,7 MB de descarga, es viable la ejecucion en equipos de desarrollo para pruebas de integracion y validacion antes de pasar a modelos de mayor tamano.

## Benchmarks y rendimiento

La model card incluye una medicion de tasa de error de palabra (WER) citando mediciones upstream correspondientes a esta cuantizacion. Segun la propia card, Saystroke no las ha reproducido de forma independiente.

| Evaluacion | Word error rate |
|---|---:|
| LibriSpeech test-clean | 3,13% |

No se han publicado en la informacion disponible resultados de benchmarks como MMLU, HumanEval o GSM8K, que no aplican a un modelo de reconocimiento automatico del habla.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo se ejecuta localmente con transcribe.cpp y la model card advierte que, ademas del tamano de descarga (252,7 MB), hay que contemplar memoria adicional para el motor y los buferes de audio.
- GPU recomendadas: el material proporcionado no especifica requisitos de GPU; la inferencia descrita en Saystroke es local con transcribe.cpp, orientada a equipos de uso general.
- Compatibilidad con GPU de consumo: no disponible de forma explicita; el formato GGUF y el motor transcribe.cpp estan disenados para ejecucion local sin GPU dedicada.
- Opciones de despliegue: aplicacion Saystroke con transcribe.cpp; el fichero GGUF se distribuye como `SenseVoiceSmall-Q8_0.gguf`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se ha proporcionado informacion sobre modelos comparables. El unico punto de referencia documentado en la model card es la conversion GGUF de handy-computer, de la que este paquete es una redistribucion sin cambios.

| Aspecto | Este paquete | handy-computer GGUF | FunAudioLLM/SenseVoiceSmall (original) |
|---|---|---|---|
| Parametros | 234M | no detallado | 234M |
| Formato | GGUF Q8_0 | GGUF Q8_0 | pesos originales |
| Idiomas | zh, yue, en, ja, ko | no detallado | no detallado |
| Licencia | model-specific | model-specific (misma base) | model-specific |
| WER LibriSpeech test-clean | 3,13% (medicion upstream) | 3,13% segun fuente enlazada | no detallado |
| Disponibilidad | Hugging Face, Saystroke | Hugging Face | Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: no se ha publicado informacion sobre sesgos en el material disponible.
- Riesgo de alucinacion: propio de modelos ASR; la model card no reporta tasas de alucinacion ni evaluaciones especificas. El WER de 3,13% en LibriSpeech test-clean corresponde a un unico conjunto, en ingles, y no se ha reproducido de forma independiente por Saystroke.
- Limitaciones de idioma: solo soporta zh, yue, en, ja y ko; no hay cobertura documentada de lenguas romance, lo que excluye el castellano en el material proporcionado.
- Limitaciones de contexto: no disponible; no se documenta la duracion maxima de audio procesable.
- Restricciones de licencia: licencia model-specific ("other") independiente de la aplicacion Saystroke (MIT); el uso comercial depende de los terminos del fichero LICENSE del repositorio, que deben revisarse antes de produccion.
- Runtime: depende de transcribe.cpp y de la aplicacion Saystroke; no se documenta compatibilidad con vLLM, TGI, Ollama ni llama.cpp en la informacion proporcionada.
- Caveat de produccion: la cuantizacion Q8_0 implica una perdida de precision respecto al modelo original; la afirmacion de calidad de transcripcion es una medicion upstream no verificada de forma independiente por el redistribuidor.
- Metadatos: el repositorio registra 0 descargas y 0 likes en la fecha consultada, lo que indica que el paquete es de reciente creacion y no ha sido validado por la comunidad.

## Enlaces

- Repositorio Hugging Face del paquete: https://huggingface.co/Saystroke/sensevoicesmall-gguf
- Descarga del fichero GGUF: https://huggingface.co/Saystroke/sensevoicesmall-gguf/resolve/main/SenseVoiceSmall-Q8_0.gguf?download=true
- Licencia del modelo: https://huggingface.co/Saystroke/sensevoicesmall-gguf/blob/main/LICENSE
- Creditos y avisos: https://huggingface.co/Saystroke/sensevoicesmall-gguf/blob/main/NOTICE
- Modelo original: https://huggingface.co/FunAudioLLM/SenseVoiceSmall
- Conversion GGUF de handy-computer: https://huggingface.co/handy-computer/SenseVoiceSmall-gguf/blob/4a08b8e900b38a977e32eb08d5d0697d6e72ba04/README.md
- Catalogo de modelos de voz de Saystroke: https://huggingface.co/Saystroke/speech-models
- Perfil del autor: https://huggingface.co/Saystroke
