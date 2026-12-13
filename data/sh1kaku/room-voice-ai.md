# sh1kaku/room-voice-ai

## Resumen

RooM Voice AI es un conjunto de pesos preentrenados publicado por el desarrollador independiente sh1kaku dentro del sistema RooM Voice AI, un asistente empresarial para reuniones y llamadas de voz. El repositorio no contiene un unico modelo generativo, sino varios checkpoints especializados: un modelo de comprension del lenguaje natural para vietnamita basado en PhoBERT-v2 con dos cabezas (clasificacion de intencion y etiquetado de entidades BIO), y uno o varios modelos de deteccion de palabra de activacion (wake-word) basados en OpenWakeWord. Todos se distribuyen en formato ONNX cuantizado a INT8 y estan disenados para ejecutarse en CPU con AVX2 en tiempo real, sin uso de VRAM.

La relevancia del proyecto esta en su enfoque de despliegue: frente a asistentes de voz que dependen de LLM en GPU, aqui se apuesta por modelos pequenos y deterministas que resuelven tareas acotadas de un dominio concreto (reuniones tecnicas en vietnamita) con latencias de milisegundos y un consumo de memoria minimo. El checkpoint NLU ocupa 128 MB y declara una latencia de hasta 35 ms por inferencia; el detector de wake-word ocupa 644 KB y procesa cada trama de 32 ms en 3,5 ms o menos.

