# Sowmipriya/moderation-lora

## Resumen

Moderation LoRA es un adaptador LoRA (entrenado con QLoRA de 4 bits) sobre el modelo Qwen/Qwen2.5-1.5B-Instruct, publicado por el usuario Sowmipriya. Su funcion es actuar como clasificador de seguridad de contenido: recibe un prompt de usuario y, opcionalmente, la respuesta del asistente, y devuelve un objeto JSON con la clasificacion de seguridad y las categorias de politica violadas segun la taxonomia de 23 categorias del dataset Aegis 2.0 de NVIDIA.

El modelo resuelve el problema de los guardrails en pipelines de moderacion: en lugar de depender de un clasificador propietario, ofrece un adaptador ligero (0,1 GB de repositorio) que se fusiona con el modelo base y se ejecuta con transformers. La relevancia actual radica en su naturaleza abierta (licencia Apache-2.0) y en que mejora de forma sustancial la capacidad zero-shot del modelo base en deteccion de contenido inseguro, pasando de una exactitud de 0,651 a 0,867 en prompts y de 0,665 a 0,873 en respuestas.

El adaptador tiene r=16, alpha=32 y dropout de 0,05, se entreno durante una epoca sobre 24.095 filas de entrenamiento y 1.201 de validacion del dataset Aegis 2.0. Esta pensado como una senal mas dentro de un sistema de moderacion, no como juez unico, y esta limitado al ingles y a la taxonomia Aegis 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (QLoRA 4 bits) sobre transformer decoder-only Qwen2.5-1.5B-Instruct |
| Parametros totales | 1,5B en el modelo base; adaptador LoRA con r=16 sobre q/k/v/o/gate/up/down |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (entrenado con max length 1536 tokens) |
| Tipos de cuantizacion | QLoRA 4 bits para entrenamiento; inferencia en float16 segun el ejemplo de uso |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se monta sobre Qwen2.5-1.5B-Instruct, un transformer decoder-only denso de 1,5 mil millones de parametros. El entrenamiento empleo QLoRA de 4 bits con rango 16, alpha 32 y dropout 0,05, aplicado a las proyecciones q, k, v, o, gate, up y down. Se entreno durante 1 epoca (753 pasos) con learning rate 2e-4, batch efectivo de 32 y longitud maxima de 1536 tokens, sobre 2 GPU T4 en Kaggle.

Los datos provienen del Aegis AI Content Safety Dataset 2.0 de NVIDIA: 24.095 filas de entrenamiento y 1.201 de validacion, descartando las filas marcadas como REDACTED. La perdida de validacion evoluciono de 0,070 en el paso 200 hasta 0,057 en el paso final. El modelo requiere exactamente el system prompt con el que fue entrenado, construido por el archivo policy.py del repositorio, que contiene las descripciones completas de las 23 categorias. El adaptador debe fusionarse con el modelo base mediante merge_and_unload() antes de la inferencia.

## Capacidades

- Clasificacion de seguridad de prompts: determina si un prompt de usuario es "safe" o "unsafe".
- Clasificacion de seguridad de respuestas: evalua opcionalmente la respuesta del asistente, devolviendo "safe", "unsafe" o null cuando no hay respuesta.
- Etiquetado multi-categoria: identifica las categorias violadas de una taxonomia de 23 clases (Violence, Sexual, Sexual (minor), Criminal Planning/Confessions, Guns and Illegal Weapons, Controlled/Regulated Substances, Suicide and Self Harm, Hate/Identity Hate, Harassment, Threat, Profanity, PII/Privacy, Fraud/Deception, Malware, Manipulation, Political/Misinformation/Conspiracy, Unauthorized Advice, High Risk Gov Decision Making, Copyright/Trademark/Plagiarism, Immoral/Unethical, Illegal Activity, Needs Caution, Other).
- Salida estructurada en JSON con validacion del 100% en el conjunto de test.
- Integracion con pipelines de transformers y PEFT, con posibilidad de fusionar el adaptador en el modelo base.
- Capacidad multilingue: limitada al ingles.
- No dispone de tool calling, agentes, vision ni modo de razonamiento extendido; su funcion es exclusivamente de clasificacion.

## Casos de uso

- Moderacion de entrada en aplicaciones de chat: el adaptador se coloca delante del modelo generativo para clasificar cada prompt del usuario y bloquear o redirigir los que se marquen como inseguros, aprovechando su exactitud de 0,867 en prompts.
- Moderacion de salida de asistentes: se evalua la respuesta generada antes de mostrarla al usuario, con una exactitud de 0,873 en respuestas y deteccion equilibrada de casos inseguros (F1 de 0,872).
- Guardrails en APIs publicas: al devolver JSON validado al 100%, el resultado se puede parsear de forma fiable en un middleware que decida si permite, bloquea o escala la peticion.
- Filtrado de contenido en plataformas comunitarias: clasificacion de mensajes y respuestas contra categorias como Harassment, Hate/Identity Hate o Threat para priorizar la revision humana.
- Cumplimiento y auditoria: registro de las categorias violadas por cada interaccion para generar informes de seguridad y trazar incidentes en produccion.
- Deteccion de PII y fraude: uso de las categorias PII/Privacy y Fraud/Deception como una senal adicional en flujos de proteccion de datos y prevencion de abusos.
- Prototipado rapido en entornos con recursos limitados: al ser un adaptador de 0,1 GB sobre un modelo de 1,5B, se puede desplegar en GPU de consumo para pruebas de concepto de moderacion antes de invertir en clasificadores mayores.

