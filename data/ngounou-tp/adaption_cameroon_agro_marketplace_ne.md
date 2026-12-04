# ngounou-tp/adaption_cameroon_agro_marketplace_ne

## Resumen

`adaption_cameroon_agro_marketplace_ne` es un adaptador LoRA entrenado mediante supervisión fina (SFT) sobre el modelo base Qwen/Qwen3-4B-Base. Lo desarrolla el usuario ngounou-tp y se ha generado con la plataforma Adaption (AutoScientist), orientada a la personalización de modelos abiertos con datos de dominio. El adaptador está especializado en el dominio agroalimentario de Camerún, con un claro sesgo hacia contenidos de agricultura y mercados agrícolas, y está pensado para tareas de generación de texto y extracción de información (NER) en ese contexto.

El modelo hereda la arquitectura transformer densa de Qwen3-4B-Base: 4.000 millones de parámetros y una ventana de contexto nativa de 32.768 tokens (extensible hasta 131.072 en la familia Qwen3, aunque el adaptador no modifica esa capacidad). El adaptador en sí es de rango bajo (LoRA r=32, alpha=64) y se distribuye como pesos PEFT en safetensors, con un tamaño de repositorio de aproximadamente 0,5 GB.

Su relevancia es acotada: es un ejemplo de adaptación de dominio de bajo coste sobre un modelo abierto, con métricas de ganancia frente al modelo base (74% de win rate en agricultura) y un conjunto de datos de 30.660 filas con distribución de dominios declarada. No es un modelo generalista ni compite con los Qwen3-4B originales; su valor está en el ajuste a un nicho concreto y en la reproducibilidad del pipeline de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3) con adaptador LoRA (PEFT) |
| Parametros totales | 4B (modelo base Qwen3-4B-Base) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la model card; el modelo base Qwen3-4B soporta 32.768 tokens nativos |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el base admite cuantizaciones estándar de Qwen3) |
| Idiomas soportados | en, fr |
| Licencia | other |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-4B-Base, un transformer decoder-only denso de 4.000 millones de parámetros. El entrenamiento es SFT con LoRA de rango 32, alpha 64, dropout 0, learning rate 1e-5, scheduler coseno con 0,5 ciclos, warmup ratio 0,1, weight decay 0,01, 3 épocas y 5 evaluaciones intermedias. Los módulos entrenables son `k_proj`, `up_proj`, `o_proj`, `q_proj`, `down_proj`, `v_proj` y `gate_proj`, es decir, atención y MLP, sin tocar las capas de normalización ni los embeddings. El formato de datos es de chat y no se entrena sobre los tokens de entrada (`train_on_inputs: false`).

El dataset de entrenamiento consta de 30.660 filas con una distribución de dominios muy desequilibrada hacia agricultura (64%), seguida de análisis de datos y visualización (9%), ciencia (9%), corporativo y negocio (6%), tecnología (3%), how-to (3%), escritura y comunicación (3%), académico (1%), médico (1%), geografía (1%), idioma (1%), matemáticas (0%) y código (0%). No se documenta el número total de tokens, la composición lingüística exacta (aunque los idiomas declarados son inglés y francés) ni si hubo etapas de RLHF o DPO posteriores al SFT. Tampoco se detalla el origen del dataset `cameroon_agro_marketplace_ner` ni su proceso de anotación.

## Capacidades

- Generación de texto en inglés y francés, con especialización en vocabulario y estructuras del dominio agrícola camerunés.
- Extracción de información y reconocimiento de entidades (NER) en el contexto de mercados agroalimentarios, según el nombre del dataset de entrenamiento.
- Respuesta a instrucciones en formato chat (el entrenamiento usa `data_format: chat`).
- Razonamiento básico y respuesta a preguntas sobre agricultura, datos y ciencia, gracias a la mezcla de dominios del dataset.
- Soporte limitado de matemáticas y código (0% de representación en el dataset), por lo que no debe usarse para esas tareas.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo thinking explícito en la model card.
- Capacidades multilingües limitadas a en y fr; no se declara soporte de otros idiomas.

## Casos de uso

- Extracción de entidades en textos agrícolas: el adaptador puede procesar descripciones de productos, precios y ubicaciones en mercados cameruneses para poblar bases de datos estructuradas, aprovechando el entrenamiento específico en NER del dominio.
- Asistencia a agricultores y cooperativas: generación de respuestas en francés e inglés sobre prácticas agrícolas, precios de mercado y logística, con vocabulario adaptado al contexto local.
- Normalización de catálogos de productos agroalimentarios: convertir descripciones libres en fichas estructuradas (categoría, unidad, región, temporada) para plataformas de comercio electrónico agrícola.
- Análisis de reseñas y feedback de mercado: clasificación y resumen de comentarios de compradores y vendedores en francés, con foco en quejas y demandas recurrentes.
- Generación de contenido divulgativo: redacción de guías breves y notas informativas sobre cultivos, plagas o precios para boletines locales, en francés e inglés.
- Enriquecimiento de datasets de dominio: uso del adaptador como generador de datos sintéticos o etiquetador auxiliar para ampliar corpus agrícolas con supervisión humana posterior.
- Soporte a tareas de análisis de datos agrícolas: interpretación de tablas y series de precios, con la cautela de que el dominio de data-analysis-visualization solo representa el 9% del entrenamiento.

## Benchmarks y rendimiento

La model card solo reporta una métrica de win rate frente al modelo base en el conjunto de test de dominio:

| Dominio | Win rate vs. modelo base |
|---|---|
| agriculture | 74% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. No se aportan métricas absolutas de precisión, recall o F1 para la tarea NER, ni tamaños de los conjuntos de test.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 8-9 GB para el modelo base de 4B, más overhead de activaciones y del adaptador fusionado.
- VRAM estimada en cuantización 8 bits: aproximadamente 5-6 GB; en 4 bits (GPTQ/AWQ/GGUF Q4): aproximadamente 3-4 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 para fp16; RTX 3090/4080/4090 y GPUs consumer de 8-12 GB para cuantizaciones de 4-8 bits.
- Cabe en GPU consumer: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 y equivalentes, usando cuantización o el base en bf16 con margen justo.
- Opciones de despliegue: transformers + PEFT (con `merge_and_unload` para fusionar el adaptador), vLLM (tras fusionar y exportar), llama.cpp/Ollama (requiere convertir el modelo fusionado a GGUF), TGI (tras fusionar y publicar el modelo completo).
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| adaption_cameroon_agro_marketplace_ne | 4B (base) + LoRA | no disponible (base: 32.768) | Agricultura Camerún / NER | other | Hugging Face (adaptador) |
| Qwen/Qwen3-4B-Base | 4B | 32.768 nativos | Generalista | Apache 2.0 (según Qwen3) | Hugging Face |
| Qwen/Qwen3-4B | 4B | 32.768 nativos | Generalista con instrucciones | Apache 2.0 (según Qwen3) | Hugging Face |
| Adaptadores LoRA de dominio comparables | variable | depende del base | Nicho | variable | Hugging Face |

La comparación directa con otros adaptadores de dominio no está disponible en la información proporcionada. Frente al base Qwen3-4B, la única ventaja documentada es el 74% de win rate en agricultura; en el resto de dominios no se reportan mejoras y el dataset está muy desequilibrado hacia agricultura, por lo que el rendimiento generalista puede degradarse respecto al base.

## Limitaciones y advertencias

- Licencia "other": no se especifican los términos exactos de uso comercial; es necesario consultar el repositorio o contactar con el autor antes de un despliegue en producción.
- El dataset está muy desequilibrado: agricultura supone el 64% y matemáticas y código el 0%, por lo que el modelo no es fiable en tareas técnicas, matemáticas o de programación.
- Riesgo de alucinación en dominios poco representados (medicina 1%, académico 1%, geografía 1%) y en cualquier tema fuera del nicho agrícola.
- Idiomas limitados a inglés y francés; no se declara soporte de otras lenguas, lo que excluye el uso en contextos multilingües amplios.
- No se documentan sesgos específicos, pero el entrenamiento con datos locales de Camerún puede reflejar sesgos regionales, de género o de mercado presentes en el corpus original.
- Solo se reporta una métrica (win rate en agricultura) sin intervalos de confianza ni tamaños de muestra, lo que limita la evaluación rigurosa del adaptador.
- El adaptador requiere fusionarse con el base para un despliegue eficiente; el uso directo con PEFT añade latencia y complejidad operativa.
- No se documenta soporte de tool calling ni de agentes, por lo que no debe asumirse en pipelines que dependan de esas capacidades.
- El modelo base Qwen3-4B-Base no está ajustado con instrucciones (es la variante base), por lo que el adaptador hereda esa limitación y puede requerir prompts muy explícitos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ngounou-tp/adaption_cameroon_agro_marketplace_ne
- Modelo base Qwen3-4B-Base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Plataforma Adaption: https://adaptionlabs.ai
