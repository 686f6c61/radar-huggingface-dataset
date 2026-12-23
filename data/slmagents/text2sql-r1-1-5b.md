# slmagents/Text2SQL-R1-1.5B

## Resumen

SLMAgents Text2SQL-R1-1.5B es un modelo de lenguaje pequeno (SLM) de 1.543.714.304 parametros especializado en generacion de consultas SQL a partir de esquemas de base de datos y preguntas en lenguaje natural (text-to-SQL / NL2SQL). Lo desarrolla el proyecto slmagents y se construye como un fine-tuning de Qwen/Qwen2.5-Coder-1.5B-Instruct mediante una tecnica que el autor denomina Weight-Space Programming (WSP) y auto-correccion condicional en pesos con etiquetas think.

El modelo resuelve un problema acotado pero critico en produccion: traducir preguntas de negocio a SQL ejecutable sobre esquemas relacionales reales (SQLite, PostgreSQL, MySQL, DuckDB) sin depender de APIs en la nube. Su relevancia actual radica en que, con 1,65 GB de huella en memoria, el autor declara un 85,0 % de exactitud de ejecucion y un 100,0 % de SQL valido y ejecutable tanto en Spider 1.0 Dev como en un benchmark propio de comercio electronico de 15 tablas, superando en esas metricas a modelos de 3B y 7B y a APIs comerciales como gpt-4o-mini.

La arquitectura base es Qwen2 (decoder-only transformer) con licencia Apache 2.0, pesos en safetensors, soporte declarado unicamente para ingles y orientado a despliegue local, edge y entornos con vLLM o transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2 (transformer decoder-only), fine-tune de Qwen/Qwen2.5-Coder-1.5B-Instruct |
| Parametros totales | 1.543.714.304 (1,54B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP16 safetensors (flagship), GGUF Q8_0, MLX 8-bit, ONNX INT4 (variantes de la familia) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers); variantes GGUF, MLX y ONNX en el repositorio de la coleccion |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-1.5B-Instruct, un transformer decoder-only de la familia Qwen2 con atencion causal estandar. Sobre esa base se aplica un fine-tuning especializado en text-to-SQL, descrito por el autor como Weight-Space Programming (WSP) con auto-correccion condicional "en pesos" y etiquetas think, es decir, el modelo emite un razonamiento intermedio antes de la consulta final y puede corregirse a si mismo cuando detecta un error en el SQL generado.

Los datos de entrenamiento declarados son trl-lab/SQaLe-text-to-SQL-dataset y xlangai/spider, con evaluacion zero-shot sobre Spider 1.0 Dev y un conjunto propio de comercio electronico de 15 tablas. No se especifica el numero total de tokens de entrenamiento ni la composicion exacta del dataset, ni si se empleo RLHF o DPO. El autor menciona tecnicas de self-correction y exec-vote (votacion por ejecucion) en la variante flagship, que elevan la exactitud a costa de mayor latencia (6624 ms de media en el benchmark de comercio electronico).

## Capacidades

- Generacion de consultas SQL a partir de un esquema DDL y una pregunta en lenguaje natural.
- Razonamiento intermedio con etiquetas think antes de producir el SQL final.
- Auto-correccion: detecta y corrige errores en la consulta generada.
- Compatibilidad con dialectos SQLite, PostgreSQL, MySQL y DuckDB (segun los tags del modelo).
- Soporte de negacion relacional (EXCEPT / NOT IN), agregaciones multi-tabla, claves foraneas no coincidentes y trampas con NULL, segun los ejemplos de la model card.
- Integracion con transformers, vLLM, text-generation-inference y endpoints compatibles.
- Orientado a agentes y a pipelines de IA agentica (tags agentic-ai, database).
- Capacidades multilingues: no disponible; el modelo declara solo ingles.
- Vision, audio y tool calling: no disponible en la informacion proporcionada.

## Casos de uso

