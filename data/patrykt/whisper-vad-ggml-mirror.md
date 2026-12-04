# PatrykT/whisper-vad-ggml-mirror

## Resumen

Este repositorio no contiene un modelo de lenguaje, sino un espejo sin modificaciones del fichero ggml del detector de actividad de voz Silero VAD v6.2.0, en el formato binario que consume whisper.cpp. El modelo original lo desarrolla el Silero Team; la conversion a ggml la realiza ggml-org, y el autor de este repositorio (PatrykT) unicamente aloja una copia byte a byte identica, verificada mediante SHA-256, para que la aplicacion Android Local Scribe pueda descargarla en tiempo de ejecucion.

Su relevancia es practica: Silero VAD es un componente de preprocesado que segmenta audio en tramos con y sin voz antes de pasarlos a un motor de reconocimiento automatico del habla (ASR). En pipelines de transcripcion permite recortar silencios, reducir coste computacional y evitar alucinaciones del ASR en segmentos vacios. Este repositorio concreto existe por una razon de disponibilidad: servir el binario a una app movil desde un origen estable.

No hay arquitectura de lenguaje, parametros, contexto ni datos de entrenamiento publicados en la informacion disponible. Cualquier ficha que atribuya a este repositorio capacidades de generacion de texto, razonamiento o codigo seria incorrecta: se trata de un fichero de 885.098 bytes (aproximadamente 0,86 MB) con funcion unica de deteccion de voz.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de deteccion de actividad de voz (Silero VAD); arquitectura interna no detallada en la informacion disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (procesa audio, no texto); no disponible la ventana de muestras |
| Tipos de cuantizacion | no disponible; se distribuye un unico binario ggml de 885.098 bytes |
| Idiomas soportados | no disponible (la deteccion de voz es independiente del idioma en la practica, pero no se declara) |
| Licencia | MIT (licencia del Silero Team, sin cambios) |
| Formato de pesos | ggml (fichero `ggml-silero-v6.2.0.bin`) |
| Version del modelo | Silero VAD v6.2.0 |
| Tarea (pipeline) | voice-activity-detection |
| Tamano del repositorio | 0,0 GB (un unico fichero de 885.098 bytes) |
| SHA-256 del fichero | `2aa269b785eeb53a82983a20501ddf7c1d9c48e33ab63a41391ac6c9f7fb6987` |
| Revision de origen | `c5c26827b67dfd053856f92e824e14fdcc123daf` (ggml-org/whisper-vad) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna de Silero VAD ni su procedimiento de entrenamiento: el repositorio es un espejo de distribucion y la model card se limita a documentar procedencia, integridad y licencias. Lo que si se especifica con precision es la cadena de custodia del artefacto: el fichero se descargo de ggml-org/whisper-vad en la revision indicada, se verifico contra su SHA-256 (que coincide con el object ID de Git LFS del repositorio fuente) y se subio sin alteraciones. Se incluyen dos ficheros de licencia MIT: el del Silero Team, copiado del tag v6.2 de snakers4/silero-vad, y el del proyecto whisper.cpp.

La innovacion tecnica relevante no esta en el modelo sino en su empaquetado: la conversion a ggml permite ejecutar la deteccion de voz en el mismo runtime que whisper.cpp, sin dependencias de Python ni de PyTorch, lo que habilita su uso en dispositivos moviles y en entornos con recursos limitados. El consumidor declarado es Local Scribe, una aplicacion Android que transcribe voz en el propio telefono y descarga este fichero desde el repositorio.

## Capacidades

- Deteccion de actividad de voz: clasifica segmentos de audio como voz o no voz, para su uso como filtro previo a un motor ASR.
- Integracion con whisper.cpp: el binario ggml esta pensado para cargarse desde el runtime de whisper.cpp.
- Ejecucion local y ligera: el fichero ocupa menos de 1 MB, adecuado para dispositivos moviles.
- Independencia de motor ASR: al ser un componente de preprocesado, puede combinarse con distintos sistemas de transcripcion.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, agentes ni modo thinking: no es un modelo de lenguaje.
- Capacidades multilingues: no declaradas en la informacion disponible.

## Casos de uso

