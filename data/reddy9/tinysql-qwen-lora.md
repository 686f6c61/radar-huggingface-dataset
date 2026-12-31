# Reddy9/tinysql-qwen-lora

## Resumen
TinySQL es un adaptador LoRA entrenado sobre el modelo base Qwen2.5-Coder-1.5B-Instruct (en su versión de Unsloth) que convierte preguntas en lenguaje natural en consultas SQL para una única base de datos SQLite: el conjunto de datos de comercio electrónico brasileño de Olist. Lo desarrolla Reddy9, y el código, la demo y las instrucciones de ejecución están en el repositorio de GitHub del proyecto.

El adaptador resuelve un problema acotado de traducción texto a SQL (text-to-SQL) sobre un esquema concreto, no un modelo generalista de SQL. Se entrenó con 1.351 pares de pregunta y consulta generados por Claude Haiku, aplicando LoRA con Unsloth (r=16, tasa de aprendizaje 2e-4, 2 épocas) en una GPU T4 de Kaggle en unos 12 minutos. El repositorio ocupa 0,1 GB y se distribuye como adaptador PEFT en formato safetensors.

Su relevancia práctica está en el coste: con un modelo base de 1.5B de parámetros y un entrenamiento de minutos, se obtiene una mejora medible frente al modelo base (de 20/60 a 33/60 en evaluación estricta y de 20/60 a 43/60 ignorando redondeos). Es un ejemplo de ajuste fino barato y de cómo evaluar correctamente un modelo text-to-SQL ejecutando las consultas generadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen2.5-Coder-1.5B-Instruct (transformer decoder-only) |
| Parametros totales | 1,5B en el modelo base; el adaptador añade parámetros LoRA (r=16); número exacto no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (depende del modelo base) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantización aplicaría al modelo base) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento
El modelo es un adaptador LoRA (r=16) sobre Qwen2.5-Coder-1.5B-Instruct, cargado con PEFT y entrenado con Unsloth y TRL mediante SFT (supervised fine-tuning). El modelo base es un transformer decoder-only orientado a código de 1,5B de parámetros; el adaptador modifica un subconjunto de pesos para especializarlo en la generación de consultas SQLite sobre el esquema de Olist. No se han publicado detalles sobre la estrategia de atención, la longitud de contexto efectiva ni sobre técnicas adicionales de decodificación.

Los datos de entrenamiento son 1.351 pares de pregunta y SQL generados por Claude Haiku, tras eliminar duplicados y coincidencias cercanas con las preguntas del conjunto de test. El entrenamiento se realizó en 2 épocas con tasa de aprendizaje 2e-4 sobre una única GPU T4 de Kaggle, con una duración aproximada de 12 minutos. No consta el uso de RLHF ni de DPO; el método documentado es SFT.

## Capacidades
- Generación de consultas SQLite a partir de preguntas en inglés para el esquema de la base de datos Olist.
- Generación de texto conversacional heredada del modelo base Qwen2.5-Coder-1.5B-Instruct.
- Generación de código en general, como capacidad residual del modelo base.
- No consta soporte documentado de tool calling ni de function calling.
- No consta soporte documentado de agentes ni de razonamiento multi-paso.
- Capacidades multilingües no documentadas.
- No consta modo de razonamiento explícito ni capacidades de visión o audio.

## Casos de uso
- Consultas analíticas sobre el dataset Olist: un analista formula en inglés preguntas como el total de pedidos por estado o la media de valoración por categoría y el adaptador devuelve la consulta SQLite correspondiente, que luego se ejecuta contra la base de datos para obtener la respuesta.
- Demo interactiva de text-to-SQL: el repositorio incluye una demo (demo.gif) que muestra la conversión de preguntas naturales en SQL en tiempo real, útil como material didáctico para explicar el ajuste fino con LoRA.
- Prototipado rápido de asistentes de datos: al estar entrenado sobre un esquema concreto, sirve para validar el flujo completo (pregunta, SQL, ejecución, comprobación) antes de invertir en modelos mayores o en infraestructura más costosa.
- Evaluación reproducible de text-to-SQL: el autor documenta una evaluación con 60 preguntas y código de ejecución, lo que permite usar el adaptador como referencia para comparar metodologías de evaluación estrictas frente a tolerantes al redondeo.
- Entrenamiento económico en hardware limitado: con una T4 de Kaggle y 12 minutos de entrenamiento, el proyecto sirve de plantilla para ajustar Qwen2.5-Coder-1.5B en notebooks gratuitos o en una GPU de gama de consumo.
- Base para adaptar a otros esquemas: el pipeline documentado (generación de pares con un modelo mayor, eliminación de duplicados y ajuste con Unsloth) se puede replicar para otros conjuntos de datos SQLite.

