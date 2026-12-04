# unilux/whisper-tiny-v2-luxembourgish

## Resumen

Whisper tiny v2 luxembourgish es un modelo de reconocimiento automatico del habla (ASR) desarrollado por el equipo del proyecto LuxASR de la Universidad de Luxemburgo, publicado bajo el identificador `unilux/whisper-tiny-v2-luxembourgish`. Se trata de un ajuste fino (fine-tuning) del modelo `openai/whisper-tiny` de OpenAI, que cuenta con 37.760.640 parametros reales segun los pesos en safetensors, y esta especializado exclusivamente en la transcripcion de audio en luxemburgues (codigo de idioma `lb`).

El modelo resuelve el problema de la escasez de sistemas ASR de calidad para una lengua de bajos recursos como el luxemburgues, que cuenta con pocos hablantes y una presencia limitada en los corpus multilingues masivos. Al partir de un modelo pequeno de Whisper, ofrece una alternativa ligera y desplegable en entornos con recursos limitados, a costa de una tasa de error relativamente alta (36,75 % de WER en el conjunto de validacion de LuxASR).

Esta version v2 es sucesora de `unilux/whisper-tiny-v1-luxembourgish` y se entrena sobre el conjunto de datos LuxASR depurado (clean_v2). Su relevancia actual radica en que demuestra el valor del ajuste fino de modelos pequenos para lenguas minoritarias, con una convencion de salida especifica (separacion del apostrofo) que el usuario debe corregir tras la decodificacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder) |
| Parametros totales | 37.760.640 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | luxemburgues (lb) |
| Licencia | openmdw-1.1 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `openai/whisper-tiny`: un transformer encoder-decoder con aproximadamente 39 millones de parametros, disenado originalmente para tareas de reconocimiento del habla multilingue. Sobre esta base, el equipo de LuxASR realizo un ajuste fino supervisado sobre el conjunto de datos LuxASR en su version depurada (clean_v2).

El entrenamiento se llevo a cabo durante 10 epocas con un tamano de lote efectivo de 640, sin aplicar SpecAugment ni context prompts, y seleccionando el mejor checkpoint en funcion del WER de validacion. No se menciona en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa. Una particularidad destacable es la convencion de salida: el modelo fue entrenado con el apostrofo separado de la palabra siguiente (por ejemplo, `d' Leit` en lugar de `d'Leit`), por lo que el autor proporciona una funcion de posprocesado para unir el apostrofo tras la decodificacion.

## Capacidades

- Transcripcion de audio a texto en luxemburgues (tarea `transcribe`).
- Reconocimiento automatico del habla de un unico idioma (luxemburgues, `lb`).
- Integracion directa con la libreria `transformers` mediante el pipeline `automatic-speech-recognition`.
- Soporte de decodificacion greedy (utilizada en la evaluacion).
- No se documentan capacidades de traduccion, tool calling, agentes, vision, audio mas alla de ASR ni modo de razonamiento.

## Casos de uso

- Transcripcion de reuniones y actas en luxemburgues: el modelo puede convertir grabaciones de voz en texto para su posterior revision, aunque su WER del 36,75 % exige supervision humana en documentos oficiales.
- Subtitulado de contenido audiovisual en luxemburgues: util como primer borrador de subtitulos que un revisor humano corrige, dado el bajo coste computacional del modelo.
- Archivado y busqueda de material oral: transcripcion de archivos de audio historicos o administrativos en luxemburgues para hacerlos indexables y consultables.
- Asistentes de voz para servicios publicos luxemburgueses: integracion en prototipos de atencion al ciudadano en lengua luxemburguesa, con validacion humana de las transcripciones.
- Investigacion linguistica y creacion de corpus: generacion de transcripciones preliminares para anotacion y estudio del luxemburgues hablado.
- Despliegue en dispositivos con recursos limitados: al tratarse de un modelo de 39 millones de parametros, puede ejecutarse en CPU o GPU de gama baja para tareas de transcripcion puntual.

## Benchmarks y rendimiento

| Conjunto de prueba | WER % (greedy, normalizado) |
|---|---|
| LuxASR validation set (1.865 clips, 9,1 h) | 36,75 |

No se han publicado en la informacion disponible resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) ni comparaciones con modelos alternativos.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (modelo de ~38 M de parametros); el repositorio ocupa 0,2 GB.
- GPU recomendadas: cualquier GPU moderna es suficiente; el modelo cabe holgadamente en tarjetas consumer como RTX 3060, RTX 4060 o superiores, e incluso en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer actual e incluso en CPU para uso no intensivo.
- Opciones de despliegue: pipeline de `transformers`, ademas de alternativas compatibles con modelos Whisper como `whisper.cpp`, `faster-whisper` o `Ollama` (previa conversion a los formatos correspondientes).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| unilux/whisper-tiny-v2-luxembourgish | 37,76 M | no disponible | lb | openmdw-1.1 | Hugging Face |
| openai/whisper-tiny | ~39 M | no disponible | multilingue | MIT (modelo base) | Hugging Face / OpenAI |
| unilux/whisper-tiny-v1-luxembourgish | ~39 M | no disponible | lb | no disponible | Hugging Face |

La comparacion con otros modelos ASR especificos para luxemburgues no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Tasa de error elevada: un WER del 36,75 % en el conjunto de validacion implica que aproximadamente una de cada tres palabras se transcribe incorrectamente, lo que limita su uso sin supervision humana.
- Entrenado exclusivamente para luxemburgues; no debe esperarse un rendimiento adecuado en otros idiomas.
- Convencion de salida peculiar: el apostrofo aparece separado de la palabra siguiente, por lo que es necesario aplicar la funcion `glue_dprime` para obtener la ortografia habitual.
- Posibles sesgos derivados del corpus LuxASR (dominio, acentos y condiciones de grabacion especificas), no documentados en detalle.
- Riesgo de alucinacion en segmentos de audio con ruido, silencios o habla no luxemburguesa.
- Licencia openmdw-1.1: deben revisarse sus terminos antes de un uso comercial; la informacion disponible no detalla restricciones adicionales.
- Modelo de muy baja difusion (26 descargas, 0 likes) y sin validacion externa conocida; conviene evaluarlo en el dominio objetivo antes de produccion.

## Enlaces

- Hugging Face: https://huggingface.co/unilux/whisper-tiny-v2-luxembourgish
- Modelo base: https://huggingface.co/openai/whisper-tiny
- Version anterior: https://huggingface.co/unilux/whisper-tiny-v1-luxembourgish
- Proyecto LuxASR, Universidad de Luxemburgo: https://luxasr.uni.lu/
