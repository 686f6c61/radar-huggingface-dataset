# vennyvirtuoso/qwen2.5-0.5b-text-to-sql

## Resumen

El modelo `qwen2.5-0.5b-text-to-sql` es un ajuste fino mediante LoRA (PEFT) del modelo base Qwen2.5-0.5B-Instruct, publicado por el usuario vennyvirtuoso en Hugging Face. Su proposito es actuar como un parser semantico especializado en la tarea text-to-SQL: recibe un esquema de base de datos en formato DDL y una pregunta en lenguaje natural, y genera la consulta SQL correspondiente. El modelo se entrena sobre el dataset sintetico `gretelai/synthetic_text_to_sql`, orientado a SQLite y a dialectos relacionales estandar.

La relevancia de esta ficha radica en su tamano extremadamente reducido (0,5 mil millones de parametros) combinado con una licencia Apache 2.0 permisiva, lo que lo hace candidato para despliegues en el borde, microservicios de baja latencia y copilotos de bases de datos que operan en entornos con recursos limitados o con requisitos de privacidad estrictos. El autor declara que el ajuste se evaluo sobre particiones de test disjuntas por grupo para medir la generalizacion a dominios de base de datos no vistos.

No obstante, la informacion publicada es escasa: no se detallan hiperparametros de entrenamiento, numero de tokens de entrenamiento, composicion exacta del dataset ni resultados de benchmarks estandar como Spider o BIRD. Los unicos datos cuantitativos disponibles son la perdida de test (0,4837) y la perplejidad de test (1,6220), que no son comparables directamente con metricas de exactitud de ejecucion SQL.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA sobre el modelo base |
| Parametros totales | 0,5 mil millones (modelo base Qwen2.5-0.5B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5-0.5B-Instruct soporta hasta 32 768 tokens, segun la documentacion de Qwen) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; el adaptador se distribuye en safetensors y el modelo base admite cuantizacion GGUF/AWQ mediante herramientas externas |
| Idiomas soportados | no disponible (el modelo base Qwen2.5 es multilingue, pero la model card no especifica idiomas para este ajuste) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA PEFT); requiere cargar el modelo base por separado |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (PEFT) entrenado sobre Qwen2.5-0.5B-Instruct, un transformer decoder-only de 0,5 mil millones de parametros. El ajuste se realiza con precision mixta (bfloat16 / fp16) sobre el dataset `gretelai/synthetic_text_to_sql`, que contiene pares de esquema DDL, pregunta en lenguaje natural y consulta SQL de referencia, con enfasis en SQLite. El autor indica que la evaluacion se realizo sobre particiones de test disjuntas por grupo (group-disjoint) para medir la generalizacion zero-shot a esquemas no vistos.

No se especifican en la model card el numero de tokens de entrenamiento, la composicion exacta del dataset, la configuracion de LoRA (rango, alpha, modulos objetivo), la tasa de aprendizaje ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal; el modelo hereda la arquitectura estandar de Qwen2.5. El prompt de sistema recomendado por el autor es: "You are an expert SQL engineer. Given the database schema and question, write the exact SQL query that answers the question."

## Capacidades

- Generacion de consultas SQL a partir de esquemas DDL y preguntas en lenguaje natural (text-to-SQL).
- Generacion de sentencias DDL y DML condicionadas por esquema, segun la model card.
- Soporte de conversacion multi-turno mediante la plantilla de chat del modelo base Qwen2.5 (apply_chat_template).
- Capacidad de ejecucion en modo determinista (do_sample=False) con temperatura baja, recomendada por el autor para tareas SQL.
- Integracion con el ecosistema Hugging Face (`transformers`, `peft`, `accelerate`).
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo thinking en la informacion disponible.
- Capacidades multilingues: no disponibles; el modelo base es multilingue, pero el ajuste se ha realizado sobre un dataset sintetico presumiblemente en ingles y no se especifican idiomas de salida.

## Casos de uso

