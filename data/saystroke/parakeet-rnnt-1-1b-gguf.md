# Saystroke/parakeet-rnnt-1.1b-gguf

## Resumen

Parakeet RNN-T 1.1B es un modelo de reconocimiento automatico del habla (ASR) en ingles desarrollado originalmente por NVIDIA y redistribuido en formato GGUF por Saystroke para su uso en la aplicacion de transcripcion local Saystroke. El modelo resuelve la tarea de transcripcion de audio a texto con marcas de tiempo, empleando una arquitectura RNN-Transducer (RNN-T) con 1.070.513.665 parametros.

Esta ficha corresponde a la cuantizacion Q8_0 publicada por Saystroke, que pesa 1,27 GB en disco (el repositorio completo ocupa 1,3 GB) y se ejecuta mediante el motor transcribe.cpp. La relevancia de esta version radica en que permite inferencia local de un modelo ASR de 1,1B parametros con un rendimiento reportado de 1,46 % de tasa de error de palabras (WER) en LibriSpeech test-clean, sin necesidad de GPU de datacenter ni de conexion a servicios en la nube.

El modelo solo soporta ingles y se distribuye bajo licencia CC-BY-4.0, independiente de la licencia MIT de la aplicacion Saystroke.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RNN-Transducer (RNN-T) |
| Parametros totales | 1.070.513.665 (~1,1B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (unica variante publicada en este repo) |
| Idiomas soportados | Ingles (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura RNN-Transducer (RNN-T), un esquema de reconocimiento de voz que combina una red de codificacion acustica, un predictor de red recurrente y una red conjunta para emitir tokens de texto de forma monotona y alineada con el audio. Esta arquitectura permite transcripcion en streaming y la generacion de marcas de tiempo, capacidades que la model card de Saystroke confirma como caracteristicas del modelo ("Features: timestamps").

Esta publicacion es una conversion a GGUF realizada por Handy y redistribuida sin cambios por Saystroke, por lo que no se ha realizado un reentrenamiento ni un ajuste adicional. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas como RLHF o DPO en la informacion proporcionada.

## Capacidades

- Transcripcion automatica de voz a texto en ingles (pipeline `automatic-speech-recognition`).
- Generacion de marcas de tiempo (timestamps) en la transcripcion.
- Modo de transcripcion "after recording": el modelo procesa el audio una vez finalizada la grabacion, no en tiempo real segun la model card de Saystroke.
- Ejecucion de inferencia local en el equipo del usuario dentro de la aplicacion Saystroke.
- Soporte de tool calling / function calling: no disponible (no es un modelo de lenguaje generativo).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas a ingles.
- Capacidades especiales: no se documentan modo thinking, vision ni audio de entrada adicional (mas alla del propio audio a transcribir).

## Casos de uso

- **Transcripcion de reuniones y notas de voz en local**: el modelo convierte grabaciones de audio en ingles a texto con marcas de tiempo, ejecutandose en el propio equipo sin enviar datos a servicios externos, lo que resulta adecuado para entornos con requisitos de privacidad.
- **Subtitulado y generacion de transcripciones sincronizadas**: la capacidad de timestamps permite alinear el texto con los segmentos de audio para generar subtitulos o transcripciones navegables.
- **Pipelines de analisis de llamadas y atencion al cliente**: transcripcion por lotes de grabaciones en ingles para su posterior analisis de calidad, busqueda de palabras clave o generacion de resumenes con otro modelo de lenguaje.
- **Procesamiento de entrevistas, clases y podcasts**: transcripcion offline de contenido hablado en ingles con un modelo de 1,1B parametros que cabe en 1,27 GB en disco y no requiere GPU dedicada de gran memoria.
- **Integracion en aplicaciones de escritorio**: la aplicacion Saystroke integra el modelo con un flujo simple (descargar, usar y detener la grabacion para obtener la transcripcion), lo que facilita su uso en herramientas de productividad locales.
- **Aplicaciones aisladas o con conectividad limitada**: al ejecutarse con transcribe.cpp sobre un archivo GGUF, el modelo puede desplegarse en entornos sin acceso a internet o con restricciones de red.

## Benchmarks y rendimiento

Los datos de la model card proceden de mediciones upstream (conversion de Handy) que Saystroke indica no haber reproducido de forma independiente.

| Evaluacion | Word error rate (WER) |
|---|---:|
| LibriSpeech test-clean | 1,46 % |

No se han publicado resultados de otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia, el archivo Q8_0 ocupa 1,27 GB en disco; la model card indica que debe reservarse memoria adicional para el motor y los buffers de audio.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU de consumo: no se especifica; el tamano del archivo (1,27 GB) sugiere que podria ejecutarse en GPU de consumo con suficiente memoria, pero no hay datos confirmados.
- Opciones de despliegue: transcribe.cpp (motor documentado por el autor); otras opciones no disponibles.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Saystroke/parakeet-rnnt-1.1b-gguf (esta publicacion) | 1,07B | no disponible | WER 1,46 % en LibriSpeech test-clean (upstream) | CC-BY-4.0 | Hugging Face (GGUF Q8_0) |
| nvidia/parakeet-rnnt-1.1b (modelo base) | 1,07B | no disponible | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada | Hugging Face |
| handy-computer/parakeet-rnnt-1.1b-gguf | 1,07B | no disponible | WER 1,46 % en LibriSpeech test-clean | no disponible en la informacion proporcionada | Hugging Face (fuente de la conversion) |
| Otros modelos ASR comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo solo soporta ingles; no es adecuado para transcripcion en otros idiomas.
- La model card advierte de que las puntuaciones de WER son mediciones upstream no reproducidas de forma independiente por Saystroke.
- Riesgo de errores de transcripcion inherente a los sistemas ASR (palabras tecnicas, nombres propios, audio con ruido o acentos); no se han publicado tasas de error en condiciones adversas.
- El modo de funcionamiento documentado es "transcription after recording", no transcripcion en streaming en tiempo real.
- La licencia CC-BY-4.0 exige atribucion al reutilizar el modelo; es independiente de la licencia MIT de la aplicacion Saystroke.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe evidencia de uso en produccion ni comunidad de soporte.
- Debe reservarse memoria adicional al tamano del archivo para el motor transcribe.cpp y los buffers de audio.
- No se dispone de informacion sobre sesgos del modelo, composicion del dataset de entrenamiento ni requisitos de hardware verificados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Saystroke/parakeet-rnnt-1.1b-gguf
- Descarga directa del GGUF: https://huggingface.co/Saystroke/parakeet-rnnt-1.1b-gguf/resolve/main/parakeet-rnnt-1.1b-Q8_0.gguf?download=true
- Licencia: https://huggingface.co/Saystroke/parakeet-rnnt-1.1b-gguf/blob/main/LICENSE
- Creditos: https://huggingface.co/Saystroke/parakeet-rnnt-1.1b-gguf/blob/main/NOTICE
- Perfil del autor: https://huggingface.co/Saystroke
- Catalogo de modelos de voz de Saystroke: https://huggingface.co/Saystroke/speech-models
- Modelo base original: https://huggingface.co/nvidia/parakeet-rnnt-1.1b
- Conversion GGUF de Handy (fuente): https://huggingface.co/handy-computer/parakeet-rnnt-1.1b-gguf/blob/58c3f5108699a6aba6d6dbb21f8fa153fe7d3f62/README.md
