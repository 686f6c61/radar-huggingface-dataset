# VladShash/ape-abstractor

## Resumen

ape-abstractor es un ajuste fino (fine-tuning) completo del modelo formalmathatepfl/qwen3-4b-cpt, que a su vez deriva de la familia Qwen3 de Alibaba. Lo desarrolla el usuario VladShash y se distribuye en Hugging Face con la librería transformers. El modelo resuelve una tarea concreta de abstracción sobre un dataset de instrucciones denominado sft_abstractor, aunque la model card no detalla el contenido ni el dominio de dicho dataset.

Con 4.022.468.096 parámetros (aproximadamente 4 mil millones), se sitúa en la gama de modelos compactos, lo que lo hace apto para despliegues con recursos moderados. La arquitectura subyacente es la de Qwen3, un transformer decoder-only con soporte nativo de tool calling y modo de razonamiento, aunque el ajuste fino puede haber alterado parte de estas capacidades.

Es relevante ahora porque ejemplifica el patrón de especialización de modelos base pequeños mediante SFT completo (full fine-tuning) con llama-factory, una práctica habitual para adaptar modelos generalistas a tareas de nicho con pocos recursos. No obstante, la ausencia de benchmarks, de documentación sobre el dataset y de especificaciones detalladas limita seriamente su evaluación objetiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el modelo base Qwen3-4B soporta hasta 32.768 tokens nativos, ampliable; no confirmado para este ajuste) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | safetensors |
| Tamano del repo | 8,8 GB |
| Modelo base | formalmathatepfl/qwen3-4b-cpt |
| Dataset de entrenamiento | sft_abstractor |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3-4B, un transformer decoder-only con atención por grupos (GQA) y las innovaciones propias de la familia Qwen3, como el modo de razonamiento con etiquetas think y el soporte de tool calling. Sobre esta base, formalmathatepfl/qwen3-4b-cpt aplicó un entrenamiento continuado (continued pre-training), y sobre ese resultado VladShash realizó un ajuste fino supervisado (SFT) completo con llama-factory.

Los hiperparámetros documentados son: learning rate de 1e-05, batch size total de 8 (1 por dispositivo en 8 GPUs), 2 épocas, optimizador AdamW con betas (0,9; 0,999) y epsilon 1e-08, scheduler coseno con warmup del 5 %, semilla 42. Se usaron Transformers 4.57.6, PyTorch 2.9.0+cu130, Datasets 4.0.0 y Tokenizers 0.22.2. No se especifica el número de tokens de entrenamiento, la composición del dataset sft_abstractor ni si hubo etapas de RLHF o DPO posteriores.

## Capacidades

- Generación de texto conversacional, heredada del modelo base Qwen3-4B.
- Abstracción y resumen de contenido, presumiblemente el objetivo del ajuste fino según el nombre del modelo y del dataset (sft_abstractor).
- Razonamiento multi-paso y modo de pensamiento (etiquetas think), si el ajuste no lo ha degradado.
- Soporte de tool calling / function calling, heredado del modelo base, aunque no verificado tras el fine-tuning.
- Capacidades multilingües del modelo base Qwen3, no confirmadas para este ajuste concreto.
- Capacidades de agente y razonamiento encadenado, no documentadas para esta variante.

## Casos de uso

- Abstracción de documentos técnicos: el modelo se usaría para condensar informes, papers o documentación en resúmenes estructurados, aprovechando su ajuste específico sobre un dataset de abstracción.
- Generación de resúmenes de actas o transcripciones: con una ventana de contexto amplia (heredada de Qwen3), puede procesar conversaciones largas y extraer los puntos clave.
- Preprocesamiento en pipelines de RAG: actuaría como paso de compresión de fragmentos recuperados antes de pasarlos a un modelo mayor, reduciendo coste de tokens.
- Extracción de ideas principales en herramientas de investigación: integrado en un flujo que recibe texto crudo y devuelve un abstract o lista de conceptos.
- Prototipado rápido en entornos con GPU de consumo: sus 4 mil millones de parámetros permiten ejecutarlo en una única GPU de gama alta consumer para pruebas de concepto.
- Fine-tuning adicional o destilación: sirve como punto de partida para especializaciones posteriores en dominios concretos de resumen.

## Benchmarks y rendimiento

El model-index de la model card declara una entrada para ape-abstractor con una lista de resultados vacía. No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 8 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, 10-12 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: en torno a 5-6 GB; en 4 bits, unos 3-4 GB (aunque no se publican cuantizaciones oficiales).
- GPU recomendadas: A100 40 GB, H100 o L40S para despliegue en producción con concurrencia; RTX 4090 (24 GB) y RTX 3090 (24 GB) para inferencia en fp16 sin problemas.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 4080 (16 GB) en fp16 con contexto moderado, y en GPUs de 8-12 GB si se cuantiza.
- Opciones de despliegue: transformers, vLLM, TGI (text-generation-inference), llama.cpp y Ollama si se generan cuantizaciones GGUF (no publicadas).
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ape-abstractor | 4,02 B | no disponible | other | Hugging Face (0 descargas) |
| Qwen3-4B (original) | 4,0 B | 32.768 tokens nativos | Apache 2.0 | Hugging Face, ampliamente usado |
| Llama 3.2 3B Instruct | 3,2 B | 128.000 tokens | Llama 3.2 Community License | Hugging Face, ampliamente usado |
| Phi-3.5-mini Instruct | 3,8 B | 128.000 tokens | MIT | Hugging Face, ampliamente usado |

El modelo carece de benchmarks públicos que permitan comparar su rendimiento con estas alternativas. Su principal desventaja frente a ellas es la falta de documentación, de cuantizaciones y de una licencia clara para uso comercial.

## Limitaciones y advertencias

- La model card está autogenerada y contiene secciones marcadas como "More information needed": no hay descripción de usos previstos, datos de entrenamiento ni evaluación.
- No se han publicado benchmarks, por lo que el rendimiento real es desconocido.
- La licencia "other" no especifica condiciones; es imprescindible revisar los términos antes de cualquier uso comercial.
- Riesgo de alucinación inherente a los modelos de 4 mil millones de parámetros, especialmente en tareas de abstracción de documentos largos.
- El ajuste fino sobre un dataset no documentado (sft_abstractor) puede haber degradado capacidades del modelo base como el tool calling o el multilingüismo.
- No se publican cuantizaciones, lo que dificulta el despliegue en hardware limitado sin trabajo adicional.
- Sin descargas ni likes en el momento de la consulta, no hay evidencia de uso comunitario ni validación externa.
- Los sesgos del modelo base Qwen3-4B se heredan y no han sido evaluados en esta variante.

## Enlaces

- Hugging Face: https://huggingface.co/VladShash/ape-abstractor
- Modelo base: https://huggingface.co/formalmathatepfl/qwen3-4b-cpt
- Familia Qwen3 (referencia): https://huggingface.co/Qwen/Qwen3-4B
- llama-factory (framework de entrenamiento): https://github.com/hiyouga/LLaMA-Factory
