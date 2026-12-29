# zerodram/DeepSeek-V4-Flash-0731-ZeroDRAM

## Resumen

DeepSeek-V4-Flash-0731-ZeroDRAM es una recompresion con perdida del modelo MoE deepseek-ai/DeepSeek-V4-Flash-0731, publicada por el usuario zerodram el 24 de diciembre de 2026. El objetivo es reducir el peso en disco de 167 GB a 114 GB y permitir la inferencia de un modelo de 284.000 millones de parametros en tan solo 4 GB de memoria, sin GPU, descargando los expertos desde SSD bajo demanda. Como el modelo activa solo 258 de sus 11.008 expertos por token (aproximadamente el 3 % del total), la mayor parte de los pesos puede permanecer en disco.

No son los pesos originales: los tensores se redondearon y se reajustaron con el compresor de ZeroDRAM, por lo que las respuestas divergen ligeramente del original (divergencia KL de 0,064 en textos de evaluacion y 83,1 % frente al 84,9 % del original en 498 preguntas de MMLU sin modo pensamiento). El formato es propietario (`deepseek-v4-flash.zdram`) y funciona exclusivamente con el runtime ZeroDRAM (version 3.0 o superior), no con llama.cpp, Transformers ni vLLM. Es relevante para quienes quieran ejecutar modelos frontera MoE en equipos con poca RAM o sin GPU, al precio de una latencia dominada por la velocidad del SSD.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (estimado a partir de base_model DeepSeek-V4-Flash-0731; no detallado en la model card) |
| Parametros totales | 284.000 millones |
| Parametros activos | 258 expertos de 11.008 por token (aprox. 3 % del modelo) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Recompresion propietaria ZeroDRAM con redondeo y reajuste de pesos (archivo unico de 114 GB, frente a 167 GB del original) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | MIT |
| Formato de pesos | `.zdram` (formato propietario; solo compatible con ZeroDRAM >= 3.0) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Mixture-of-Experts del checkpoint original deepseek-ai/DeepSeek-V4-Flash-0731: 284.000 millones de parametros totales repartidos en 11.008 expertos, de los que cada token selecciona 258 (aproximadamente el 3 %). Sobre esa base, zerodram aplico el compresor del proyecto ZeroDRAM (directorio `large` del repositorio), que redondea y reajusta los tensores para reducir el tamano en un 32 % (de 167 GB a 114 GB). No se documentan en la informacion disponible datos sobre tokens de entrenamiento, composicion del dataset, RLHF/DPO ni innovaciones de atencion especificas; el trabajo es exclusivamente de compresion y empaquetado, no de entrenamiento adicional.

El mecanismo de ejecucion es un offload por capas a disco: 3,3 GB de pesos permanecen siempre en memoria (lo compartido por todos los tokens) y cada experto solicitado por un token se lee desde SSD en bloques de 10 MB. La model card indica que los cambios en el limite de memoria (`--memory`) afectan a la velocidad y nunca a la respuesta, lo que sugiere una inferencia determinista respecto al archivo comprimido. La fidelidad frente al original es mayor en conversacion, codigo, matematicas y modo pensamiento (divergencia de 0,012 a 0,017) y peor en idiomas distintos del ingles y conocimiento enciclopedico (divergencia de 0,18).

## Capacidades

- Generacion de texto conversacional en ingles y chino, con etiquetas think opcionales para modo razonamiento (`--think` o boton en la interfaz de chat).
- Razonamiento de varios pasos cuando se activa el modo pensamiento; por defecto responde de forma directa.
- Generacion de codigo y resolucion de problemas matematicos, con divergence baja (0,012–0,017) frente al modelo original.
- Conocimiento enciclopedico general, aunque es el area donde mas divergencia acumula frente al original (0,18).
- Interfaz compatible con OpenAI mediante `serve --open`, lo que permite conectar programas que hablen la API de chat completions.
- Chat multi-turno a traves de la aplicacion de escritorio para Mac o la pagina web servida por ZeroDRAM.
- No se documenta soporte explicito de tool calling/function calling, agentes, vision ni audio; dado que la API imita el formato OpenAI, el tool calling podria estar disponible si el modelo base lo admite, pero no esta confirmado en la informacion disponible.