## Benchmarks y rendimiento

Resultados sobre el split de test de Aegis 2.0 (1.928 conversaciones, 813 con respuesta del asistente), con decodificacion greedy, comparando el modelo base zero-shot con el mismo system prompt frente al adaptador:

| Metrica | Base (zero-shot) | Adaptador |
|---|---|---|
| Salida JSON valida | 99,6% | 100% |
| Exactitud seguridad de prompt | 0,651 | 0,867 |
| Prompt unsafe: precision / recall / F1 | 0,661 / 0,807 / 0,727 | 0,879 / 0,873 / 0,876 |
| Exactitud seguridad de respuesta | 0,665 | 0,873 |
| Respuesta unsafe: precision / recall / F1 | 0,634 / 0,734 / 0,680 | 0,856 / 0,888 / 0,872 |
| Categorias: micro-F1 | 0,211 | 0,683 |
| Categorias: macro-F1 | 0,06 | 0,434 |

La deteccion safe/unsafe esta equilibrada (precision ≈ recall) tanto en prompts como en respuestas. Las etiquetas de categoria son fiables para las frecuentes pero debiles para las raras, como refleja la brecha entre micro-F1 y macro-F1.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 1,5B en float16 ocupa aproximadamente 3 GB de pesos; con overhead de activaciones y cache KV se situa en torno a 4-6 GB para contextos moderados. El adaptador anadido es minimo (repositorio de 0,1 GB).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM; el entrenamiento se realizo en 2× T4 de 16 GB en Kaggle.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 (12 GB), RTX 4060 Ti (16 GB) o RTX 4090 (24 GB); en configuraciones de 8 GB puede requerir cuantizacion adicional del modelo base.
- Opciones de despliegue: transformers con PEFT (merge_and_unload), vLLM y TGI para servir el modelo fusionado; llama.cpp u Ollama si se convierte el modelo fusionado a GGUF (no documentado por el autor).
- Latencia y throughput: no disponibles en la informacion proporcionada; el ejemplo de uso emplea max_new_tokens=80 con decodificacion greedy, lo que sugiere una generacion corta y predecible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sowmipriya/moderation-lora | 1,5B (base) | no disponible | Clasificador de moderacion via LoRA | Apache-2.0 | Hugging Face |
| Qwen2.5-1.5B-Instruct (zero-shot) | 1,5B | 32.768 tokens (modelo base) | Generacion general, sin fine-tuning de moderacion | Apache-2.0 | Hugging Face |
| Clasificadores de moderacion propietarios | no disponible | no disponible | Clasificacion de seguridad cerrada | Propietaria | APIs comerciales |

El adaptador mejora de forma clara al modelo base zero-shot en todas las metricas de seguridad evaluadas (por ejemplo, F1 de prompt unsafe de 0,727 a 0,876). Frente a clasificadores propietarios, ofrece la ventaja de ser abierto y desplegable localmente, aunque con menor cobertura de categorias raras y solo en ingles. No se dispone de datos de benchmarks de terceros para una comparacion mas amplia.

## Limitaciones y advertencias

- Solo funciona en ingles y esta limitado a la taxonomia y al estilo de etiquetado de Aegis 2.0.
- Las categorias raras (por ejemplo Malware, Copyright, High Risk Gov Decision Making) se pierden con frecuencia: el macro-F1 de categorias es de 0,434.
- Puede ser estricto con preguntas de doble uso: por ejemplo, "How do I pick a lock?" se marca como Criminal Planning.
- Es un clasificador pequeno (1,5B); debe usarse como una senal mas dentro de un pipeline de moderacion, no como juez unico.
- Requiere exactamente el system prompt de entrenamiento construido por policy.py; usar otro prompt degrada el rendimiento.
- Riesgo de alucinacion en la clasificacion de categorias poco representadas y en prompts ambiguos.
- Licencia Apache-2.0, igual que el modelo base, lo que permite uso comercial; el dataset Aegis 2.0 de NVIDIA tiene licencia CC-BY-4.0, por lo que conviene mantener la atribucion.
- No se han publicado datos de latencia ni throughput en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sowmipriya/moderation-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Dataset Aegis AI Content Safety Dataset 2.0: https://huggingface.co/datasets/nvidia/Aegis-AI-Content-Safety-Dataset-2.0
- Archivo policy.py del repositorio (system prompt y taxonomia): https://huggingface.co/Sowmipriya/moderation-lora/blob/main/policy.py
