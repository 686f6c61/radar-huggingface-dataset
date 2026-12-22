# spuntly/parakeet-tdt-0.6b-v3-onnx-int8

## Resumen

`spuntly/parakeet-tdt-0.6b-v3-onnx-int8` es una réplica sin modificaciones de los ficheros ONNX int8 que la aplicación de dictado Spuntly utiliza en escritorio como fuente secundaria. No es un modelo entrenado por el autor del repositorio: se trata de una conversión a ONNX y cuantización a int8 del modelo `parakeet-tdt-0.6b-v3` de NVIDIA, realizada por Ilya Stupakov (`istupakov/parakeet-tdt-0.6b-v3-onnx`, revisión `2b137ccbd5ba5421c1e1391a227af0ab94a9beb5`).

El modelo subyacente es un sistema de reconocimiento automático del habla (ASR) de tipo TDT (Token-and-Duration Transducer) con aproximadamente 0,6 mil millones de parámetros, orientado a transcripción de voz en tiempo real o casi real con latencia baja. La versión publicada aquí está pensada para inferencia en CPU mediante ONNX Runtime, con pesos cuantizados a int8 que reducen el tamaño del repositorio a unos 1,3 GB.

Su relevancia práctica es acotada: sirve como referencia reproducible (con hashes SHA-256 publicados) de un pipeline ASR ligero y desplegable localmente sin GPU, útil para aplicaciones de dictado, subtitulado o transcripción en entornos de escritorio. La licencia CC BY 4.0 permite uso comercial con atribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TDT (Token-and-Duration Transducer) de NVIDIA Parakeet; exportada a ONNX en dos grafos (encoder y decoder_joint) |
| Parametros totales | ~0,6 mil millones (según el nombre del modelo original) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de entrada no especificada en la información proporcionada) |
| Tipos de cuantizacion | int8 (cuantización de los grafos ONNX) |
| Idiomas soportados | no disponible |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (`encoder-model.int8.onnx`, `decoder_joint-model.int8.onnx`) más `vocab.txt` |

## Arquitectura y entrenamiento

El modelo original de NVIDIA emplea una arquitectura TDT (Token-and-Duration Transducer), una variante de transducer RNN-T en la que el decodificador predice conjuntamente el token de salida y su duración, lo que permite saltar varios fotogramas por paso y acelerar la decodificación. La conversión a ONNX separa el modelo en dos componentes: un encoder que procesa las características acústicas y un decoder_joint que genera tokens y duraciones.

No se dispone en la información proporcionada de detalles sobre el corpus de entrenamiento, el número de tokens de audio, el uso de técnicas de ajuste fino o alineación, ni innovaciones adicionales más allá de la propia arquitectura TDT. La única modificación documentada respecto al modelo de NVIDIA es la exportación a ONNX y la cuantización int8 realizada por Ilya Stupakov; el repositorio de Spuntly no introduce cambios adicionales.

## Capacidades

- Reconocimiento automático del habla (transcripción de audio a texto) en modo offline.
- Inferencia en CPU mediante ONNX Runtime, sin necesidad de GPU.
- Decodificación TDT con predicción conjunta de token y duración, orientada a baja latencia.
- Ejecución local en aplicaciones de escritorio (caso de uso declarado: dictado en PC).
- No se documentan capacidades de traducción, diarización de hablantes, puntuación, marcas de tiempo por palabra ni tool calling.
- Soporte multilingüe: no disponible en la información proporcionada.

## Casos de uso

- Dictado por voz en aplicaciones de escritorio: integración del grafo ONNX en un cliente nativo (por ejemplo, mediante ONNX Runtime) para transcribir la voz del usuario en local, sin enviar audio a la nube, aprovechando el tamaño reducido (~1,3 GB) y la cuantización int8.
- Subtitulado y transcripción de reuniones offline: procesado por lotes de grabaciones en equipos sin GPU, donde el coste de inferencia en CPU es aceptable frente a soluciones basadas en servicios externos.
- Verificación de integridad en pipelines de distribución de software: el repositorio publica hashes SHA-256 de cada fichero, lo que permite a una aplicación comprobar que los pesos descargados coinciden con los esperados antes de cargarlos.
- Asistentes de voz embebidos en entornos con recursos limitados: el modelo de 0,6B en int8 cabe en memoria de un portátil convencional y puede ejecutarse junto a otras tareas del sistema.
- Transcripción de notas de voz en aplicaciones móviles o de escritorio con requisitos de privacidad: al ejecutarse localmente, el audio no abandona el dispositivo.
- Base para experimentación en ASR: punto de partida reproducible (con revisión y hashes fijados) para comparar el impacto de la cuantización int8 frente a los pesos originales de NVIDIA en precisión y velocidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 1,3 GB y los pesos int8 suman aproximadamente 660 MB (`encoder-model.int8.onnx` ~636 MB y `decoder_joint-model.int8.onnx` ~23,5 MB), por lo que la huella en memoria es del orden de 1 GB o inferior en CPU.
- GPU recomendadas: no disponible; el formato ONNX int8 está orientado a ejecución en CPU mediante ONNX Runtime.
- Compatibilidad con GPU de consumo: no se documenta; al ser ONNX, podría ejecutarse en GPU con los proveedores de ejecución correspondientes, pero no hay datos de rendimiento en la información proporcionada.
- Opciones de despliegue: ONNX Runtime (CPU o con proveedores de ejecución alternativos); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo ASR.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `spuntly/parakeet-tdt-0.6b-v3-onnx-int8` | ~0,6B | no disponible | no disponible | CC BY 4.0 | Hugging Face (este repositorio) |
| `istupakov/parakeet-tdt-0.6b-v3-onnx` | ~0,6B | no disponible | no disponible | CC BY 4.0 | Hugging Face |
| `nvidia/parakeet-tdt-0.6b-v3` | ~0,6B | no disponible | no disponible | CC BY 4.0 | Hugging Face |

Los tres modelos comparten arquitectura y origen; las diferencias se limitan al formato de pesos (ONNX int8 frente a los pesos originales de NVIDIA) y a que el repositorio de Spuntly es una copia verificada por SHA-256 sin modificaciones. No se dispone de datos de benchmarks para establecer comparaciones de rendimiento.

## Limitaciones y advertencias

- Es una copia sin modificaciones: cualquier limitación del modelo original de NVIDIA se hereda íntegramente.
- La cuantización int8 puede degradar la precisión de transcripción frente a los pesos en punto flotante; no se publican métricas que cuantifiquen esa pérdida.
- No se documentan los idiomas soportados ni el dominio de audio recomendado (calidad de micrófono, ruido, acentos).
- No se especifica la ventana máxima de audio procesable ni si el modelo admite streaming.
- Riesgo de alucinación en ASR: en segmentos de silencio o audio degradado los modelos transducer pueden generar texto espurio; no hay información sobre mitigaciones.
- Licencia CC BY 4.0: permite uso comercial, pero exige atribución a NVIDIA y a Ilya Stupakov como autores del modelo y de la conversión, respectivamente.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; su mantenimiento y soporte no están garantizados.
- Los hashes SHA-256 publicados son la única garantía de integridad; si los ficheros se sustituyen, la aplicación que los verifica rechazará la carga.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/spuntly/parakeet-tdt-0.6b-v3-onnx-int8
- Conversión ONNX de referencia: https://huggingface.co/istupakov/parakeet-tdt-0.6b-v3-onnx
- Modelo original de NVIDIA: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
