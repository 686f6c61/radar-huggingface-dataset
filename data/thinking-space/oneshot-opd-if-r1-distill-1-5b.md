# Thinking-Space/OneShot-OPD-IF-R1-Distill-1.5B

## Resumen

OneShot-OPD-IF-R1-Distill-1.5B es un modelo de lenguaje de 1.500 millones de parametros derivado de DeepSeek-R1-Distill-Qwen-1.5B mediante destilacion on-policy (OPD) de un unico ejemplo de entrenamiento. Lo desarrolla el equipo Thinking-Space y su objetivo es demostrar que la destilacion on-policy con un solo prompt de instrucciones multi-turno puede mejorar de forma medible el seguimiento de instrucciones de un modelo pequeno ya entrenado para razonamiento.

El modelo parte de la arquitectura Qwen2 de 1,5B de DeepSeek-R1-Distill y se afina con 300 pasos de AdamW (learning rate 1e-6, 64 rollouts por paso) usando como profesor a UltraData-IF-1.5B y un prompt aleatorio del subconjunto IF de openbmb/UltraData-SFT-2605. La relevancia actual reside en que cuestiona la necesidad de grandes volumenes de datos en la destilacion on-policy: con un solo ejemplo se obtienen mejoras consistentes en Multi-IF e IFBench respecto al modelo base.

El modelo esta publicado bajo licencia MIT, soporta ingles y chino, y esta pensado para generacion de texto conversacional con capacidad de razonamiento y seguimiento de instrucciones en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen2 (derivada de DeepSeek-R1-Distill-Qwen-1.5B) |
| Parametros totales | 1.777.088.000 (aproximadamente 1,78B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el entrenamiento uso max prompt 4.096 y max response 7.680 tokens) |
| Tipos de cuantizacion | no disponible en la model card (pesos en safetensors, compatibles con cuantizacion estandar de transformers) |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de la familia Qwen2, heredada del modelo base DeepSeek-R1-Distill-Qwen-1.5B, que a su vez es un destilado de razonamiento de DeepSeek-R1 sobre Qwen2-1.5B. El modelo conserva las capacidades de razonamiento del base (generacion de cadenas de pensamiento mediante etiquetas think) y anade un ajuste especifico para seguimiento de instrucciones.

El entrenamiento consiste en destilacion on-policy (sampled-token) con un unico prompt multi-turno de instrucciones extraido aleatoriamente de openbmb/UltraData-SFT-2605 (exportado en el paso 300). Se ejecutaron 300 pasos con batch de 64 rollouts por paso, optimizador AdamW con learning rate 1e-6, longitud maxima de prompt de 4.096 tokens y de respuesta de 7.680 tokens. El profesor es UltraData-IF-1.5B. La innovacion tecnica destacable es precisamente la metodologia "one-shot OPD": demostrar que un solo ejemplo de entrenamiento basta para transferir habilidades de seguimiento de instrucciones del profesor al estudiante, lo que reduce drasticamente el coste computacional de la destilacion.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y chino.
- Razonamiento explicito mediante cadenas de pensamiento (etiquetas think heredadas del modelo base DeepSeek-R1-Distill).
- Seguimiento de instrucciones complejas, incluidas restricciones de formato y tareas multi-turno (evaluado en Multi-IF e IFBench).
- Capacidad de resolver instrucciones con multiples restricciones simultaneas (formato, longitud, idioma, contenido).
- Soporte de plantilla de chat mediante `apply_chat_template` de transformers.
- No se documenta soporte de tool calling, function calling ni uso de agentes en la informacion disponible.
- No se documenta soporte de vision, audio ni otras modalidades.

## Casos de uso

- Asistentes conversacionales ligeros en produccion: el modelo puede gestionar dialogos multi-turno con instrucciones encadenadas gracias a su entrenamiento especifico en seguimiento de instrucciones, con un coste de inferencia muy bajo al tener solo 1,78B de parametros.
- Generacion de respuestas con formato estricto: tareas como generar JSON, listas numeradas o textos con restricciones de longitud se benefician de la mejora en IFBench (de 15,00 a 21,00 en prompt-level loose), util en pipelines de extraccion de datos.
- Razonamiento en dispositivos con recursos limitados: al caber en GPU de consumo (por ejemplo, RTX 3060 o superiores con cuantizacion), es adecuado para prototipos de razonamiento local sin depender de API externas.
- Evaluacion de tecnicas de destilacion: investigadores pueden reproducir el experimento one-shot OPD con el codigo del repositorio GitHub y el prompt del dataset UltraData-SFT-2605 para estudiar la transferencia de habilidades con un solo ejemplo.
- Filtrado y clasificacion de textos con instrucciones: el modelo puede recibir instrucciones del tipo "clasifica este texto segun los siguientes criterios" y devolver la respuesta en el formato solicitado, aprovechando su entrenamiento en instrucciones multi-restriccion.
- Educacion y tutoria en ingles y chino: la combinacion de razonamiento paso a paso (etiquetas think) y seguimiento de instrucciones permite generar explicaciones estructuradas en ambos idiomas.
- Generacion de datos sinteticos para ajuste fino: su bajo coste permite generar respuestas etiquetadas en lote para construir datasets de instrucciones en ingles y chino.

