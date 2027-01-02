# Saystroke/sava-gguf

## Resumen
SAVA es un modelo de deteccion de actividad vocal (VAD) y de finalizacion de turno ("turn detection") para pipelines de audio. Lo desarrolla originalmente inworld y esta ficha corresponde a la redistribucion en formato GGUF publicada por Saystroke bajo el identificador `Saystroke/sava-gguf`.

El modelo resuelve dos tareas concretas: determinar si hay voz en una senal de audio y estimar cuando un hablante ha terminado su turno, lo que resulta critico en sistemas de reconocimiento de voz en tiempo real, asistentes conversacionales y pipelines de dictado que necesitan cortar la entrada en el momento adecuado.

Se distribuye como un unico archivo `sava-Q8_0.gguf` de 28,5 MB con cuantizacion Q8_0, compatible con runtimes de audio como transcribe.cpp. El repositorio tiene 25.708.118 parametros en los pesos completos y el tamano de repo reportado en el Hub es de 0,0 GB (redondeo de un archivo de ~28,5 MB). La licencia es Apache 2.0.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de audio para clasificacion y deteccion de turno; arquitectura interna no detallada en la informacion proporcionada) |
| Parametros totales | 25.708.118 |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 (archivo publicado: `sava-Q8_0.gguf`) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
La informacion disponible no detalla la arquitectura interna del modelo (tipo de capas, encoder de audio, mecanismo de atencion). Lo que se deduce de los metadatos es que se trata de un modelo de clasificacion de audio orientado a dos tareas: deteccion de actividad vocal y deteccion de final de turno. El pipeline declarado en el Hub es `audio-classification`.

El modelo original es `inworld/sava`. Saystroke redistribuye sin cambios la conversion GGUF realizada por Handy (repositorio `handy-computer/sava-gguf`, commit `14148ff23a26fb049b8491388b9b23c3ddd05834`), con cuantizacion Q8_0. No se dispone de datos sobre volumen de entrenamiento, composicion del dataset, uso de RLHF/DPO ni innovaciones tecnicas especificas. Tampoco se documenta en esta ficha el procedimiento de tokenizacion ni las caracteristicas acusticas de entrada.

## Capacidades
- Deteccion de actividad vocal (VAD): discrimina tramos con voz frente a silencio o ruido.
- Deteccion de final de turno: estima si el hablante ha terminado de hablar, util para barge-in y control de turnos en agentes de voz.
- Clasificacion de audio por ventanas, tal y como declara el pipeline `audio-classification`.
- Integracion en runtimes de audio compatibles con el formato GGUF, en particular transcribe.cpp.
- Ejecucion local con un archivo de 28,5 MB, lo que facilita el despliegue en entornos con recursos limitados.
- No se documenta soporte de tool calling, agentes, vision, thinking mode ni capacidades multilingues explicitas.

## Casos de uso
- Asistentes de voz en tiempo real: usar la deteccion de actividad vocal para activar la captura de microfono solo cuando hay voz, reduciendo consumo y falsos positivos en entornos con ruido. Su tamano de 28,5 MB permite ejecutarlo junto al modelo ASR en el mismo dispositivo.
- Control de turnos en agentes conversacionales: integrar la salida de "turn" para decidir cuando el usuario ha terminado de hablar antes de invocar el modelo de lenguaje, evitando cortes prematuros o esperas innecesarias.
- Pipelines de dictado: segmentar audio continuo en tramos de habla antes de pasarlo a un modelo de reconocimiento, tal y como sugiere la model card al recomendar modelos de reconocimiento aparte.
- Telefonia y atencion al cliente automatizada: filtrar silencios y musica de espera en grabaciones o flujos en directo para reducir el coste computacional aguas abajo.
- Transcripcion de reuniones y notas de voz: preprocesado que elimina regimenes sin voz antes de la transcripcion, mejorando la eficiencia del pipeline.
- Sistemas embebidos y edge: al ser un GGUF Q8_0 de ~28,5 MB, puede ejecutarse en dispositivos con poca memoria para segmentacion de audio local sin dependencias de red.
- Deteccion de barge-in en interfaces de voz: estimar el final de turno para permitir que el usuario interrumpa al asistente de forma natural.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: el archivo `sava-Q8_0.gguf` ocupa 28,5 MB; la huella en memoria es del orden de decenas de megabytes, aunque no se documenta el pico exacto de VRAM/RAM en inferencia.
- GPU recomendadas: no se especifican; por tamano, cualquier GPU consumer moderna (por ejemplo, RTX 4090 o gamas inferiores) puede alojarlo con holgura. Tambien es viable en CPU.
- Cabe en GPU consumer: si, dado el tamano de 28,5 MB; no se detalla lista de GPUs minimas.
- Opciones de despliegue: runtimes compatibles con GGUF y esta arquitectura de audio, como transcribe.cpp (citado en la model card). No se confirma compatibilidad con vLLM, llama.cpp, Ollama ni TGI, ya que estan orientados a modelos de texto.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares
No disponible. La informacion proporcionada no incluye referencias a modelos comparables de VAD o de deteccion de turno, ni metricas para establecer comparacion.

## Limitaciones y advertencias
- No es un modelo de reconocimiento de voz: la propia model card remite a modelos ASR de Saystroke para dictado; usarlo como transcriptor seria un uso incorrecto.
- No se documenta la arquitectura interna, lo que dificulta evaluar su comportamiento en dominios acusticos especificos (telefonia, audio multiparlante, ruido de fondo).
- Requiere un runtime que soporte esta arquitectura; no se garantiza compatibilidad con herramientas estandar de GGUF orientadas a texto.
- No se dispone de informacion sobre sesgos, idiomas soportados ni robustez frente a acentos o ruido, por lo que conviene evaluarlo con datos propios antes de produccion.
- Riesgo de alucinacion en clasificacion: en tareas de deteccion, el equivalente es el error de clasificacion (falsos positivos de voz o cortes de turno prematuros); no hay metricas publicadas para cuantificarlo.
- La licencia Apache 2.0 permite uso comercial, pero revise el archivo NOTICE del repositorio por los requisitos de atribucion y los procedimientos de cambio.
- El repositorio reporta 0 descargas y 0 likes en el momento de la consulta: no hay evidencia publica de validacion por parte de la comunidad.

## Enlaces
- Hugging Face: https://huggingface.co/Saystroke/sava-gguf
- Descarga directa del GGUF: https://huggingface.co/Saystroke/sava-gguf/resolve/main/sava-Q8_0.gguf?download=true
- Licencia: https://huggingface.co/Saystroke/sava-gguf/blob/main/LICENSE
- Atribucion: https://huggingface.co/Saystroke/sava-gguf/blob/main/NOTICE
- Perfil del autor: https://huggingface.co/Saystroke
- Modelo original: https://huggingface.co/inworld/sava
- Conversion GGUF de Handy (commit): https://huggingface.co/handy-computer/sava-gguf/tree/14148ff23a26fb049b8491388b9b23c3ddd05834
- Runtime transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Modelos de reconocimiento de voz de Saystroke: https://huggingface.co/Saystroke/speech-models
