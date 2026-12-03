# s-ds-hiro/qwen35-08b-matsuoken2-subq-v1

## Resumen

`qwen35-08b-matsuoken2-subq-v1` es un ajuste fino (fine-tuning) del modelo base `Qwen/Qwen3.5-0.8B` desarrollado por el usuario s-ds-hiro en el marco del curso de LLM de Matsuo Lab (Universidad de Tokio, edición 2026). El modelo está especializado en una tarea muy concreta: la generación de subconsultas de búsqueda para el segundo salto de un pipeline de recuperación multi-hop (multi-hop retrieval). Devuelve su salida en formato JSON estructurado como `{"queries": [...]}`.

Técnicamente, se trata de un LoRA SFT (r=16, alpha=32, learning rate 5e-05, 1,5 épocas, seed=42) fusionado de vuelta en la arquitectura original de Qwen3.5-0.8B, sin cambios estructurales. El resultado es un modelo de aproximadamente 853 millones de parámetros con licencia Apache 2.0, pensado exclusivamente como componente auxiliar de un sistema de búsqueda, no como un modelo conversacional de propósito general.

Su relevancia es acotada pero clara: demuestra cómo un modelo pequeño (sub-1B) puede especializarse mediante SFT para una subtarea de un pipeline RAG, reduciendo coste y latencia frente a usar un LLM grande para generar consultas intermedias. No obstante, el alcance de la tarea es muy estrecho y los datos de entrenamiento están mayoritariamente en japonés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (arquitectura original de Qwen3.5-0.8B, sin cambios; pipeline image-text-to-text) |
| Parametros totales | 852.985.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones publicadas) |
| Idiomas soportados | no disponible (los datos de entrenamiento son mayoritariamente en japonés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-0.8B` (revision `2fc06364715b967f1860aea9cf38778875588b17`), un transformer multimodal con pipeline image-text-to-text, y aplica un ajuste fino supervisado mediante LoRA con `r=16`, `lora_alpha=32`, `learning_rate=5e-05`, `num_epochs=1.5` y `seed=42`. Tras el entrenamiento, los adaptadores se fusionan en los pesos base, de modo que la arquitectura final es idéntica a la del modelo original.

Los datos de entrenamiento proceden de tres fuentes: `cl-nagoya/auto-wiki-qa` (campos `chain` y `comp_syn`, convertidos mecánicamente a formato de consulta de título del segundo artículo), JEMHopQA (campo `hop2_title`, excluyendo el conjunto de validación cruzada) y datos sintéticos extraídos de los chunks distribuidos en `bumbuboon/llm-course-final-2026` (derivados de Wikipedia en japonés). Todas las transformaciones son mecánicas o generadas por modelos permitidos; no hay anotación humana ni uso de modelos no autorizados. El objetivo de entrenamiento es generar una salida JSON con las subconsultas del segundo salto: `{"queries": [...]}`. Se documentan identificadores de ejecución (`subq_prompt_sha16=bb14ac1a108b9890`, `data_run_id=sftdata9_20261127_141845`, `train_run_id=train_sft_v9_20261127_174141`).

## Capacidades

- Generación de subconsultas de búsqueda para el segundo salto de un pipeline multi-hop, en formato JSON `{"queries": [...]}`.
- Especialización en consultas de búsqueda de títulos de artículos (derivadas de `hop2_title` y del formato de título del segundo artículo).
- Procesamiento de texto en japonés (idioma dominante en los datos de entrenamiento).
- Capacidad multimodal heredada del modelo base (pipeline image-text-to-text), aunque no se documenta su uso en este ajuste.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso general.
- No se documenta modo thinking ni otras capacidades especiales.

## Casos de uso

- Generación de subconsultas en sistemas RAG multi-hop: dado el resultado del primer salto de recuperación (los tres chunks superiores), el modelo produce las consultas del segundo salto en JSON, integrándose como paso intermedio de un pipeline de búsqueda.
- Recuperación sobre Wikipedia en japonés: al haberse entrenado con datos derivados de Wikipedia japonesa, es adecuado para pipelines de búsqueda sobre ese corpus.
- Reducción de coste en pipelines de búsqueda: al ser un modelo de 853M parámetros, sustituye a un LLM grande en la subtarea de generación de consultas, con menor huella de memoria y latencia.
- Prototipado de sistemas de pregunta-respuesta multi-hop: sirve como componente de referencia para experimentar con descomposición de consultas en dos etapas.
- Evaluación académica de técnicas de SFT con LoRA: el modelo documenta hiperparámetros, seeds e identificadores de ejecución, lo que facilita la reproducibilidad en experimentos de ajuste fino.
- Extracción estructurada de consultas: la salida JSON fija permite parsear directamente las consultas generadas sin postprocesado complejo, útil en orquestadores de búsqueda.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,7 GB en fp16 (853M parámetros) y alrededor de 0,9 GB en cuantización de 8 bits; en 4 bits, en torno a 0,5 GB (estimaciones teóricas, no documentadas por el autor).
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM es suficiente para fp16; para despliegues con mayor concurrencia, una A100 o H100 no aporta ventaja significativa por el reducido tamaño del modelo.
- Cabe en GPU consumer: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 y similares.
- Opciones de despliegue: transformers (librería declarada); al ser safetensors con arquitectura Qwen3.5, es compatible con vLLM, TGI y llama.cpp/Ollama previa conversión a GGUF, aunque no se documentan conversiones publicadas.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen35-08b-matsuoken2-subq-v1 | 853M | no disponible | Subconsultas de búsqueda multi-hop (japonés) | apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-0.8B | ~0,8B | no disponible | Modelo base multimodal generalista | apache-2.0 | Hugging Face |
| cl-nagoya/auto-wiki-qa (dataset) | no aplica | no aplica | Corpus de entrenamiento, no modelo | CC BY-SA 4.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Alcance muy restringido: el modelo está entrenado exclusivamente para generar subconsultas del segundo salto; no es un modelo conversacional ni de propósito general.
- Sesgo lingüístico: los datos de entrenamiento son mayoritariamente en japonés, por lo que el rendimiento en castellano u otros idiomas no está garantizado ni documentado.
- Riesgo de alucinación: al generar consultas de búsqueda, puede producir títulos o términos inexistentes en el corpus, lo que degradaría la recuperación.
- Dependencia del formato de prompt: el modelo espera un formato de entrada concreto (identificado por `subq_prompt_sha16`); usarlo con otro formato puede producir salidas no válidas.
- Salida JSON no garantizada: no se documenta un esquema de validación estricto ni la tasa de fallos de parseo.
- Licencia Apache 2.0: permite uso comercial, pero los datos de entrenamiento derivados de Wikipedia japonesa están bajo CC BY-SA 4.0, lo que conviene revisar si se redistribuyen derivados del corpus.
- Sin datos de benchmarks ni de evaluación cuantitativa publicados: no es posible verificar su calidad frente a alternativas.
- Modelo con 53 descargas y 0 likes: ecosistema y soporte comunitario muy limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/s-ds-hiro/qwen35-08b-matsuoken2-subq-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Dataset de chunks distribuidos: https://huggingface.co/datasets/bumbuboon/llm-course-final-2026
- Dataset auto-wiki-qa: https://huggingface.co/datasets/cl-nagoya/auto-wiki-qa
- JEMHopQA: https://github.com/aiishii/JEMHopQA