## Benchmarks y rendimiento

| Benchmark | Student base | OneShot-OPD-IF-R1-Distill-1.5B | Profesor (UltraData-IF-1.5B) |
|---|---:|---:|---:|
| Multi-IF (8 idiomas, turno final) | 20,84 | 25,07 | 28,58 |
| Multi-IF (8 idiomas, media de 3 turnos) | 28,56 | 34,26 | 40,39 |
| IFBench (prompt-level loose) | 15,00 | 21,00 | 22,00 |

Los datos proceden de la model card del autor. No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de razonamiento o codigo.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 3,6 GB de pesos mas overhead de activaciones y cache KV, en torno a 4-6 GB segun longitud de contexto.
- VRAM estimada con cuantizacion de 8 bits: aproximadamente 2 GB de pesos; con 4 bits, alrededor de 1 GB.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para fp16 (RTX 3060, RTX 4060, RTX 4070, A10, L4). Para cuantizacion 4 bits cabe en GPUs de 4 GB.
- Cabe en GPU de consumo: si, en RTX 3060/4060 y superiores en fp16; en GPUs de 4 GB con cuantizacion.
- Opciones de despliegue: transformers (soporte nativo), text-generation-inference (etiqueta `text-generation-inference` en el Hub), endpoints compatibles; llama.cpp, Ollama y vLLM no estan documentados explicitamente, aunque al ser safetensors Qwen2 son convertibles a GGUF con las herramientas habituales.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| OneShot-OPD-IF-R1-Distill-1.5B | 1,78B | no disponible | MIT | Razonamiento + IF via OPD one-shot | Hugging Face (transformers) |
| DeepSeek-R1-Distill-Qwen-1.5B | 1,78B | no disponible en la informacion | MIT | Razonamiento destilado de R1 | Hugging Face |
| UltraData-IF-1.5B | 1,78B (misma base) | no disponible | no disponible en la informacion | Profesor de IF en el experimento | Hugging Face |
| Qwen2-1.5B | 1,54B | 32.768 (segun documentacion publica de Qwen2) | Apache 2.0 | Modelo base generalista | Hugging Face |

La comparativa se limita a los modelos referenciados en la informacion disponible. No se dispone de datos de benchmarks de los modelos alternativos en esta ficha, salvo los del profesor y el estudiante base incluidos en la tabla de benchmarks.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la model card; al derivar de DeepSeek-R1-Distill-Qwen-1.5B y entrenarse con un unico ejemplo, puede heredar los sesgos del modelo base y del profesor.
- Riesgo de alucinacion: presente como en cualquier modelo de 1,5B; el entrenamiento con un solo ejemplo no mitiga este riesgo y puede reforzar patrones especificos del prompt usado.
- Limitaciones de contexto e idioma: solo se declaran ingles y chino; el contexto maximo no esta documentado y el entrenamiento uso ventanas de 4.096 tokens de prompt y 7.680 de respuesta.
- Restricciones de licencia: licencia MIT, permite uso comercial con atribucion y sin garantia; el modelo base DeepSeek-R1-Distill-Qwen-1.5B tambien es MIT, pero conviene verificar las condiciones de Qwen2 subyacente.
- Caveat para produccion: el modelo se entrena con un unico prompt multi-turno, por lo que su generalizacion a dominios muy distintos del prompt usado puede ser limitada; las mejoras en Multi-IF e IFBench son de 4-6 puntos sobre el base, no un salto cualitativo.
- El modelo no documenta soporte de tool calling ni agentes, por lo que no es adecuado para pipelines que requieran function calling sin verificacion previa.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Thinking-Space/OneShot-OPD-IF-R1-Distill-1.5B
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Profesor: https://huggingface.co/Thinking-Space/UltraData-IF-1.5B
- Dataset: https://huggingface.co/datasets/openbmb/UltraData-SFT-2605
- Paper: https://arxiv.org/abs/2609.04172
- Paper en Hugging Face: https://huggingface.co/papers/2609.04172
- Repositorio GitHub: https://github.com/Thinking-Space/One-Shot-OPD
- Coleccion: https://huggingface.co/collections/Thinking-Space/one-shot-opd
- Publicacion en X: https://x.com/HBX_hbx/status/2095716853196747175
