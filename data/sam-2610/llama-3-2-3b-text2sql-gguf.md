# Sam-2610/Llama-3.2-3B-Text2SQL-GGUF

## Resumen

Llama-3.2-3B-Text2SQL-GGUF es un ajuste fino del modelo meta-llama/Llama-3.2-3B-Instruct orientado a la generacion de consultas SQLite a partir de un esquema de base de datos y una pregunta en lenguaje natural. Lo publica el usuario Sam-2610 en Hugging Face y se distribuye exclusivamente en formato GGUF cuantizado a Q4_K_M (1,9 GB), lo que lo hace ejecutable en CPU con llama.cpp. El entrenamiento se realizo con QLoRA sobre 600 ejemplos y el adaptador se fusiono en fp16 antes de cuantizar.

El modelo resuelve el problema clasico de text-to-SQL en el dialecto SQLite: recibe un esquema y una pregunta y devuelve una unica consulta SQL como salida. Su interes practico reside en el tamano reducido (3.212.749.888 parametros) y en la posibilidad de desplegarlo en hardware modesto, con una precision de ejecucion del 66,7% sobre un conjunto de evaluacion de 150 preguntas y un 98,0% de SQL sintacticamente valido.

Se trata de un artefacto de nicho, con 296 descargas y sin likes, pensado para integraciones ligeras en herramientas de analitica o asistentes de bases de datos donde no se dispone de GPU. La licencia es la Llama 3.2 Community License, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino con QLoRA |
| Parametros totales | 3.212.749.888 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unico publicado) |
| Idiomas soportados | no disponible |
| Licencia | Llama 3.2 Community License |
| Formato de pesos | GGUF |
| Tamano del repositorio | 2,0 GB |
| Tamano del archivo cuantizado | 1,9 GB |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Adaptador QLoRA | Sam-2610/Llama-3.2-3B-Text2SQL-QLoRA |
| SHA-256 | b19060933001b8703a1761afe230aa4419a1b4f153706fdb55a1c4e1a3ae1d90 |

## Arquitectura y entrenamiento

El modelo parte de Llama-3.2-3B-Instruct, un transformer decoder-only denso de aproximadamente 3.200 millones de parametros. Sobre esa base se aplico un ajuste fino QLoRA con un conjunto de 600 ejemplos de entrenamiento orientados a la tarea text-to-SQL en dialecto SQLite. El adaptador resultante se fusiono en el modelo base en fp16 y posteriormente se cuantizo a Q4_K_M para su distribucion en GGUF.

La model card no detalla la composicion del dataset de entrenamiento, el numero de tokens vistos, ni si se aplicaron tecnicas de RLHF o DPO adicionales. Tampoco se especifica la innovacion tecnica mas alla del propio proceso de ajuste y cuantizacion. El formato de prompt sigue la plantilla de chat de Llama 3.2 con un mensaje de sistema fijo que instruye al modelo a actuar como experto en SQLite y a devolver unicamente la consulta SQL, y un mensaje de usuario con el esquema y la pregunta. Se recomienda decodificacion greedy (temperatura 0) y no anadir un segundo token BOS.

## Capacidades

- Generacion de consultas SQLite a partir de un esquema de base de datos y una pregunta en lenguaje natural.
- Salida restringida a una unica consulta SQL, segun el prompt de sistema recomendado.
- Soporte del template de chat de Llama 3.2, lo que permite conversaciones multi-turno aunque el uso previsto es de un solo turno.
- Capacidad multilingue heredada del modelo base, aunque no se documenta ni se evalua en la model card.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Asistente de consultas para bases de datos SQLite embebidas: el modelo traduce preguntas de negocio a SQL sobre el esquema de una aplicacion de escritorio o movil, aprovechando su tamano reducido para ejecutarse en el propio dispositivo.
- Generacion de SQL en herramientas de BI ligeras: se integra en un panel de analitica que permite a usuarios no tecnicos formular preguntas en lenguaje natural sobre un esquema conocido y obtener la consulta ejecutable.
- Automatizacion de tareas de reporting: en pipelines de datos que operan sobre SQLite, el modelo puede generar las consultas de extraccion a partir de plantillas de preguntas predefinidas, con validacion posterior del SQL generado.
- Prototipado rapido de interfaces text-to-SQL: sirve como baseline para equipos que evaluan la viabilidad de un asistente de consultas antes de invertir en modelos mayores o en servicios en la nube.
- Educacion y formacion en SQL: el modelo puede generar consultas de ejemplo a partir de un esquema docente, utiles para material de practicas, siempre con revision humana.
- Despliegue en entornos sin GPU: al ejecutarse con llama.cpp en CPU (5,8 s de mediana y 14,4 s en p95 en un portatil con 8 hilos), encaja en escenarios de baja concurrencia o de procesamiento por lotes nocturno.
- Preprocesamiento de consultas en asistentes conversacionales: combinado con un validador sintactico y un ejecutor SQLite, puede formar parte de un flujo donde el modelo propone y el sistema verifica antes de ejecutar.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 150 preguntas reservadas (50 faciles, 50 medias, 50 dificiles). La precision de ejecucion compara el resultado de la consulta generada con el de la referencia.

