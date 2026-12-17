# Sentovara/Sentinel-7B-Toolsv2

## Resumen

Sentinel-7B-Toolsv2 es un ajuste fino (fine-tune) de Sentovara/Sentinel-7B-Tools, a su vez derivado de allenai/Olmo-3-7B-Instruct. Lo desarrolla Sentovara, con Jonathan Harriss como responsable del proyecto, y esta orientado especificamente al uso de herramientas (tool calling y function calling) en conversaciones multi-turno. El modelo tiene 7.298.011.136 parametros y arquitectura Olmo-3, con licencia Apache 2.0.

El cambio principal respecto a su predecesor es el entrenamiento sobre 24.000 conversaciones multi-paso generadas en 496 "mundos" simulados de herramientas. El objetivo es que el modelo encadene varias llamadas a herramientas de forma secuencial: invocar una herramienta, leer el resultado, decidir la siguiente llamada y terminar con una respuesta en lenguaje natural. Tambien se entrena para rechazar peticiones cuando ninguna herramienta encaja, abstenerse o pedir un dato que falta antes de actuar.

Es relevante porque aborda un problema practico de los agentes basados en LLM: la mayoria de modelos pequenos fallan al encadenar llamadas dependientes. El modelo duplica los resultados de su predecesor en la seccion multi-turno del BFCL (de 8,50% a 17,75% global), a costa de perder rendimiento en algunas tareas de un solo turno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Olmo-3 (transformer decoder-only) |
| Parametros totales | 7.298.011.136 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenamiento con max length de 4.096 tokens) |
| Tipos de cuantizacion | GGUF disponible en repo separado (Sentovara/Sentinel-7B-Toolsv2-GGUF); niveles concretos no disponibles |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 14,6 GB); GGUF en repo aparte |

## Arquitectura y entrenamiento

El modelo parte de Sentovara/Sentinel-7B-Tools (revision `b5999902b5f3b3d64c51847c7c2c088db886d979`), que a su vez es allenai/Olmo-3-7B-Instruct con el complemento de herramientas de Sentovara integrado en los pesos. Sobre esa base se aplico un nuevo LoRA con rango 16, alpha 32, dropout 0,05, en todas las proyecciones, learning rate 1e-4, acumulacion de gradiente 16 y longitud maxima de 4.096 tokens, con perdida calculada solo sobre la respuesta final. Se ejecuto una pasada de 1.500 pasos en una NVIDIA RTX PRO 6000 Blackwell durante unas 3 horas; la perdida paso de 0,97 inicial a aproximadamente 0,20 final. Despues se fusiono con `merge_and_unload` de PEFT y se verifico que el modelo fusionado y el modelo con adaptador daban respuestas identicas en 10 prompts de control.

Los datos de entrenamiento son 24.000 filas: 16.362 llamadas a herramientas de peticiones que requieren dos o mas llamadas, 2.400 respuestas finales tras resultados de herramientas, 2.428 rechazos por "ninguna herramienta encaja", 1.947 abtenciones y 863 turnos de "pide primero el dato que falta", repartidos en 496 de 500 mundos simulados de herramientas. Las conversaciones las genero Qwen/Qwen4-35B-A3B (Apache 2.0) actuando en esos mundos. El formato de herramientas de Olmo-3 usa lineas `<function_calls>`; BFCL no tiene handler nativo para ese formato y el autor anadio uno basado en el handler de Qwen de BFCL.

## Capacidades

- Generacion de texto conversacional en ingles con soporte de multi-turno.
- Tool calling y function calling con encadenamiento secuencial de varias llamadas dependientes.
- Decision de siguiente llamada tras leer el resultado de una herramienta.
- Capacidad de rechazar peticiones cuando ninguna herramienta disponible encaja.
- Capacidad de abstenerse o pedir un dato faltante antes de invocar una herramienta.
- Generacion y validacion de JSON contra esquemas (con caveat: tiende a envolverlo en bloque de codigo `json`).
- Generacion de expresiones regulares y consultas SQL.
- Extraccion de campos de texto.
- Aritmetica, fechas, conversiones de unidades, cifrado simple (Cesar, Base64) y calculos fiscales del Reino Unido cuando se combina con herramientas.
- No dispone de vision, audio ni modo de razonamiento explicito (thinking mode).

