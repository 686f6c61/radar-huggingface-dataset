# nkiyohara/ia-760m-fineweb-edu

## Resumen

El modelo `nkiyohara/ia-760m-fineweb-edu` es un modelo de lenguaje causal de 781.498.752 parámetros desarrollado por Naoki Kiyohara y colaboradores, que implementa una nueva arquitectura denominada Interdomain Attention (Base IA). A diferencia de los transformers estándar, cada consulta (query) lee de una memoria recurrente de claves que combina información de una segunda memoria de valores, con historiales de convolución que ocupan 38.633.472 bytes por secuencia en FP32, independientemente de la longitud del prefijo. El modelo ha sido entrenado con 14.999.879.680 tokens del subconjunto FineWeb-Edu 100BT en secuencias de 4.096 tokens, y está asociado al paper "Interdomain Attention: Beyond Token-Level Key-Value Memory" (ICLR 2027, arXiv:2605.24330).

La arquitectura combina elementos de Space State Models (SSM), en concreto S4D, con mecanismos de atención interdominio, lo que lo sitúa en la intersección entre los modelos SSM puros (como Mamba o S4) y los transformers convencionales. Su relevancia radica en que propone una alternativa a la memoria KV tradicional de los transformers, con un coste de memoria constante respecto a la longitud de contexto, lo que lo convierte en un objeto de estudio interesante para investigadores que trabajan en eficiencia de memoria en modelos de lenguaje.

El modelo se distribuye bajo licencia Apache 2.0 con pesos en formato safetensors y requiere un tokenizer externo (Llama 2) no incluido en el repositorio. El repo ocupa 3.1 GB y el checkpoint exportado fue entrenado hasta el paso 28.610 con una perplejidad de validación de 9.49 en FineWeb-Edu.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Interdomain Attention (Base IA) con 24 capas, ancho 1.536, 16 cabezas de ancho 96 y 64 modos S4D por cabeza; proyección de salida no atada de 32.000 tokens |
| Parametros totales | 781.498.752 |
| Parametros activos | No es MoE (no aplica) |
| Longitud de contexto | 4.096 tokens en entrenamiento; memoria recurrente de 38.633.472 bytes por secuencia en FP32 independiente de la longitud del prefijo |
| Tipos de cuantizacion | No disponible (solo se proporcionan pesos en precisión completa o FP32; no se documentan formatos cuantizados) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (tokenizer externo Llama 2 sujeto a Llama 2 Community License Agreement) |
| Formato de pesos | Safetensors (librería pytorch) |

## Arquitectura y entrenamiento

El modelo implementa la arquitectura Interdomain Attention (Base IA), descrita en el paper "Interdomain Attention: Beyond Token-Level Key-Value Memory" (arXiv:2605.24330, ICLR 2027). Se trata de un modelo causal de predicción del siguiente token con 24 capas, ancho oculto de 1.536, 16 cabezas de atención de ancho 96 y 64 modos S4D por cabeza. La innovación principal es el mecanismo de atención interdominio: cada query lee de una memoria recurrente de claves que combina información de una segunda memoria de valores, con historiales de convolución que ocupan 38.633.472 bytes por secuencia en FP32, independientemente de la longitud del prefijo (excluyendo pesos, activaciones y logits). El modelo utiliza una proyección de salida no atada de 32.000 tokens.

El entrenamiento se realizó con 14.999.879.680 tokens extraídos del subconjunto FineWeb-Edu 100BT (mezclado), en secuencias de 4.096 tokens. El checkpoint final exportado corresponde al paso 28.610, con una NLL de 2.249816 y una perplejidad de 9.49 en validación FineWeb-Edu (200 iteraciones de validación). El mejor resultado del run reportado en el paper se alcanzó en el paso 25.000, con NLL de 2.189953 y perplejidad de 8.93. No se documenta uso de RLHF, DPO ni fine-tuning de instrucciones; es un modelo base puro entrenado para completado de texto. Los recursos de computación fueron proporcionados por Isambard-AI.

## Capacidades

- Generación de texto causal (next-token prediction) en inglés y otros idiomas presentes en FineWeb-Edu (idiomas exactos no documentados).
- Completado de texto y continuación de prompts sin formato de chat ni instrucciones.
- Modelado de lenguaje de contexto largo con memoria recurrente de tamaño constante (38,6 MB por secuencia en FP32).
- Integración con el ecosistema PyTorch y Hugging Face mediante la librería de referencia `interdomain_attention`.
- Tokenizer basado en Llama 2 (32.000 tokens de vocabulario), con codificación sin tokens especiales automáticos.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking.

## Casos de uso

