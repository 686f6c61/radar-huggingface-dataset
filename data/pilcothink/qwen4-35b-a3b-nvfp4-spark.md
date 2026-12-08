# Pilcothink/Qwen4-35B-A3B-NVFP4-spark

## Resumen

Qwen4-35B-A3B-NVFP4-spark es una cuantización NVFP4 del modelo Qwen4-35B-A3B, publicada por el usuario Pilcothink en Hugging Face. Se trata de una variante de pesos cuantizados a 4 bits en formato NVFP4 (FP4 con escalado por bloques, definido por NVIDIA), empaquetada en safetensors y orientada a su despliegue en hardware NVIDIA DGX Spark, tal como indica el sufijo "spark" del identificador.

El modelo base Qwen4-35B-A3B es un transformer de tipo mixture-of-experts (MoE) con 35.000 millones de parámetros totales y 3.000 millones de parámetros activos por token, desarrollado por el equipo Qwen de Alibaba. La arquitectura declarada en los metadatos es `qwen4_moe` y el pipeline es `image-text-to-text`, lo que implica capacidades multimodales de entrada (imagen y texto). El contexto, los idiomas y los detalles de entrenamiento del modelo base no se especifican en la información proporcionada.

La relevancia de esta ficha radica en que combina tres elementos poco habituales: un modelo MoE multimodal de última generación, una cuantización de precisión ultrabaja (NVFP4) y un destino de despliegue concreto (DGX Spark). El repositorio incluye además la etiqueta `mtp` (multi-token prediction) y `endpoints_compatible`, lo que sugiere compatibilidad con infraestructura de endpoints de Hugging Face. La licencia del modelo base es Apache 2.0, aunque el campo de licencia del propio repositorio aparece como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`qwen4_moe`), multimodal image-text-to-text |
| Parametros totales | 35B (según identificador del modelo base) |
| Parametros activos | 3B (según identificador del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (4 bits, formato NVIDIA), etiqueta adicional "8-bit" en metadatos |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (modelo base); campo de licencia del repo: no disponible |
| Formato de pesos | safetensors (cuantizado, modelopt) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos con 35.000 millones de parámetros totales y 3.000 millones activos por token, lo que reduce el coste computacional de inferencia manteniendo una capacidad de representación propia de un modelo denso mucho mayor. La etiqueta `image-text-to-text` confirma que el modelo procesa imágenes además de texto, y la etiqueta `mtp` apunta a multi-token prediction, una técnica de decodificación que predice varios tokens por paso para acelerar la generación.

Esta variante concreta no es un modelo entrenado desde cero, sino una cuantización post-entrenamiento realizada con NVIDIA ModelOpt y publicada en formato NVFP4. Los metadatos citan cuatro datasets de NVIDIA (Nemotron-SFT-Agentic-v4, Nemotron-SFT-SWE-v2, Nemotron-SFT-Instruction-Following-Chat-v4 y Nemotron-SFT-Multilingual-v2), que probablemente corresponden a los datos de calibración o al linaje de entrenamiento SFT del modelo base, aunque la información disponible no permite distinguir con certeza cuál de los dos usos aplica. No se detallan el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multi-turno, heredadas del modelo base Qwen4-35B-A3B.
- Procesamiento de imagen y texto combinados (pipeline `image-text-to-text`), lo que habilita tareas de descripción de imágenes, VQA y extracción de información visual.
- Razonamiento agéntico y uso de herramientas: los datasets Nemotron-SFT-Agentic-v4 y Nemotron-SFT-SWE-v2 sugieren entrenamiento específico en tareas de agente y en ingeniería de software (SWE).
- Seguimiento de instrucciones conversacionales, según el dataset Nemotron-SFT-Instruction-Following-Chat-v4.
- Capacidades multilingües, según el dataset Nemotron-SFT-Multilingual-v2 (los idiomas concretos no están disponibles).
- Decodificación con multi-token prediction (etiqueta `mtp`), orientada a reducir la latencia de generación.
- Compatibilidad con endpoints (`endpoints_compatible`) y con vLLM (etiqueta `vllm`).

## Casos de uso

- Despliegue en DGX Spark: el formato NVFP4 y el sufijo "spark" indican que el modelo está pensado para ejecutarse en el hardware compacto de NVIDIA DGX Spark, donde la cuantización a 4 bits permite ajustar un MoE de 35B al presupuesto de memoria del dispositivo.
- Agentes autónomos de ingeniería de software: el entrenamiento SFT sobre Nemotron-SFT-SWE-v2 lo hace adecuado para tareas de resolución de issues, generación de parches y navegación de repositorios dentro de pipelines de CI/CD.
- Asistencia multimodal en atención al cliente: al aceptar image-text-to-text, puede procesar capturas de pantalla o fotos de producto junto con texto en conversaciones multi-turno.
- Extracción de información de documentos escaneados: combinación de OCR implícito (visión) y razonamiento textual para convertir facturas, formularios o tickets en datos estructurados.
- Enrutamiento y function calling en sistemas agénticos: con 3B parámetros activos, el coste por llamada es bajo, lo que lo hace viable como nodo de decisión en orquestadores multi-agente.
- Prototipado en local con vLLM: la integración con vLLM y el formato safetensors permiten levantar un servidor compatible con la API de OpenAI en una sola máquina para pruebas de concepto.
- Evaluación comparativa de cuantizaciones: sirve como referencia para medir la degradación de calidad de NVFP4 frente a los pesos originales en tareas de visión y agente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: con 35B parámetros en NVFP4 (4 bits), el peso ronda los 17,5 GB; añadiendo overhead de activaciones, KV cache y buffers de runtime, se debe prever un consumo de 20-24 GB en inferencia.
- GPU recomendadas: NVIDIA DGX Spark (destino declarado), así como GPUs con soporte nativo de FP4 como Blackwell (B200) y, con conversión previa, arquitecturas Hopper.
- GPU de consumo: la cuantización a 4 bits permite en principio encajar el modelo en GPUs con 24 GB (RTX 4090), aunque el soporte de kernels NVFP4 en Ada Lovelace no es nativo y requeriría fallback, con la consiguiente pérdida de rendimiento.
- Opciones de despliegue: vLLM (etiqueta explícita), transformers (librería declarada) y endpoints de Hugging Face (`endpoints_compatible`). No se confirma soporte de llama.cpp u Ollama para NVFP4.
- Latencia y throughput: no disponibles. La etiqueta `mtp` sugiere decodificación especulativa multi-token, que en teoría incrementa el throughput, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-NVFP4-spark | 35B | 3B | no disponible | NVFP4 | Apache 2.0 (base) | Hugging Face |
| Qwen4-35B-A3B (base) | 35B | 3B | no disponible | BF16/FP16 | Apache 2.0 | Hugging Face |
| Alternativas MoE de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente sobre modelos comparables de la misma generación para establecer una comparativa con datos verificables.

## Limitaciones y advertencias

- La cuantización NVFP4 introduce degradación numérica respecto a los pesos originales; la magnitud de la pérdida en tareas de visión y agente no está documentada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria de su calidad ni de su reproducibilidad.
- El campo de licencia del repositorio aparece como "no disponible", aunque el modelo base es Apache 2.0; conviene verificar los términos antes de uso comercial.
- La etiqueta "8-bit" en los metadatos contradice la designación NVFP4 (4 bits); es necesario inspeccionar los pesos reales antes de asumir un presupuesto de memoria concreto.
- No se especifican idiomas soportados ni longitud de contexto, lo que impide garantizar su comportamiento en castellano o en contextos largos.
- Riesgo de alucinación inherente a los modelos generativos, no cuantificado en esta variante.
- El soporte de NVFP4 está ligado a hardware NVIDIA reciente; su ejecución en GPUs no Blackwell puede requerir de-cuantización y perder las ventajas de rendimiento.
- Los datasets Nemotron citados son de NVIDIA y su presencia en los metadatos no garantiza que el modelo se haya entrenado con ellos; podría tratarse solo de datos de calibración.

## Enlaces

- Hugging Face: https://huggingface.co/Pilcothink/Qwen4-35B-A3B-NVFP4-spark
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset Nemotron-SFT-Agentic-v4: https://huggingface.co/datasets/nvidia/Nemotron-SFT-Agentic-v4
- Dataset Nemotron-SFT-SWE-v2: https://huggingface.co/datasets/nvidia/Nemotron-SFT-SWE-v2
- Dataset Nemotron-SFT-Instruction-Following-Chat-v4: https://huggingface.co/datasets/nvidia/Nemotron-SFT-Instruction-Following-Chat-v4
- Dataset Nemotron-SFT-Multilingual-v2: https://huggingface.co/datasets/nvidia/Nemotron-SFT-Multilingual-v2
