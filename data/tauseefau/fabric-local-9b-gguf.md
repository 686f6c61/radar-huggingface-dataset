# tauseefau/fabric-local-9b-GGUF

## Resumen

fabric-local-9b es un ajuste fino (LoRA) del modelo Qwen3.5-9B orientado a una tarea muy concreta: generar planes de pagina de informes de Power BI a partir de una peticion en lenguaje natural. Dado el esquema de un modelo de datos (tablas, columnas y medidas), el modelo produce un plan en JSON con visuales, medidas, granularidad, filtros y top N, que una aplicacion externa (Alkindex) valida y ejecuta sobre los datos reales antes de construir nada. Tambien escribe expresiones DAX.

El modelo lo publica el usuario tauseefau y se distribuye unicamente en formato GGUF para su uso con Ollama. Esta construido sobre Qwen3.5-9B, del que hereda una arquitectura transformer densa de unos 8.950 millones de parametros, y se ha entrenado con QLoRA sobre un conjunto de datos sintetico generado por un modelo profesor (DeepSeek v4.1 flash) y filtrado por validacion automatica.

Su relevancia es de nicho pero clara: cubre la generacion asistida de contenido para Microsoft Fabric y Power BI, un area donde los modelos generalistas rara vez producen JSON estructuralmente valido y consultas ejecutables. El autor reporta tasas de exito superiores al 94% en su conjunto de evaluacion, aunque con limitaciones importantes de verificacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3.5-9B) |
| Parametros totales | 8.953.803.264 (aproximadamente 8,95 mil millones) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el entrenamiento uso secuencias de hasta 8.192 tokens) |
| Tipos de cuantizacion | GGUF; la model card menciona Q4_K_M (aproximadamente 5,7 GB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (orientado a Ollama) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B, un transformer denso de aproximadamente 8,95 mil millones de parametros. Sobre esa base se aplico un ajuste fino con LoRA de rango 16 y alpha 32, durante 2 epocas, con secuencias de hasta 8.192 tokens y en una unica GPU alquilada. El resultado se convirtio a GGUF para su distribucion.

El conjunto de datos de la version v8 contiene 5.555 ejemplos. Los planes de pagina se generaron con un modelo profesor (DeepSeek v4.1 flash) sobre 21 conjuntos de datos abiertos, y solo se conservaron aquellos que validaban y se ejecutaban correctamente en DuckDB y que un juez automatico considero que respondian a la peticion. Las respuestas DAX se ejecutaron sobre un modelo semantico de demostracion y se evaluaron con un juez. Se incluyen ademas filas de versiones anteriores sobre uso de herramientas de Fabric, T-SQL y DAX. Los conjuntos de validacion de Ofcom y tres conjuntos de datos sinteticos nuevos nunca se usaron en entrenamiento. La model card menciona etiquetas think del modelo base (Qwen3.5), que deben desactivarse para obtener respuestas en el campo de contenido.

## Capacidades

- Generacion de planes de pagina de Power BI en JSON a partir de una peticion en lenguaje natural y un esquema de datos (tablas, columnas, medidas).
- Produccion de visuales, medidas, granularidad, filtros y top N dentro del plan.
- Generacion de expresiones DAX.
- Uso de herramientas de Microsoft Fabric (el modelo responde y emplea herramientas en tareas de Fabric, segun los resultados del autor).
- Generacion de T-SQL (incluido en los datos de entrenamiento).
- Razonamiento multi-paso implicito en la planificacion (seleccion de visuales y medidas coherentes con la peticion).
- Capacidad conversacional basica (etiqueta conversational en Hugging Face).
- Soporte de modo thinking del modelo base, que debe desactivarse para esta tarea.
- No se documentan capacidades de vision, audio ni tool calling generico fuera del dominio de Fabric.

## Casos de uso

- Generacion asistida de informes en Power BI: el modelo recibe el esquema de un modelo semantico y una peticion como "quiero una pagina de ventas por region y mes" y devuelve un plan JSON con los visuales y medidas necesarios, que la aplicacion valida y ejecuta sobre los datos.
- Creacion de medidas DAX: a partir de una descripcion funcional, el modelo redacta la expresion DAX, que despues se prueba contra un modelo semantico de demostracion antes de incorporarla.
- Automatizacion de tareas en Microsoft Fabric: el modelo responde a tareas de administracion o consulta de Fabric y selecciona herramientas (comandos fab/az) cuando estan disponibles, lo que permite integrarlo en asistentes operativos.
- Prototipado rapido de cuadros de mando: un analista describe el informe deseado y el modelo propone la estructura completa (paginas, visuales, filtros) en minutos, reduciendo el trabajo manual de diseno.
- Generacion de consultas T-SQL auxiliares: el modelo puede producir consultas para las fuentes de datos que alimentan los informes, aprovechando los datos de entrenamiento especificos.
- Validacion previa de peticiones de negocio: el plan generado se ejecuta en DuckDB o en el motor de Alkindex antes de construir nada, lo que permite detectar peticiones ambiguas o incompatibles con el esquema.
- Despliegue local en entornos con requisitos de privacidad: al ejecutarse con Ollama en una GPU de 8 GB o mas, los esquemas y datos no salen de la maquina, algo relevante para informes con datos sensibles.

## Benchmarks y rendimiento

Resultados publicados por el autor (v8, Q4_K_M en Ollama, temperatura 0, thinking desactivado). Las metricas de planes de pagina se miden con el verificador de Alkindex: el plan debe parsear, validar contra el esquema y que cada consulta de visual se ejecute sobre los datos.

| Conjunto de prueba | Casos | 9B v8 | 9B v7 | 4B v8 |
|---|---|---|---|---|
| Retenido: conjuntos de Ofcom, nunca en entrenamiento | 99 | 96,0% | 80,8%* | 69,7% |
| Dificil: las peticiones mas complejas | 264 | 82,6% | 73,9% | 70,1% |
| Evaluacion | 350 | 94,9% | 93,1%* | 92,0% |
| Nuevo: tres conjuntos sinteticos de negocio | 90 | 100% | 100%* | 100% |

*Medido con la version anterior del verificador; el resto con la actual.

Uso de herramientas de Fabric (30 tareas retenidas, sin inicio de sesion en Fabric, thinking desactivado):

| Modelo | Respondio | Uso de herramienta | Fundamentado | Fundamentado con comandos |
|---|---|---|---|---|
| 9B v8 | 87% | 100% | 83% | 8/9 |
| 4B v8 | 97% | 100% | 83% | 6/10 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: la cuantizacion Q4_K_M ocupa aproximadamente 5,7 GB; se recomienda una GPU con 8 GB o mas.
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas (por ejemplo, RTX 3060 Ti, RTX 4060 Ti, RTX 4070 en adelante); en tarjetas con menos memoria funciona con offload a CPU, con latencia mucho mayor.
- Cabe en GPU consumer: si, en modelos con al menos 8 GB de VRAM usando Q4_K_M.
- Opciones de despliegue: Ollama (via `ollama pull hf.co/tauseefau/fabric-local-9b-GGUF:Q4_K_M`), y por ser GGUF tambien es compatible con llama.cpp. La model card no menciona vLLM ni TGI para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fabric-local-9b | 8,95 mil millones | No disponible | Planes de Power BI, DAX, Fabric | Apache 2.0 | GGUF en Hugging Face |
| fabric-local-4b | No disponible (hermano menor) | No disponible | Misma tarea, menor tamano | Apache 2.0 | GGUF en Hugging Face |
| Qwen3.5-9B (base) | 8,95 mil millones | No disponible | Modelo generalista | No disponible en la informacion | Hugging Face |

El modelo base Qwen3.5-9B es generalista y no esta especializado en planes de Power BI ni en DAX, por lo que su rendimiento en esta tarea concreta seria previsiblemente inferior. El hermano menor fabric-local-4b obtiene resultados claramente peores en el conjunto retenido (69,7% frente a 96,0%) y algo peores en el conjunto dificil (70,1% frente a 82,6%). No se dispone de datos de otros modelos especializados en Power BI para una comparacion mas amplia.

## Limitaciones y advertencias

- El modelo planifica pero no verifica: puede producir planes que pasan el esquema y se ejecutan pero responden a una pregunta ligeramente distinta de la solicitada. Es imprescindible usar un verificador externo o revisar la salida manualmente.
- El DAX para inteligencia temporal, ranking y totales acumulados fue el area mas debil en la ultima prueba de DAX del autor (v6).
- Solo soporta ingles; no se documentan capacidades multilingues.
- El modo thinking del modelo base debe desactivarse explicitamente (`"think": false` en `/api/chat`, `/set nothink` en `ollama run`, o `"reasoning_effort": "none"` en el endpoint compatible con OpenAI); de lo contrario la respuesta puede quedar en el campo de razonamiento y el contenido aparecer vacio.
- La aplicacion Alkindex, que valida y ejecuta los planes, no esta publicada todavia; solo estan disponibles el codigo de entrenamiento y evaluacion.
- Los resultados publicados son del propio autor y miden tareas muy especificas con su propio verificador; no son comparables con benchmarks estandar.
- Riesgo de alucinacion en nombres de columnas o medidas no presentes en el esquema, y en la seleccion de visuales inadecuados para la peticion.
- No se documentan sesgos especificos, pero al entrenarse con datos sinteticos generados por un modelo profesor puede heredar sesgos de este y limitaciones de cobertura de dominios de negocio.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen3.5-9B tiene su propia licencia, que debe revisarse por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tauseefau/fabric-local-9b-GGUF
- Modelo hermano menor: https://huggingface.co/tauseefau/fabric-local-4b-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Codigo de entrenamiento y evaluacion: https://github.com/tauseefau/fabric-local
