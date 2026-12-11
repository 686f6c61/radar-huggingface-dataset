# pedromramon3333/qwen2.5-1.5b-text-to-sql-lora

## Resumen

El modelo `pedromramon3333/qwen2.5-1.5b-text-to-sql-lora` es un adaptador LoRA (Low-Rank Adaptation) publicado por el usuario pedromramon3333 sobre el modelo base Qwen/Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1.500 millones de parametros desarrollado por Alibaba Qwen. El adaptador especializa al modelo base en la tarea de text-to-SQL: recibe un esquema de base de datos en forma de sentencias `CREATE TABLE` junto con una pregunta en lenguaje natural y devuelve una unica consulta SQL como respuesta.

El problema que resuelve es concreto: convertir preguntas de negocio en SQL ejecutable sin que el usuario tenga que conocer el esquema ni la sintaxis. El adaptador se entrena sobre el dataset `b-mc2/sql-create-context` mediante el pipeline `lora-finetuning-pipeline` del propio autor, y segun la model card mejora la metrica de execution match del 53,2 % al 79,3 % sobre 200 filas de test retenidas, con un coste de entrenamiento muy bajo (18,46 millones de parametros entrenables de un total de 1.562 millones, es decir, un 1,18 %).

La relevancia de esta ficha es doble: por un lado, documenta un caso de especializacion ligera y reproducible sobre un modelo pequeno; por otro, advierte de que se trata de un adaptador de autor individual, sin licencia declarada, sin idiomas declarados y sin publicacion de benchmarks frente a terceros. El repositorio ocupa 0,1 GB y fue creado el 11 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen2.5-1.5B-Instruct) con adaptador LoRA |
| Parametros totales | 1.562.179.072 (modelo base); 18.464.768 entrenables en el adaptador |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el entrenamiento uso max sequence length de 512 tokens) |
| Tipos de cuantizacion | El modelo base se cuantizo a 4-bit NF4 (bitsandbytes) durante el entrenamiento; no se declaran otras cuantizaciones para inferencia |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); el modelo base se distribuye aparte |
| Libreria | peft |
| Rango LoRA / alpha / dropout | 16 / 32 / 0,05 |
| Modulos objetivo | q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj |
| Dataset de entrenamiento | b-mc2/sql-create-context |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-1.5B-Instruct, un transformer decoder-only con atencion causal estandar. La intervencion LoRA inserta matrices de bajo rango en las proyecciones de atencion (q_proj, k_proj, v_proj, o_proj) y en las proyecciones del bloque MLP (gate_proj, up_proj, down_proj), con rango 16, alpha 32 y dropout 0,05. El modelo base se mantiene congelado y cuantizado a 4-bit NF4 mediante bitsandbytes durante el entrenamiento, lo que reduce el coste de memoria del ajuste.

El entrenamiento se realizo sobre el dataset `b-mc2/sql-create-context`, que empareja esquemas `CREATE TABLE` con preguntas y consultas SQL de referencia. La configuracion declarada incluye learning rate de 0,0002, batch size efectivo de 16 (8 x 2 de acumulacion de gradientes), longitud maxima de secuencia de 512 tokens y 688 pasos de optimizador. La perdida final de entrenamiento fue de 0,0477 y la de evaluacion de 0,0336. No se menciona en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa; el pipeline de generacion recomendado es greedy decoding (`do_sample=False`).

## Capacidades

- Generacion de SQL a partir de un esquema `CREATE TABLE` y una pregunta en lenguaje natural, devolviendo una unica consulta.
- Generacion de texto conversacional heredada del modelo base Qwen2.5-1.5B-Instruct.
- Soporte de plantilla de chat mediante `apply_chat_template`, con mensaje de sistema que instruye al modelo a responder solo con SQL.
- Capacidad de ejecucion en precision reducida (el modelo base se entreno en 4-bit NF4).
- No se declaran capacidades de tool calling, function calling, agentes multi-paso, vision, audio ni modo thinking en la informacion disponible.
- Capacidades multilingues: no disponibles; el dataset de entrenamiento `sql-create-context` esta mayoritariamente en ingles, pero la model card no lo especifica.

## Casos de uso

- Asistente de consultas sobre bases de datos internas: el adaptador traduce preguntas de analistas a SQL ejecutable contra un esquema dado, reduciendo la dependencia de conocimiento de sintaxis. Es adecuado porque el entrenamiento esta centrado exactamente en el par esquema + pregunta.
- Generacion de SQL en herramientas de BI: integrar el adaptador en un panel donde el usuario escribe en lenguaje natural y el modelo produce la consulta que luego se valida y ejecuta contra SQLite u otro motor compatible.
- Prototipado rapido de interfaces de datos: al ocupar 0,1 GB el adaptador y 1,5B el modelo base, se puede desplegar en una estacion de trabajo para demos internas sin infraestructura dedicada.
- Generacion de consultas de ejemplo para documentacion: el modelo puede producir SQL ilustrativo a partir de esquemas reales para manuales y tutoriales.
- Filtrado y prevalidacion de preguntas: usar el adaptador como primer paso para detectar preguntas que no se pueden responder con el esquema disponible, antes de enviarlas a un analista humano.
- Educacion y formacion en SQL: el modelo puede mostrar la consulta equivalente a una pregunta, sirviendo como apoyo en cursos, siempre con validacion humana y sin garantia de correccion.
- Automatizacion de tareas de reporting: generar consultas de agregacion sencillas (`COUNT`, `SUM`, `GROUP BY`) sobre tablas conocidas, con revision posterior antes de ejecutar en produccion.

