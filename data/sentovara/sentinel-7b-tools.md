# Sentovara/Sentinel-7B-Tools

## Resumen

Sentinel-7B-Tools es un ajuste fino de allenai/Olmo-3-7B-Instruct desarrollado por Sentovara, orientado especificamente al uso de herramientas externas (tool calling) y a la integracion de sus resultados en la respuesta final. El modelo no incorpora un router ni un add-on separado: la capacidad de invocar herramientas se ha plegado directamente en los pesos mediante un LoRA fusionado, de modo que se comporta como un unico modelo de 7B parametros. Su proposito es delegar tareas exactas (aritmetica, fechas, Sudoku, codificacion Caesar/Base64, calculos financieros y fiscalidad del Reino Unido) a pequenos scripts Python en lugar de resolverlas internamente.

El modelo parte de la revision `6e5971d9eba42665f5bd5a0fcf047f299ce1dccc` de Olmo-3-7B-Instruct (licencia Apache 2.0) y anade dos comportamientos: llamar a la herramienta adecuada cuando la pregunta lo requiere y abstenerse de llamarla cuando ninguna encaja. Este segundo punto es relevante porque una version previa entrenada solo con ejemplos de uso de herramientas aprendio a invocar siempre una herramienta, degradando la categoria de irrelevancia de BFCL hasta el 1,2%; la version actual corrige ese sesgo con 2.993 conversaciones de "sin herramienta necesaria".

Con 7.298.011.136 parametros, licencia Apache 2.0 y pesos en safetensors, es un modelo pequeno y desplegable en hardware de consumo. Su interes practico reside en la mejora medida sobre el modelo base en tareas verificables: aritmetica del 95,7% al 100%, fechas del 46,3% al 100% o fiscalidad britanica del 82,7% al 100%, siempre que se ejecuten las herramientas que acompanan al repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Olmo-3-7B-Instruct) |
| Parametros totales | 7.298.011.136 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF no indicadas) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | allenai/Olmo-3-7B-Instruct (revision 6e5971d9eba42665f5bd5a0fcf047f299ce1dccc) |
| Tamano del repositorio | 14,6 GB |
| Libreria | transformers |
| Pipeline | text-generation |
| Fecha de publicacion | 2026-12-03 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Olmo-3-7B-Instruct, un transformer decoder-only de aproximadamente 7.300 millones de parametros. Sobre esa base se aplico un ajuste fino con LoRA (rank 16, alpha 32, tasa de aprendizaje 1e-4, una sola pasada, funcion de perdida calculada unicamente sobre la respuesta final) y posteriormente se fusiono con los pesos mediante `merge_and_unload` de PEFT. El resultado es un checkpoint unico sin adaptadores separados.

El conjunto de entrenamiento consta de 12.993 ejemplos. De ellos, 10.000 son conversaciones de uso de herramientas generadas por scripts propios de Sentovara, con resultados y cifras producidos por las propias herramientas (no por otro modelo de IA): 4.000 de calculadora, Sudoku, fechas y codigos; 3.000 de matematicas financieras; y 3.000 de fiscalidad britanica. Los 2.993 restantes son conversaciones de "sin herramienta necesaria", en las que se ofrecian herramientas que no encajaban con la pregunta y las respuestas fueron redactadas por el Olmo-3-7B-Instruct sin ajustar, descartando aquellas que invocaban una herramienta. Las preguntas provienen de glaiveai/glaive-function-calling-v2 (Apache 2.0) y databricks/databricks-dolly-15k (CC BY-SA 3.0), sin solapamiento con preguntas de test de BFCL. No se menciona en la informacion disponible el uso de RLHF o DPO.

La innovacion principal no es arquitectonica sino de comportamiento: el modelo utiliza el formato de herramientas nativo de Olmo-3, con las llamadas devueltas como bloques `<function_calls>` con argumentos con nombre, y los resultados reintroducidos con rol `tool`. Las herramientas acompanantes son ficheros Python planos (`sa5_tools.py`, `money_tools.py`, `tax_tools.py`, `tax_rates.json`) y `run.py` se encarga de conectarlas.

## Capacidades