- Asistentes de analitica de negocio: un usuario pregunta "quien gasto mas en pedidos completados" y el modelo genera la consulta SQL sobre el esquema de clientes y pedidos, ejecutable directamente contra SQLite o PostgreSQL.
- Generacion de SQL en produccion con auto-correccion: el modelo emite un borrador, lo revisa con etiquetas think y entrega una version corregida, reduciendo el porcentaje de consultas invalidas en pipelines automatizados.
- Consultas sobre esquemas grandes de comercio electronico: el autor lo evalua sobre un esquema normalizado de 15 tablas con claves foraneas no coincidentes, escenario tipico de ERPs y bases de datos de ventas.
- Despliegue en edge y entornos sin conexion: con 1,65 GB en memoria y variantes ONNX INT4 de 998 MB, puede ejecutarse en portatiles o dispositivos con CPU para cuadros de mando internos con datos sensibles que no pueden salir a la nube.
- Integracion en agentes de bases de datos: el modelo puede actuar como generador de consultas dentro de un agente que planifica, ejecuta y valida resultados multi-paso sobre un almacen relacional.
- Herramientas de BI self-service: traducir preguntas de usuarios no tecnicos a SQL para generar informes bajo demanda, con coste de API cero.
- Generacion de consultas de negacion relacional: casos como "correos de clientes sin factura superior a 500", resueltos con EXCEPT o NOT IN, segun los ejemplos oficiales.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados por un tercero):

