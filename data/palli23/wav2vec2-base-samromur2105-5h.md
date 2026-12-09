# palli23/wav2vec2-base-samromur2105-5h

## Resumen

wav2vec2-base-samromur2105-5h es un modelo de reconocimiento automatico del habla (ASR) para islandes, desarrollado por Páll Rúnarsson en el HUMI Laboratory (Language and Voice Laboratory) de la Universidad de Reikiavik. Se trata de un ajuste fino de la arquitectura wav2vec2-base sobre un subconjunto de 5 horas del corpus Samrómur 21.05, y forma parte del conjunto de checkpoints de escalado "samromur-21.05" empleado en el articulo "Scaling Smaller ASR Models Against Multilingual ASR Giants" (en revision para ICASSP 2027).

El modelo aborda el problema clasico de las lenguas de bajos recursos: el islandes dispone de mucho menos material transcrito que lenguas como el ingles, por lo que los sistemas multilingues gigantes no siempre rinden de forma optima. Este checkpoint concreto explora el extremo inferior de la curva de escalado, con solo 5 horas de audio de entrenamiento, lo que permite estudiar como se degrada (o no) un modelo acustico de ~94 millones de parametros cuando los datos son muy escasos.

Es relevante para investigadores que trabajan en ASR de bajos recursos y en estrategias de ajuste fino eficiente, asi como para quien necesite un punto de referencia ligero (0,4 GB de repo) para experimentos de comparacion. La arquitectura es wav2vec2-base, con 94.403.241 parametros y pesos en formato safetensors. No se dispone de informacion publica sobre la longitud de contexto ni sobre resultados de benchmarks en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2-base (transformer encoder sobre representaciones convolucionales de audio) |
| Parametros totales | 94.403.241 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | islandes (is) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors |
| Tarea | reconocimiento automatico del habla (ASR) |
| Datos de entrenamiento | 5 horas del corpus Samrómur 21.05 |
| Tamano del repositorio | 0,4 GB |
| Pipeline declarado | no disponible |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura wav2vec2-base: un extractor de caracteristicas convolucional que convierte la forma de onda de audio en representaciones latentes, seguido de un encoder transformer que produce representaciones contextualizadas, sobre las que se aplica una cabeza de clasificacion CTC para la transcripcion. Con 94,4 millones de parametros, es un modelo acustico compacto, pensado para ajuste fino y despliegue con requisitos de computo moderados.

El entrenamiento se realizo sobre un subconjunto de 5 horas del corpus islandes Samrómur 21.05, dentro de un conjunto de checkpoints de escalado que varia la cantidad de datos para estudiar el efecto del tamano del corpus en la calidad del ASR. La model card no detalla el numero de tokens, la composicion exacta del dataset, ni si se aplicaron tecnicas de regularizacion como SpecAugment o mezcla de habla; tampoco se documenta el uso de RLHF ni de DPO, algo por otra parte poco habitual en modelos ASR. No se han publicado en la informacion disponible innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal u otras).

## Capacidades

- Reconocimiento automatico del habla en islandes: transcripcion de audio a texto con salida CTC.
- Ajuste fino sobre corpus pequenos: el checkpoint esta disenado precisamente para escenarios de bajos recursos (5 horas de audio).
- Modelo acustico base: puede servir como punto de partida para ajustes posteriores con mas datos o para decodificacion con modelos de lenguaje externos.
- No soporta tool calling ni function calling: es un modelo ASR, no un modelo generativo de instrucciones.
- No soporta agentes ni razonamiento multi-paso.
- Capacidad multilingue limitada al islandes; no se documentan otros idiomas.
- No dispone de modo thinking, vision ni audio generativo.

## Casos de uso

- Investigacion en escalado de datos para ASR: comparar este checkpoint de 5 horas con los demas del conjunto samromur-21.05 permite trazar curvas de rendimiento frente a horas de entrenamiento en islandes, un caso de estudio de bajos recursos.
- Transcripcion de audio islandes en prototipos: util para validar pipelines de ASR con un modelo ligero de 0,4 GB antes de invertir en modelos mayores.
- Generacion de transcripciones para anotacion asistida: el modelo puede pre-transcribir grabaciones y reducir el esfuerzo manual de revision en proyectos de corpus islandeses.
- Punto de partida para ajuste fino con datos propios: al ser un checkpoint base pequeno, se puede reentrenar con dominio especifico (por ejemplo, entrevistas o lectura de noticias) usando recursos de GPU modestos.
- Evaluacion comparativa de modelos multilingues frente a especializados: sirve como referencia "pequena y especializada" en estudios que contrastan con modelos multilingues gigantes.
- Docencia y experimentacion en ASR: su tamano y licencia abierta permiten usarlo en practicas de laboratorio sobre decodificacion CTC y extraccion de caracteristicas wav2vec2.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al articulo en revision para ICASSP 2027, pero no incluye cifras de WER ni de otros indicadores.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,4 GB de pesos, con overhead adicional del orden de 1-2 GB segun el tamano del lote y la longitud del audio.
- Cabe holgadamente en cualquier GPU consumer (GTX 1060 6 GB, RTX 3060, RTX 4090) e incluso en CPU para audios cortos.
- GPU recomendadas para ajuste fino: RTX 3090/4090 (24 GB) o A100/H100 si se entrena con lotes grandes o audios largos.
- Opciones de despliegue: transformers (PyTorch) con safetensors; exportacion a ONNX; integracion en pipelines de Hugging Face. No se documenta soporte especifico para vLLM, llama.cpp ni Ollama, que no estan orientados a modelos ASR de este tipo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| wav2vec2-base-samromur2105-5h | 94,4 M | no disponible | islandes | CC BY-SA 4.0 | 5 h de entrenamiento |
| wav2vec2-base (original, Facebook) | ~95 M | no disponible | multilingue (preentrenado) | MIT/Apache (segun version) | Base preentrenada, requiere ajuste fino |
| Whisper small | ~244 M | 30 s de audio | multilingue (incluye islandes) | MIT | Modelo generativo seq2seq, mas pesado |
| Whisper large-v3 | ~1.550 M | 30 s de audio | multilingue | MIT | Referencia de alta calidad, mucho mayor coste |

La comparacion con otros checkpoints del mismo conjunto samromur-21.05 (distintas horas de entrenamiento) seria la mas directa, pero no se dispone de sus especificaciones en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado con solo 5 horas de audio: la cobertura acustica y de vocabulario es limitada, con riesgo de mayor tasa de error en dominios no vistos.
- Especifico de islandes: no debe esperarse un rendimiento aceptable en otras lenguas.
- Riesgo de alucinacion y de transcripciones incorrectas, especialmente con ruido de fondo, acentos no representados o audio de baja calidad.
- Sesgos potenciales derivados de la composicion del corpus Samrómur (posible sobrerrepresentacion de determinados hablantes, edades o registros).
- Licencia CC BY-SA 4.0: permite uso comercial con atribucion, pero obliga a compartir las obras derivadas bajo la misma licencia, lo que puede ser restrictivo en productos propietarios.
- No hay informacion publica sobre cuantizacion, contexto maximo de audio ni latencia, por lo que la planificacion de produccion requiere validacion empirica propia.
- Articulo asociado en revision: los resultados definitivos pueden cambiar respecto a lo que se publique finalmente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/palli23/wav2vec2-base-samromur2105-5h
- Glóð (financiador): https://glod.ai
- Corpus Samrómur: no disponible en la informacion proporcionada
- Articulo "Scaling Smaller ASR Models Against Multilingual ASR Giants" (ICASSP 2027, en revision): no disponible enlace en la informacion proporcionada
