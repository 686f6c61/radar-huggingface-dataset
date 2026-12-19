# yuvidhepe/t3-voice-julia1

## Resumen

T3 Voice Julia1 es un clasificador de intenciones (text-classification) derivado de SupersonicLabs/Julia-1 (144M parametros) y ajustado por el usuario yuvidhepe sobre el dataset T3 Voice Commands. Su funcion es decidir si una frase corta en ingles corresponde a un comando de voz ("switch to opus", "show the terminal") o debe pasar sin modificaciones al agente de codigo. Se integra en t3-voice, una capa de voz local para T3 Code.

El modelo se distribuye en formato ONNX (encoder_fp32.onnx) junto con cabezales en heads.npz y tokenizador, y esta pensado para ejecutarse en CPU sin PyTorch: aproximadamente 40 ms por turno con 8 hilos. El umbral de decision es muy alto (0,999814) de forma deliberada, priorizando evitar falsos positivos sobre perder comandos.

Es relevante porque ilustra un patron de despliegue muy concreto: un modelo pequeno de 144M parametros, cuantizado/exportado a ONNX, con inferencia local en CPU, orientado a una tarea acotada de enrutamiento de comandos en lugar de generacion abierta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Basada en SupersonicLabs/Julia-1 (etiqueta mmbert en la model card); encoder transformer para clasificacion de texto |
| Parametros totales | 144.292.870 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la model card limita el uso a turnos de 12 palabras o menos) |
| Tipos de cuantizacion | No disponible (se distribuye encoder_fp32.onnx en FP32) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (encoder_fp32.onnx), heads.npz, tokenizador |
| Libreria de inferencia | onnxruntime |
| Tamano del repositorio | 1,2 GB |
| Pipeline | text-classification |
| Modelo base | SupersonicLabs/Julia-1 |

## Arquitectura y entrenamiento

El modelo parte de SupersonicLabs/Julia-1, un modelo de 144M parametros etiquetado como mmbert en la model card, y se ajusta como clasificador de texto para deteccion de comandos de voz con 17 posibles salidas (una de ellas "none", es decir, no es un comando). La inferencia se realiza con el encoder exportado a ONNX en precision FP32 y cabezales almacenados en un archivo NPZ, de modo que el despliegue requiere unicamente numpy, onnxruntime y tokenizers, sin torch.

El ajuste se realizo sobre el dataset yuvidhepe/t3-voice-commands, compuesto por frases sinteticas en ingles (no grabaciones de hablantes reales). La model card indica que el umbral de decision se fija en 0,999814, muy alto, para minimizar disparos erroneos: un comando perdido sigue llegando al agente, pero un comando falso ejecuta una accion no deseada. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Clasificacion de intenciones en ingles para comandos de voz o texto corto, con 17 etiquetas posibles.
- Deteccion de comandos frente a texto libre: devuelve la etiqueta "none" cuando la frase no es un comando.
- Extraccion de argumento asociado al comando (por ejemplo, "switch to opus" devuelve change_model con argumento claude-opus-4-1).
- Ejecucion local en CPU con onnxruntime, sin dependencia de GPU ni de PyTorch.
- Inferencia de baja latencia: aproximadamente 40 ms por turno con 8 hilos.
- No soporta generacion de texto, razonamiento abierto, codigo, matematicas, vision ni tool calling general; su alcance es exclusivamente la clasificacion de comandos.

## Casos de uso

