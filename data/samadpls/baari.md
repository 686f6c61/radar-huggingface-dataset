# samadpls/baari

## Resumen

baari (باری, "turno" en urdu) es un modelo de deteccion de fin de turno (end-of-turn detection) para agentes de voz en urdu. Lo desarrolla samadpls y se distribuye como modelo ONNX de 0,1 GB en el repositorio de Hugging Face. Su funcion es decidir, en cada pausa del hablante, si este ha terminado de hablar (responder ahora) o solo esta haciendo una pausa a mitad de frase (seguir escuchando), un problema critico en sistemas de voz conversacionales donde la latencia y los cortes prematuros degradan la experiencia.

El modelo parte de Indic Smart Turn tiny (un encoder Whisper-tiny con attention pooling y un clasificador pequeno, unos 8 millones de parametros) y se afina con 57.182 clips de conversaciones telefonicas reales en urdu del split `train` de IndicVoices, mezclados con 39.925 clips de otros 11 idiomas indios para no perder el conocimiento previo. La entrada es el espectrograma log-mel de Whisper de los ultimos 8 segundos de audio a 16 kHz y la salida es una probabilidad de que el hablante haya terminado.

Su relevancia practica es directa: se integra en Pipecat sustituyendo a Smart Turn con una sola linea de codigo, y en el conjunto de test de 1.588 clips reales alcanza un 77,0% de balanced accuracy en int8, superando a Indic Smart Turn tiny int8 (73,4%) y a Smart Turn v3.2 (63,4%).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder Whisper-tiny con attention pooling y clasificador pequeno (heredada de Indic Smart Turn tiny) |
| Parametros totales | ~8 millones (segun la model card: "8M parameters") |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8 segundos de audio a 16 kHz (espectrograma log-mel de 80 x 800) |
| Tipos de cuantizacion | int8 (por defecto, 8,8 MB) y fp32 (32 MB) |
| Idiomas soportados | urdu (ur); entrenado con mezcla de datos de 11 idiomas indios adicionales |
| Licencia | BSD-2-Clause |
| Formato de pesos | ONNX (`baari-int8.onnx`, `baari-fp32.onnx`) y PyTorch (`baari.pt`) |

## Arquitectura y entrenamiento

El modelo reutiliza la arquitectura de Indic Smart Turn tiny: un encoder Whisper-tiny seguido de attention pooling y un clasificador binario que produce un unico logit. La entrada es `input_features`, un tensor float32 de forma `[batch, 80, 800]` correspondiente al espectrograma log-mel de Whisper de los ultimos 8 segundos de audio a 16 kHz, con relleno de ceros al principio y normalizacion de media cero y varianza unitaria. La salida es `logits` de forma `[batch, 1]`, que en realidad representa la probabilidad de que el hablante haya terminado (por encima de 0,5 significa "responder ahora").

El entrenamiento parte de Indic Smart Turn tiny fp32, cuyos pesos se leyeron de vuelta a PyTorch desde el ONNX original (una reconstruccion que coincide con el archivo ONNX con un error de 6e-6). Se anadieron 57.182 clips de conversaciones en urdu del split `train` de IndicVoices, excluyendo hablantes de test y ambos lados de cada llamada de test, y se mezclaron 39.925 clips del split de entrenamiento de Indic Smart Turn (11 idiomas indios adicionales). En total, 97.107 clips de entrenamiento, de los cuales 17.417 son "unfinished". Las etiquetas se generaron haciendo que un agente LLM leyera la transcripcion de cada llamada en orden y marcara si el hablante habia terminado al final de cada segmento. Cada clip comprende los ultimos 8 segundos de audio que terminan en el segmento, usando los segmentos anteriores del hablante como contexto. El entrenamiento fue de 3 epocas con AdamW, learning rate 2e-5 con warm-up y decaimiento lineal, batch 64 y fp16.

## Capacidades

