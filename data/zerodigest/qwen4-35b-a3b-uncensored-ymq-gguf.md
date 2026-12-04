# zerodigest/Qwen4-35B-A3B-Uncensored-YMQ-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-YMQ-GGUF es una familia de cuantizaciones GGUF del modelo base OpenUncensored/Qwen4-35B-A3B-Uncensored, publicada por el usuario zerodigest bajo el marco propio YMQ-Compiler v2.0. No se trata de un modelo entrenado desde cero, sino de un trabajo de compresión "architecture-aware" con precisión mixta inspirada en AutoRound, orientado a preservar rutas lógicas críticas mediante barridos de matrices de importancia (imatrix). El modelo subyacente es un MoE de 35B nominales con aproximadamente 3B parámetros activos, según indica su nombre, y arquitectura híbrida que combina MoE con capas tipo Mamba/SSM y predicción multi-token (MTP).

La relevancia de esta publicación radica en su estrategia de despliegue: cada fichero GGUF incluye una capa ngram de aproximadamente 11 GB que se sirve desde SSD y no consume VRAM, lo que permite ejecutar un modelo de matriz MoE de 35B en GPUs de consumo con entre 11 y 17 GB de VRAM para los pesos. El autor publica tres presets (L-TI, XS-Pro y XXS-TI) con métricas de perplejidad sobre WikiText-2, lo que facilita la elección según el hardware disponible.

La licencia declarada es Apache 2.0, heredada del modelo base, y el pipeline es text-generation con soporte conversacional. El repositorio ocupa 79,6 GB e incluye los tres ficheros GGUF. No se dispone de información sobre idiomas soportados ni de resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la documentación proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido con capas Mamba/SSM y predicción multi-token (MTP) |
| Parametros totales | 56.376.690.560 (según safetensors del modelo base); nominal 35B |
| Parametros activos | ~3B (indicado por el sufijo A3B del nombre) |
| Longitud de contexto | no disponible (la model card menciona caché q4_0 de 256k como ejemplo de configuración) |
| Tipos de cuantizacion | Precisión mixta: Q6_K, IQ4_NL, IQ3_XXS, IQ4_XS (L-TI); Q8_0, Q5_K, IQ3_S, IQ2_S, IQ2_XXS (XS-Pro); sin detalle completo para XXS-TI |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tres presets: L-TI ~28 GB, XS-Pro ~24 GB, XXS-TI ~22 GB) |

## Arquitectura y entrenamiento

El modelo base es un MoE de 35B nominales con unos 3B parámetros activos por token, según la convención de nomenclatura. La model card etiqueta la arquitectura como híbrida, combinando capas MoE con componentes Mamba/SSM, e incorpora un mecanismo de predicción multi-token (MTP) que el autor describe como motor de especulación paralela. Esta combinación es coherente con las tendencias recientes de modelos Qwen con capas de estado y decodificación especulativa, aunque no se aportan detalles sobre el número de expertos, la proporción de capas SSM ni la dimensión de las capas de atención.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset, ni si el modelo base pasó por RLHF o DPO. El proceso de cuantización sí está documentado: el YMQ-Compiler v2.0 aplica un esquema de precisión mixta en espacio logarítmico con barridos de imatrix para asignar bits según la importancia de cada capa. Los presets asignan bits altos a las capas de expertos compartidos y a la atención, y bits más bajos a los expertos con menor impacto. Cada fichero GGUF incorpora además una capa ngram de aproximadamente 11 GB que se lee desde disco y no ocupa VRAM, lo que reduce el consumo efectivo de memoria del modelo.

## Capacidades

- Generación de texto conversacional multi-turno, con soporte de plantilla de chat según el modelo base.
- Razonamiento y generación de código, con optimización declarada para entornos de desarrollo como RooCode y Aider.
- Predicción multi-token (MTP) para decodificación especulativa, que puede acelerar la generación en motores compatibles.
- Soporte de tool calling y function calling: no confirmado explícitamente en la model card, pero habitual en la familia Qwen; se debe verificar con el modelo base.
- Capacidades de agente y razonamiento multi-paso, reforzadas según el autor por la preservación de "rutas lógicas" mediante imatrix.
- Variante "uncensored": el modelo base ha sido desbloqueado de filtros de rechazo, lo que amplía el rango de respuestas pero aumenta el riesgo de contenido inapropiado.
- Capacidades multilingües: no disponible.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Asistente de código en IDE: integrado en RooCode o Aider, el preset L-TI con Q6_K en las capas de razonamiento mantiene la coherencia en bucles de agente largos, y su perplejidad de 7,2388 lo hace adecuado para autocompletado y refactorización en producción.
- Despliegue en GPU de 16 GB: el preset XS-Pro ocupa unos 13 GB de VRAM para los pesos y deja margen para caché de contexto, lo que permite servir un MoE de 35B en una RTX 4080 o 4090 con cuantización q4_0 de contexto largo.
- Servicio de chat en GPU de 12 GB: el preset XXS-TI reduce los pesos a unos 11 GB y, con caché q4_0 de 256k, el consumo total ronda los 14 GB, lo que lo hace viable en tarjetas de gama alta de consumo con gestión cuidadosa del contexto.
- Generación de texto sin censura para investigación: la variante uncensored permite estudiar comportamientos del modelo sin rechazos automáticos, útil en evaluación de sesgos y alineación, siempre con revisión humana.
- Procesamiento por lotes en servidores con poca VRAM: al servir la capa ngram desde SSD, el modelo puede ejecutarse en nodos con 16 GB de VRAM y almacenamiento NVMe rápido, reduciendo costes frente a alternativas densas de tamaño similar.
- Prototipado de agentes multi-paso: la combinación de MTP y capas SSM permite decodificación especulativa y contextos largos, adecuada para pipelines de agentes que encadenan tool calls y razonamiento iterativo.
- Evaluación de cuantizaciones: los tres presets con perplejidad publicada permiten comparar el impacto de la compresión en un mismo modelo base, útil para calibrar políticas de despliegue en producción.

