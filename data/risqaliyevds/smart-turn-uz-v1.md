# risqaliyevds/smart-turn-uz-v1

## Resumen

smart-turn-uz-v1 es un clasificador de audio de 8 millones de parametros disenado para detectar el final de turno (end-of-turn) en llamadas telefonicas en uzbeko. Lo desarrolla el usuario risqaliyevds como un fine-tune adicional de gurinbaev/smart-turn-uz, que a su vez deriva de pipecat-ai/smart-turn-v3 (v3.2). El modelo recibe los ultimos 8 segundos del audio del interlocutor y devuelve la probabilidad de que su turno haya terminado, resolviendo el problema clasico de los agentes de voz: decidir si una pausa de 0,2 s implica que el hablante ha acabado o si va a continuar.

La relevancia practica reside en que los agentes de voz en telefonia necesitan decidir con rapidez y fiabilidad cuando responder, y los detectores genericos entrenados en ingles rinden peor en lenguas como el uzbeko. Este modelo se ha ajustado sobre un conjunto privado mas amplio de llamadas telefonicas uzbecas con etiquetado automatico, manteniendo la arquitectura, el tamano y la velocidad del modelo base. Se distribuye en PyTorch y ONNX, con una latencia de unos 65 ms por peticion en un solo hilo de CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de Whisper tiny (80 bandas mel, ventana de 8 s) mas cabeza clasificadora binaria |
| Parametros totales | 8 millones (aproximadamente) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8 segundos de audio (ventana fija; audio mas corto se rellena con ceros a la izquierda) |
| Tipos de cuantizacion | no disponible (se distribuyen pesos PyTorch y ONNX en float32) |
| Idiomas soportados | uz (uzbeko), ru (ruso) |
| Licencia | BSD-2-Clause |
| Formato de pesos | PyTorch `state_dict` (`.pt`) y ONNX (`.onnx`); el ONNX recibe `input_features` float32 `[batch, 80, 800]` y devuelve `logits` `[batch]` |
| Tamano del repositorio | 0,1 GB |
| Pipeline | audio-classification |
| Libreria | onnx |

## Arquitectura y entrenamiento

El modelo reutiliza sin cambios la arquitectura de smart-turn-v3: un encoder de Whisper tiny que procesa caracteristicas log-mel de 80 bandas sobre una ventana de 8 segundos, seguido de una cabeza clasificadora que emite un logit. La salida se convierte en probabilidad mediante sigmoide. En la version ONNX, la extraccion de caracteristicas se realiza fuera del grafo (a diferencia del grafo de audio crudo de smart-turn-uz), lo que exige calcular las caracteristicas log-mel con `smart_turn.py` antes de la inferencia.

El entrenamiento parte de los pesos publicados de smart-turn-uz.pt y aplica un fine-tune adicional sobre un conjunto privado de llamadas telefonicas uzbecas. Las etiquetas son automaticas: un punto de decision es una pausa de 0,2 s en el habla de un interlocutor, y la etiqueta es `end` si el siguiente en hablar es el otro participante o `continue` si el mismo hablante prosigue poco despues. Se excluyen casos ambiguos como solapamientos de voz y backchannels cortos. La mayoria de las llamadas de entrenamiento son grabaciones mono; para cada hablante se sustituye el habla del otro por ruido de linea, imitando un lado de la linea telefonica. El resto son grabaciones reales de dos canales. Se usan pausas tanto del operador como del cliente. La configuracion de entrenamiento indicada es 3 epocas, batch de 64, optimizador AdamW con weight decay 0,01 y learning rate 5e-5 con warm-up.

## Capacidades

- Deteccion binaria de final de turno: devuelve la probabilidad de que el turno del hablante haya terminado.
- Procesamiento de audio telefonico en uzbeko y ruso.
- Entrada de 8 segundos mono a 16 kHz en float32 en el rango [-1, 1]; audio mas corto se rellena con ceros a la izquierda.
- Compatibilidad con audio telefonico de 8 kHz (reescalado a 16 kHz) y con audio de banda ancha (filtrado paso bajo previo a la banda telefonica).
- Inferencia en PyTorch y en ONNX Runtime con CPUExecutionProvider; el ONNX coincide con PyTorch con un error inferior a 5e-7 en probabilidad.
- No soporta generacion de texto, tool calling, agentes ni razonamiento multi-paso: es un clasificador de audio, no un modelo generativo.

## Casos de uso

- Agentes de voz en telefonia: el modelo decide si el cliente ha terminado de hablar antes de que el agente sintetice respuesta, evitando interrupciones prematuras. Su ventana de 8 s y su latencia de 65 ms en CPU lo hacen apto para bucles en tiempo real.
- Atencion al cliente automatizada en uzbeko: integrado en un pipeline de ASR mas LLM mas TTS, actua como componente de turn-taking para conversaciones multi-turno donde el reconocedor necesita saber cuando cerrar el turno.
- Enrutamiento de llamadas en call centers: al detectar pausas finales con umbrales ajustados (por ejemplo 0,74 o 0,84), el sistema puede transferir la llamada o activar un menu sin esperar silencios largos.
- Sistemas IVR con reconocimiento de habla: el detector permite cortar la grabacion de la respuesta del usuario en el momento adecuado, reduciendo la latencia percibida y el coste de transcripcion.
- Evaluacion de calidad de grabaciones telefonicas: el modelo puede puntuar segmentos de audio para analizar patrones de pausa y solapamiento en llamadas reales de operador y cliente.
- Investigacion en procesamiento de voz para lenguas de bajos recursos: sirve como referencia para adaptar detectores de turno a uzbeko y ruso, y como base para experimentos de mezcla de pesos (los archivos mix50 y mix25 permiten interpolar entre este modelo y smart-turn-uz).
- Filtrado previo en pipelines de transcripcion: descartar segmentos que no corresponden a final de turno antes de invocar un ASR mas costoso.

