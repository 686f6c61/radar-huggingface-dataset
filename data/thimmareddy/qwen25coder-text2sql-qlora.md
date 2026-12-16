# Thimmareddy/qwen25coder-text2sql-qlora

## Resumen

`Thimmareddy/qwen25coder-text2sql-qlora` es un adaptador LoRA entrenado con QLoRA de 4 bits sobre el modelo base `Qwen/Qwen2.5-Coder-1.5B-Instruct`. Su proposito es especializar un modelo de codigo pequeno en la tarea text-to-SQL: dado un esquema de base de datos expresado con sentencias `CREATE TABLE` o `CREATE VIEW` y una pregunta en lenguaje natural, generar una unica consulta SQL.

El adaptador se entreno con Unsloth y TRL sobre un subconjunto de 20.000 filas del dataset `gretelai/synthetic_text_to_sql`, con un maximo de 2048 tokens de secuencia, un learning rate de 2e-4, una epoca y enmascaramiento de perdida solo en la respuesta. El adaptador tiene 18.464.768 parametros entrenables, un 1,18% de los 1.562.179.072 parametros del modelo base, lo que da un artefacto muy ligero (el repositorio ocupa 0,1 GB).

Es relevante porque demuestra que un fine-tuning QLoRA de bajo coste (27,5 minutos en una Tesla T4 gratuita de Colab, con 9,9 GB de memoria GPU pico) mejora de forma medible la precision de ejecucion de un modelo de 1,5B en text-to-SQL, especialmente en dominios no vistos. No obstante, el propio autor lo restringe a prototipado y demostracion, no a bases de datos en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-Coder) con adaptador LoRA (PEFT) |
| Parametros totales | 1.562.179.072 en el modelo base; 18.464.768 entrenables en el adaptador (1,18%) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens durante el entrenamiento; la ventana nativa del modelo base no se indica en la informacion disponible |
| Tipos de cuantizacion | QLoRA 4-bit NF4 para el entrenamiento del adaptador; el adaptador se distribuye en safetensors sin cuantizar |
| Idiomas soportados | Ingles (`en` segun la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere cargar el modelo base `Qwen/Qwen2.5-Coder-1.5B-Instruct` |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen2.5-Coder-1.5B-Instruct`, un transformer decoder-only de 1,5B parametros. La configuracion LoRA usa rango `r=16`, `lora_alpha=16`, `lora_dropout=0` y modulos objetivo `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`. El entrenamiento se realizo con QLoRA de 4 bits (base en NF4) mediante Unsloth y TRL.

Los hiperparametros documentados son: `N_TRAIN = 20.000` filas (excluyendo 5 dominios reservados), `MAX_SEQ = 2048`, `lr = 2e-4`, optimizador `adamw_8bit`, batch efectivo de 16 (`4 x 4`, `packing=False`), 1 epoca, enmascaramiento de perdida solo en la respuesta y semilla 3407. El entrenamiento se reanudo en el paso 275 de 1.250 desde un checkpoint previo de 3k. El dataset fuente es `gretelai/synthetic_text_to_sql` (Apache-2.0), del que se tomo un subconjunto de 20.000 filas con comprobacion de fugas (leak-checked). No se menciona RLHF ni DPO.

## Capacidades

- Generacion de consultas SQL unicas a partir de un esquema (`CREATE TABLE` / `CREATE VIEW`) y una pregunta en lenguaje natural.
- Razonamiento sobre esquemas pequenos y generacion de SQL para distintos dialectos, aunque el autor advierte de posibles funciones especificas de dialecto erroneas.
- Capacidad de seguir instrucciones mediante plantilla de chat (system/user) heredada del modelo base Instruct.
- Generacion de texto y codigo general como capacidades residuales del modelo base Qwen2.5-Coder-1.5B-Instruct.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Prototipado de asistentes text-to-SQL: el modelo puede recibir un esquema y una pregunta y devolver una consulta SQL para validacion manual, gracias a su entrenamiento especifico con enmascaramiento de perdida en la respuesta.
- Demostracion y benchmarking de pipelines QLoRA: sirve como caso de referencia para medir mejoras de precision de ejecucion con adaptadores de bajo coste (68,7% in-distribution y 77,0% en dominios no vistos segun la evaluacion del autor).
- Generacion de consultas sobre esquemas pequenos en entornos de analisis exploratorio: adecuado para tablas y vistas sencillas en prototipos internos, con revision humana obligatoria.
- Educacion y formacion en SQL: puede usarse como asistente de ejemplo para mostrar como traducir preguntas a SQL, siempre con supervision.
- Evaluacion comparativa de adaptadores: el repositorio incluye `sql_eval.py` y resultados con intervalos de confianza, util para reproducir experimentos de text-to-SQL.
- Integracion en notebooks de investigacion: al ser un adaptador ligero (0,1 GB) sobre un base de 1,5B, se puede cargar en entornos con recursos limitados para experimentos rapidos.
- No es adecuado para ejecucion automatica sobre bases de datos reales: el autor lo restringe explicitamente a `SELECT` de solo lectura sobre datos de muestra.

## Benchmarks y rendimiento

Evaluacion con precision de ejecucion (execution accuracy) y decodificacion greedy, `max_new_tokens=200`, comparacion multiconjunto de filas (redondeo de floats a 4 decimales). DuckDB para los conjuntos Gretel (se omitieron 54/300 ID y 39/300 OOD por incompatibilidades de contexto/gold sintetico) y SQLite para el conjunto ETL de 50 preguntas (0/50 omitidas).

| Sistema | In-distribution (n=246) | Dominios no vistos (n=261) | Validacion ETL (n=50) |
|---|---|---|---|
| Base, zero-shot | 56,5% (IC 50,3-62,6%; validos 84,1%) | 64,8% (IC 58,8-70,3%; validos 91,2%) | 70,0% (IC 56,3-80,9%; validos 90,0%) |
| Base, 3-shot | 64,6% (IC 58,5-70,3%; validos 86,6%) | 63,6% (IC 57,6-69,2%; validos 86,2%) | 66,0% (IC 52,2-77,6%; validos 92,0%) |
| Fine-tuned (QLoRA) | 68,7% (IC 62,7-74,2%; validos 91,1%) | 77,0% (IC 71,5-81,7%; validos 96,9%) | 68,0% (IC 54,2-79,2%; validos 90,0%) |

Pruebas de signos emparejadas (fine-tuned frente a baselines): in-distribution frente a zero-shot +44/-14 (188 empates, p=0,0001) y frente a 3-shot +32/-22 (192 empates, p=0,2203); dominios no vistos frente a zero-shot +37/-5 (219 empates, p=0,0) y frente a 3-shot +42/-7 (212 empates, p=0,0); validacion ETL frente a zero-shot +3/-4 (43 empates, p=1,0) y frente a 3-shot +5/-4 (41 empates, p=1,0).

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador ocupa 0,1 GB; el modelo base de 1,5B en float32 requiere aproximadamente 6 GB, y en cuantizacion de 4 bits alrededor de 1-2 GB (estimacion orientativa, no documentada por el autor).
- GPU recomendadas: el propio autor entreno en una Tesla T4 de 15,6 GB (9,9 GB pico). Para inferencia basta una GPU consumer con 4-8 GB de VRAM.
- Cabe en GPU consumer: si, por ejemplo RTX 3060, RTX 4060 o superiores, cargando el base en cuantizacion o float16.
- Opciones de despliegue: el ejemplo usa `transformers` + `peft` (`PeftModel.from_pretrained`). No se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI; al ser un adaptador LoRA sobre un base Qwen2.5-Coder, seria posible fusionarlo y exportarlo a GGUF, pero no esta verificado en la informacion disponible.
- Latencia y throughput: no disponibles. El entrenamiento completo duro 27,5 minutos en una T4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento text-to-SQL | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Thimmareddy/qwen25coder-text2sql-qlora | 1,5B base + adaptador LoRA | 2048 (entrenamiento) | 68,7% ID / 77,0% OOD (evaluacion del autor) | Apache-2.0 | Hugging Face (34 descargas) |
| Qwen/Qwen2.5-Coder-1.5B-Instruct (base) | 1,5B | no disponible en esta ficha | 56,5% ID / 64,8% OOD zero-shot; 64,6% ID 3-shot | Apache-2.0 | Hugging Face |
| Alternativas text-to-SQL de mayor tamano | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de modelos comparables de la misma categoria en la informacion proporcionada, salvo el propio modelo base utilizado en la evaluacion.

## Limitaciones y advertencias

- El autor indica explicitamente que no es apto para bases de datos en produccion.
- Riesgo de alucinacion: el modelo puede inventar tablas, columnas o funciones especificas de dialecto (`YEAR()`, `DATE_FORMAT()`).
- No es inmune a prompt injection ni a inyeccion SQL; hay que revisar siempre el SQL generado y restringir la ejecucion a `SELECT` de solo lectura sobre datos de muestra.
- Entrenado solo en ingles; no se documenta soporte multilingue.
- Evaluado sobre esquemas pequenos (`CREATE TABLE` / `CREATE VIEW`); su comportamiento en esquemas grandes o complejos no esta documentado.
- En el conjunto de validacion ETL el fine-tuning no mejoro al base zero-shot (68,0% frente a 70,0%), y las pruebas de signos no alcanzaron significacion estadistica en ese conjunto.
- La evaluacion omite parte de los conjuntos Gretel (54/300 ID y 39/300 OOD) por incompatibilidades de contexto/gold sintetico, lo que puede afectar a la comparabilidad.
- Licencia Apache-2.0 heredada del base y del dataset; permite uso comercial, pero las advertencias de seguridad del autor siguen aplicando.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Thimmareddy/qwen25coder-text2sql-qlora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Dataset: https://huggingface.co/datasets/gretelai/synthetic_text_to_sql
