# rsoohyun213/Qwen2.5-VL-3B-Instruct-v7_tx_F1s_v2_o4-lr5e-6-letter-full_SFT

## Resumen

Este repositorio contiene un ajuste fino (SFT) del modelo Qwen2.5-VL-3B-Instruct, desarrollado por el usuario rsoohyun213. Se trata de un modelo multimodal de tipo image-text-to-text que parte del modelo base de Alibaba Qwen y ha sido entrenado mediante Supervised Fine-Tuning con la librería TRL. El nombre del checkpoint sugiere un entrenamiento orientado a razonamiento espacial y tareas con letras, aunque la model card no detalla la composición del dataset.

El modelo conserva la arquitectura Qwen2.5-VL de 3.000 millones de parámetros y la ventana de contexto del modelo base, pero el autor no publica especificaciones propias ni resultados de evaluación. El repositorio ocupa 75,1 GB, lo que indica que contiene múltiples checkpoints o artefactos de entrenamiento además de los pesos finales. Es relevante como ejemplo de fine-tuning comunitario de un VLM pequeño para tareas específicas, aunque su falta de documentación y de licencia explícita limita su uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen2.5-VL (visión-lenguaje) |
| Parametros totales | 3.000 millones (heredados del modelo base Qwen2.5-VL-3B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (el modelo base Qwen2.5-VL-3B-Instruct soporta hasta 128K tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible (la model card indica "licence: license" sin especificar) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-VL-3B-Instruct, un transformer multimodal con encoder de visión y decoder de lenguaje de 3.000 millones de parámetros. El ajuste se realizó mediante Supervised Fine-Tuning (SFT) usando TRL 1.3.0, Transformers 4.57.6, PyTorch 2.8.0+cu128 y Datasets 4.8.5. El nombre del checkpoint (`v7_tx_F1s_v2_o4-lr5e-6-letter-full_SFT`) y el proyecto de Weights & Biases asociado (`spatial_reasoning@SFT-full`) indican un entrenamiento centrado en razonamiento espacial y tareas con letras, con una tasa de aprendizaje de 5e-6.

No se documenta el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF o DPO. Tampoco se describen innovaciones técnicas propias más allá del ajuste fino estándar sobre el modelo base.

## Capacidades

- Generación de texto e imagen-a-texto (pipeline image-text-to-text).
- Razonamiento visual y espacial, presumiblemente reforzado por el ajuste fino según el nombre del proyecto de entrenamiento.
- Conversación multi-turno en formato chat (etiquetas de rol user/assistant).
- Capacidades heredadas del modelo base Qwen2.5-VL-3B-Instruct: comprensión de imágenes, OCR, grounding visual y razonamiento multimodal.
- Soporte de tool calling y agentes: no confirmado en la model card; depende de las capacidades del modelo base.
- Capacidades multilingües: no documentadas en este repositorio.

## Casos de uso

- Reconocimiento de caracteres y letras en imágenes: el nombre del checkpoint sugiere especialización en tareas con letras, útil para OCR o clasificación de texto en escenas.
- Razonamiento espacial sobre imágenes: el proyecto de entrenamiento (`spatial_reasoning`) apunta a tareas de localización, relaciones espaciales y conteo de objetos.
- Asistente multimodal conversacional: el formato chat permite integrarlo en interfaces de usuario que reciben imágenes y preguntas en múltiples turnos.
- Prototipado de investigación en fine-tuning de VLMs: el repositorio sirve como referencia reproducible de un pipeline SFT con TRL sobre Qwen2.5-VL-3B.
- Evaluación comparativa de ajustes finos: útil para estudiar el efecto de hiperparámetros (lr 5e-6, configuraciones `F1s_v2_o4`) sobre el rendimiento del modelo base.
- Despliegue ligero en GPU de consumo: al tratarse de un modelo de 3B, puede ejecutarse en GPUs consumer si se cuantiza, aunque el repositorio no publica pesos cuantizados.
- Extracción de información estructurada de documentos con imágenes: aprovechando las capacidades OCR del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Como referencia del modelo base de 3B parámetros, se estima entre 6 y 8 GB en FP16/BF16 y entre 2 y 4 GB en cuantización de 4 bits, pero estos valores no están verificados para este checkpoint.
- GPU recomendadas: no disponible. Por tamaño del modelo base, cabría en RTX 3090, RTX 4090, A100 o H100; en GPUs consumer de 8-12 GB requeriría cuantización.
- Cabe en GPU consumer: probablemente sí con cuantización (no confirmado).
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag `text-generation-inference`), endpoints compatibles (tag `endpoints_compatible`). No se mencionan GGUF, llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| rsoohyun213/Qwen2.5-VL-3B-Instruct-v7_tx_F1s_v2_o4-lr5e-6-letter-full_SFT | 3B | no disponible | no disponible | Hugging Face (0 descargas) |
| Qwen/Qwen2.5-VL-3B-Instruct (modelo base) | 3B | hasta 128K tokens | Apache 2.0 (según el modelo base) | Hugging Face, ampliamente usado |
| Qwen2.5-VL-7B-Instruct | 7B | hasta 128K tokens | Apache 2.0 | Hugging Face |
| Llama-3.2-11B-Vision-Instruct | 11B | 128K tokens | Llama 3.2 Community License | Hugging Face |

El ajuste fino no publica métricas que permitan comparar su rendimiento con el modelo base ni con alternativas. Su principal diferencia frente al base es el entrenamiento SFT específico, pero sin evaluación pública no puede afirmarse mejora alguna.

## Limitaciones y advertencias

- Licencia no especificada: la model card indica "licence: license" sin detallar términos, lo que impide confirmar si el uso comercial está permitido.
- Sin resultados de evaluación: no hay benchmarks que validen el efecto del ajuste fino ni posibles regresiones respecto al modelo base.
- Documentación mínima: no se describe el dataset de entrenamiento, la composición de datos ni los hiperparámetros completos.
- Riesgo de alucinación: inherente a los modelos de lenguaje y visión-lenguaje; no se documenta mitigación específica.
- Sesgos: no documentados; hereda los sesgos del modelo base Qwen2.5-VL-3B-Instruct.
- Idiomas: no se especifican los idiomas soportados tras el ajuste; el modelo base es multilingüe, pero el SFT podría haber sesgado el comportamiento hacia los idiomas del dataset de entrenamiento.
- Tamaño del repositorio (75,1 GB) muy superior al de un checkpoint de 3B en safetensors, lo que sugiere artefactos de entrenamiento adicionales; conviene revisar qué archivos se descargan antes de usarlo en producción.
- Cero descargas y cero likes: no hay evidencia de uso comunitario ni validación externa.
- Contexto: la model card no confirma la ventana de contexto efectiva tras el ajuste.

## Enlaces

- Hugging Face: https://huggingface.co/rsoohyun213/Qwen2.5-VL-3B-Instruct-v7_tx_F1s_v2_o4-lr5e-6-letter-full_SFT
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct
- TRL (librería de entrenamiento): https://github.com/huggingface/trl
- Run de Weights & Biases del entrenamiento: https://forge.coreweave.com/wandb/joyhyun/spatial_reasoning%40SFT-full/runs/x5i4zdap