## Benchmarks y rendimiento

Los resultados publicados se refieren a llamadas telefonicas propias retenidas, nunca usadas en entrenamiento ni en la seleccion del checkpoint:

| Metrica | Valor | Notas |
|---|---|---|
| AUC en test propio | 0,900 | Mayoritariamente grabaciones mono con ruido de linea inyectado |
| AUC en subconjunto de dos canales | 0,902 | Solo llamadas reales de dos canales |
| AUC en test del modelo base | 0,800 | Medicion independiente; smart-turn-uz obtiene 0,822 |
| Finales de turno detectados con 5 % de falsos positivos | 50 % | Umbral 0,84 |
| Finales de turno detectados con 10 % de falsos positivos | 66 % | Umbral 0,74 |
| Latencia por peticion | ~65 ms | Un hilo de CPU, PyTorch |
| Diferencia ONNX frente a PyTorch | < 5e-7 | En probabilidad |

Los archivos experimentales mix50 y mix25 alcanzan AUC 0,895 y 0,870 respectivamente en las llamadas de dos canales del test propio, frente a 0,902 del modelo principal. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) porque el modelo no es generativo.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 8 millones de parametros en float32 el modelo ocupa del orden de decenas de MB, por lo que cabe en cualquier GPU consumer y en CPU.
- GPU recomendadas: no se especifican; el modelo esta pensado para ejecucion en CPU (ONNX Runtime con CPUExecutionProvider) y no requiere GPU.
- Cabe en GPU consumer: si, practicamente en cualquier tarjeta, aunque el caso de uso declarado es CPU.
- Opciones de despliegue: PyTorch (`smart_turn.py` con `SmartTurn` y `state_dict`), ONNX Runtime; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un clasificador de audio.
- Latencia y throughput: aproximadamente 65 ms por peticion en un solo hilo de CPU en PyTorch, igual que el modelo base. El throughput no se ha publicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | AUC en test propio | AUC en test del base | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| smart-turn-uz-v1 (este modelo) | ~8 M | 8 s de audio | 0,900 | 0,800 | BSD-2-Clause | Hugging Face, PyTorch y ONNX |
| gurinbaev/smart-turn-uz | ~8 M | 8 s de audio | no disponible | 0,822 | no disponible | Hugging Face, PyTorch |
| pipecat-ai/smart-turn-v3 (v3.2) | ~8 M | 8 s de audio | no disponible | no disponible | no disponible | Hugging Face |

El autor advierte explicitamente de que este modelo no ha demostrado ser mejor que smart-turn-uz: en el test del modelo base obtiene 0,800 frente a 0,822, y en el test propio del modelo nuevo la comparacion no se ha publicado de forma equitativa. La recomendacion del autor es probar ambos sobre llamadas propias antes de elegir.

## Limitaciones y advertencias

- El modelo no ha demostrado superioridad sobre su modelo base; en el test de smart-turn-uz rinde peor (0,800 frente a 0,822).
- Los umbrales de decision difieren de los del modelo base: no se debe reutilizar 0,7 sin validar sobre llamadas propias.
- Las etiquetas de entrenamiento son automaticas, no revisadas manualmente, lo que introduce ruido en la supervision.
- La mayor parte de los datos de entrenamiento y test son grabaciones mono con ruido de linea inyectado; el rendimiento en llamadas reales de dos canales puede diferir.
- Solo cubre uzbeko y ruso; no hay evidencia de rendimiento en otras lenguas.
- Requiere alimentar unicamente el canal del interlocutor y respetar el formato (mono, 16 kHz, float32 en [-1, 1]); audio de 8 kHz debe reescalarse y el de banda ancha filtrarse paso bajo antes.
- La version ONNX no incluye la extraccion de caracteristicas en el grafo, por lo que es obligatorio calcular las caracteristicas log-mel con `smart_turn.py`.
- Licencia BSD-2-Clause: permisiva para uso comercial, con obligacion de conservar el aviso de copyright y la clausula de exencion de responsabilidad.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de clasificacion erronea en pausas ambiguas, solapamientos y backchannels, casos que el entrenamiento excluye deliberadamente.
- Los archivos mix50 y mix25 son experimentales y no se han evaluado en el test del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/risqaliyevds/smart-turn-uz-v1
- Modelo base: https://huggingface.co/gurinbaev/smart-turn-uz
- Modelo original: https://huggingface.co/pipecat-ai/smart-turn-v3