- Investigación en arquitecturas eficientes: el modelo sirve como implementación de referencia para estudiar el trade-off entre memoria KV de transformers y memoria recurrente de SSM/atención interdominio, con un checkpoint de 760M accesible para experimentos de ablación.
- Evaluación de perplejidad en dominios educativos: al haberse entrenado sobre FineWeb-Edu, es adecuado como baseline para medir perplejidad en corpus educativos y comparar contra transformers de tamaño similar.
- Generación de texto de contexto largo con presupuesto de memoria fijo: en escenarios donde la VRAM es limitada y la longitud del prefijo crece, la memoria recurrente de tamaño constante permite procesar secuencias largas sin crecimiento lineal del coste de memoria KV.
- Reproducción de experimentos del paper: los investigadores pueden cargar el checkpoint final (paso 28.610) y reproducir las curvas de escalado y validación reportadas (perplejidad 9.49).
- Base para fine-tuning experimental: al ser un modelo base con licencia Apache 2.0, puede adaptarse mediante fine-tuning supervisado a tareas específicas de generación de texto en dominios concretos.
- Estudio de tokenizers y vocabularios: al usar el tokenizer de Llama 2 (32.000 tokens) sin tokens especiales, es útil para comparar el impacto del vocabulario en arquitecturas SSM/atención híbrida.
- Docencia y divulgación: como ejemplo didáctico de arquitectura híbrida SSM + atención con código de referencia disponible en GitHub.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El único dato de evaluación es la perplejidad en validación FineWeb-Edu:

| Evaluación FineWeb-Edu | Paso | NLL | Perplejidad |
|---|---:|---:|---:|
| Mejor del run (paper) | 25.000 | 2.189953 | 8.93 |
| Checkpoint final exportado | 28.610 | 2.249816 | 9.49 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 781.498.752 parámetros, en FP32 los pesos ocupan aproximadamente 3,1 GB; en BF16/FP16 aproximadamente 1,56 GB; en int8 aproximadamente 0,78 GB; en int4 aproximadamente 0,39 GB (estimaciones derivadas del número de parámetros, no publicadas por el autor).
- Memoria recurrente adicional: 38.633.472 bytes por secuencia en FP32 (unos 38,6 MB), independiente de la longitud del prefijo, excluyendo pesos, activaciones y logits.
- GPU recomendadas: no disponible. Por tamaño, el modelo cabe en GPUs consumer como RTX 4090 (24 GB) o RTX 3090 (24 GB) en FP32/BF16, y en GPUs de datacenter como A100 (40/80 GB) o H100 (80 GB) con margen amplio.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con al menos 8-12 GB de VRAM en BF16/FP16 (estimación, no confirmada por el autor).
- Opciones de despliegue: la model card solo documenta la librería de referencia `interdomain_attention` con PyTorch. No se documenta soporte para vLLM, llama.cpp, Ollama, TGI ni formatos GGUF.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se han proporcionado datos de benchmarks que permitan una comparativa de rendimiento cuantitativa. A continuación se comparan características estructurales con alternativas de tamaño similar de la misma categoría (modelos base de ~760M-1.1B parámetros):

| Modelo | Parámetros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nkiyohara/ia-760m-fineweb-edu | 781M | 4.096 (entrenamiento) | Interdomain Attention + S4D | Apache 2.0 | Hugging Face + GitHub |
| Llama 2 7B (referencia de tokenizer) | 7B | 4.096 | Transformer | Llama 2 Community License | Hugging Face |
| Modelos SSM de ~1B (p. ej. Mamba) | ~1B | variable | SSM puro | Apache 2.0 (según variante) | Hugging Face |

Nota: la comparativa con modelos SSM y transformers de ~1B se incluye solo a nivel estructural; no hay datos de rendimiento publicados para el modelo evaluado que permitan comparar perplejidad o benchmarks con ellos.

## Limitaciones y advertencias

- Es un modelo base entrenado solo para completado de texto; no está alineado con instrucciones, por lo que puede generar texto falso, sesgado u ofensivo.
- La memoria recurrente de tamaño fijo puede descartar detalles necesarios para recuperación exacta; el autor recomienda evaluar recall y precisión en los datos de destino antes de usarlo en producción.
- La longitud de contexto de entrenamiento es de 4.096 tokens; no se documenta soporte para contextos más largos.
- Idiomas soportados no documentados; el entrenamiento se realizó sobre FineWeb-Edu, mayoritariamente en inglés.
- El tokenizer no está incluido en el repositorio: requiere acceso autenticado al tokenizer de Llama 2 (meta-llama/Llama-2-7b-hf), sujeto a la Llama 2 Community License Agreement, con restricciones de uso comercial propias.
- No se documentan formatos cuantizados ni integración con motores de inferencia estándar (vLLM, llama.cpp, Ollama), lo que limita el despliegue en producción.
- El checkpoint exportado (paso 28.610, perplejidad 9.49) no es el mejor del run (paso 25.000, perplejidad 8.93), por lo que su rendimiento es ligeramente inferior al reportado en el paper.
- No hay benchmarks estándar (MMLU, HumanEval, GSM8K) publicados, lo que impide validar su rendimiento en tareas downstream.
- El modelo tiene 0 likes y 134 descargas en el Hub en el momento de la consulta, lo que indica una adopción muy temprana y limitada.

## Enlaces

- Hugging Face: https://huggingface.co/nkiyohara/ia-760m-fineweb-edu
- Paper (arXiv): https://arxiv.org/abs/2605.24330
- Código de referencia (GitHub): https://github.com/nkiyohara/interdomain-attention
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Tokenizer Llama 2: https://huggingface.co/meta-llama/Llama-2-7b-hf
