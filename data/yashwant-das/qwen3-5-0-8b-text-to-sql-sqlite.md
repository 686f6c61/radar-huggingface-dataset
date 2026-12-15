# yashwant-das/Qwen3.5-0.8B-text-to-sql-sqlite

## Resumen

Qwen3.5-0.8B-text-to-SQL-sqlite es un ajuste fino (fine-tuning) del modelo base Qwen/Qwen3.5-0.8B, publicado por el usuario yashwant-das, orientado a la generacion de consultas SQL para SQLite a partir de definiciones de tablas y preguntas en ingles. El ajuste se realizo con LoRA sobre 2.000 ejemplos del dataset sintetico gretelai/synthetic_text_to_sql y el adaptador ya esta fusionado con los pesos base, por lo que se carga como un modelo transformers convencional.

El modelo resuelve una tarea acotada: dado un esquema de tablas (sentencias CREATE TABLE, opcionalmente con filas INSERT de ejemplo) y una pregunta en lenguaje natural, devuelve una unica consulta SQLite. Es relevante como ejemplo de especializacion de un modelo pequeno (0,8B parametros) mediante SFT de bajo coste: el autor lo entrena en un Apple M4 Max en unos 9 minutos y documenta con honestidad sus limitaciones, incluyendo que aproximadamente una de cada tres consultas generadas es incorrecta.

Se trata de un proyecto de aprendizaje, no de un modelo de produccion: la propia model card advierte de que las consultas erroneas a menudo se ejecutan sin error y recomienda validacion humana y conexiones de solo lectura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5-0.8B, familia Qwen3.5) |
| Parametros totales | 0,8B (segun el nombre del modelo base; recuento sin verificar) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-0.8B, un transformer de 0,8B parametros de la familia Qwen3.5, y aplica un ajuste fino supervisado (SFT) con LoRA sobre 2.000 ejemplos del dataset gretelai/synthetic_text_to_sql (Apache 2.0). El adaptador LoRA se fusiona posteriormente en los pesos base, de modo que el resultado es un checkpoint unico cargable con transformers.

Los hiperparametros documentados son: 1 epoca, batch size 8, learning rate 2e-4, LoRA de rango 16 con alpha 32, dropout 0,05 aplicado a todas las capas lineales excepto la capa de salida, precision bfloat16 y semilla 42. El entrenamiento se realizo en un Apple M4 Max en aproximadamente 9 minutos, con Transformers 5.27.1, TRL 1.20.0, PEFT 0.22.0 y PyTorch 2.15.0. El modelo aprendio unicamente de las respuestas SQL, no de las preguntas. No se documenta RLHF, DPO ni ninguna innovacion arquitectonica adicional; el uso de `enable_thinking=False` en el ejemplo de inferencia indica que el modelo base soporta modo de razonamiento (etiquetas think), aunque el ajuste se evalua sin activarlo.

## Capacidades

- Generacion de consultas SQLite a partir de un esquema de tablas y una pregunta en ingles.
- Acepta filas INSERT de ejemplo en el esquema para mostrar el formato de los valores (el autor sugiere usar filas ficticias).
- Formato conversacional con mensaje de sistema fijo: "You write SQLite queries. Use only the tables given. Return one SQL query and nothing else."
- Generacion determinista recomendada (do_sample=False, token mas probable).
- No se documentan capacidades de tool calling, agentes, vision ni audio.
- Capacidad multilingue limitada al ingles.
- El modelo base soporta modo de razonamiento (etiquetas think), desactivado en el ejemplo de uso.

## Casos de uso

