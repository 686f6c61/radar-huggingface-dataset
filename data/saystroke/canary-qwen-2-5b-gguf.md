# Saystroke/canary-qwen-2.5b-gguf

## Resumen

Canary-Qwen 2.5B GGUF es una conversión al formato GGUF (cuantización Q8_0) del modelo de reconocimiento automático del habla nvidia/canary-qwen-2.5b, publicada por el usuario Saystroke como redistribución sin cambios de una conversión previa de handy-computer. El modelo resuelve la transcripción de audio a texto en inglés, orientado a la transcripción después de grabar ("transcription after recording"), con inferencia local en el equipo del usuario.

El artefacto pesa 2,80 GB en disco y declara 2.533.757.456 parámetros en los metadatos del Hub. Se distribuye bajo licencia CC-BY-4.0, heredada del modelo base de NVIDIA, y su ejecución se plantea sobre el runtime transcribe.cpp. La relevancia práctica es que permite llevar a un portátil o estación de trabajo un modelo ASR de calidad cercana al estado del arte sin depender de servicios en la nube.

Al tratarse de una redistribución de una cuantización, el valor técnico está en el formato de despliegue (GGUF Q8_0 + transcribe.cpp) más que en innovaciones propias del autor de la conversión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en la informacion proporcionada (el modelo base es nvidia/canary-qwen-2.5b, de arquitectura no detallada en la ficha) |
| Parametros totales | 2.533.757.456 (metaetiquetas del Hub); el autor indica 2.5B |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (unico archivo publicado: canary-qwen-2.5b-Q8_0.gguf) |
| Idiomas soportados | en (ingles) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | GGUF (runtime transcribe.cpp) |

Otros datos del repositorio: tamano del repo 2,8 GB, SHA-256 del archivo `d89aad1285d5bd5aa441c464d3a4cf37bd5474f70705408e71558d8627415b34`.

## Arquitectura y entrenamiento

La ficha proporcionada no detalla la arquitectura interna, los datos de entrenamiento ni el proceso de alineacion del modelo base nvidia/canary-qwen-2.5b; esa informacion debe consultarse en la ficha del modelo original. Lo que si se documenta es el pipeline de tarea: `automatic-speech-recognition`, es decir, entrada de audio y salida de texto en ingles.

La unica intervencion de esta publicacion es la conversion a GGUF Q8_0 realizada por handy-computer y redistribuida sin cambios por Saystroke. No se describe ningun reentrenamiento, ajuste fino ni modificacion de pesos: se trata de una cuantizacion de 8 bits del modelo original, con el objetivo de ejecutarlo en transcribe.cpp.

## Capacidades

- Reconocimiento automatico del habla (speech-to-text) en ingles.
- Transcripcion posterior a la grabacion: el flujo descrito en la aplicacion Saystroke consiste en grabar y detener la grabacion para obtener la transcripcion.
- Inferencia completamente local: el runtime se ejecuta en el ordenador del usuario, sin llamadas a servicios externos.
- Etiqueta `conversational` en los metadatos del Hub, sin mas detalle sobre si implica diarizacion, marcas de hablante o gestion de turnos.
- No se documentan capacidades de traduccion, vision, audio generation, tool calling ni agentes.

## Casos de uso

- Transcripcion de reuniones y notas de voz: el modelo convierte grabaciones en ingles a texto en local, lo que evita enviar audio confidencial a terceros y aprovecha el empaquetado GGUF para integrarse en una aplicacion de escritorio.
- Subtitulado de material audiovisual en ingles: se procesa el audio por segmentos y se generan subtitulos, con la ventaja de que el archivo unico de 2,80 GB cabe en el almacenamiento de un portatil.
- Dictado en herramientas de productividad: integrado mediante transcribe.cpp en un editor o gestor de notas, permite dictar texto en ingles sin conexion.
- Accesibilidad para personas con discapacidad auditiva: transcripcion de conversaciones presenciales o de material grabado, ejecutandose en el propio dispositivo.
- Procesamiento por lotes de archivos de audio historicos: al ser una cuantizacion Q8_0 con buena fidelidad respecto al modelo original, es adecuado para digitalizar archivos de voz en ingles en un servidor modesto.
- Prototipado y evaluacion de pipelines ASR: sirve como punto de partida reproducible para comparar el rendimiento de transcribe.cpp frente a otros runtimes antes de adoptar una solucion en produccion.