## Benchmarks y rendimiento

| Variante | Tamano | VRAM (pesos) | Perplejidad (WikiText-2, 4096 ctx) |
|---|---|---|---|
| L-TI | ~28 GB | ~17 GB | 7,2388 |
| XS-Pro | ~24 GB | ~13 GB | 7,3931 |
| XXS-TI | ~22 GB | ~11 GB | no disponible (truncado en la información) |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible. Las métricas de perplejidad se obtuvieron con `llama-perplexity` sobre el corpus de test de WikiText-2 con ventana de 4096 tokens.

## Requisitos de hardware

- VRAM estimada para inferencia: ~17 GB (L-TI), ~13 GB (XS-Pro), ~11 GB (XXS-TI) solo para pesos; añadir entre 2 y 4 GB para caché de contexto según longitud y cuantización de la KV cache.
- GPU recomendadas: RTX 4090 o RTX 4080 para L-TI y XS-Pro; RTX 4070 Ti Super o superior para XXS-TI; A100 o H100 para despliegues multi-usuario con contexto largo.
- Cabe en GPU de consumo: sí, en todas las variantes con 12 GB o más de VRAM, siempre que se gestione la caché de contexto; la capa ngram de ~11 GB se sirve desde SSD y no consume VRAM.
- Opciones de despliegue: llama.cpp y sus derivados (Ollama, LM Studio) por el formato GGUF; vLLM y TGI no soportan GGUF de forma nativa, por lo que requerirían conversión o el modelo base en safetensors.
- Latencia y throughput: no disponibles. La decodificación especulativa MTP puede mejorar el throughput en motores que la soporten, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-YMQ (este) | ~56B reales / 35B nominales | ~3B | no disponible | Apache 2.0 | GGUF | Cuantización mixta con capa ngram externa; perplejidad 7,24 en L-TI |
| Modelo base OpenUncensored/Qwen4-35B-A3B-Uncensored | ~56B reales / 35B nominales | ~3B | no disponible | Apache 2.0 | safetensors (BF16) | Sin cuantizar; requiere ~112 GB en BF16 |
| Qwen3-30B-A3B (referencia de familia) | 30B | 3B | 128k (típico en la familia) | Apache 2.0 | safetensors, GGUF | MoE denso sin capas SSM; benchmarks públicos disponibles |
| Mixtral 8x7B | 46,7B | 12,9B | 32k | Apache 2.0 | safetensors, GGUF | MoE clásico; mayor coste de inferencia por más parámetros activos |

La comparación con Qwen3-30B-A3B y Mixtral 8x7B es orientativa: no se dispone de benchmarks de tareas del modelo evaluado que permitan una comparación directa de calidad. La ventaja principal de esta publicación es el consumo de VRAM reducido gracias a la capa ngram externa y a la cuantización mixta.

## Limitaciones y advertencias

- La variante "uncensored" elimina filtros de rechazo del modelo base, lo que puede producir contenido ofensivo, ilegal o peligroso; no es apta para aplicaciones orientadas al público sin moderación adicional.
- Riesgo de alucinación inherente a los modelos de lenguaje; la cuantización agresiva en los presets XS-Pro y XXS-TI puede incrementar la degradación en tareas de razonamiento largo.
- La perplejidad de XXS-TI no está disponible en la información proporcionada, por lo que no se puede evaluar su degradación frente a los otros presets.
- No se dispone de información sobre idiomas soportados; el rendimiento en castellano no está verificado.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base uncensored puede incumplir políticas de plataformas y legislaciones locales sobre contenido; se recomienda revisión legal.
- La capa ngram de ~11 GB requiere almacenamiento SSD rápido; en discos lentos la latencia de carga y la decodificación pueden degradarse notablemente.
- El soporte de tool calling y agentes no está confirmado explícitamente en la model card; conviene validarlo antes de usarlo en producción.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validación comunitaria del rendimiento real.
- El autor incluye enlaces de afiliado y direcciones de donación en la model card; no afecta al uso técnico, pero conviene tenerlo en cuenta al evaluar la independencia de las métricas publicadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zerodigest/Qwen4-35B-A3B-Uncensored-YMQ-GGUF
- Modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Compilador YMQ v2.0: https://github.com/minyor/ymq-compiler
- Fichero L-TI: https://huggingface.co/zerodigest/Qwen4-35B-A3B-Uncensored-YMQ-GGUF/blob/main/Qwen4-35B-A3B-Uncensored-YMQ-L-TI.gguf
- Fichero XS-Pro: https://huggingface.co/zerodigest/Qwen4-35B-A3B-Uncensored-YMQ-GGUF/blob/main/Qwen4-35B-A3B-Uncensored-YMQ-XS-Pro.gguf
- Fichero XXS-TI: https://huggingface.co/zerodigest/Qwen4-35B-A3B-Uncensored-YMQ-GGUF/blob/main/Qwen4-35B-A3B-Uncensored-YMQ-XXS-TI.gguf