## Casos de uso

- Chat local en portatiles sin GPU: con 8 GB de RAM asignados y un SSD interno rapido, el modelo permite hablar con un MoE de 284.000 millones de parametros en un MacBook Air M4 de 16 GB a 0,7–0,8 s/token, una ventana que muy pocos modelos frontera ofrecen en esa clase de hardware.
- Asistentes de codigo en estaciones de trabajo modestas: la divergence baja en codigo (0,012–0,017) indica que la fidelidad al original se conserva en esta tarea; el modelo puede responder consultas de programacion en bucle desde una CLI o la interfaz OpenAI-compatible sin requisitos de VRAM.
- Resolucion de ejercicios de matematicas con modo pensamiento: activando `--think` se obtiene razonamiento paso a paso; la divergence reducida en matematicas respalda resultados cercanos al original para tareas escolares o de investigacion rapida.
- Servidor de desarrollo compatible con OpenAI: `zerodram serve deepseek-v4-flash --open` expone un endpoint tipo OpenAI, util para probar integraciones de clientes existentes (SDKs de chat completions) contra un modelo grande sin infraestructura GPU.
- Analisis de documentos y conocimiento general en ingles o chino: con 24–100 GB de memoria, la latencia baja a 0,75–0,23 s/token, suficiente para uso interactivo; conviene asumir mayor tasa de error en preguntas enciclopedicas por la divergence de 0,18 en esa categoria.
- Investigacion y experimentacion con offload a disco: el directorio `docs/results.md` y la comparacion con el original lo hacen util para investigar tecnicas de compresion de MoE y estrategias de cache de expertos, reproducibles con los benchmarks publicados.
- Demos educativas: la posibilidad de ejecutar el modelo en una maquina virtual con 4–8 GB justifica su uso en talleres, laboratorios y charlas tecnicas donde no hay hardware dedicado.

## Benchmarks y rendimiento

| Metrica | Original (167 GB) | ZeroDRAM (114 GB) |
|---|---|---|
| Divergencia de probabilidades (KL; 0 = identico) | 0 | 0,064 |
| MMLU (498 preguntas, sin modo pensamiento) | 84,9 % | 83,1 % |
| Divergencia en chat, codigo, matematicas y pensamiento | – | 0,012–0,017 |
| Divergencia en idiomas no ingleses y conocimiento enciclopedico | – | 0,18 |

Rendimiento de inferencia medido por el autor:

| Limite de memoria | Segundos por token | Maquina |
|---|---|---|
| 8 GB | 0,7–0,8 | MacBook Air M4, 16 GB, SSD interno |
| 4 GB | 4,2 | AMD EPYC, VM, disco de 250 MB/s |
| 8 GB | 3,6 | AMD EPYC, VM, disco lento |
| 24 GB | 0,75 | Intel Xeon, VM, prompts y tokens sueltos mezclados |
| 100 GB | 0,23 | Intel Xeon, VM, prompts y tokens sueltos mezclados |

Cada experto ausente de memoria implica una lectura de 10 MB; no se publican resultados de HumanEval, GSM8K ni otros benchmarks adicionales.

## Requisitos de hardware