## Benchmarks y rendimiento

El autor publica una unica medida de calidad, tomada de las mediciones upstream de la conversion de handy-computer, que Saystroke advierte que no ha reproducido de forma independiente.

| Evaluacion | Word error rate |
|---|---:|
| LibriSpeech test-clean | 1,63 % |

No hay mas resultados de benchmarks en la informacion disponible. El autor recomienda comparar resultados sobre el mismo idioma y el mismo conjunto de test.

## Requisitos de hardware

- VRAM/RAM estimada: el archivo Q8_0 ocupa 2,80 GB en disco; hay que sumar memoria para el motor transcribe.cpp, los buffers de audio y el estado de inferencia. No se proporciona una cifra de pico de memoria.
- GPU recomendadas: no disponible en la informacion proporcionada. El runtime transcribe.cpp sugiere ejecucion en CPU, pero no se documenta el soporte de aceleracion por GPU.
- Uso en GPU de consumo: no confirmado; el tamano del fichero (2,80 GB en Q8_0) es compatible con tarjetas de consumo con 6 GB o mas de memoria si el runtime soporta offload, pero este dato no esta documentado.
- Opciones de despliegue: transcribe.cpp (runtime indicado por el autor) y la aplicacion Saystroke como interfaz de usuario. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Licencia | Contexto | Rendimiento | Disponibilidad |
|---|---|---|---|---|---|---|
| Saystroke/canary-qwen-2.5b-gguf | 2,53B | GGUF Q8_0 | CC-BY-4.0 | no disponible | WER 1,63 % en LibriSpeech test-clean (medicion upstream) | Hub, 0 descargas, 0 likes |
| handy-computer/canary-qwen-2.5b-gguf | no disponible | GGUF | no disponible en la ficha | no disponible | origen de la medicion de WER | Hub (conversion original) |
| nvidia/canary-qwen-2.5b | 2,5B | pesos originales (formato no especificado) | no disponible en esta ficha | no disponible | referencia upstream | Hub (modelo base de NVIDIA) |

No se identifican en la informacion proporcionada otros modelos comparables de la misma categoria y tamano con los que contrastar cifras; cualquier comparacion adicional seria especulativa.

## Limitaciones y advertencias

- Solo ingles: el codigo de idioma declarado es `en`, sin soporte multilingue documentado.
- Sesgos: no disponibles en la informacion proporcionada; al heredar el comportamiento del modelo base deberian revisarse los sesgos acusticos y dialectales del original.
- Riesgo de alucinacion en transcripcion: no se documentan medidas de mitigacion; como en todo ASR, con audio ruidoso o con silencios pueden aparecer inserciones de texto.
- Licencia CC-BY-4.0: permite uso comercial con atribucion obligatoria al autor original y sin clausula de comparticion igual; es distinta de la licencia MIT de la aplicacion Saystroke.
- El autor advierte explicitamente de que no ha reproducido de forma independiente las metricas de WER y de que deben compararse sobre el mismo idioma y conjunto de test.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria del artefacto.
- Cuantizacion Q8_0 unica: no hay variantes mas ligeras (Q4, Q5) para entornos con poca memoria.
- La ejecucion se plantea via transcribe.cpp; si el runtime no soporta una caracteristica concreta (por ejemplo, aceleracion por GPU), el rendimiento real puede diferir del esperado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Saystroke/canary-qwen-2.5b-gguf
- Descarga directa del GGUF: https://huggingface.co/Saystroke/canary-qwen-2.5b-gguf/resolve/main/canary-qwen-2.5b-Q8_0.gguf?download=true
- Licencia del repositorio: https://huggingface.co/Saystroke/canary-qwen-2.5b-gguf/blob/main/LICENSE
- Creditos: https://huggingface.co/Saystroke/canary-qwen-2.5b-gguf/blob/main/NOTICE
- Catalogo de modelos de Saystroke: https://huggingface.co/Saystroke/speech-models
- Perfil del autor: https://huggingface.co/Saystroke
- Modelo base: https://huggingface.co/nvidia/canary-qwen-2.5b
- Conversion original (upstream): https://huggingface.co/handy-computer/canary-qwen-2.5b-gguf