- Filtrado previo a transcripcion en aplicaciones moviles: Local Scribe descarga este binario y lo usa para detectar donde hay voz antes de invocar al ASR, ahorrando bateria y computo en el telefono.
- Segmentacion de reuniones y podcasts: dividir un audio largo en tramos con voz para transcribir solo lo relevante y evitar que el ASR genere texto espurio en silencios.
- Reduccion de alucinaciones del ASR: los motores de transcripcion tienden a producir texto inventado en segmentos sin habla; un VAD previo elimina esos tramos.
- Pipelines de subtitulado automatizado: detectar inicio y fin de intervenciones para alinear subtitulos con el habla real.
- Asistentes de voz con activacion por habla: usar la deteccion para decidir cuando empieza una intervencion del usuario en un flujo de captura continua.
- Preprocesado en sistemas de grabacion y notas de voz: recortar silencios antes de almacenar o enviar audio, reduciendo tamano y coste de transcripcion en servidor.
- Despliegue en entornos sin Python: al ser ggml, se integra en aplicaciones C/C++ o moviles que ya usan whisper.cpp, sin anadir un stack de inferencia pesado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de precision, recall, latencia ni throughput para este fichero.

## Requisitos de hardware

- VRAM estimada: inferior a 1 MB para el fichero; el consumo en memoria de ejecucion no esta documentado en la informacion disponible.
- GPU recomendadas: no aplica; el caso de uso declarado es ejecucion en CPU de un telefono Android.
- GPU de consumo: irrelevante para este componente por su tamano; no requiere GPU dedicada.
- Opciones de despliegue: runtime de whisper.cpp (formato ggml nativo); no se documenta soporte para vLLM, TGI, llama.cpp ni Ollama, que estan orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Formato | Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este repositorio (Silero VAD v6.2.0 ggml, espejo) | Detector de actividad de voz | ggml | 885.098 bytes | MIT | Hugging Face (espejo) |
| ggml-org/whisper-vad | Detector de actividad de voz | ggml | no disponible | MIT (declarada en origen) | Hugging Face (fuente) |
| snakers4/silero-vad (v6.2) | Detector de actividad de voz | PyTorch / ONNX, entre otros | no disponible | MIT | GitHub |

La comparativa se limita al mismo componente en distintos empaquetados, porque no hay datos de otros detectores de voz (por ejemplo, WebRTC VAD) en la informacion proporcionada. No se dispone de metricas para comparar rendimiento entre ellos.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni responde a prompts; usarlo como tal es un error de categoria.
- Es un espejo no oficial: el autor declara explicitamente que no esta hecho ni respaldado por el Silero Team, ggml-org ni los autores de whisper.cpp.
- Sin soporte del autor del espejo: al ser una copia sin modificaciones, no caben correcciones ni mejoras en este repositorio; deben dirigirse al origen.
- Dependencia de un unico fichero: si el repositorio se elimina o cambia, la app consumidora pierde su origen de descarga; conviene fijar la revision y verificar el SHA-256 en el cliente.
- Sin datos de rendimiento ni de sesgos: la informacion disponible no incluye evaluacion de precision, falsos positivos ni comportamiento en distintos idiomas o condiciones de ruido.
- Licencia MIT: permite uso comercial y modificacion con atribucion; se deben conservar los ficheros LICENSE y LICENSE-whisper.cpp incluidos.
- Idiomas no declarados: no se puede afirmar soporte multilingue a partir de la informacion disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/PatrykT/whisper-vad-ggml-mirror
- Repositorio fuente del fichero ggml: https://huggingface.co/ggml-org/whisper-vad
- Revision de origen: https://huggingface.co/ggml-org/whisper-vad/tree/c5c26827b67dfd053856f92e824e14fdcc123daf
- Modelo original Silero VAD: https://github.com/snakers4/silero-vad
- Licencia del Silero Team (tag v6.2): https://github.com/snakers4/silero-vad/blob/be95df9152c0d7618fa1edfeb296fc3dae32376f/LICENSE
- Proyecto whisper.cpp: https://github.com/ggml-org/whisper.cpp
- Licencia de whisper.cpp: https://github.com/ggml-org/whisper.cpp/blob/927cfce34f31707e17f2bff35c349632fb9e2c3a/LICENSE