- Clasificacion binaria de fin de turno: dada una pausa en audio de 16 kHz, devuelve si el hablante ha terminado o sigue hablando.
- Salida probabilistica: `probability()` devuelve un valor entre 0 y 1, ademas de la decision booleana `is_finished()`.
- Integracion directa con Pipecat mediante `LocalSmartTurnAnalyzerV3(smart_turn_model_path=model_path())`, sustituyendo a Smart Turn con una linea.
- Compatibilidad de interfaz con Smart Turn: misma entrada (`input_features`) y misma salida (`logits`) que Smart Turn v3.
- Ejecucion en CPU con ONNX Runtime, con control del numero de hilos (`threads=1` o `4`).
- Soporte de audio float o int16 mono a 16 kHz (requiere remuestreo previo si la fuente es telefonica a 8 kHz).
- Multilingue parcial: el modelo esta especializado en urdu, pero conserva capacidad sobre los 11 idiomas indios presentes en los datos de Indic Smart Turn.
- No dispone de generacion de texto, razonamiento, codigo, vision, tool calling ni modo de pensamiento.

## Casos de uso

- Deteccion de fin de turno en agentes de voz en urdu: en cada pausa del usuario, baari decide si el agente debe responder o seguir escuchando, evitando cortes prematuros en conversaciones telefonicas reales. Es su proposito principal y para el que se entreno con 57.182 clips de IndicVoices.
- Integracion en pipelines de Pipecat: se sustituye el analizador de turno por defecto (`LocalSmartTurnAnalyzerV3`) por baari con una sola linea, manteniendo el resto del pipeline sin cambios y ganando 3,3 puntos de balanced accuracy sobre Indic Smart Turn tiny int8.
- Atencion al cliente telefonica automatizada: el modelo procesa audio de 8 kHz remuestreado a 16 kHz (por ejemplo con `soxr.resample(audio, 8000, 16000)`) y decide en 12 ms con 4 hilos si el cliente ha terminado, lo que permite respuestas mas naturales en lineas de soporte en urdu.
- Despliegue en servidores de alta concurrencia: con `threads=1` y la version int8 (8,8 MB), el modelo consume muy poca CPU y memoria, adecuado para granjas de servidores que atienden muchas llamadas simultaneas.
- Ejecucion en dispositivos de borde o moviles: la version int8 de 8,8 MB y 36 ms por llamada en un solo hilo de un Apple M3 Pro permite ejecutar la deteccion de turno en local sin GPU.
- Filtrado de pausas en sistemas de transcripcion y diarizacion: el modelo puede usarse para segmentar audio de conversaciones en urdu en turnos reales frente a pausas internas, aprovechando su entrenamiento con etiquetas generadas por un LLM sobre transcripciones.
- Evaluacion comparativa de analizadores de turno: el repositorio incluye `metrics.json` con el registro de entrenamiento y las puntuaciones de dev y test por epoca, util para reproducir y comparar frente a Smart Turn v3.2 o Indic Smart Turn.

## Benchmarks y rendimiento

Conjunto de test: 1.588 clips de conversaciones telefonicas reales en urdu del split `valid` de IndicVoices (1.470 terminados, 118 con pausa a mitad de frase). Evaluado en CPU de un MacBook Pro (M3 Pro) con la preparacion de audio de Pipecat.

| Modelo | Balanced accuracy (IC 95%) | Espera si no ha terminado | Responde si ha terminado |
|---|---|---|---|
| baari int8 (por defecto) | 77,0% (72,9-81,0) | 62,7% | 91,4% |
| baari fp32 | 76,8% (72,4-80,7) | 63,6% | 89,9% |
| Indic Smart Turn tiny (int8) | 73,4% (69,0-77,8) | 61,0% | 85,9% |
| Indic Smart Turn base (fp32) | 70,9% (66,5-75,4) | 47,5% | 94,4% |
| Indic Smart Turn tiny (fp32) | 70,0% (65,8-74,4) | 51,7% | 88,4% |
| Smart Turn v3.2 (CPU, int8) | 63,4% (58,8-68,1) | 57,6% | 69,2% |
| Smart Turn v3.2 (GPU, fp32) | 58,8% (54,8-63,0) | 76,3% | 41,3% |
| PuristanLabs1/urdu-turn-v2 | 51,8% (48,4-55,4) | 16,9% | 86,7% |

Notas del autor: la balanced accuracy de int8 depende de la CPU; baari int8 obtiene 77,0% en Arm (Apple) y 74,9% en x86 (Intel y AMD, lo habitual en servidores), mientras que fp32 obtiene 76,8% en ambos. Sobre los mismos clips, baari fp32 supera a Indic Smart Turn tiny int8 en 3,3 puntos (bootstrap emparejado, IC 95% +0,3 a +6,4) y a su punto de partida Indic Smart Turn tiny fp32 en 6,7 puntos (+3,8 a +10,0).

