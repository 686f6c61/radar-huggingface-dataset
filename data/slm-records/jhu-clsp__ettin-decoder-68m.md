# SLM-Records/jhu-clsp__ettin-decoder-68m

## Resumen

Ettin decoder 68M es un modelo de lenguaje de tipo decoder-only de 68 millones de parámetros, desarrollado por el grupo JHU-CLSP (Johns Hopkins University) dentro de la suite Ettin, una colección de modelos encoder y decoder emparejados entrenados con datos, arquitectura y receta idénticos. El objetivo del proyecto es permitir comparaciones justas entre arquitecturas encoder-only (bidireccional, MLM) y decoder-only (causal, CLM) a distintas escalas, desde 17M hasta 1B de parámetros.

Este modelo en concreto pertenece a la rama decoder de la suite y está especializado en fill-mask según su pipeline tag, aunque internamente utiliza una arquitectura modernbert-decoder (transformer causal). Se entrenó sobre 2 billones de tokens de datos abiertos organizados en tres fases (pre-training, mid-training y decay), lo que lo convierte en una referencia útil para investigadores que quieren evaluar el comportamiento de decoders pequeños con datos completamente reproducibles.

Su relevancia actual radica en que ofrece una alternativa open-data y reproducible a modelos como SmolLM2 o Llama 3.2 en el rango de tamaño pequeño, con todos los checkpoints y el orden de entrenamiento publicados, lo que facilita estudios de escalado y comparativas controladas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | modernbert-decoder (transformer decoder-only, atencion causal) |
| Parametros totales | 68M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 0.3 GB) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura modernbert-decoder, es decir, un transformer decoder-only con atención causal derivado de la familia ModernBERT, adaptado para el objetivo de modelado del lenguaje causal (CLM). Pertenece a la suite Ettin, en la que cada modelo tiene una contraparte encoder de igual tamaño entrenada con los mismos datos y receta, diferenciándose únicamente en el patrón de atención (bidireccional frente a causal) y en el objetivo de entrenamiento (MLM frente a CLM).

El entrenamiento se realizó sobre 2 billones de tokens de datos abiertos repartidos en tres fases: pre-training (1,7T tokens de mezcla diversa), mid-training o extensión (250B tokens de datos filtrados de mayor calidad) y decay (100B tokens de fuentes premium). El dataset, el orden de batches y los más de 250 checkpoints están publicados de forma abierta. No se especifica en la información disponible si hubo fases de RLHF o DPO ni los detalles exactos de composición del dataset.

## Capacidades

- Generación de texto en inglés con modelado causal.
- Relleno de máscaras (fill-mask), según el pipeline tag del modelo.
- Capacidades de razonamiento y código derivadas de su entrenamiento sobre datos mixtos, con rendimiento competitivo reportado frente a SmolLM2 y Llama 3.2 en tareas generativas.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso específico.
- Soporte multilingüe limitado al inglés.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito (thinking).

## Casos de uso

- Investigación comparativa de arquitecturas: el modelo permite comparar decoder frente a encoder de 68M con datos y receta idénticos, midiendo el efecto de la atención causal frente a bidireccional en tareas de clasificación y generación.
- Prototipado en dispositivos con recursos limitados: con 68M de parámetros y un repo de 0.3 GB, es viable en GPU de consumo y entornos edge para pruebas de generación de texto en inglés.
- Relleno de máscaras y tareas de completado: útil para pipelines de preprocesado o aumentación de datos donde se necesita un modelo pequeño y rápido para fill-mask.
- Fine-tuning de clasificadores: aprovechando su naturaleza de decoder con embeddings, se puede adaptar con cabezas de clasificación para tareas de análisis de sentimiento o categorización en inglés.
- Reproducción de experimentos de escalado: al publicarse el orden de entrenamiento por batches y los checkpoints, se pueden replicar curvas de aprendizaje y estudios de leyes de escalado.
- Generación de texto en pipelines de bajo coste: para tareas generativas sencillas en inglés donde el coste computacional y la latencia importan más que la calidad máxima.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks específicos para el modelo de 68M en la información disponible. La model card proporciona resultados agregados de la suite (no desglosados por tamaño para el 68M):