- Enrutamiento de comandos en asistentes de voz locales: el modelo recibe la transcripcion de una frase corta y decide si debe interpretarse como comando ("show the terminal") o pasar al agente de codigo como consulta normal. Es adecuado por su latencia de 40 ms en CPU y su umbral conservador.
- Integracion en T3 Code como capa de voz: permite controlar la interfaz mediante ordenes habladas sin enviar audio ni texto a servicios externos, ya que la inferencia es local con ONNX.
- Automatizacion de escritorio o IDE por voz: comandos como cambiar de modelo o abrir la terminal se traducen a acciones concretas mediante la etiqueta y el argumento devueltos por el modelo.
- Filtrado previo en pipelines de agentes: antes de invocar un agente costoso, el clasificador descarta o etiqueta frases que son comandos de control, evitando gasto innecesario de tokens en el agente.
- Prototipos de interfaces manos libres en entornos con recursos limitados: al ejecutarse en CPU con 144M parametros y ONNX, cabe en portatiles y equipos sin GPU.
- Evaluacion de sistemas de reconocimiento de voz: el modelo sirve como componente de deteccion de intencion sobre transcripciones (la model card reporta resultados tanto sobre texto tecleado como sobre speech-to-text).
- Control de aplicaciones con confirmacion y deshacer: dado que el modelo puede dispararse por error en torno a 1-2 de cada 100 frases normales, encaja en flujos donde el usuario puede revertir la accion.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index y la model card (no verificados de forma independiente):

| Tarea | Dataset / split | Metrica | Valor |
|---|---|---|---|
| Voice command detection | T3 Voice Commands, test_locked_v2 (clean text) | Recall (umbral 0,999814) | 0,9206 |

Resultados adicionales reportados en la model card sobre un conjunto de test de 427 turnos escrito por otro autor:

| Entrada | Comandos detectados | Disparos erroneos |
|---|---|---|
| Texto tecleado | 92,1% | 1,3% |
| Speech to text | 91,0% | 2,1% |

La model card indica que la mayoria de los fallos son respuestas cortas como "nope" o "yeah"; excluyendolas, la deteccion de comandos alcanza el 96,3%. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica para inferencia en CPU; el modelo se distribuye en ONNX FP32 y el repositorio ocupa 1,2 GB.
- GPU recomendadas: no disponibles ni necesarias; el autor indica ejecucion en CPU.
- Cabe en GPU consumer: si, aunque no es el escenario previsto; con 144M parametros en FP32 el peso del encoder es del orden de cientos de MB.
- Opciones de despliegue: onnxruntime (libreria principal), con numpy y tokenizers; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato y tarea.
- Latencia y throughput estimados: aproximadamente 40 ms por turno en CPU con 8 hilos, segun la model card.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. Como referencia estructural, el propio modelo base SupersonicLabs/Julia-1 (144M parametros) es el punto de partida, pero no se dispone de metricas de terceros para una comparativa cuantitativa.

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| t3-voice-julia1 | 144.292.870 | No disponible | Clasificacion de comandos de voz (17 etiquetas) | Apache-2.0 | Hugging Face (ONNX) |
| SupersonicLabs/Julia-1 | 144M | No disponible | Modelo base | Apache-2.0 | Hugging Face |
| Alternativas de clasificacion de intenciones | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Solo ingles: no se ha entrenado ni evaluado en otros idiomas.
- Turnos de 12 palabras o menos: frases mas largas quedan fuera del ambito previsto.
- Falsos positivos: la model card advierte de aproximadamente 1 a 2 disparos erroneos por cada 100 frases normales; se recomienda ofrecer al usuario una accion de deshacer.
- Entrenamiento con frases sinteticas, no con hablantes reales, lo que puede reducir la generalizacion a vocabulario y acentos reales.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si existe riesgo de clasificacion erronea (comando falso o comando perdido).
- Restricciones de licencia: Apache-2.0, igual que el modelo base; permite uso comercial con las obligaciones habituales de atribucion y aviso de licencia.
- Caveat para produccion: el umbral de 0,999814 es muy alto y prioriza precision sobre recall; si el caso de uso exige capturar mas comandos, habra que recalibrar el umbral y asumir mas falsos positivos.
- El modelo no genera texto ni ejecuta acciones: solo devuelve etiqueta y argumento, por lo que la logica de ejecucion y validacion debe implementarse aparte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yuvidhepe/t3-voice-julia1
- Modelo base: https://huggingface.co/SupersonicLabs/Julia-1
- Dataset: https://huggingface.co/datasets/yuvidhepe/t3-voice-commands
- Demo Space: https://huggingface.co/spaces/yuvidhepe/t3-voice-demo
