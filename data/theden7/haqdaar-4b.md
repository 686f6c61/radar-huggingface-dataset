# theden7/haqdaar-4b

## Resumen

Haqdaar-4B es un adaptador LoRA sobre el modelo base Qwen/Qwen3.5-4B, desarrollado por theden7, disenado para determinar que esquemas de bienestar social del gobierno central de la India cumplen los ciudadanos a partir de una descripcion en lenguaje natural de su situacion personal. El nombre proviene del hindi "haqdaar" (aquel que tiene derecho). El modelo devuelve que esquemas le corresponden, cual es la razon de cada decision y que documentos debe aportar, con una salida en JSON verificable de forma automatica.

El adaptador se entreno con Adaption AutoScientist sobre el dataset SchemeBench-IN, cuyas etiquetas provienen de un motor de reglas construido a partir de las paginas oficiales de los esquemas. La eleccion de un modelo de 4B parametros responde a un requisito de despliegue: debe poder ejecutarse en un portatil o en un PC de un Common Service Centre sin que los datos personales del ciudadano salgan de la maquina.

La relevancia actual del proyecto radica en su enfoque metodologico: demuestra que ensenar a un modelo de 4B a razonar explicitamente (primero restating los hechos, luego comprobando cada regla y finalmente emitiendo el JSON) eleva la precision exacta de conjunto del 8% al 71% en la version v2, frente al 19,7% de una linea base trivial. Es un caso de estudio sobre como el formato de los datos de entrenamiento supera a la escala en tareas de razonamiento con reglas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer decoder (Qwen/Qwen3.5-4B) |
| Parametros totales | No disponible (el adaptador LoRA se distribuye en 0,2 GB; el modelo base tiene 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (evaluado en bf16 tras fusionar el LoRA) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

Haqdaar-4B es un adaptador LoRA (r=16) sobre Qwen/Qwen3.5-4B, entrenado durante 3 epocas con Adaption AutoScientist sobre el dataset SchemeBench-IN. La version v2 se entreno sobre completions que primero reformulan los hechos del perfil del ciudadano, despues comprueban linea por linea la regla de cada esquema y finalmente emiten la respuesta JSON. La version v1 (conservada en el directorio `v1/` del repositorio) se entreno solo con la respuesta final.

El dataset cubre 11 esquemas: PM-KISAN, PMSBY, PMJJBY, APY, PM-SYM, PMMVY, IGNOAPS, IGNWPS, PMUY, SSY y Ayushman Bharat PM-JAY para mayores de 70 anos. Las etiquetas se generan mediante un motor de reglas escrito a partir de las paginas oficiales de cada esquema, lo que proporciona una verdad de referencia determinista y auditable. El split de test se regenera con `build_dataset.py --seed 7` y nunca se sube al repositorio.

La innovacion tecnica destacable no es arquitectonica sino de formato de entrenamiento: el paso intermedio de "hechos -> comprobacion de reglas -> respuesta" actua como una cadena de razonamiento supervisada que fuerza al modelo a verificar cada umbral antes de decidir. Segun la model card, la tasa de victoria frente al modelo base es de 0,966 en v2, frente a 0,776 en v1.

## Capacidades

- Generacion de texto en ingles orientada a conversacion multi-turno.
- Evaluacion de elegibilidad para 11 esquemas de bienestar social del gobierno central de la India.
- Razonamiento explicito con formato "hechos -> comprobacion de reglas -> respuesta" en la version v2.
- Salida en JSON estructurado con las claves `eligible` y `not_eligible`, con una razon por esquema descartado.
- Generacion de explicaciones en lenguaje llano, lista de documentos a aportar y referencia al portal oficial o al Common Service Centre mas cercano.
- Capacidad de auditoria humana: cada decision va acompanada de su justificacion.
- No soporta tool calling, function calling, agentes multi-paso, vision ni audio segun la informacion disponible.
- Capacidades multilingues limitadas al ingles; no se documenta soporte de hindi ni de otras lenguas indias.

## Casos de uso

- Atencion ciudadana en Common Service Centres: el modelo se ejecuta en el PC del centro sin conexion a la nube, de modo que el ciudadano describe su situacion en lenguaje natural y recibe en segundos una lista de esquemas elegibles con los documentos necesarios. La salida JSON permite que la aplicacion del centro muestre el resultado y que un operador humano lo audite antes de tramitar.
- Triaje de solicitudes en ONG y trabajadores sociales: un asistente social puede introducir perfiles de familias de una aldea y obtener un cribado inicial de elegibilidad para PM-KISAN, PMMVY o PMUY antes de derivar los casos al portal oficial.
- Integracion en aplicaciones moviles de bajo consumo: al ser un adaptador sobre un modelo de 4B, puede desplegarse en portatiles o equipos modestos, lo que permite aplicaciones de asistencia en zonas con conectividad limitada.
- Generacion de formularios y listas de verificacion: a partir del JSON de elegibilidad, una aplicacion puede generar automaticamente la lista de documentos a presentar y el formulario correspondiente a cada esquema, reduciendo errores de tramitacion.
- Investigacion y evaluacion de politicas publicas: el dataset SchemeBench-IN y el motor de reglas permiten medir la cobertura efectiva de los esquemas sobre perfiles sinteticos y comparar el comportamiento de distintos modelos frente a la verdad de referencia.
- Educacion y formacion de funcionarios: el modelo puede usarse como herramienta de simulacion para que los agentes de los centros de servicio aprendan los criterios de elegibilidad de cada esquema con casos realistas y explicaciones paso a paso.
- Auditoria de decisiones automatizadas: al incluir la razon de cada descarte en el JSON, un supervisor puede revisar por que un ciudadano fue excluido de un esquema y detectar errores sistematicos del modelo.

## Benchmarks y rendimiento

Resultados de la version v2 sobre los primeros 100 perfiles del conjunto de test (las mismas filas para todos los sistemas):

| Sistema | Precision exacta de conjunto | Micro F1 | Macro F1 | JSON valido |
|---|---|---|---|---|
| Mayoria ("PMSBY + PMJJBY" para todos, 300 filas) | 19,7% | – | – | – |
| Qwen3.5-4B base con system prompt de los 11 esquemas | 7% | 0,403 | 0,325 | 57% |
| Haqdaar-4B v1 (solo respuesta) | 8% | 0,560 | 0,230 | 100% |
| Haqdaar-4B v2 (hechos -> comprobacion -> respuesta) | 71% | 0,914 | 0,811 | 100% |

F1 por esquema en v2: PMSBY 0,99; PMJJBY 0,99; APY 0,90; PMMVY 0,86; PM-KISAN 0,79; PMUY 0,78; PM-SYM 0,67; SSY 0,67; IGNOAPS 0,70; IGNWPS 0,57; PMJAY-70 1,00.

Resultados de la version v1 sobre las 300 filas de test:

| Sistema | Precision exacta de conjunto | Micro F1 | Macro F1 | JSON valido |
|---|---|---|---|---|
| Mayoria | 19,7% | – | – | – |
| Qwen3.5-4B base con system prompt | 3,3% | 0,397 | 0,326 | 59,3% |
| Haqdaar-4B v1 sin system prompt | 9,0% | 0,569 | 0,250 | 100% |
| Motor de reglas de referencia | 100% | 1,000 | 1,000 | 100% |

F1 por esquema en v1 (base -> Haqdaar-4B): PMSBY 0,57 -> 0,86; PMJJBY 0,55 -> 0,72; APY 0,44 -> 0,49; PM-SYM 0,11 -> 0,18; PMMVY 0,07 -> 0,09; PM-KISAN 0,55 -> 0,19; PMUY 0,30 -> 0,22; IGNOAPS, IGNWPS, SSY y PMJAY-70 caen a 0.

Metodologia de evaluacion: decodificacion greedy, thinking desactivado, maximo 450 tokens nuevos en v1 y 700 en v2. El modelo base se evaluo en una Kaggle T4 con transformers; Haqdaar-4B en Apple Silicon con mlx-lm tras fusionar el LoRA en pesos bf16. La version v2 se puntuo sobre las primeras 100 de las 300 filas de test por limite de plazo; la ejecucion completa de las 300 filas queda pendiente segun la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA ocupa 0,2 GB en disco; el modelo base Qwen3.5-4B en bf16 requiere aproximadamente 8 GB de VRAM, y en cuantizacion de 4 bits puede reducirse a unos 2,5-3 GB (estimacion orientativa, no publicada por el autor).
- GPU recomendadas: el autor evaluo el modelo base en una Kaggle T4 y el adaptador en Apple Silicon con mlx-lm. No se publican recomendaciones especificas de A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, al tratarse de un modelo de 4B; en tarjetas de 8 GB o mas en bf16 y en tarjetas de 4 GB en cuantizacion de 4 bits (estimacion).
- Opciones de despliegue: transformers con PEFT (codigo de ejemplo en la model card), mlx-lm en Apple Silicon tras fusionar el LoRA con `merge_lora_mlx.py`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, aunque al ser un adaptador sobre Qwen3.5-4B podrian ser viables tras fusionar el adaptador (no confirmado por el autor).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision exacta (SchemeBench-IN) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Haqdaar-4B v2 | 4B (LoRA) | No disponible | 71% (100 filas) | Apache 2.0 | Hugging Face, 48 descargas |
| Qwen3.5-4B base | 4B | No disponible | 7% (100 filas) | No disponible en la informacion | Hugging Face |
| Haqdaar-4B v1 | 4B (LoRA) | No disponible | 8% (100 filas) / 9,0% (300 filas) | Apache 2.0 | Directorio `v1/` del repositorio |
| Motor de reglas de referencia | No aplica | No aplica | 100% | No disponible | No disponible |

No se dispone de datos de otros modelos comparables en la misma tarea de elegibilidad de esquemas de bienestar indios. La comparativa se limita al modelo base, la version anterior del adaptador y el motor de reglas que genera las etiquetas.

## Limitaciones y advertencias

- Sesgos conocidos: la version v1 sobrepredice los esquemas de seguro y pension comunes (PMSBY, PMJJBY) y falla en los esquemas con reglas mas complejas (pensiones de vejez y viudedad, SSY, PM-JAY 70+). La version v2 corrige este problema segun la model card, pero solo se ha evaluado sobre 100 de las 300 filas de test.
- Riesgo de alucinacion: el modelo puede emitir JSON valido con una decision incorrecta; el 100% de JSON valido no garantiza correccion. La evaluacion completa de las 300 filas esta pendiente.
- Limitaciones de contexto e idioma: solo soporta ingles; no se documenta soporte de hindi ni de otras lenguas indias, lo que limita su uso directo con ciudadanos que no hablen ingles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-4B tiene su propia licencia que debe verificarse por separado antes de desplegar en produccion.
- Caveats para produccion: el modelo no sustituye la determinacion oficial de elegibilidad; debe usarse como cribado previo con revision humana. Los datos de entrenamiento son perfiles sinteticos generados por un motor de reglas, no casos reales, por lo que el rendimiento sobre distribuciones reales de ciudadanos no esta validado. El autor no publica la longitud de contexto ni los tipos de cuantizacion soportados.
- La evaluacion de v2 se realizo con thinking desactivado y decodificacion greedy; el comportamiento con muestreo o con thinking activado no esta documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/theden7/haqdaar-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset SchemeBench-IN: https://huggingface.co/datasets/theden7/schemebench-in
- Plataforma de entrenamiento Adaption: https://adaptionlabs.ai
- No se han encontrado papers, blogs ni demos adicionales en la informacion disponible.