- Copiloto de business intelligence: el modelo recibe el esquema de un data warehouse y una pregunta de negocio ("cuales fueron las ventas por region el ultimo trimestre") y devuelve la consulta SQL lista para ejecutar en PostgreSQL o MySQL, reduciendo la dependencia de analistas para consultas ad hoc.
- Consulta de bases de datos para usuarios no tecnicos: integrado en una interfaz de chat, permite a usuarios sin conocimientos de SQL obtener respuestas sobre datos relacionales a partir de preguntas en lenguaje natural, con el esquema inyectado en el prompt de sistema.
- Microservicio de baja latencia en el borde: con solo 0,5B de parametros, puede desplegarse en CPU o GPU consumer y responder en milisegundos, lo que lo hace adecuado para entornos con restricciones de latencia o sin acelerador dedicado.
- Analitica offline con privacidad de datos: al poder ejecutarse localmente con llama.cpp u Ollama, permite generar SQL sobre bases de datos sensibles sin enviar esquemas ni datos a servicios en la nube.
- Generacion de migraciones y DDL: el modelo puede producir sentencias de creacion y alteracion de tablas a partir de descripciones en lenguaje natural, util en pipelines de integracion continua para bases de datos.
- Educacion y formacion en SQL: sirve como generador de ejemplos de consultas a partir de enunciados, util para crear ejercicios o para explicar la traduccion de una pregunta a SQL en herramientas docentes.
- Preprocesamiento en pipelines de datos: puede convertir especificaciones en lenguaje natural de analistas en consultas ejecutables dentro de un orquestador (Airflow, dbt) antes de su validacion humana.

## Benchmarks y rendimiento

Los unicos datos publicados por el autor en la model card son los siguientes:

| Metrica | Valor |
|---|---|
| test_loss | 0,4837 |
| test_perplexity | 1,6220 |

No se han publicado resultados de benchmarks estandar de text-to-SQL (Spider, BIRD, WikiSQL) ni comparaciones con modelos similares en la informacion disponible. La perplejidad de 1,6220 no es directamente interpretable como exactitud de ejecucion SQL y no permite comparar con la metrica execution accuracy habitual en la literatura.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB en bfloat16/fp16 para el modelo base de 0,5B, mas el adaptador LoRA (de pocos MB); en cuantizacion de 4 bits puede reducirse por debajo de 0,5 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente (RTX 3060, RTX 4060, RTX 4090); tambien funciona en CPU para cargas de baja concurrencia.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 2 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: vLLM, Hugging Face TGI, Ollama y llama.cpp (segun la model card); tambien es posible servirlo con `transformers` + `peft` directamente.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo, se espera latencia de decenas de milisegundos por consulta en GPU consumer, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen2.5-0.5b-text-to-sql (este) | 0,5B + LoRA | no disponible (base: 32k) | Text-to-SQL especializado | Apache 2.0 | Hugging Face |
| Qwen2.5-0.5B-Instruct (base) | 0,5B | 32 768 tokens | Instruccion general | Apache 2.0 | Hugging Face |
| Qwen2.5-Coder-0.5B-Instruct | 0,5B | 32 768 tokens | Codigo general | Apache 2.0 | Hugging Face |
| Modelos text-to-SQL de mayor tamano (p. ej. variantes de 7B) | 7B o mas | variable | Text-to-SQL | variable | Hugging Face |

No se dispone de resultados de benchmarks comparativos publicados en la informacion proporcionada para establecer una comparacion cuantitativa con alternativas. La comparativa anterior es estructural (tamano, contexto, licencia) y no de rendimiento.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al entrenarse sobre un dataset sintetico, puede reflejar sesgos de la generacion sintetica y del dominio SQLite.
- Riesgo de alucinacion: como todo modelo generativo, puede producir columnas, tablas o funciones SQL inexistentes en el esquema proporcionado; se recomienda validacion sintactica y de ejecucion antes de usar la consulta en produccion.
- Limitaciones de contexto e idioma: la model card no especifica la longitud de contexto efectiva del ajuste ni los idiomas soportados; el dataset de entrenamiento parece orientado al ingles y a SQLite, por lo que el rendimiento en otros dialectos (PostgreSQL, MySQL) o idiomas no esta garantizado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las licencias del modelo base (Qwen2.5-0.5B-Instruct, Apache 2.0) y del dataset (`gretelai/synthetic_text_to_sql`) antes de un despliegue comercial.
- Caveats para produccion: el modelo es un adaptador LoRA y requiere cargar el modelo base por separado; el repositorio tiene un tamano de 0,0 GB segun los metadatos, lo que sugiere que solo contiene los pesos del adaptador. No hay garantias de robustez ante esquemas muy grandes o consultas complejas (joins multiples, subconsultas correlacionadas).
- Metricas limitadas: la unica evaluacion publicada es perdida y perplejidad, sin exactitud de ejecucion SQL, por lo que no se puede afirmar su calidad en tareas reales sin una evaluacion propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vennyvirtuoso/qwen2.5-0.5b-text-to-sql
- Modelo base Qwen2.5-0.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/gretelai/synthetic_text_to_sql
- Repositorio vLLM: https://github.com/vllm-project/vllm
- Repositorio Text Generation Inference: https://github.com/huggingface/text-generation-inference
- Repositorio Ollama: https://github.com/ollama/ollama
- Repositorio llama.cpp: https://github.com/ggerganov/llama.cpp
- Licencia Apache 2.0: https://opensource.org/licenses/Apache-2.0
