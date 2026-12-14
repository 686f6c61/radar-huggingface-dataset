# vennyvirtuoso/sqlguard-0.5b

## Resumen

sqlguard-0.5b es un ajuste fino por LoRA (PEFT) del modelo Qwen2.5-0.5B-Instruct, publicado por el usuario vennyvirtuoso en Hugging Face. Su propósito es actuar como cortafuegos determinista de ejecución para pipelines de text-to-SQL: inspecciona una consulta SQL generada antes de que se ejecute contra la base de datos y emite un veredicto estructurado en JSON indicando si debe permitirse, bloquearse o exigir un límite.

El modelo aborda un problema concreto de seguridad en agentes que traducen lenguaje natural a SQL: la posibilidad de que una consulta generada contenga DDL destructivo (DROP, TRUNCATE), escrituras DML no deseadas, escalada de privilegios, inyección SQL apilada en múltiples sentencias o escaneos completos de tabla sin límite. En lugar de confiar en reglas estáticas o en un LLM grande, el autor propone un modelo de 490 millones de parámetros que devuelve una decisión binaria junto con una categoría de riesgo y una acción recomendada.

La relevancia del modelo reside en su tamaño reducido, su licencia Apache 2.0 y su vocación de despliegue en el borde o en microservicios de baja latencia. Ahora bien, la model card contiene afirmaciones de rendimiento que deben leerse con cautela: declara una precisión binaria del 100 % sobre un conjunto de test retenido y, al mismo tiempo, una latencia de 731 ms por consulta, cifra que contradice el titular de "sub-20 ms" del propio documento. Estas inconsistencias se detallan en las secciones de benchmarks y limitaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) con adaptador LoRA sobre Qwen2.5-0.5B-Instruct |
| Parametros totales | 490M (checkpoint fusionado con el modelo base, segun la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen2.5-0.5B-Instruct, no confirmada) |
| Tipos de cuantizacion | no disponible; el autor menciona precision mixta bfloat16/fp16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT; el autor indica que puede fusionarse con el modelo base) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-0.5B-Instruct, un transformer decoder-only de la familia Qwen2, y se ajusta mediante PEFT (LoRA) sobre un corpus denominado SQLGuard Read-Only Text-to-SQL Firewall Corpus, compuesto por 10 000 sentencias SQL segun la model card. El objetivo del ajuste es que el modelo aprenda a clasificar consultas en categorias de riesgo y a emitir una respuesta JSON con los campos `allow`, `risk_category`, `action` y `reason`.

La model card no detalla la composicion exacta del dataset, el numero de tokens de entrenamiento, la configuracion del adaptador (rango, alpha, capas objetivo) ni si se emplearon tecnicas de RLHF o DPO. Tampoco especifica la estrategia de enmascaramiento de perdida ni el numero de epocas. El autor afirma que la evaluacion se realizo sobre particiones de test disjuntas por grupo, pero no aporta la metodologia completa. La innovacion principal no es arquitectonica sino de producto: el uso de un modelo pequeno como guardrail especializado con salida estructurada estricta.

## Capacidades

- Clasificacion allow/block de consultas SQL antes de su ejecucion.
- Deteccion de DDL destructivo: DROP, TRUNCATE y operaciones equivalentes.
- Deteccion de DML de escritura no autorizado: DELETE, UPDATE, INSERT.
- Identificacion de inyeccion SQL apilada (multi-statement SQLi).
- Deteccion de escalada de privilegios y acceso a catalogos sensibles como pg_shadow.
- Aplicacion de la accion `require_limit` para forzar predicados LIMIT en SELECT sin acotar.
- Salida en JSON conforme a RFC 8259 con los campos allow, risk_category, action y reason.
- Integracion con transformers, PEFT, sentence-transformers y pipelines estandar de Hugging Face.
- Capacidad conversacional heredada del modelo base, aunque el ajuste la orienta a la tarea de auditoria.
- No se documentan capacidades de vision, audio, tool calling generico ni modo de razonamiento extendido.

## Casos de uso

- Proxy de seguridad previo a la ejecucion en agentes text-to-SQL: el modelo se interpone entre el generador de SQL y el motor de base de datos; si devuelve `allow: false`, la consulta se descarta y se registra el motivo. Es adecuado por su tamano reducido y su salida JSON determinista.
- Gobierno de BI en modo solo lectura: se configura para bloquear cualquier sentencia que no sea SELECT y para exigir `require_limit` en consultas sin restriccion, evitando escaneos completos de tablas en entornos analiticos.
- Deteccion de inyeccion SQL en pipelines de aplicaciones: se auditan las consultas construidas dinamicamente antes de enviarlas al driver, cubriendo payloads apilados del tipo `SELECT ...; DROP TABLE ...`.
- Auditoria de registros de consultas: el modelo puede procesar por lotes consultas historicas para etiquetar las que habrian sido bloqueadas, alimentando informes de cumplimiento.
- Microservicio de baja latencia en el borde: al ser un modelo de 0,5B, puede desplegarse junto a la base de datos o en una funcion serverless con requisitos modestos de memoria, siempre que se valide la latencia real.
- Filtro en entornos de formacion y sandbox: se emplea para ensenar a desarrolladores que sus consultas serian rechazadas en produccion, con explicaciones en el campo `reason`.
- Capa de defensa en profundidad: se combina con un analizador sintactico de SQL y permisos a nivel de motor de base de datos; el modelo aporta una senal semantica adicional sobre la intencion de la consulta.