## Casos de uso

- Agentes de automatizacion de tareas con cadenas de API: el modelo puede recibir una peticion que requiera consultar un CRM, luego un servicio de facturacion y luego enviar un correo, encadenando las tres llamadas de forma secuencial gracias al entrenamiento multi-paso sobre 16.362 llamadas encadenadas.
- Asistentes de atencion al cliente con herramientas: gestiona conversaciones donde primero debe identificar al cliente (llamada a base de datos), luego consultar el pedido y finalmente responder; el modelo sabe pedir el identificador si falta antes de invocar.
- Pipelines de extraccion de datos estructurados: dado un texto libre y un esquema JSON, el modelo extrae campos y los devuelve; util para ingestas ETL donde se requiera tolerancia a esquemas nuevos (76,6% estricto y 98,8% laxo en esquemas frescos).
- Generacion de SQL en asistentes de analitica: con 67,3% en la prueba SQL de 300 preguntas, puede servir como primer paso en un flujo donde un humano revise o una herramienta valide la consulta antes de ejecutarla.
- Automatizacion de calculos con herramientas: el modelo delega en una calculadora o en una API de divisas para aritmetica y fechas (100% en aritmetica y fechas con herramienta), evitando errores de calculo propios del LLM.
- Validacion de regex en herramientas de desarrollo: con 98,3% en la prueba de regex de 300 casos, puede generar patrones de validacion en editores o linters asistidos.
- Orquestacion de agentes con rechazo controlado: en flujos donde el modelo podria invocar herramientas innecesarias, el entrenamiento en 2.428 rechazos y 1.947 abtenciones reduce llamadas espurias (86,7% en "saber cuando NO llamar a una herramienta").

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card. La comparativa es contra Sentinel-7B-Tools (el predecesor). BFCL multi-turno con 800 preguntas, vLLM 0.31.0, greedy, NVIDIA RTX PRO 6000 Blackwell; BFCL de un turno con 3.472 preguntas.

| Prueba | Sentinel-7B-Tools | Sentinel-7B-Toolsv2 |
|---|---|---|
| BFCL multi-turno global (800) | 8,50% (68) | 17,75% (142) |
| BFCL multi-turno base | 11,0% (22) | 23,0% (46) |
| BFCL multi-turno, falta herramienta | 8,5% (17) | 19,5% (39) |
| BFCL multi-turno, falta detalle | 7,5% (15) | 18,0% (36) |
| BFCL multi-turno, conversaciones largas | 7,0% (14) | 10,5% (21) |
| BFCL un turno global (3.472) | 75,8% | 71,5% |
| BFCL simple | 88,0% | 90,2% |
| BFCL eleccion entre herramientas | 90,0% | 90,0% |
| BFCL usuario real simple | 62,0% | 67,8% |
| BFCL usuario real, eleccion entre herramientas | 69,4% | 65,8% |
| BFCL varias llamadas a la vez | 80,5% | 67,0% |
| BFCL varias llamadas, varias herramientas | 73,5% | 34,0% |
| BFCL saber cuando NO llamar | 90,8% | 86,7% |
| BFCL mismo, preguntas de usuario real | 75,1% | 73,2% |
| Sudoku (modelo + herramienta, 300) | 97,3% | 94,0% |
| Aritmetica (modelo + herramienta, 300) | 100% | 100% |
| Fechas (modelo + herramienta, 300) | 100% | 100% |
| Codigos Cesar / Base64 (modelo + herramienta, 300) | 98,7% | 96,7% |
| Fiscalidad UK (modelo + herramienta, 300) | 100% | 97,0% |
| Matematicas de dinero (modelo + herramienta, 300) | 96,3% | 98,7% |
| JSON schema bench, estricto / laxo | 73,1% / 73,6% | 45,5% / 77,6% |
| JSON, esquemas frescos, estricto / laxo | 97,2% / 97,2% | 76,6% / 98,8% |
| Regex (300) | 96,7% | 98,3% |
| SQL (300) | 66,0% | 67,3% |
| Extraccion de campos (300) | 68,7% | 57,7% |
| Quimica (300) | 32,7% | 21,3% |
| Conversiones de unidades (300) | 37,3% | 26,0% |
| Intencion (400) | 41,2% | 40,8% |