## Benchmarks y rendimiento
Evaluación sobre 60 preguntas; una consulta se considera correcta solo si al ejecutarla devuelve la respuesta esperada.

| Modelo | Estricto | Ignorando redondeo |
|---|---|---|
| Qwen2.5-Coder-1.5B-Instruct (antes del entrenamiento) | 20/60 (33%) | 20/60 (33%) |
| TinySQL (después del entrenamiento) | 33/60 (55%) | 43/60 (72%) |
| Claude Haiku (como referencia) | 46/60 (77%) | 48/60 (80%) |

El autor señala que 10 de los fallos de TinySQL eran correctos salvo por redondeo, motivo por el que añadió la segunda columna. En preguntas difíciles, el resultado es de 4 sobre 15. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explícita; al tratarse de un modelo base de 1,5B, el adaptador se carga sobre ese modelo y el consumo dependerá de la cuantización aplicada al modelo base (el autor no publica cifras).
- GPU recomendadas: una GPU T4 de Kaggle fue suficiente para el entrenamiento; no se recomiendan GPU específicas para inferencia en la información disponible.
- Cabe en GPU de consumo: con un modelo base de 1,5B es previsible que sí quepa en GPU de consumo, pero no hay datos publicados que lo confirmen.
- Opciones de despliegue: el autor indica peft, transformers y trl; el despliegue se realizaría cargando el adaptador sobre el modelo base. No consta compatibilidad documentada con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares
No se han encontrado comparativas con modelos de la misma categoría (adaptadores LoRA especializados en text-to-SQL sobre un esquema concreto) en la información disponible. Los únicos datos comparativos publicados son los de la tabla de benchmarks: el propio modelo base Qwen2.5-Coder-1.5B-Instruct y Claude Haiku.

| Aspecto | TinySQL (adaptador LoRA) | Qwen2.5-Coder-1.5B-Instruct (modelo base) | Claude Haiku |
|---|---|---|---|
| Parámetros | 1,5B base + LoRA | 1,5B | no disponible |
| Evaluación estricta (60 preguntas) | 33/60 (55%) | 20/60 (33%) | 46/60 (77%) |
| Evaluación ignorando redondeo | 43/60 (72%) | 20/60 (33%) | 48/60 (80%) |
| Licencia | no disponible | no disponible en la información | no disponible en la información |
| Disponibilidad | Hugging Face (PEFT) y GitHub | Hugging Face | no disponible |

## Limitaciones y advertencias
- El adaptador está entrenado para una única base de datos (Olist) y no se ha probado en otros esquemas.
- Rendimiento débil en preguntas difíciles: 4 de 15 correctas.
- Puede generar SQL incorrecto; el propio autor recomienda revisar las consultas antes de ejecutarlas.
- La evaluación se hizo ignorando redondeos en una segunda métrica, lo que indica sensibilidad a errores numéricos de formato.
- Sesgos conocidos: no documentados.
- Riesgo de alucinación: no cuantificado; aplica el riesgo típico de generación de código y de modelos de 1,5B.
- Limitaciones de contexto e idioma: no documentadas; el entrenamiento se hizo con preguntas en inglés.
- La licencia del adaptador no está disponible, por lo que no se puede confirmar el uso comercial; el dataset Olist se distribuye bajo CC BY-NC-SA 4.0, con restricción de uso no comercial.
- Para producción conviene validar las consultas generadas contra el esquema y comprobar los resultados de la ejecución.

## Enlaces
- Hugging Face: https://huggingface.co/Reddy9/tinysql-qwen-lora
- Repositorio GitHub del proyecto: https://github.com/Varshini-Yenjarlapati/tinysql
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-Coder-1.5B-Instruct
- Dataset Olist: https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce
