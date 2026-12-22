# nkiyohara/ia-full-125m-fineweb-edu

## Resumen

`ia-full-125m-fineweb-edu` es un modelo de lenguaje causal decoder-only de 147.596.640 parámetros desarrollado por Naoki Kiyohara y colaboradores, publicado en el Hub de Hugging Face bajo el identificador `nkiyohara/ia-full-125m-fineweb-edu`. Implementa la variante "Full IA" (Full Interdomain Attention) descrita en el artículo *Interdomain Attention: Beyond Token-Level Key-Value Memory* (ICLR 2027, arXiv:2605.24330), un trabajo que propone una arquitectura híbrida que combina atención interdominio con capas SSM del tipo S4D para superar las limitaciones de la memoria clave-valor a nivel de token.

El modelo tiene 12 capas, ancho de 768, cuatro cabezas de atención de 192 dimensiones cada una y 64 modos S4D por cabeza, con una proyección de salida no atada de 32.000 tokens. Se entrenó con 2.499.805.184 tokens del subconjunto FineWeb-Edu 100BT en secuencias de 4.096 tokens. Su relevancia radica en que es el punto final de un estudio de modelado de lenguaje (Apéndice B del artículo) que evalúa el comportamiento de la atención interdominio frente a arquitecturas SSM puras y transformers clásicos.

Es un modelo de investigación de escala pequeña (125M nominales), pensado para validar una arquitectura novedosa más que para uso productivo general. Su estado de memoria en streaming FP32 ocupa 9.658.368 bytes por secuencia a cualquier longitud de prefijo, lo que ilustra la propiedad de coste constante en inferencia que persigue el diseño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder causal híbrido interdomain attention + SSM (S4D); 12 capas, ancho 768, 4 cabezas de 192, 64 modos S4D por cabeza |
| Parametros totales | 147.596.640 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrenado con secuencias de 4.096 tokens) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors, presumiblemente FP32/BF16) |
| Idiomas soportados | No disponible (tokenizador Llama 2 de 32.000 tokens, multilingüe por herencia) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería PyTorch) |

## Arquitectura y entrenamiento

El modelo es un decoder causal de 12 capas con ancho 768 que combina atención interdominio con capas SSM S4D. Cada una de las cuatro cabezas tiene 192 dimensiones y 64 modos S4D. La variante "Full IA" añade un MLP de consulta residual de 317 dimensiones, escritura y decaimiento selectivos, una ruta directa de valores y una puerta de salida. Aplica convoluciones de ancho cuatro a las consultas y las claves, sin convolución sobre los valores. La proyección de salida es de 32.000 tokens y no está atada a la matriz de embeddings.

El entrenamiento utilizó 2.499.805.184 tokens del subconjunto FineWeb-Edu 100BT, barajado, en secuencias de 4.096 tokens. El checkpoint final alcanzó la mejor perplejidad de validación del estudio. No se menciona en la información disponible el uso de RLHF, DPO ni instrucción tuning; el modelo está entrenado únicamente para completado de texto. La innovación técnica principal es la atención interdominio, que según el artículo permite ir más allá de la memoria clave-valor a nivel de token manteniendo un estado de streaming de tamaño fijo (9.658.368 bytes por secuencia en FP32, excluyendo pesos, activaciones y logits).

## Capacidades

- Generación de texto autoregresiva (completado de texto) en secuencias de hasta 4.096 tokens durante el entrenamiento.
- Razonamiento y modelado de lenguaje general a escala 125M, limitado por su tamaño.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües no documentadas explícitamente; el tokenizador Llama 2 es multilingüe, pero el entrenamiento se realizó solo con FineWeb-Edu (predominantemente inglés).
- No se documenta modo thinking, visión ni audio.
- Propiedad de memoria constante en inferencia: el estado de streaming ocupa un número fijo de bytes independientemente de la longitud del prefijo, lo que es la característica diferencial del modelo.

## Casos de uso