- Generacion de texto conversacional en ingles sobre la base de Olmo-3-7B-Instruct.
- Tool calling y function calling en el formato nativo de Olmo-3 (bloques de llamada con argumentos con nombre y rol `tool` para los resultados).
- Uso de herramientas integradas: solucionador de Sudoku, calculadora, aritmetica de fechas, decodificadores Caesar y Base64, matematicas financieras (interes, prestamos, porcentajes, estadistica) y fiscalidad del Reino Unido (IVA, stamp duty, impuesto sobre la renta, National Insurance, impuesto de sociedades y consulta de tipos).
- Capacidad de decidir cuando no llamar a ninguna herramienta y responder directamente.
- Soporte para pasar herramientas propias definidas por el usuario en lugar de las integradas, mediante el parametro `tools=` de la plantilla de chat.
- Razonamiento en varios pasos dentro de una misma conversacion con resultados de herramientas intercalados.
- Capacidades generales de regex, SQL, extraccion de campos y clasificacion de intencion, medidas en los benchmarks del autor.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Calculo fiscal britanico asistido: el modelo delega en `tax_tools.py` y `tax_rates.json` el calculo de IVA, stamp duty, IRPF o National Insurance, devolviendo cifras exactas en lugar de estimaciones. Adecuado para asistentes contables que necesiten trazabilidad del calculo.
- Atencion al cliente con calculos financieros: prestamos, intereses y porcentajes se resuelven mediante `money_tools.py`, lo que reduce errores aritmeticos en conversaciones multi-turno donde el cliente aporta datos parciales.
- Automatizacion de operaciones con fechas: diferencias entre fechas, vencimientos y plazos se calculan con la herramienta de fechas (100% en el test del autor), util en gestores de tareas y flujos de facturacion.
- Validacion y decodificacion de datos: decodificadores Caesar y Base64 integrados permiten procesar cargas ofuscadas o verificar codificaciones en pipelines de datos sin escribir logica adicional.
- Generacion de expresiones regulares y consultas SQL: con un 96,7% en regex y un 66,0% en SQL en las pruebas del autor, sirve como asistente para construir patrones y consultas en herramientas de desarrollo.
- Enrutamiento de intenciones y extraccion de campos: util como primera capa en un sistema de agentes para clasificar la peticion (41,2% en intent) y extraer entidades (68,7% en field extraction) antes de derivar a un componente especializado.
- Integracion en pipelines de CI/CD como paso de function calling: al exponer un formato de llamada estable y soportar BFCL con un 75,8% global, puede actuar como seleccionador de herramientas en agentes de automatizacion con herramientas definidas por el usuario.

## Benchmarks y rendimiento

Resultados publicados por el autor, comparando Olmo-3-7B-Instruct sin ajustar frente a Sentinel-7B-Tools, ambos con decodificacion greedy en vLLM 0.31.0 y sobre NVIDIA L40S. Las filas "modelo + herramienta" implican que el modelo invoco la herramienta y esta produjo la cifra exacta.

| Test | Olmo-3-7B-Instruct | Sentinel-7B-Tools |
|---|---|---|
| Sudoku (modelo + herramienta), 300 | 72,7% | 97,3% |
| Aritmetica (modelo + herramienta), 300 | 95,7% | 100% |
| Fechas (modelo + herramienta), 300 | 46,3% | 100% |
| Codigos Caesar / Base64 (modelo + herramienta), 300 | 25,7% | 98,7% |
| Fiscalidad britanica (modelo + herramienta), 300 | 82,7% | 100% |
| Matematicas financieras (modelo + herramienta), 300 | 61,0% | 96,3% |
| Preguntas de quimica, 300 | 22,0% | 32,7% |
| Regex, 300 | 81,3% | 96,7% |
| SQL, 300 | 63,3% | 66,0% |
| Extraccion de campos, 300 | 66,0% | 68,7% |
| Intencion, 400 | 40,8% | 41,2% |
| BFCL tool calling global (3.472) | 73,2% | 75,8% |
| BFCL simple | 86,2% | 88,0% |
| BFCL eleccion entre herramientas | 84,5% | 90,0% |
| BFCL varias llamadas a la vez | 75,0% | 80,5% |
| BFCL varias llamadas, varias herramientas | 37,5% | 73,5% |
| BFCL llamadas de usuario real (multiple en vivo) | 66,5% | 69,4% |
| BFCL saber cuando NO llamar | 92,5% | 90,8% |
| BFCL mismo, preguntas de usuario real | 80,0% | 75,1% |
| JSON schema bench (estricto) | 70,4% | 73,1% |
| JSON con esquemas nuevos (estricto) | 98,0% | 97,2% |
| Conversiones de unidades, 300 | 39,7% | 37,3% |