| Modelo | Parametros / tamano | E-Commerce 20 EX | E-Commerce SQL valido | Spider Dev 100 EX | Spider SQL valido | Spider Norm. Exact Match | Latencia media (E-Commerce) |
|---|---:|---:|---:|---:|---:|---:|---:|
| SLMAgents Text2SQL-R1-1.5B (Self-Correct + Exec-Vote) | 1,5B (1,65 GB) | 85,0 % | 100,0 % | 85,0 % | 100,0 % | 45,0 % | 6624 ms |
| SLMAgents Text2SQL-R1-1.5B-GGUF (Q8_0 Self-Correct) | 1,5B (1,65 GB) | 85,0 % | 100,0 % | 80,0 % | 98,0 % | 44,0 % | 509 ms |
| SLMAgents Text2SQL-R1-1.5B-MLX-8bit (1-Pass Greedy) | 1,5B (1,65 GB) | 75,0 % | 90,0 % | 80,0 % | 97,0 % | 44,0 % | 602 ms |
| SLMAgents Text2SQL-R1-1.5B-ONNX (Pure-CPU INT4 1-Pass) | 1,5B (998 MB) | 75,0 % | 100,0 % | 80,0 % | 97,0 % | 44,0 % | 2566 ms |
| OpenAI gpt-6-luna | Cloud API | 75,0 % | 100,0 % | 83,0 % | 100,0 % | 22,0 % | 2346 ms |
| OpenAI gpt-5.6-luna | Cloud API | 75,0 % | 100,0 % | 85,0 % | 100,0 % | 16,0 % | 2256 ms |
| OpenAI gpt-4.1-mini | Cloud API | 80,0 % | 100,0 % | 87,0 % | 100,0 % | 20,0 % | 1452 ms |
| OpenAI gpt-4o-mini | Cloud API | 70,0 % | 100,0 % | 84,0 % | 100,0 % | 17,0 % | 1211 ms |
| Defog SQLCoder-7B-2 (Q4_K_M) | 7,0B (4,1 GB) | 70,0 % | 90,0 % | 58,0 % | 78,0 % | 0,0 % | 2128 ms |
| Microsoft Phi-3.5-mini-instruct (4-bit) | 3,8B (2,2 GB) | 70,0 % | 95,0 % | 51,0 % | 71,0 % | 4,0 % | 1953 ms |
| Meta Llama-3.2-3B-Instruct (4-bit) | 3,2B (1,8 GB) | 45,0 % | 80,0 % | 61,0 % | 85,0 % | 14,0 % | 863 ms |
| Qwen2.5-Coder-3B-Instruct (4-bit) | 3,1B (1,7 GB) | 70,0 % | 95,0 % | 69,0 % | 89,0 % | 17,0 % | 1004 ms |
| Prem-1B-SQL (Q4_K_M) | 1,3B (873 MB) | 50,0 % | 85,0 % | 86,0 % | 96,0 % | 44,0 % | 500 ms |
| Qwen2.5-Coder-1.5B-Instruct (Base) | 1,5B (868 MB) | 55,0 % | 80,0 % | 60,0 % | 80,0 % | 19,0 % | 912 ms |

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,65 GB en FP16 para la variante flagship; 998 MB para la variante ONNX INT4; 873-868 MB para cuantizaciones de 4 bits del modelo base.
- GPU recomendadas: no se especifican modelos concretos; por tamano, cabe en cualquier GPU consumer con al menos 2 GB de VRAM (GTX 1650, RTX 3050 en adelante, RTX 4090 con margen amplio) y en aceleradores de datacenter como A100 o H100 sin problema.
- Cabe en GPU consumer: si, en practicamente todas las GPU consumer modernas; tambien en CPU pura con la variante ONNX INT4.
- Opciones de despliegue: transformers, vLLM, text-generation-inference, endpoints compatibles; variantes GGUF para llama.cpp/Ollama y variante MLX para Apple Silicon.
- Latencia y throughput estimados: segun el autor, 6624 ms de latencia media por consulta en la variante flagship con self-correct + exec-vote sobre E-Commerce 20; 509 ms con la variante GGUF Q8_0; 602 ms con MLX 8-bit; 2566 ms con ONNX INT4 en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Spider Dev EX | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| SLMAgents Text2SQL-R1-1.5B | 1,54B | no disponible | 85,0 % | Apache 2.0 | Hugging Face, pesos completos |
| Qwen2.5-Coder-1.5B-Instruct (base) | 1,54B | no disponible | 60,0 % | Apache 2.0 | Hugging Face |
| Prem-1B-SQL | 1,3B | no disponible | 86,0 % | no disponible | Hugging Face |
| Defog SQLCoder-7B-2 | 7,0B | no disponible | 58,0 % | no disponible | Hugging Face |
| Qwen2.5-Coder-3B-Instruct | 3,1B | no disponible | 69,0 % | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no estan verificados por terceros; los resultados de modelos de OpenAI y de otros modelos abiertos se presentan en la misma tabla sin metodologia independiente.
- El modelo solo declara soporte de ingles; las preguntas en castellano u otros idiomas no estan cubiertas oficialmente.
- Riesgo de alucinacion en nombres de columnas, tablas o funciones SQL cuando el esquema es ambiguo o incompleto; la auto-correccion reduce pero no elimina este riesgo.
- La variante flagship con self-correct + exec-vote tiene una latencia media de 6624 ms, considerablemente mayor que las variantes de una sola pasada.
- La longitud de contexto no esta documentada, lo que limita la planificacion de esquemas muy grandes sin truncado previo.
- El modelo esta especializado en text-to-SQL; no es adecuado como modelo generalista de conversacion, razonamiento abierto o generacion de codigo fuera del ambito SQL.
- Aunque la licencia es Apache 2.0, conviene revisar las licencias de los datasets de entrenamiento (SQaLe, Spider) para usos comerciales especificos.
- El numero de descargas (58) y likes (0) indica un modelo muy reciente y poco validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/slmagents/Text2SQL-R1-1.5B
- Coleccion Text2SQL-R1-1.5B: https://huggingface.co/collections/slmagents/slmagents-text2sql-r1-15b-6b2413bf5975c2e1610456c7
- Documentacion del autor: https://www.slmagents.ai/sql.html
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Dataset SQaLe text-to-SQL: https://huggingface.co/datasets/trl-lab/SQaLe-text-to-SQL-dataset
- Dataset Spider: https://huggingface.co/datasets/xlangai/spider
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