## Benchmarks y rendimiento

Datos publicados en la model card, comparando el modelo base con el adaptador fusionado, sobre 200 filas de test retenidas, misma precision y decodificacion greedy:

| Metrica | Base | Fine-tuned |
|---|---|---|
| Execution match | 53,2 % | 79,3 % |
| Exact match | 48,0 % | 72,0 % |
| SQL valido | 97,3 % | 98,4 % |
| Test loss | 0,3100 | 0,0452 |
| Perplexity | 1,363 | 1,046 |

Nota de la model card: execution match y SQL valido se miden sobre las 188 filas cuya consulta de referencia se ejecuta y devuelve filas en bases SQLite sinteticas; el resto de metricas usan las 200 filas. No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base en FP16 requiere aproximadamente 3,1 GB solo para pesos; en 4-bit NF4 baja a unos 0,8-1 GB. Sumando el adaptador (18,5 M de parametros, unos 37 MB en FP16) y el overhead de activaciones y cache KV, se puede operar en torno a 2-3 GB en FP16 y 1-1,5 GB en 4-bit.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (GTX 1650 Super, RTX 3050, RTX 4060, RTX 4090). Para despliegue en servidor, A100 o H100 son sobredimensionadas para este tamano y no aportan ventaja significativa.
- Cabe en GPU consumer: si, en la mayoria de tarjetas con 4 GB o mas, especialmente con cuantizacion 4-bit.
- Opciones de despliegue: `peft` + `transformers` (como muestra la model card), `vLLM` tras fusionar el adaptador, `llama.cpp` u `Ollama` si se convierte a GGUF, y `TGI` tras fusion y exportacion. La model card solo documenta el flujo con `AutoPeftModelForCausalLM`.
- Latencia y throughput: no disponibles en la informacion proporcionada. Con greedy decoding y `max_new_tokens=128` sobre un modelo de 1,5B, la latencia esperada es del orden de decimas de segundo a pocos segundos en GPU consumer, pero no se aportan mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen2.5-1.5b-text-to-sql-lora (este) | 1,5B + LoRA 18,5M | No disponible | Text-to-SQL via LoRA sobre Qwen2.5 | No disponible | Hugging Face, 0 descargas |
| Qwen/Qwen2.5-1.5B-Instruct (base) | 1,5B | No disponible en esta ficha | Instruccion general | Apache 2.0 (segun el modelo base, no verificado aqui) | Hugging Face, ampliamente usado |
| Defog SQLCoder (familias 7B/15B) | 7B-15B | No disponible | Text-to-SQL especializado | No disponible en esta ficha | Hugging Face |
| Otros adaptadores text-to-SQL sobre modelos pequenos | Variable | Variable | LoRA sobre bases de 1-3B | Variable | Hugging Face |

No se dispone de datos de benchmarks comparativos con estos modelos en la informacion proporcionada; la comparacion se limita a tamano, enfoque y disponibilidad.

## Limitaciones y advertencias

- Licencia no declarada: no se especifica si el uso comercial esta permitido. Antes de cualquier despliegue en produccion es imprescindible contactar con el autor o verificar la licencia del modelo base Qwen2.5-1.5B-Instruct.
- Idiomas no declarados: el adaptador se entreno sobre `sql-create-context`, mayoritariamente en ingles; el rendimiento en castellano u otros idiomas no esta verificado.
- Longitud de contexto de entrenamiento limitada a 512 tokens: esquemas de base de datos grandes o preguntas con mucho contexto pueden truncarse o degradar la calidad de la consulta.
- Riesgo de alucinacion: el modelo puede generar tablas o columnas inexistentes, funciones SQL no soportadas por el motor destino o consultas sintacticamente validas pero semanticamente incorrectas. La metrica de SQL valido (98,4 %) no garantiza correccion logica.
- Sesgos del modelo base: Qwen2.5-1.5B-Instruct puede arrastrar sesgos de sus datos de preentrenamiento; el adaptador no los corrige.
- Repositorio sin descargas ni likes y de autoria individual: no hay validacion externa de los resultados reportados en la model card.
- El adaptador no incluye el modelo base: es necesario descargar Qwen/Qwen2.5-1.5B-Instruct por separado y cargarlo junto con el adaptador.
- Fechas del repositorio (creado en diciembre de 2026) posteriores a la fecha habitual de publicacion de Qwen2.5: conviene verificar la integridad del repositorio antes de usarlo.
- No se documentan tecnicas de mitigacion de alucinacion ni validacion automatica de SQL generado; en produccion se recomienda ejecutar en modo solo lectura y con revision humana.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pedromramon3333/qwen2.5-1.5b-text-to-sql-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/b-mc2/sql-create-context
- Pipeline de fine-tuning del autor: https://github.com/piterramon33/lora-finetuning-pipeline
- Documentacion de PEFT: https://huggingface.co/docs/peft