Los datos de BFCL corresponden a una ejecucion propia del autor sobre las categorias de un solo turno de BFCL v3 (no live y live) con el formato de herramientas de Olmo-3, no a una entrada oficial en el leaderboard. El autor senala retrocesos en conversiones de unidades (sin herramienta dedicada), en "saber cuando no llamar" con preguntas de usuario real y en un subgrupo de llamadas paralelas en vivo (7 de 16 frente a 6 de 16).

## Requisitos de hardware

- VRAM estimada para inferencia: en FP16/BF16 el checkpoint de 7.298 millones de parametros ocupa aproximadamente 14,6 GB, por lo que requiere alrededor de 16 GB de VRAM con overhead. En cuantizacion de 8 bits se situaria en torno a 8-9 GB y en 4 bits alrededor de 4-5 GB, aunque el autor no publica cuantizaciones oficiales.
- GPU recomendadas: NVIDIA L40S (usada por el autor en sus pruebas), A100 y H100 para despliegues de produccion. En consumer, una RTX 4090 (24 GB) permite FP16 completo; una RTX 3090 (24 GB) tambien; tarjetas de 16 GB pueden ejecutar el modelo en FP16 con margen ajustado o en 8 bits.
- Cabe en GPU de consumo en formato completo con 24 GB de VRAM; con 12-16 GB es recomendable cuantizar.
- Opciones de despliegue: transformers (via `run.py` del repositorio), vLLM (utilizado por el autor en la evaluacion) y, en principio, cualquier runtime compatible con safetensors y la plantilla de chat de Olmo-3. No se documentan integraciones con llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tool calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sentinel-7B-Tools | 7,30B | no disponible | BFCL global 75,8% (run propio) | Apache 2.0 | Hugging Face |
| Olmo-3-7B-Instruct | 7,30B | no disponible | BFCL global 73,2% (run propio) | Apache 2.0 | Hugging Face |
| Otros modelos de tool calling de ~7B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion directa mas fiable es contra su modelo base, Olmo-3-7B-Instruct, del que mejora en la mayoria de pruebas de herramientas y empeora ligeramente en conversiones de unidades y en la deteccion de irrelevancia con preguntas reales. No se dispone en la informacion proporcionada de datos de benchmarks de terceros (por ejemplo, modelos de 7B especializados en function calling de otras familias) para establecer una comparativa adicional fiable.

## Limitaciones y advertencias

- Solo soporta ingles; no se documentan capacidades multilingues.
- Los tipos fiscales britanicos dependen de `tax_rates.json` (ano fiscal 2026-2027, verificado contra GOV.UK el 28 de noviembre de 2026); deben revisarse antes de confiar en ellos en produccion.
- La exactitud del modelo esta acotada por sus herramientas: sin `run.py` o un ejecutor propio, las llamadas son solo texto y no producen resultados.
- Fuera de las tareas con herramienta se comporta como el Olmo-3-7B-Instruct base, con sus mismas fortalezas y debilidades, incluido el riesgo de alucinacion en conocimiento general.
- Retrocesos medidos: conversiones de unidades (39,7% a 37,3%), deteccion de irrelevancia con preguntas de usuario real (80,0% a 75,1%) y un subgrupo de llamadas paralelas en vivo.
- El sesgo de invocar siempre una herramienta se corrigio con ejemplos negativos, pero la categoria de irrelevancia en BFCL no live baja ligeramente (92,5% a 90,8%).
- Los benchmarks de BFCL son una ejecucion propia del autor con el formato de Olmo-3, no una entrada oficial en el leaderboard; no son directamente comparables con cifras publicadas de otros modelos.
- No se documentan sesgos especificos mas alla de los heredados del modelo base.
- Uso comercial permitido por la licencia Apache 2.0, sin restricciones adicionales indicadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sentovara/Sentinel-7B-Tools
- Modelo base: https://huggingface.co/allenai/Olmo-3-7B-Instruct
- Sitio del autor: https://sentovara.com
- Dataset glaiveai/glaive-function-calling-v2: https://huggingface.co/datasets/glaiveai/glaive-function-calling-v2
- Dataset databricks/databricks-dolly-15k: https://huggingface.co/datasets/databricks/databricks-dolly-15k