- Investigación en arquitecturas eficientes: el modelo sirve como referencia reproducible para comparar atención interdominio frente a transformers y SSM puras en tareas de modelado de lenguaje, ya que el artículo publica curvas de perplejidad y el código de referencia está disponible.
- Experimentos de memoria constante: útil para validar empíricamente el coste fijo de estado en streaming a longitudes de prefijo crecientes, algo relevante para diseñar modelos de contexto largo.
- Completado de texto en dominios educativos: entrenado sobre FineWeb-Edu, puede usarse para generar continuaciones de texto de estilo enciclopédico o educativo, aunque con calidad limitada por los 125M de parámetros.
- Base para fine-tuning académico: al ser Apache 2.0 y de tamaño pequeño, es adecuado como punto de partida para experimentos de ajuste en dominios concretos con recursos modestos.
- Evaluación de tokenizadores: al usar el tokenizador Llama 2 de 32.000 tokens, permite estudiar el impacto del vocabulario en arquitecturas SSM híbridas.
- Benchmarking de decodificación: su tamaño permite ejecutar barridos de hiperparámetros de generación (temperatura, top-k, top-p) en GPU de consumo en tiempos razonables.
- Docencia y reproducción de papers: útil en cursos o laboratorios para reproducir resultados del Apéndice B del artículo con código PyTorch puro.

## Benchmarks y rendimiento

Los únicos datos de evaluación publicados en la información disponible son de perplejidad en validación sobre FineWeb-Edu (80 lotes de ocho secuencias de 4.096 tokens):

| Paso | Validation NLL | Best PPL | Final PPL |
|---:|---:|---:|---:|
| 4.768 | 2,773119 | 16,008 | 16,008 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6 GB en FP32 para los pesos (147,6M parámetros × 4 bytes), más el estado de streaming de 9,66 MB por secuencia y las activaciones. En BF16/FP16 bajaría a unos 0,3 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; cabe en GPUs de consumo como RTX 3060, RTX 4060, RTX 4090, así como en A100/H100 sin aprovechar su capacidad.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna e incluso en CPU para inferencia puntual.
- Opciones de despliegue: inferencia en PyTorch puro mediante el paquete de referencia `interdomain_attention` (`pip install ".[text]"`) y `transformers` para el tokenizador. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que la arquitectura no es un transformer estándar.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ia-full-125m-fineweb-edu | 147,6M | 4.096 (entrenamiento) | Híbrido interdomain attention + S4D | Apache 2.0 | Hugging Face |
| GPT-2 124M | 124M | 1.024 | Transformer decoder | MIT | Hugging Face |
| Pythia 160M | 162M | 2.048 | Transformer decoder | Apache 2.0 | Hugging Face |
| Mamba 130M | ~130M | No disponible | SSM selectivo | Apache 2.0 | Hugging Face |

La comparativa se ofrece a título orientativo; no se han publicado resultados de benchmarks comparativos directos en la información disponible. Frente a GPT-2 y Pythia, el modelo de Kiyohara et al. introduce la atención interdominio y un estado de memoria constante, pero su ecosistema de despliegue es mucho más limitado (solo PyTorch de referencia). Frente a Mamba, comparte la naturaleza SSM pero añade mecanismos de atención interdominio.

## Limitaciones y advertencias

- Sesgos conocidos: el autor advierte que el modelo puede generar texto falso, sesgado u ofensivo; no se documentan análisis de sesgo específicos.
- Riesgo de alucinación: presente, como en cualquier modelo de lenguaje de 125M entrenado solo para completado; no hay alineación ni instrucción tuning.
- Limitaciones de contexto: la memoria fija puede descartar detalles necesarios para recuperación exacta, según la propia model card.
- Restricciones de licencia: los pesos son Apache 2.0, pero el tokenizador Llama 2 externo está sujeto a los términos de Meta y no se incluye en el repositorio; el dataset FineWeb-Edu usa ODC-By 1.0.
- Caveat para producción: es un modelo de investigación de 125M sin instrucción tuning ni soporte de tool calling; no es adecuado para aplicaciones de producción que requieran fiabilidad, razonamiento complejo o despliegue en servidores de inferencia estándar.
- La arquitectura no es un transformer estándar, por lo que no es compatible con frameworks de inferencia optimizados (vLLM, TGI, llama.cpp) sin adaptación.
- No se documentan idiomas soportados; el entrenamiento con FineWeb-Edu está dominado por inglés.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nkiyohara/ia-full-125m-fineweb-edu
- Artículo (arXiv): https://arxiv.org/abs/2605.24330
- Código de referencia: https://github.com/nkiyohara/interdomain-attention
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Tokenizador Llama 2: https://huggingface.co/meta-llama/Llama-2-7b-hf