La caida en "varias llamadas a la vez" se explica porque el modelo ahora trabaja paso a paso: de las 83 preguntas perdidas en "varias llamadas, varias herramientas", 80 son respuestas con menos llamadas de las que Sentinel-7B-Tools hacia en una sola respuesta (68 con exactamente una llamada donde se pedian entre dos y cuatro). La caida en JSON estricto y extraccion de campos se debe a que el modelo envuelve el JSON en bloque de codigo `json` (1.239 de 2.554 respuestas del schema bench, frente a 3 antes). El autor indica que la prueba multi-turno es la que mide el uso paso a paso.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. Con 7,3B parametros, en FP16 se situa en torno a 14-15 GB, en 8 bits alrededor de 7-8 GB y en 4 bits aproximadamente 4-5 GB, aunque estas cifras no las publica el autor.
- GPU recomendadas: el autor ejecuto inferencia con vLLM 0.31.0 en NVIDIA RTX PRO 6000 Blackwell y en NVIDIA L40S (esta ultima para el predecesor). No se publican recomendaciones adicionales.
- Cabe en GPU de consumo: no disponible de forma explicita; con cuantizacion GGUF (repo Sentovara/Sentinel-7B-Toolsv2-GGUF) es plausible en GPUs de consumo con 8-12 GB, pero no esta confirmado por el autor.
- Opciones de despliegue: vLLM (usado por el autor), llama.cpp, Ollama y LM Studio (via los ficheros GGUF), transformers con PEFT.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| Sentinel-7B-Toolsv2 | 7,3B | no disponible | Tool calling multi-turno | Apache 2.0 |
| Sentinel-7B-Tools | 7,3B (mismo base) | no disponible | Tool calling de un turno | Apache 2.0 |
| allenai/Olmo-3-7B-Instruct | 7,3B | no disponible | Instrucciones generales | Apache 2.0 |

Sentinel-7B-Toolsv2 y Sentinel-7B-Tools comparten base (Olmo-3-7B-Instruct) y tamano; la diferencia es el entrenamiento multi-paso. Frente a Olmo-3-7B-Instruct, el ajuste de Sentovara anade el formato `<function_calls>` y el comportamiento de encadenamiento. No se dispone de comparativa con modelos de otros autores (Qwen, Llama, Mistral) en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles (`en`).
- El modelo tiende a envolver el JSON en bloque de codigo `json`, lo que penaliza evaluaciones que exigen JSON plano; si se necesita JSON sin envoltorio hay que pedirlo explicitamente o eliminar el bloque.
- Caida notable en "varias llamadas a la vez" (34,0% frente a 73,5% del predecesor) porque el modelo prioriza el encadenamiento paso a paso; no es adecuado para escenarios que exijan multiples llamadas en una sola respuesta.
- Regresiones en quimica (21,3%), conversiones de unidades (26,0%), Sudoku (282 de 300 frente a 292) y busquedas fiscales de UK (8 de 300), atribuidas a que los datos de entrenamiento no repitieron las lecciones originales de herramientas.
- Riesgo de alucinacion en tareas de conocimiento general no cubiertas por herramientas; el modelo esta optimizado para delegar en herramientas, no para razonar sin ellas.
- Los resultados de BFCL son ejecuciones propias del autor con un handler anadido para el formato de Olmo-3, no una entrada oficial del leaderboard; la reproducibilidad depende de ese handler.
- La model card esta truncada en la informacion disponible; no se detallan sesgos conocidos ni restricciones adicionales de uso comercial mas alla de la licencia Apache 2.0.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no hay validacion independiente de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Sentovara/Sentinel-7B-Toolsv2
- Modelo base: https://huggingface.co/Sentovara/Sentinel-7B-Tools
- GGUF: https://huggingface.co/Sentovara/Sentinel-7B-Toolsv2-GGUF
- Modelo original de AllenAI: allenai/Olmo-3-7B-Instruct (referenciado en la model card)
- Generador de datos: https://huggingface.co/Qwen/Qwen4-35B-A3B
- BFCL (Berkeley Function Calling Leaderboard): referenciado en la model card (bfcl-eval 2026.3.23), sin URL explicita en la informacion disponible.