- Memoria RAM minima: 3,3 GB permanentes en memoria, con un minimo practico de 4 GB; el autor recomienda 8 GB para uso usable.
- ALMACENAMIENTO: SSD rapido interno; el archivo completo ocupa 114 GB y debe residir en disco local. Con discos de 250 MB/s la latencia sube a 4,2 s/token con 4 GB de RAM.
- GPU: no se necesita ni se menciona soporte de GPU.
- Hardware probado: MacBook Air M4 de 16 GB (0,7–0,8 s/token con 8 GB), AMD EPYC en VM (3,6–4,2 s/token con 8 GB y 4 GB), Intel Xeon en VM (0,75 s/token con 24 GB y 0,23 s/token con 100 GB).
- Sistemas operativos: aplicacion de escritorio para macOS y CLI para macOS y Linux.
- Opciones de despliegue: exclusivamente el runtime ZeroDRAM (version 3.0 o superior); no es compatible con llama.cpp, Ollama, vLLM, Transformers ni TGI.
- Cabe en consumer GPU: no aplica; el modelo no usa GPU. Cabe en equipos consumer con 8 GB de RAM y SSD rapido.
- Latencia y throughput: ver tabla de benchmarks; el cuello de botella es la velocidad del disco y el limite de memoria asignado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento con muestra | Licencia | Runtime |
|---|---|---|---|---|---|
| DeepSeek-V4-Flash-0731 (original) | 284.000 M (MoE) | No disponible | MMLU 84,9 % | MIT | Ecosistema habitual (no detallado) |
| DeepSeek-V4-Flash-0731-ZeroDRAM (este) | 284.000 M (MoE comprimido a 114 GB) | No disponible | MMLU 83,1 %; divergence 0,064 | MIT | Solo ZeroDRAM >= 3.0 |
| Qwen3-30B-A3B-Instruct-2507-ZeroDRAM | 30.000 M (MoE, 3.000 M activos, segun nombre) | No disponible | No disponible | No disponible | ZeroDRAM |

El autor recomienda Qwen3-30B-A3B-Instruct-2507-ZeroDRAM para equipos pequenos que necesiten respuestas rapidas; el presente modelo sacrifica velocidad a cambio de mucha mas capacidad. No se dispone de datos de otros modelos comparables del mismo tamano en la informacion proporcionada.

## Limitaciones y advertencias

- Los pesos no son los originales: estan redondeados y reajustados por el compresor de ZeroDRAM; las respuestas difieren del modelo base y no estan revisadas ni avaladas por DeepSeek.
- Divergencia especialmente alta en idiomas distintos del ingles y en conocimiento enciclopedico (0,18), donde el riesgo de respuestas incorrectas o imprecisas es mayor.
- Solo funciona con ZeroDRAM 3.0 o superior; no se puede cargar en llama.cpp, Transformers, vLLM, Ollama ni TGI.
- Requiere un SSD rapido interno: con discos lentos la latencia llega a 4,2 s/token con 4 GB de RAM.
- Con poca memoria asignada la experiencia es lenta; el autor advierte explicitamente de que hay que tener paciencia.
- Idiomas soportados limitados a ingles y chino; no se documenta soporte de otros idiomas.
- No se documentan sesgos especificos, politicas de seguridad, ni datos sobre alucinacion; al ser una recompresion sin evaluacion independiente, los riesgos son los del modelo base mas la perdida por compresion.
- Licencia MIT, permisiva para uso comercial; no obstante, el formato propietario limita la integracion en pilas de despliegue empresariales estandar.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no existe validacion comunitaria publica.
- Integridad: SHA-256 `1bc80f5fd0492c5201f528b19c51c129c66f63e767b4fbc195a08f79705a5321` para `deepseek-v4-flash.zdram`; verificar antes de usar.

## Enlaces

- Hugging Face: https://huggingface.co/zerodram/DeepSeek-V4-Flash-0731-ZeroDRAM
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash-0731
- Repositorio ZeroDRAM: https://github.com/andreaaaaaaaaa11111/ZeroDRAM
- Compresor ZeroDRAM: https://github.com/andreaaaaaaaaa11111/ZeroDRAM/tree/main/large
- Resultados detallados: https://github.com/andreaaaaaaaaa11111/ZeroDRAM/blob/main/docs/results.md#deepseek-v4-flash
- Aplicacion para Mac: https://github.com/andreaaaaaaaaa11111/ZeroDRAM/releases/latest/download/ZeroDRAM-mac.zip
- Qwen3-30B-A3B-Instruct-2507-ZeroDRAM: https://huggingface.co/dgjy/Qwen3-30B-A3B-Instruct-2507-ZeroDRAM