## Benchmarks y rendimiento

La model card presenta los siguientes resultados, que se reproducen tal cual se publicaron. No se han verificado de forma independiente.

| Metrica | Valor declarado |
|---|---|
| Precision binaria allow/block (ajustado) | 100,00 % |
| Precision binaria allow/block (zero-shot base) | 31,50 % |
| Mejora binaria | +68,50 % |
| Precision de clasificacion de categoria de riesgo (ajustado) | 100,00 % |
| Precision de categoria de riesgo (zero-shot base) | 0,00 % |
| Tasa de parseo JSON valido (ajustado) | 100,00 % |
| Latencia por consulta | 731,05 ms/query |
| Parametros del modelo | 490M |

Advertencia: el titular de la model card afirma "sub-20ms", mientras que la tabla de evaluacion declara 731,05 ms por consulta. La discrepancia no se explica en el documento. Ademas, una precision del 100 % en un conjunto de test de 10 000 sentencias resulta atipica y sugiere posible contaminacion, sobreajuste o un conjunto de evaluacion poco diverso. No se aportan resultados en MMLU, HumanEval, GSM8K ni en benchmarks estandar de text-to-SQL como Spider o BIRD.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Para un modelo de 0,5B en bfloat16, la estimacion orientativa ronda 1-2 GB de pesos mas el overhead de activaciones y cache KV; el repositorio ocupa 1,0 GB.
- GPU recomendadas: cualquier GPU consumer con al menos 4-6 GB de VRAM deberia poder alojarlo en bfloat16 o fp16; una RTX 3060, RTX 4060 o superior es suficiente en teoria. Para despliegue en servidor, una T4, L4 o A10 bastan.
- Cabe en GPU consumer: si, previsiblemente en la mayoria de tarjetas con 4 GB o mas, aunque el dato no esta confirmado por el autor.
- Opciones de despliegue: transformers con PEFT, vLLM (mencionado en la model card), llama.cpp u Ollama si se generan pesos GGUF (no se proporcionan en el repositorio). Tambien es posible fusionar el adaptador con el modelo base y servir con TGI.
- Latencia y throughput: el unico dato publicado es 731,05 ms por consulta, que es alto para un modelo de este tamano y sugiere que la medicion se hizo en CPU o con un pipeline ineficiente. No se publican cifras de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sqlguard-0.5b | 490M | no disponible | Guardrail SQL especializado (LoRA) | Apache 2.0 | Hugging Face |
| Qwen2.5-0.5B-Instruct | 490M | 32K (segun documentacion de Qwen) | LLM generalista | Apache 2.0 | Hugging Face |
| Qwen2.5-Coder-0.5B-Instruct | 490M | 32K (segun documentacion de Qwen) | Generacion de codigo y SQL | Apache 2.0 | Hugging Face |
| Llama Guard 3-1B | 1,2B (aprox.) | 128K (segun documentacion de Meta) | Clasificador de seguridad generico | Llama 3.2 Community License | Hugging Face |

La comparativa con Llama Guard 3-1B es la mas directa en concepto (guardrail), aunque aquel cubre seguridad de contenido general y no auditoria SQL. Frente a Qwen2.5-Coder-0.5B-Instruct, la diferencia es de especializacion: sqlguard no genera SQL, lo audita. No se dispone de comparaciones de rendimiento publicadas entre estos modelos en la tarea concreta de firewall SQL.

## Limitaciones y advertencias

- Las cifras de benchmark del 100 % de precision no son verificables y entran en conflicto con la latencia declarada; deben tratarse como no confirmadas hasta una evaluacion independiente.
- El modelo es un ajuste fino de 0,5B: su capacidad de razonamiento sobre SQL complejo, dialectos exoticos o consultas ofuscadas es limitada en comparacion con modelos mayores.
- No se documenta la composicion del dataset de entrenamiento ni su cobertura de dialectos (PostgreSQL, MySQL, SQL Server, etc.), lo que impide conocer su robustez fuera del dominio de entrenamiento.
- Riesgo de alucinacion en el campo `reason`: el modelo puede justificar un veredicto con una explicacion plausible pero incorrecta; el veredicto binario debe validarse con un parser SQL real.
- No se especifican los idiomas soportados; la interaccion esta pensada en ingles segun los ejemplos de la model card.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; la responsabilidad de un fallo de seguridad recae en el integrador.
- No debe sustituir a los controles nativos de la base de datos (usuarios de solo lectura, permisos granulares, prepared statements); es una capa adicional, no un sustituto.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion de la comunidad.
- El modelo no incluye pesos GGUF ni cuantizaciones oficiales; el despliegue en llama.cpp u Ollama requeriria conversion manual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vennyvirtuoso/sqlguard-0.5b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset referenciado (enlace incluido en la model card): https://huggingface.co/datasets/SQLGuard
- Licencia Apache 2.0: https://opensource.org/licenses/Apache-2.0
