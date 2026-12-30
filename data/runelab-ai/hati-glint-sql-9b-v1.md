# runelab-ai/Hati-Glint-SQL-9B-v1

## Resumen

Hati Glint SQL (Hati-Glint-SQL-9B-v1) es un modelo de text-to-SQL en turco de 9B de parámetros, desarrollado por RuneLab.ai mediante fine-tuning de Qwen/Qwen3.5-9B. Su proposito es convertir preguntas en lenguaje natural (turco e ingles) en consultas SQLite ejecutables, orientadas a agentes de IA, business intelligence y despliegue on-premise. Segun el autor, es el modelo abierto de text-to-SQL en turco con mejor puntuacion por debajo de 10B entre los evaluados en TURSpider y BIRDTurk.

El modelo mantiene las capacidades generales en turco e ingles de su base (TurkishMMLU 65,11; Belebele-TR 86,22; XCOPA-TR 91,60) y mejora la precision de llamadas a herramientas en familias no vistas en entrenamiento (76,9 -> 78,9 de exact-call accuracy). Ademas es token-efficient: responde en unos 38-53 tokens en modo directo y consume entre 3 y 3,6 veces menos tokens de razonamiento que el modelo base cuando activa el modo think.

Es relevante porque la mayoria de los modelos text-to-SQL se entrenan en ingles y pierden precision con preguntas en turco y con nombres de tablas y columnas en turco. La licencia Apache 2.0 permite uso comercial con atribucion y el despliegue local mantiene los datos fuera de servicios externos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5, tag qwen3_5) |
| Parametros totales | 9B (segun nombre del modelo; recuento de parametros no verificado en la ficha) |
| Parametros activos | No aplica (no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Turco (tr) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer decoder-only de 9B de parametros, y se ha adaptado mediante fine-tuning a la tarea text-to-SQL sobre SQLite. Los tags de la ficha indican que se soportan tool calling y function calling, asi como modo conversacional con etiquetas think para razonamiento. El pipeline declarado en la ficha de Hugging Face es image-text-to-text, aunque el uso descrito se centra en la generacion de consultas SQL.

Los datos de entrenamiento concretos (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada. El autor indica que el fine-tuning preserva la habilidad general en turco e ingles del modelo base y mejora la precision de llamadas a herramientas en familias no vistas durante el entrenamiento.

## Capacidades

- Generacion de consultas SQLite ejecutables a partir de preguntas en turco o ingles.
- Modo directo y modo think (etiquetas think) para razonamiento previo a la generacion de la consulta.
- Modo agente con feedback de ejecucion: permite iterar sobre la consulta a partir del resultado de la ejecucion.
- Tool calling y function calling, con mejora de exact-call accuracy en familias no vistas en entrenamiento.
- Conversacion multi-turno en turco e ingles.
- Capacidades generales de asistencia en turco e ingles heredadas del modelo base.
- Pipeline declarado image-text-to-text en la ficha, aunque la capacidad multimodal no se detalla en la informacion disponible.

## Casos de uso

- Analisis de datos en empresas turcas: un analista formula preguntas en turco sobre una base SQLite y obtiene consultas ejecutables, adecuado porque el modelo se ha entrenado con esquemas y preguntas en turco.
- Automatizacion de business intelligence: integracion en un pipeline que traduce preguntas de negocio a SQL y ejecuta sobre vistas locales, aprovechando el modo agente con feedback para corregir consultas fallidas.
- Agentes de automatizacion de procesos internos: el modelo soporta tool calling y function calling con exact-call accuracy de 78,9 en llamadas turcas no vistas en entrenamiento, lo que permite encadenar consultas a herramientas.
- Despliegue on-premise con datos sensibles: al poder ejecutarse en local con pesos safetensors bajo licencia Apache 2.0, los datos de clientes, financieros o de RRHH no necesitan salir de la empresa.
- Asistencia en SQLite embebido: generacion de consultas para aplicaciones que usan SQLite como almacen local, donde el modelo directo responde en 38-53 tokens.
- Chatbot general en turco: el modelo retiene TurkishMMLU 65,11, Belebele-TR 86,22 y XCOPA-TR 91,60, adecuado para atencion al usuario en turco con contexto empresarial.
- Traduccion de preguntas en ingles a SQL sobre esquemas turcos: con EX directo de 84,24 en Spider en ingles.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados):

| Dataset | Metrica | Modo | Valor |
|---|---|---|---|
| TURSpider (dev) | execution_accuracy | direct | 73,21 |
| TURSpider (dev) | execution_accuracy | thinking | 76,79 |
| TURSpider (dev) | execution_accuracy | agent, thinking + feedback | 77,85 |
| BIRDTurk (dev) | execution_accuracy | direct | 47,26 |
| BIRDTurk (dev) | execution_accuracy | thinking | 54,37 |
| BIRDTurk (dev) | execution_accuracy | agent, thinking + feedback | 55,35 |
| Spider en ingles (dev) | execution_accuracy | direct | 84,24 |

Comparacion frente al modelo base Qwen3.5-9B y Arctic-R1-7B declarada en la model card:

| Modelo | TURSpider EX direct | BIRDTurk EX direct |
|---|---|---|
| Hati Glint SQL 9B | 73,2 | 47,26 |
| Qwen3.5-9B (base) | 64,1 | 40,1 |
| Arctic-R1-7B | No disponible | 43,42 |

Otros datos declarados por el autor: en modo thinking, 3-3,6 veces menos tokens generados que el base (299 frente a 1.089 en TURSpider; 522 frente a 1.582 en BIRDTurk); exact-call accuracy en 1.000 llamadas a herramientas en turco: 76,9 (base) frente a 78,9 (fine-tuned).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para cuantizacion concreta; el repo pesa 19,7 GB en safetensors, por lo que las opciones en precision completa no caben en GPU consumer de 24 GB.
- GPU recomendadas: no disponible; para un modelo de 9B en precisiones reducidas se requiere al menos una GPU consumer de 24 GB o una GPU de datacenter como A100/H100.
- Cabe en GPU consumer: depende de la cuantizacion, dato no disponible en la informacion ofrecida.
- Opciones de despliegue: libreria transformers (declarada en la ficha) y formatos de despliegue compatibles con safetensors; no se detallan opciones como vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible; el autor solo indica que responde en 38-53 tokens en modo directo y con 3-3,6 veces menos tokens en modo thinking.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento text-to-SQL turco | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hati Glint SQL 9B | 9B | No disponible | TURSpider 73,21 / BIRDTurk 47,26 (EX direct) | Apache 2.0 | Hugging Face (runelab-ai/Hati-Glint-SQL-9B-v1) |
| Qwen3.5-9B (base) | 9B | No disponible | TURSpider 64,1 / BIRDTurk 40,1 (EX direct) | No disponible | Hugging Face (Qwen/Qwen3.5-9B) |
| Arctic-R1-7B | 7B | No disponible | BIRDTurk 43,42 (EX direct) | No disponible | No disponible |

No se han encontrado otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Resultados de benchmarks declarados por el autor y no verificados; el paper o evaluacion independiente no esta disponible.
- Longitud de contexto y datos de cuantizacion no disponibles, lo que dificulta planificar despliegues con esquemas grandes.
- Puntuacion menor en BIRDTurk (47-55) que en TURSpider (73-78) y Spider ingles (84,24), lo que sugiere mayor dificultad en consultas turcas complejas.
- Licencia Apache 2.0: uso comercial permitido con atribucion; revisar los terminos de la licencia de Qwen3.5-9B base no disponibles en la informacion.
- Riesgo de alucinacion en esquemas no presentes en el contexto; el modo agente con feedback de ejecucion ayuda a detectar consultas invalidas.
- Sesgos no documentados.
- El pipeline image-text-to-text declarado en la ficha no esta respaldado con detalle sobre capacidades de vision.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/runelab-ai/Hati-Glint-SQL-9B-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Pagina del modelo (TR): https://runelab.ai/models/hati-glint-sql
- Pagina del modelo (EN): https://runelab.ai/en/models/hati-glint-sql
- Explicativo interactivo (TR): https://runelab.ai/blog/post/veritabaniniza-turkce-sorun
- Explicativo interactivo (EN): https://runelab.ai/en/blog/post/ask-your-database-in-turkish
- Dataset TURSpider: https://huggingface.co/datasets/AliBugra/TURSpider
- Dataset BIRDTurk: https://huggingface.co/datasets/metunlp/birdturk
- Dataset Spider: https://huggingface.co/datasets/xlangai/spider
