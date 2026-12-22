# nkiyohara/ia-125m-fineweb-edu

## Resumen

Interdomain Attention 125M (IA-125M) es un modelo de lenguaje causal de tipo base desarrollado por Naoki Kiyohara y colaboradores, presentado en el artículo "Interdomain Attention: Beyond Token-Level Key-Value Memory" (ICLR 2027, arXiv:2605.24330). El modelo sustituye la atención estándar por un mecanismo recurrente con dos memorias (clave y valor) que una consulta lee para combinar los valores almacenados, combinando ideas de state space models (S4D) con atención interdominio.

Con 135.416.208 parámetros y 12 capas de anchura 768, el modelo se entrenó sobre 2.499.805.184 tokens del subconjunto FineWeb-Edu 100BT en secuencias de 4.096 tokens, alcanzando una perplejidad de 16,47 en validación. Su relevancia radica en que demuestra una arquitectura alternativa a los transformers clásicos con estado recurrente de tamaño fijo (9.658.368 bytes por secuencia en FP32), lo que permite inferencia con coste de memoria constante independientemente de la longitud del prefijo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Interdomain Attention LM (decoder causal híbrido con memorias recurrentes y S4D) |
| Parametros totales | 135.416.208 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud de secuencia de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; sin variantes GGUF/AWQ/GPTQ documentadas) |
| Idiomas soportados | no disponible (entrenado con FineWeb-Edu, mayoritariamente inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería pytorch) |

## Arquitectura y entrenamiento

El modelo es un decoder causal de 12 capas con anchura 768. Cada capa emplea 12 cabezas de anchura 64, convoluciones de anchura 4 sobre queries y keys, y 64 modos S4D por cabeza. En lugar de atención token a token, el modelo predice el siguiente token a partir de dos memorias recurrentes: una memoria de claves que la query lee para determinar cómo combinar los valores almacenados en la memoria de valores. La proyección de salida tiene 32.000 tokens y no está atada (untied) a los embeddings de entrada.

El entrenamiento utilizó 2.499.805.184 tokens del subconjunto FineWeb-Edu 100BT barajado, en secuencias de 4.096 tokens, durante 4.768 pasos de actualización. No se documenta en la información disponible el uso de RLHF, DPO ni fases de ajuste por instrucciones; se trata de un modelo base de completado de texto. El estado de streaming en FP32 ocupa 9.658.368 bytes por secuencia con cualquier longitud de prefijo, excluyendo pesos, activaciones y logits, lo que evidencia el coste de memoria constante de la arquitectura.

## Capacidades

- Generación de texto causal (completado de secuencia) en inglés principalmente, dado el corpus FineWeb-Edu.
- Modelado de lenguaje autoregresivo con perplejidad de 16,47 en validación de FineWeb-Edu.
- Inferencia con estado recurrente de tamaño fijo: el coste de memoria del estado no crece con la longitud del prefijo.
- No se documenta soporte de tool calling, function calling ni modo agente.
- No se documenta modo de razonamiento extendido ni etiquetas think.
- No se documentan capacidades multimodales (visión, audio).
- No se documenta soporte multilingüe explícito.

## Casos de uso

- Investigación en arquitecturas alternativas a transformers: el modelo sirve como referencia reproducible para comparar Interdomain Attention frente a atención estándar en tareas de modelado de lenguaje con presupuesto de 2.500 millones de tokens.
- Experimentos de eficiencia de memoria en secuencias largas: gracias al estado recurrente de 9,66 MB por secuencia en FP32, es adecuado para estudiar el escalado de longitud de contexto sin crecimiento del estado.
- Completado de texto en dominios educativos: al estar entrenado con FineWeb-Edu, puede usarse para generar continuaciones de texto de temática educativa y evaluar calidad de completado.
- Base para ajuste fino (fine-tuning) en tareas específicas: al ser un modelo base de 135M parámetros con licencia Apache 2.0, es viable adaptarlo con LoRA o ajuste completo en una GPU consumer.
- Benchmark de referencia para métodos SSM y atención lineal: su implementación en PyTorch pura permite integrarlo en pipelines de evaluación académica junto a modelos S4, Mamba o transformers pequeños.
- Docencia y prototipado de modelos de lenguaje: el tamaño reducido (0,5 GB de repo) y la dependencia de un tokenizer externo lo hacen manejable para demostraciones de arquitecturas recurrentes.

## Benchmarks y rendimiento

| Validacion (FineWeb-Edu, 200 iteraciones) | NLL | Perplejidad |
|---|---:|---:|
| Mejor durante entrenamiento | 2,800485 | 16,45 |
| Checkpoint final (paso 4.768) | 2,801542 | 16,47 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,54 GB solo para pesos (135,4 M × 4 bytes), más 9,66 MB de estado recurrente por secuencia, más activaciones y logits. En BF16/FP16 los pesos bajarían a unos 0,27 GB.
- Cabe holgadamente en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en CPU para inferencia de baja latencia.
- GPU recomendadas: no se especifican; cualquier GPU con al menos 2 GB de VRAM es suficiente para inferencia en precisión reducida.
- Opciones de despliegue: la model card solo documenta inferencia en PyTorch puro mediante el paquete de referencia `interdomain_attention` (`pip install ".[text]"`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad validacion | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| IA-125M (este modelo) | 135,4 M | 4.096 | 16,47 (FineWeb-Edu) | Apache 2.0 | Hugging Face, PyTorch puro |
| GPT-2 124M | 124 M | 1.024 | no comparable (WebText) | MIT | Hugging Face, amplio ecosistema |
| Pythia 160M | 162 M | 2.048 | no comparable (The Pile) | Apache 2.0 | Hugging Face, transformers |
| Mamba 130M | ~130 M | ilimitado (SSM) | no comparable | Apache 2.0 | Hugging Face, código oficial |

La comparación directa de perplejidad no es válida entre modelos entrenados con corpus distintos; los datos de GPT-2, Pythia y Mamba no se han incluido porque no aparecen en la información proporcionada.

## Limitaciones y advertencias

- Modelo base de completado de texto: no está ajustado por instrucciones ni alineado, por lo que puede generar texto falso, sesgado u ofensivo.
- La memoria recurrente de tamaño fijo puede descartar detalles necesarios para recuperación exacta de información, según advierte el propio autor.
- El tokenizer no está incluido en el repositorio: requiere acceso autenticado al tokenizer de Llama 2 (meta-llama/Llama-2-7b-hf), sujeto a los términos separados de Meta.
- El corpus de entrenamiento (FineWeb-Edu, ODC-By 1.0) es mayoritariamente en inglés; no hay datos de rendimiento en castellano ni en otros idiomas.
- La longitud de contexto documentada es de 4.096 tokens; no se ha validado el comportamiento más allá de esa longitud.
- La licencia Apache 2.0 permite uso comercial de los pesos, pero el tokenizer externo tiene condiciones propias que deben respetarse.
- El modelo tiene 47 descargas y 0 likes en el momento de la consulta, sin validación independiente por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nkiyohara/ia-125m-fineweb-edu
- Artículo (arXiv): https://arxiv.org/abs/2605.24330
- Código de referencia: https://github.com/nkiyohara/interdomain-attention
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Tokenizer Llama 2: https://huggingface.co/meta-llama/Llama-2-7b-hf
