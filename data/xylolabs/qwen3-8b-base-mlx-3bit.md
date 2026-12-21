# Xylolabs/Qwen3-8B-Base-MLX-3bit

## Resumen

Qwen3-8B-Base-MLX-3bit es una cuantización de 3 bits del modelo base Qwen3-8B-Base, publicada por Xylolabs en formato MLX para su ejecución en Apple Silicon. El modelo original, desarrollado por el equipo Qwen de Alibaba, es un transformer causal denso de 8.2 mil millones de parámetros (6.95B no embeddings) con 36 capas, atención GQA (32 cabezas Q, 8 KV) y una ventana de contexto de 32 768 tokens, preentrenado sobre 36 billones de tokens en 119 idiomas.

La versión cuantizada aplica una técnica OBS/GPTQ con un mapa de precisión mixto: capas de atención en 3 bits con group_size=64, capas MLP en 3 bits con group_size=128, embeddings y lm_head en 4 bits, y pesos RMSNorm en BF16. El resultado pesa 3.531 GB, lo que permite ejecutar un modelo de 8B en equipos con memoria unificada limitada (Mac de 8-16 GB) usando el framework mlx-lm.

Su relevancia radica en que demuestra que la cuantización agresiva a 3 bits con calibración OBS/GPTQ mantiene una fidelidad razonable frente al BF16 de referencia (KL de 0.14 en WikiText-2, 82.96 % de acuerdo top-1), aunque con una degradación notable respecto a las variantes de 4, 6 y 8 bits del mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen3), GQA 32Q/8KV, qk layernorm |
| Parametros totales | 8.2B (6.95B no embeddings) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32 768 tokens |
| Tipos de cuantizacion | 3 bits (atención y MLP), 4 bits (embedding/lm_head), BF16 (RMSNorm); OBS/GPTQ |
| Idiomas soportados | 119 idiomas (según model card del Qwen3-8B-Base original) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (repo de 3.5 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen3-8B-Base es un transformer causal denso de 36 capas con atención por grupos (GQA) de 32 cabezas de consulta y 8 de clave/valor, además de qk layernorm para estabilizar el entrenamiento. El preentrenamiento se realizó en tres etapas sobre 36 billones de tokens: la primera centrada en modelado de lenguaje general, la segunda en razonamiento (STEM, código, razonamiento lógico) y la tercera en comprensión de contexto largo, extendiendo las secuencias hasta 32k tokens. Los hiperparámetros se ajustaron mediante estudios de scaling law específicos para modelos densos y MoE.

Sobre ese base, Xylolabs aplica una cuantización OBS/GPTQ a 3 bits en MLX con precisión mixta: las proyecciones de atención usan 3 bits con group_size=64, las proyecciones MLP 3 bits con group_size=128, el embedding y lm_head no atados 4 bits con group_size=128, y los pesos de normalización se mantienen en BF16. La evaluación de fidelidad se realiza frente a la referencia PyTorch BF16 en WikiText-2 (80×512) y prosa retenida (40×512), con decodificación greedy en mlx-lm.

## Capacidades

- Generación de texto autoregresiva en modo completado (modelo base, no ajustado a instrucciones).
- Razonamiento y conocimiento general en 119 idiomas, heredado del preentrenamiento de Qwen3.
- Capacidades de código, matemáticas y STEM derivadas de la segunda etapa de preentrenamiento.
- Comprensión de contexto largo hasta 32 768 tokens, gracias a la tercera etapa de entrenamiento.
- No dispone de modo thinking ni de plantilla de chat; es un modelo base y requiere prompts de completado.
- No soporta tool calling ni function calling de forma nativa (no es un modelo instruct).
- No tiene capacidades de visión, audio ni multimodalidad.

## Casos de uso

- Generación de texto en local en Mac con memoria unificada limitada: con 3.531 GB de pesos, el modelo cabe en equipos de 8-16 GB y se ejecuta con `mlx_lm.generate`, ideal para prototipos sin GPU dedicada.
- Completado de código en editores locales: el modelo base puede usarse como motor de autocompletado en entornos Apple Silicon, aprovechando su entrenamiento en código y su contexto de 32k.
- Investigación sobre cuantización: sirve como referencia reproducible para estudiar la degradación de calidad a 3 bits con OBS/GPTQ frente a las variantes de 4, 6 y 8 bits del mismo autor.
- Procesamiento de documentos largos offline: la ventana de 32 768 tokens permite resumir o extraer información de textos extensos en un portátil sin conexión.
- Generación de texto multilingüe en aplicaciones de escritorio: los 119 idiomas del preentrenamiento cubren casos de traducción y redacción en herramientas nativas de macOS.
- Base para fine-tuning ligero en MLX: al ser un modelo base con licencia Apache 2.0, puede adaptarse con LoRA sobre datasets específicos antes de desplegarlo en producción local.
- Evaluación comparativa de cuantizaciones: los ficheros CSV y gráficas del repo permiten integrar el modelo en pipelines de benchmarking de fidelidad (KL, top-1) frente a BF16.

## Benchmarks y rendimiento

Datos de fidelidad frente a la referencia PyTorch BF16 (WikiText-2 80×512 y prosa retenida 40×512, decodificación greedy en mlx-lm):

| Cuantizacion | Tamano (GB) | WikiText-2 KL | Top-1 | Held-out KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|
| MLX 3-bit (esta ficha) | 3.531 | 0.140719 | 82.96 % | 0.101262 | 85.29 % | 7/7 |
| MLX 4-bit | 4.997 | 0.028978 | 92.09 % | 0.018921 | 93.77 % | 7/7 |
| MLX 6-bit | 6.967 | 0.004402 | 96.67 % | 0.002395 | 97.52 % | 7/7 |
| MLX 8-bit | 8.703 | 0.003066 | 95.96 % | 0.001345 | 97.83 % | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible para esta cuantización concreta; la model card remite al blog de Qwen3 para las evaluaciones del modelo base.

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 3.5 GB para los pesos en 3 bits, más overhead de KV cache y activaciones; con contexto de 32k la caché puede añadir varios GB según el batch.
- GPU recomendadas: Apple Silicon (M1/M2/M3/M4) con memoria unificada de 8 GB o superior; el formato MLX está optimizado para Metal.
- Cabe en GPU de consumo: sí, en Mac de 8-16 GB; no está pensado para GPUs NVIDIA (formato MLX, no GGUF ni safetensors estándar de transformers).
- Opciones de despliegue: `mlx-lm` (`mlx_lm.generate`), ecosistema MLX de Apple; no es directamente compatible con vLLM, llama.cpp, Ollama ni TGI sin reconversión.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-8B-Base-MLX-3bit | 8.2B | 32 768 | MLX 3-bit | Apache 2.0 | 3.531 GB, KL 0.1407 |
| Xylolabs/Qwen3-8B-Base-MLX-4bit | 8.2B | 32 768 | MLX 4-bit | Apache 2.0 | 4.997 GB, KL 0.0290 |
| Xylolabs/Qwen3-8B-Base-MLX-8bit | 8.2B | 32 768 | MLX 8-bit | Apache 2.0 | 8.703 GB, KL 0.0031 |
| Qwen/Qwen3-8B-Base (original) | 8.2B | 32 768 | safetensors BF16 | Apache 2.0 | Referencia de fidelidad |

Frente a las variantes de mayor precisión del mismo autor, la versión de 3 bits sacrifica aproximadamente 10 puntos de acuerdo top-1 en WikiText-2 a cambio de reducir el tamaño en un 29 % respecto a 4 bits y un 59 % respecto a 8 bits.

## Limitaciones y advertencias

- Es un modelo base, no instruct: no sigue instrucciones ni mantiene formato conversacional sin ajuste previo.
- La cuantización a 3 bits introduce una degradación medible (KL 0.1407 frente a 0.0031 en 8 bits); no es recomendable para tareas sensibles a la fidelidad exacta.
- Riesgo de alucinación inherente a un modelo de 8B sin RLHF; el preentrenamiento puro no incorpora alineación.
- Restricción de plataforma: el formato MLX solo se ejecuta en Apple Silicon; no hay soporte directo en CUDA.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base carece de salvaguardas de contenido.
- La ventana de 32 768 tokens es la del modelo base; el rendimiento efectivo en contextos muy largos puede degradarse.
- El recuento de parámetros del repo no está verificado y no debe usarse para inferir VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-8B-Base-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B-Base
- Variante 4-bit: https://huggingface.co/Xylolabs/Qwen3-8B-Base-MLX-4bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Qwen3-8B-Base-MLX-6bit
- Variante 8-bit: https://huggingface.co/Xylolabs/Qwen3-8B-Base-MLX-8bit
- Guía del Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-8b-base-mlx-3bit/
- mlx-lm: https://github.com/ml-explore/mlx-lm
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- GitHub de Qwen3: https://github.com/QwenLM/Qwen3
- Documentación de Qwen: https://qwen.readthedocs.io/en/latest/
- Paper Qwen3 Technical Report: https://arxiv.org/abs/2505.09388