Latencia por llamada (incluida la preparacion de audio, CPU de MacBook Pro M3 Pro):

| Archivo | 1 hilo | 4 hilos |
|---|---|---|
| int8 (por defecto) | 36 ms | 12 ms |
| fp32 (`TurnDetector(precision="fp32")`) | 77 ms | 23 ms |

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; el modelo corre en CPU con ONNX Runtime. El archivo int8 ocupa 8,8 MB y el fp32 32 MB.
- GPU recomendadas: no aplica; no se documenta uso de GPU. El autor evalua en CPU (MacBook Pro M3 Pro).
- Cabe en cualquier consumer GPU y en cualquier CPU moderna, incluso en dispositivos de borde, por el tamano de 8,8 MB en int8.
- Opciones de despliegue: ONNX Runtime (via el paquete `baari` en PyPI), integracion en Pipecat con `LocalSmartTurnAnalyzerV3`, y uso directo de los archivos `.onnx` en cualquier runtime compatible con ONNX.
- Latencia y throughput estimados: 36 ms con 1 hilo y 12 ms con 4 hilos en int8; 77 ms y 23 ms respectivamente en fp32. El autor recomienda 1 hilo en servidores que atienden muchas llamadas a la vez.
- Requisito de audio: 16 kHz mono; si la fuente es telefonica a 8 kHz, remuestrear antes (por ejemplo `soxr.resample(audio, 8000, 16000)`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Balanced accuracy (test urdu) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| baari int8 | ~8 M | 8 s de audio | 77,0% | BSD-2-Clause | ONNX + PyPI + Hugging Face |
| Indic Smart Turn tiny (int8) | ~8 M | 8 s de audio | 73,4% | no disponible en la informacion | ONNX |
| Indic Smart Turn base (fp32) | no disponible | 8 s de audio | 70,9% | no disponible en la informacion | ONNX |
| Smart Turn v3.2 (CPU, int8) | no disponible | 8 s de audio | 63,4% | no disponible en la informacion | repo pipecat-ai/smart-turn |
| PuristanLabs1/urdu-turn-v2 | no disponible | no disponible | 51,8% | no disponible en la informacion | Hugging Face |

La comparativa se limita a la tarea de deteccion de fin de turno; no se dispone de datos de parametros ni licencia de las alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado en urdu; su rendimiento en otros idiomas no esta documentado, aunque conserva datos de 11 idiomas indios del entrenamiento base.
- La balanced accuracy de la version int8 depende de la arquitectura de CPU: 77,0% en Arm y 74,9% en x86. Si el despliegue es en servidores x86, conviene validar el impacto o usar fp32 (76,8% estable).
- La tasa de acierto cuando el hablante no ha terminado es del 62,7% (int8), es decir, en torno a un 37% de las pausas a mitad de frase se clasifican como fin de turno, lo que puede provocar interrupciones.
- El conjunto de test tiene un fuerte desbalance (1.470 terminados frente a 118 en pausa), por lo que la accuracy simple no es una metrica fiable; el autor recomienda usar balanced accuracy.
- El modelo requiere audio a 16 kHz; no remuestrear audio telefonico de 8 kHz degrada la entrada.
- Riesgo de alucinacion no aplica (no genera texto), pero si hay riesgo de falsos positivos y falsos negativos en la deteccion de turno.
- La licencia BSD-2-Clause permite uso comercial con atribucion; no se documentan restricciones adicionales.
- No se documentan sesgos especificos mas alla de los derivados de los datos de IndicVoices (conversaciones telefonicas reales en urdu).

## Enlaces

- Hugging Face: https://huggingface.co/samadpls/baari
- Repositorio GitHub: https://github.com/samadpls/baari-urdu-turn-detector
- Paquete PyPI: https://pypi.org/project/baari/
- Smart Turn (Pipecat): https://github.com/pipecat-ai/smart-turn
- Pipecat: https://github.com/pipecat-ai/pipecat
- Prompt de etiquetado: https://github.com/samadpls/baari-urdu-turn-detector/blob/main/prompts/label.md
- Dataset IndicVoices: https://huggingface.co/datasets/ai4bharat/IndicVoices
- Dataset indic-smart-turn-data: https://huggingface.co/datasets/adimyth/indic-smart-turn-data
- Modelo base: https://huggingface.co/adimyth/indic-smart-turn
- Web del autor: https://samadpls.com