| Modelo / Suite | Metrica | Resultado Ettin | Referencia |
|---|---|---|---|
| Ettin decoder | Average score vs SmolLM2-135M | 46.2 vs 45.2 | SmolLM2-135M |
| Ettin 1B decoder | Average score vs Llama 3.2-1B | 59.0 vs 56.6 | Llama 3.2-1B |
| Ettin encoder Base | GLUE average vs ModernBERT | 88.9 vs 88.4 | ModernBERT |
| Ettin encoder Large | GLUE average vs ModernBERT | 90.8 vs 90.4 | ModernBERT |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,3-0,5 GB en fp32/bf16 para el modelo de 68M de parámetros; inferior en cuantización de 8 o 4 bits (no se publican rangos exactos).
- GPU recomendadas: cualquier GPU moderna; cabe sobradamente en RTX 3060, RTX 4060, RTX 4090, A100 o H100, aunque su tamaño no requiere hardware de datacenter.
- Cabe en GPU de consumo y en CPU; también es apto para dispositivos edge o móviles.
- Opciones de despliegue: PyTorch y Hugging Face Transformers (se indica que los decoders requieren transformers desde main hasta el release 4.54.X; encoders funcionan con 4.48.0+). No se documentan soportes específicos de vLLM, llama.cpp ni Ollama en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ettin decoder 68M | 68M | no disponible | no desglosado para 68M (suite: 46.2 vs 45.2 de media frente a SmolLM2-135M) | MIT | Hugging Face |
| SmolLM2-135M | 135M | no disponible | referencia comparativa de la suite (45.2 de media) | no disponible en la información | Hugging Face |
| Llama 3.2-1B | 1B | no disponible | referencia comparativa de la suite (56.6 de media) | no disponible en la información | Hugging Face |
| ModernBERT (encoder) | 150M/400M | no disponible | referencia superada por Ettin encoder en GLUE y MTEB v2 | no disponible en la información | Hugging Face |

## Limitaciones y advertencias

- Solo está entrenado y evaluado en inglés; no se garantiza rendimiento en castellano ni en otros idiomas.
- Sesgos conocidos: no se documentan sesgos específicos, pero al entrenarse con datos web abiertos hereda los sesgos habituales de este tipo de corpora.
- Riesgo de alucinación: presente, como en cualquier modelo de lenguaje de 68M de parámetros entrenado con CLM.
- Limitaciones de contexto: la longitud máxima de contexto no está disponible en la información, lo que dificulta planificar usos con entradas largas.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial, con la obligación de mantener el aviso de copyright.
- Caveat de producción: la model card indica que los decoders de Ettin requieren instalar Transformers desde main (la versión estable con soporte llegaría en 4.54.X), por lo que conviene fijar versiones antes de desplegar.
- El pipeline tag figurado es fill-mask aunque el modelo es un decoder causal; verificar la tarea real antes de integrarlo.

## Enlaces

- Hugging Face: https://huggingface.co/SLM-Records/jhu-clsp__ettin-decoder-68m
- Paper (arXiv): https://arxiv.org/abs/2507.11412
- GitHub: https://github.com/jhu-clsp/ettin-encoder-vs-decoder
- Organización JHU-CLSP en Hugging Face: https://huggingface.co/jhu-clsp
- Datasets de entrenamiento: https://huggingface.co/datasets/jhu-clsp/ettin-pretraining-data, https://huggingface.co/datasets/jhu-clsp/ettin-extension-data, https://huggingface.co/datasets/jhu-clsp/ettin-decay-data, https://huggingface.co/datasets/jhu-clsp/ettin-data-order