| Artefacto | Precision de ejecucion | SQL valido | Facil | Media | Dificil |
|---|---|---|---|---|---|
| Modelo base | 52,7% | 87,3% | 78% | 50% | 30% |
| Adaptador sobre base 4-bit | 69,3% | 99,3% | 86% | 78% | 44% |
| Fusionado fp16 | 66,7% | 98,7% | 86% | 74% | 40% |
| Este archivo (Q4_K_M) | 66,7% | 98,0% | 86% | 76% | 38% |

El propio autor advierte que, con 150 preguntas, el intervalo de confianza al 95% es de aproximadamente +/- 7,5 puntos, por lo que las diferencias de unos pocos aciertos entre filas estan dentro del ruido estadistico.

Rendimiento de velocidad medido por el autor: en CPU de portatil con 8 hilos y llama.cpp, mediana de 5,8 s y p95 de 14,4 s por consulta.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el caso principal, ya que el artefacto esta pensado para CPU; el archivo Q4_K_M ocupa 1,9 GB y requiere del orden de 2 a 3 GB de RAM para cargarse con llama.cpp.
- GPU recomendadas: no se especifican; al ser un modelo de 3B en Q4_K_M, cabe en cualquier GPU consumer con 4 GB o mas de VRAM (por ejemplo, RTX 3050, RTX 4060, GTX 1660), aunque no hay mediciones publicadas en GPU.
- Cabe en GPU consumer: si, en la mayoria de tarjetas con al menos 4 GB de VRAM.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama (importando el GGUF), y servidores compatibles con la API de endpoints indicada en los tags; no se documenta soporte de vLLM ni TGI para este artefacto.
- Latencia y throughput: mediana de 5,8 s y p95 de 14,4 s por consulta en CPU de portatil con 8 hilos; no hay datos de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision text-to-SQL | Licencia | Formato |
|---|---|---|---|---|---|
| Llama-3.2-3B-Text2SQL-GGUF (este) | 3,2B | no disponible | 66,7% ejecucion (150 preguntas) | Llama 3.2 Community | GGUF Q4_K_M |
| Llama-3.2-3B-Instruct (base) | 3,2B | no disponible | 52,7% ejecucion (mismo conjunto) | Llama 3.2 Community | safetensors, GGUF |
| Alternativas text-to-SQL de 3B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos publicados de otros modelos comparables en la informacion proporcionada, por lo que la comparativa se limita al modelo base y a la ausencia de alternativas documentadas.

## Limitaciones y advertencias

- Solo soporta el dialecto SQLite; las consultas generadas no son portables a PostgreSQL, MySQL u otros motores sin revision.
- Un SQL sintacticamente valido no implica que sea correcto: la precision de ejecucion es del 66,7%, por lo que aproximadamente un tercio de las consultas no devuelven el resultado esperado.
- El benchmark es pequeno (150 preguntas) y el entrenamiento se realizo en una unica ejecucion con 600 ejemplos, lo que limita la robustez de las conclusiones.
- No se documentan sesgos conocidos ni el comportamiento multilingue; el modelo hereda los sesgos del base Llama 3.2 sin evaluacion especifica.
- Riesgo de alucinacion en nombres de tablas o columnas no presentes en el esquema, especialmente en preguntas dificiles (38% de acierto en la categoria dificil).
- La licencia Llama 3.2 Community License impone restricciones de uso comercial y obligaciones de atribucion; debe revisarse antes de un despliegue en produccion.
- No se documenta la longitud de contexto soportada, lo que impide garantizar el comportamiento con esquemas grandes.
- El modelo no incluye mecanismos de validacion ni ejecucion de la consulta; en produccion es necesario anadir un validador sintactico y un ejecutor con permisos restringidos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sam-2610/Llama-3.2-3B-Text2SQL-GGUF
- Adaptador QLoRA: https://huggingface.co/Sam-2610/Llama-3.2-3B-Text2SQL-QLoRA
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- llama.cpp: https://github.com/ggerganov/llama.cpp
