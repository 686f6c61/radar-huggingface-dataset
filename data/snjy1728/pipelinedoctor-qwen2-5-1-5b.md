# Snjy1728/pipelinedoctor-qwen2.5-1.5b

## Resumen

PipelineDoctor es un ajuste fino mediante LoRA del modelo Qwen2.5-1.5B-Instruct, desarrollado por el usuario Snjy1728, especializado en el diagnóstico automatizado de fallos en pipelines de datos. El modelo recibe logs de error procedentes de plataformas como Azure Data Factory, dbt, Snowflake, Kafka, Spark y Airflow, y devuelve una respuesta estructurada en JSON con la categoría del fallo (13 clases posibles), la plataforma de origen, la severidad, si el error es reintentable, una causa raíz concreta y una lista de pasos de corrección.

El modelo resuelve un problema muy concreto del ciclo de vida DataOps: la clasificación y el triaje rápido de errores en entornos de ingeniería de datos, donde los equipos de guardia pierden tiempo interpretando mensajes de error heterogéneos entre múltiples herramientas. Al ser un modelo pequeño (1.500 millones de parámetros) y con licencia Apache 2.0, está pensado para desplegarse de forma económica en infraestructura modesta, incluso en una única GPU de consumo.

La relevancia actual del modelo reside en su enfoque de salida estructurada y su especialización vertical: no compite en capacidades generales con modelos grandes, sino que ofrece una precisión muy alta en formatos de error vistos durante el entrenamiento (97,3 % de acierto de categoría) y un rendimiento razonable en formatos no vistos (78,7 %). Es un ejemplo típico de adaptación de un modelo base generalista a una tarea de dominio mediante PEFT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) con adaptador LoRA sobre el modelo base Qwen2.5-1.5B-Instruct |
| Parametros totales | 1.500 millones (modelo base); el adaptador LoRA se entrena sobre las proyecciones q, k, v, o, gate, up y down con r=16 y alpha=32 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada; el modelo se distribuye en safetensors y admite carga con torch_dtype="auto" |
| Idiomas soportados | Ingles (declarado en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador LoRA compatible con PEFT y transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1.500 millones de parámetros. Sobre él se aplica un ajuste fino con LoRA de rango 16, alpha 32 y dropout 0,05, dirigido a las proyecciones de atención (q, k, v, o) y a las proyecciones del bloque feed-forward (gate, up, down). El entrenamiento se realizó durante 2 épocas con tasa de aprendizaje 2e-4 y scheduler coseno, batch efectivo de 16, precisión fp16 y una única GPU T4. La pérdida se calculó únicamente sobre los tokens de respuesta, lo que concentra el aprendizaje en el formato de salida JSON y no en la reproducción del prompt.

El conjunto de datos de entrenamiento es el PipelineDoctor dataset, publicado en Kaggle, con aproximadamente 3.600 ejemplos sintéticos distribuidos en 13 categorías de error y 130 plantillas. El 20 % de las plantillas se reservó para evaluación, lo que permite medir la generalización a formatos de error no vistos. No se menciona en la información disponible el uso de RLHF ni DPO; el ajuste es supervisado sobre pares log–respuesta. La innovación principal no es arquitectónica sino de especialización: el modelo aprende a mapear mensajes de error heterogéneos de seis plataformas distintas a un esquema JSON fijo y accionable.

## Capacidades

- Clasificación de fallos de pipeline en 13 categorías predefinidas a partir de logs de error.
- Identificación de la plataforma de origen entre Azure Data Factory, dbt, Snowflake, Kafka, Spark y Airflow.
- Estimación de severidad del fallo y recomendación sobre si el error es reintentable.
- Generación de una causa raíz en lenguaje natural y de una lista de pasos de corrección concretos.
- Salida estructurada en JSON válido (99,3 % de validez en la evaluación realizada por el autor).
- Conversación multi-turno mediante plantilla de chat (apply_chat_template) con rol de sistema, usuario y asistente.
- Capacidad de razonamiento específica del dominio de ingeniería de datos; no se declaran capacidades de visión, audio ni tool calling.
- Soporte multilingüe limitado: la model card declara únicamente inglés.

## Casos de uso

- Triaje automático en guardias de datos: el modelo recibe el log de error de un job fallido y devuelve categoría, severidad y pasos de corrección, lo que permite al ingeniero de guardia priorizar incidencias sin leer cada traza manualmente.
- Enriquecimiento de alertas en herramientas de observabilidad: integrado como paso previo a un sistema de alertas (PagerDuty, Opsgenie), añade metadatos estructurados como plataforma, categoría y reintentabilidad para enrutar la alerta al equipo correcto.
- Automatización de reintentos inteligentes: la salida booleana de reintentabilidad permite a un orquestador (Airflow, Azure Data Factory) decidir si relanzar un job automáticamente o escalarlo a un humano.
- Documentación automática de incidentes: el campo root_cause y fix_steps alimentan un registro de incidentes o un sistema de base de conocimiento, reduciendo el trabajo manual de postmortem.
- Asistente en el IDE o en el chat interno del equipo: dado que el modelo es pequeño y se puede servir en una GPU T4, puede desplegarse como endpoint interno para que los ingenieros consulten errores de pipeline en tiempo real.
- Generación de tests de validación de datos: a partir de la categoría y la causa raíz, el equipo puede derivar reglas de calidad de datos o checks preventivos para evitar que el mismo fallo se repita.
- Filtrado y agrupación de errores en lote: procesar históricos de logs de Airflow o Spark para agrupar fallos por categoría y detectar patrones recurrentes en la plataforma de datos.

## Benchmarks y rendimiento

Los resultados publicados por el autor corresponden a una muestra estratificada de 300 ejemplos de test (150 con formatos vistos y 150 con formatos no vistos):

| Metrica | Base (zero-shot) | Ajustado |
|---|---|---|
| JSON valido | 99,0 % | 99,3 % |
| Precision de categoria, formatos vistos | 56,7 % | 97,3 % |
| Precision de categoria, formatos no vistos | 50,0 % | 78,7 % |
| Precision de severidad, no vistos | 29,3 % | 90,7 % |
| Precision de recomendacion de reintento, no vistos | 38,0 % | 96,7 % |
| F1 de tokens de causa raiz, vistos / no vistos | 0,24 / 0,22 | 0,96 / 0,29 |
| Recall de entidades, vistos / no vistos | 0,37 / 0,35 | 0,93 / 0,31 |

Como referencia, el autor indica que un baseline de TF-IDF más regresión logística alcanza un 100 % de precisión de categoría en formatos vistos pero solo un 64,1 % en formatos no vistos. No se han publicado comparaciones con otros modelos de lenguaje en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 1.500 millones de parámetros, en fp16 requiere aproximadamente 3 GB de pesos más overhead de activaciones y caché KV; en cuantización de 8 bits o 4 bits el consumo baja considerablemente, aunque el autor no publica cifras exactas de cuantización.
- GPU recomendadas: el entrenamiento se realizó en una única T4, por lo que la inferencia es viable en GPUs de consumo como RTX 3060, RTX 4060, RTX 4090 o superiores; también en A100 o H100 para despliegues con mayor concurrencia.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 6-8 GB de VRAM en fp16, y en GPUs con 4 GB si se cuantiza.
- Opciones de despliegue: transformers con PEFT (carga del adaptador LoRA), text-generation-inference (el tag endpoints_compatible sugiere compatibilidad con endpoints de HF), vLLM y llama.cpp/Ollama previa conversión a GGUF (no se proporciona un GGUF oficial en la información disponible).
- Latencia y throughput estimados: no disponibles en la información proporcionada; el autor solo documenta el entrenamiento en una T4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PipelineDoctor (Qwen2.5-1.5B LoRA) | 1.500 M | No disponible | Diagnostico de fallos de pipeline de datos | Apache 2.0 | Hugging Face |
| Qwen2.5-1.5B-Instruct (base) | 1.500 M | No disponible en esta ficha | Proposito general | Apache 2.0 | Hugging Face |
| Baseline TF-IDF + regresion logistica | No aplica (modelo clasico) | No aplica | Clasificacion de categoria de error | No disponible | Referencia en la model card |

No se dispone de datos de benchmarks comparativos con otros modelos de lenguaje especializados en diagnostico de pipelines en la informacion proporcionada.

## Limitaciones y advertencias

- Los datos de entrenamiento son sintéticos (3.600 ejemplos, 130 plantillas), por lo que la precision caera previsiblemente ante formatos de error propietarios o poco representados.
- En formatos de error no vistos, la causa raiz generada suele reutilizar el vocabulario de las plantillas de entrenamiento y puede no nombrar el objeto exacto del log; el autor recomienda verificar la salida contra el log original.
- El F1 de tokens de causa raiz en formatos no vistos es bajo (0,29), lo que indica que la explicacion detallada es poco fiable fuera de la distribucion de entrenamiento.
- El recall de entidades en formatos no vistos es de 0,31, por lo que los nombres de tablas, columnas o jobs pueden omitirse o ser incorrectos.
- El modelo solo declara soporte de ingles; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Es un asistente de triaje, no un sistema de correccion automatica: los pasos de correccion deben revisarse antes de aplicarlos en produccion.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5-1.5B-Instruct tiene sus propios terminos que deben respetarse.
- No se declaran capacidades de tool calling ni de agentes multi-paso; el modelo esta disenado para una unica llamada de clasificacion y generacion de JSON.
- El aviso de la model card indica que no se usaron datos personales ni corporativos en el entrenamiento, pero la salida puede alucinar causas raiz plausibles que no correspondan al fallo real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Snjy1728/pipelinedoctor-qwen2.5-1.5b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Repositorio del proyecto (incluye SYSTEM_PROMPT): https://github.com/snjy-ab1709/pipelinedoctor
- Dataset de entrenamiento en Kaggle: https://www.kaggle.com/datasets/sanjay1728/pipelinedoctor-data-pipeline-failure-logs