El modelo esta orientado exclusivamente al idioma vietnamita, se publica bajo licencia MIT y su pipeline declarado en Hugging Face es text-classification. No es un modelo de proposito general: es un componente de un sistema mayor, por lo que su evaluacion debe hacerse en el contexto de esa arquitectura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PhoBERT-v2 (transformer encoder) con doble cabeza: Softmax de intencion y clasificacion lineal de secuencia BIO; wake-word con Depthwise Separable Conv + Conformer |
| Parametros totales | no disponible (el checkpoint NLU pesa 128 MB en INT8; el de wake-word, 644 KB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ONNX INT8 |
| Idiomas soportados | vietnamita (vi) |
| Licencia | MIT |
| Formato de pesos | ONNX (INT8); tokenizer BPE de PhoBERT en `tokenizer/` (vocab.txt, bpe.codes, configs) |

## Arquitectura y entrenamiento

El modulo NLU parte de `vinai/phobert-base-v2` y anade dos cabezas sobre la representacion del encoder: una capa Softmax para clasificar la intencion del turno de dialogo en seis clases empresariales (resumen de reunion, consulta de conocimiento de proyecto, asignacion de tareas, programacion de seguimiento, explicacion de conceptos tecnicos y charla o aclaracion) y una cabeza lineal de etiquetado de secuencias con esquema BIO de 11 etiquetas que extrae personas, fechas y horas, tareas, temas y herramientas tecnicas. Ambas tareas se optimizan de forma conjunta con una perdida ponderada al 50 % para cada cabeza, de modo que una sola pasada hacia delante produce intencion y entidades.

El modulo de wake-word emplea una arquitectura de convolucion separable en profundidad combinada con un bloque Conformer sobre espectrogramas Log-Mel de 80 canales extraidos de audio PCM mono a 16 kHz, con tramas de 32 ms (512 muestras) y un buffer circular deslizante de 1,5 segundos (24 000 muestras). La deteccion aplica suavizado de la posterior temporal con media movil sobre cuatro tramas, histeresis de doble umbral (0,75 para activacion y 0,40 para reinicio) y un bloqueo refractario de 2 segundos para evitar activaciones duplicadas. Las palabras de activacion objetivo son variantes de "AI Star Light", "Star Light oi", "AI Tro ly" y "Hey Star Light".

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Clasificacion de intencion en seis clases de reunion empresarial en vietnamita.
- Etiquetado de entidades tipo BIO para personas, marcas temporales, tareas, temas y herramientas tecnicas (Jira, gRPC, Git, Docker, etc.).
- Inferencia conjunta de intencion y entidades en una sola pasada.
- Deteccion de palabra de activacion en audio en tiempo real con umbrales configurables.
- Procesamiento de audio PCM mono a 16 kHz con ventanas de 32 ms.
- Ejecucion en CPU con AVX2 multihilo, sin GPU.
- Preprocesado de texto con segmentacion de palabras vietnamitas mediante PyVi.
- No se documentan capacidades de generacion de texto, codigo, matematicas, vision, audio generativo, tool calling ni razonamiento multi-paso.

## Casos de uso

- Enrutado de comandos en un asistente de reuniones: el modelo clasifica cada intervencion del usuario en una de las seis intenciones y dirige la peticion al modulo correspondiente (resumen, consulta de documentacion, asignacion de tareas), con 35 ms de latencia maxima en CPU.
- Extraccion de action items en actas: la cabeza BIO identifica la persona asignada, la tarea y la fecha limite en frases como la del ejemplo de la model card, lo que permite generar listas de tareas estructuradas sin intervencion manual.
- Deteccion de la palabra de activacion en salas de reunion: el checkpoint OpenWakeWord escucha de forma continua con menos de 30 MB de RAM y 0 MB de VRAM, lo que permite desplegarlo en equipos de sala sin GPU.
- Integracion en sistemas de transcripcion de reuniones: tras la transcripcion, el modulo NLU anota cada turno con intencion y entidades para construir resumenes y seguimientos automaticos.
- Asistente de consulta de conocimiento de proyecto: la intencion `Query_Project_Knowledge` permite desviar preguntas sobre arquitectura de microservicios o documentacion interna hacia un motor de busqueda o un LLM externo.
- Programacion de reuniones de seguimiento: la intencion `Schedule_Followup` junto con las entidades `B-TIME` y `B-PER` alimenta un flujo que crea el evento en el calendario con los participantes y la fecha extraidos.
- Despliegue en entornos con hardware limitado: al ejecutarse solo en CPU con ONNX Runtime, encaja en mini-PC, portatiles o servidores sin acelerador para procesar audio de sala de forma local y con baja latencia.
- Filtrado previo en pipelines de voz: el detector de wake-word actua como puerta de bajo coste que evita enviar audio innecesario a modulos mas pesados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente declara cifras de latencia y recursos: hasta 35 ms por inferencia para el checkpoint NLU y hasta 3,5 ms por trama para el wake-word en un Intel Core i7, con menos de 30 MB de RAM y 0 MB de VRAM en el segundo caso.

## Requisitos de hardware

- VRAM: 0 MB; ambos checkpoints estan disenados para inferencia exclusiva en CPU.
- RAM: menos de 30 MB para el detector de wake-word; el checkpoint NLU de 128 MB requiere adicionalmente la memoria del runtime de ONNX y del tokenizer.
- CPU: se requiere soporte AVX2 y ejecucion multihilo; la model card cita un Intel Core i7 como referencia de las latencias declaradas.
- GPU: no necesaria ni soportada de forma nativa en la configuracion descrita (`CPUExecutionProvider`).
- Cabe en cualquier equipo de consumo actual, incluidos mini-PC y portatiles, siempre que la CPU tenga AVX2.
- Despliegue: ONNX Runtime con `CPUExecutionProvider`; dependencias declaradas `onnxruntime`, `numpy`, `transformers`, `pyvi` y `huggingface_hub`.
- Latencia: hasta 35 ms por inferencia NLU y hasta 3,5 ms por trama de 32 ms en wake-word; no se documenta throughput agregado.

## Comparativa con modelos similares

| Modelo | Tipo | Idioma | Formato | Licencia | Contexto | Rendimiento |
|---|---|---|---|---|---|---|
| sh1kaku/room-voice-ai (NLU) | PhoBERT-v2 con doble cabeza | vi | ONNX INT8 | MIT | no disponible | hasta 35 ms en CPU |
| vinai/phobert-base-v2 | Encoder base sin cabezas de tarea | vi | safetensors | MIT | 256 tokens | no disponible |
| Modelos de clasificacion de intenciones genericos (p. ej. mBERT fine-tuned) | Encoder multilingue | multi | safetensors, ONNX | variable | 512 tokens | no disponible |
| OpenWakeWord (modelos oficiales) | Detector de wake-word | en | ONNX/tflite | Apache 2.0 | no aplica | no disponible |

La comparacion con alternativas genericas es limitada porque el modelo esta especializado en un dominio y un idioma concretos; no se dispone de resultados comparativos publicados.

## Limitaciones y advertencias

- El modelo solo soporta vietnamita; no se ha validado su comportamiento en otros idiomas.
- La taxonomia de intenciones esta cerrada a seis clases de reunion empresarial; cualquier peticion fuera de ese conjunto caera probablemente en `Chitchat_Clarification` o se clasificara de forma incorrecta.
- No es un modelo generativo: no produce texto, codigo ni resumenes; solo etiqueta intencion y entidades.
- No se documentan datos de entrenamiento, tamanos de dataset ni evaluacion de sesgos, por lo que el riesgo de sesgo y de alucinacion en la clasificacion no puede cuantificarse.
- La latencia declarada depende del hardware (Intel Core i7 con AVX2); en CPUs sin AVX2 o con menos nucleos puede degradarse.
- El detector de wake-word puede producir falsos positivos o negativos segun ruido ambiental; los umbrales y el bloqueo refractario son parametros fijos en la configuracion descrita.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantias ni soporte documentado.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica una validacion externa practicamente nula.
- El proyecto depende de la segmentacion de palabras con PyVi, cuyo mantenimiento y calidad condicionan el rendimiento del tokenizer.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sh1kaku/room-voice-ai
- Repositorio GitHub: https://github.com/sh1kaku59/room-voice-ai
- Preprint en Zenodo: https://zenodo.org/records/22761612
- DOI: https://doi.org/10.5281/zenodo.22761612
- Licencia en GitHub: https://github.com/sh1kaku59/room-voice-ai/blob/main/LICENSE
- ONNX Runtime: https://onnxruntime.ai/
- Modelo base PhoBERT-v2: https://huggingface.co/vinai/phobert-base-v2