- Asistente de consultas para analitica interna: con un esquema pequeno de tablas de negocio y preguntas en ingles, el modelo propone una consulta SQLite que un analista revisa antes de ejecutar; adecuado para prototipos y entornos de solo lectura.
- Generacion de SQL en herramientas de BI o notebooks: integrado como paso previo a la ejecucion, con validacion humana obligatoria, dado que ~33% de las consultas son incorrectas.
- Educacion y aprendizaje de SQL: el modelo sirve como generador de ejemplos de consultas para comparar con la solucion del estudiante, en tablas pequenas y sinteticas.
- Automatizacion de informes sobre datos de prueba: el autor sugiere incluir filas INSERT ficticias en el esquema; el modelo puede generar consultas de agregacion (COUNT, GROUP BY, WHERE) sobre esos datos de ejemplo.
- Evaluacion de pipelines text-to-SQL: util como baseline ligero (0,8B, ejecutable en portatil) para comparar tecnicas de prompting o fine-tuning antes de pasar a modelos mayores.
- Prototipado rapido en local: al ser un modelo de 0,8B con licencia Apache 2.0, cabe en hardware consumer y permite experimentar con la tarea sin coste de API.
- Generacion de consultas en entornos de solo lectura con limite de tiempo: el autor recomienda restringir a consultas de lectura y aplicar timeouts, escenario aplicable a dashboards internos con revision previa.

## Benchmarks y rendimiento

El autor publica una evaluacion propia sobre 300 preguntas del split de test del dataset (ninguna presente en entrenamiento), ejecutando cada consulta en una base SQLite pequena y comparando filas con la referencia:

| 300 preguntas de test | La consulta se ejecuta | Filas correctas |
|---|---|---|
| Qwen3.5-0.8B antes del entrenamiento | 92% | 51% |
| Este modelo | 96% | 67% |

El entrenamiento corrigio 57 preguntas y rompio 11. Una consulta cuenta como incorrecta tambien si devuelve los datos correctos con columnas de mas o de menos. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 1,5 GB en safetensors; con 0,8B parametros en bfloat16 el peso ronda 1,6 GB, por lo que la inferencia cabe holgadamente en GPU consumer de 4-8 GB (estimacion a partir del tamano del repo, no publicada por el autor).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4070, RTX 4090) o incluso CPU; el autor entreno en un Apple M4 Max, lo que indica que la inferencia es viable en hardware de portatil.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 4 GB o mas de VRAM.
- Opciones de despliegue: transformers (probado con Transformers 5.27.1, torch y accelerate); no se documentan vLLM, llama.cpp, Ollama ni TGI, aunque el formato safetensors es compatible con el ecosistema transformers.
- Latencia y throughput: no disponible; el autor solo reporta ~9 minutos de entrenamiento en Apple M4 Max.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento text-to-SQL (filas correctas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Qwen3.5-0.8B-text-to-sql-sqlite) | 0,8B | no disponible | 67% (300 preguntas, SQLite) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-0.8B (base) | 0,8B | no disponible | 51% (misma evaluacion) | Apache 2.0 | Hugging Face |
| Otros modelos text-to-SQL de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de otros modelos text-to-SQL en la informacion proporcionada; la unica comparacion documentada es frente al modelo base.

## Limitaciones y advertencias

- Aproximadamente una de cada tres consultas generadas es incorrecta, y una consulta erronea a menudo se ejecuta sin error; el propio autor lo advierte.
- Solo SQLite; otras bases de datos usan SQL ligeramente distinto.
- Solo ingles, y probado unicamente con tablas pequenas y sinteticas; bases de datos reales grandes con muchas tablas son mucho mas dificiles.
- Puede inventar nombres de tablas o columnas inexistentes.
- Los joins entre varias tablas y las preguntas con varios pasos fallan con mas frecuencia (no medido por separado).
- Ejemplo de fallo documentado: ante "Which suite had the slowest run?", genera `SELECT suite, MAX(seconds) FROM test_runs GROUP BY suite;`, que se ejecuta pero lista todas las suites en lugar de solo la mas lenta.
- Riesgo de alucinacion en SQL: consultas plausibles pero semanticamente incorrectas.
- Recomendaciones de seguridad del autor: mostrar la consulta a una persona antes de ejecutarla, usar conexion de solo lectura o copia de los datos, permitir solo consultas de lectura con limite de tiempo y no conectar el modelo a una base de datos consultable por usuarios no confiables.
- Licencia Apache 2.0, igual que el modelo base Qwen3.5-0.8B; no hay restricciones comerciales documentadas mas alla de las de dicha licencia.
- Proyecto de aprendizaje con 0 descargas y 0 likes en el momento de la consulta; sin garantias de mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yashwant-das/Qwen3.5-0.8B-text-to-sql-sqlite
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Dataset de entrenamiento: https://huggingface.co/datasets/gretelai/synthetic_text_to_sql
