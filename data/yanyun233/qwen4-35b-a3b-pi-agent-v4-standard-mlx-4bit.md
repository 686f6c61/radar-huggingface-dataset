# Yanyun233/Qwen4-35B-A3B-Pi-Agent-v4-Standard-MLX-4bit

## Resumen

Qwen4-35B-A3B-Pi-Agent-v4-Standard-MLX-4bit es una exportación cuantizada en formato MLX (4 bits mixtos) para Apple Silicon de un modelo multimodal de tipo MoE basado en Qwen4-35B-A3B, fusionado con adaptadores LoRA orientados a uso como agente (Pi-Agent) y ajuste con Swift. Lo publica el usuario Yanyun233 en Hugging Face bajo licencia Apache 2.0, con soporte de entrada imagen-texto y etiquetas que indican function calling, razonamiento multi-paso y decodificación especulativa mediante cabeza MTP.

El modelo resuelve la necesidad de ejecutar un MoE de gran tamaño (35B parámetros totales, ~3B activos según la nomenclatura A3B) en hardware Apple Silicon mediante cuantización mixta: atención densa, GDN y expertos compartidos en 8 bits, cabeza de salida en 6 bits, expertos enrutados en 4 bits y tabla PLE en 4 bits. Incluye intactos la torre de visión ViT de 27 bloques y la cabeza MTP de decodificación especulativa.

Su relevancia actual radica en que permite desplegar localmente en Mac un modelo multimodal con capacidades de agente y tool calling sin depender de GPUs NVIDIA, aunque la model card advierte de que los benchmarks publicados corresponden a exportaciones GGUF del mismo origen BF16 y no a esta cuantización MLX concreta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (atención densa + GDN + expertos enrutados + torre ViT), con cabeza MTP de decodificación especulativa |
| Parametros totales | 35B (según nomenclatura del modelo; recuento no verificado) |
| Parametros activos | ~3B (según nomenclatura A3B; no verificado) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MLX 4-bit mixto: 8-bit (atención densa, GDN, expertos compartidos), 6-bit (lm_head), 4-bit (expertos enrutados, tabla PLE), group_size 64 (32 en PLE) |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (8 shards, 3.259 tensores, 32,80 GiB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un MoE multimodal con torre de visión ViT de 27 bloques y mecanismo GDN (atención lineal de tipo gated delta network) combinado con atención densa. Sobre esa base se han fusionado varios adaptadores: ukisai/Swift-Qwen4-35B-A3B, jamesarslan/Qwen4-35B-A3B-Pi-Agent-LoRA (v5.0) y AtomicChat/Qwen4-35B-A3B-Pi-LoRA (capa L39, q/v_proj). La fusión se realizó en FP32 antes de exportar con mlx 0.33.0.

La cuantización es mixta y sensible a la capa: los expertos enrutados (40 capas × 256 expertos) se comprimen a 4 bits, mientras que la atención, GDN y expertos compartidos mantienen 8 bits para preservar calidad. Se conservan íntegras la cabeza MTP para decodificación especulativa y la torre de visión. No se dispone de datos sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento en inglés y chino.
- Comprensión de imágenes (pipeline image-text-to-text, torre ViT de 27 bloques).
- Function calling / tool calling, según las etiquetas del modelo.
- Uso como agente con razonamiento multi-paso (etiquetas pi-agent, harness-adapter).
- Decodificación especulativa mediante cabeza MTP para acelerar la inferencia.
- Capacidades de código y matemáticas, respaldadas por los benchmarks GGUF del mismo origen (LiveCodeBench, HumanEval+, MATH-200).
- Ejecución local en Apple Silicon mediante MLX, mlx-lm, OXIL y oMLX.

## Casos de uso

- Asistente de código local en Mac: el modelo puede integrarse en flujos de autocompletado y revisión de código gracias a su rendimiento en HumanEval+ (88,4% en GGUF Q6_K del mismo origen) y su soporte de function calling.
- Agente autónomo de escritorio en Apple Silicon: la combinación de tool calling, razonamiento multi-paso y ejecución vía MLX permite construir agentes que invocan herramientas locales sin conexión a la nube.
- Análisis de documentos con imágenes: al ser multimodal, puede extraer información de capturas, diagramas o PDFs renderizados y responder preguntas sobre ellos.
- Atención al cliente bilingüe chino-inglés: soporta conversaciones multi-turno en ambos idiomas, aunque la longitud de contexto no está documentada.
- Automatización de tareas de razonamiento matemático: los resultados en MATH-200 (80,5% en GGUF Q4_K_M) lo hacen adecuado para resolución de problemas paso a paso en local.
- Prototipado de pipelines de agentes con decodificación especulativa: la cabeza MTP incluida permite medir ganancias de latencia en entornos MLX antes de escalar a producción.
- Evaluación de cuantizaciones: útil como referencia para comparar calidad entre MLX 4-bit mixto y las exportaciones GGUF del mismo checkpoint.

## Benchmarks y rendimiento

Los datos publicados corresponden a exportaciones GGUF del mismo origen BF16, no a esta cuantización MLX 4-bit, que no ha sido reevaluada de forma independiente.

| Benchmark | Resultado | Configuracion | Notas |
|---|---|---|---|
| LiveCodeBench v6 | 93/175 (53,14%) | GGUF Q6_K, high | +9,71 pp vs v4 Q6_K (76/175), McNemar p=0,0015 |
| GPQA-Diamond | 170/198 (85,86%) | xhigh, max_tokens 81.920, seed 42 | 0 truncamientos, salida más larga 66.135 tokens |
| C-Eval | 94,23% | GGUF Q4_K_M | +2,31 pp vs versión anterior |
| MATH-200 | 80,5% | GGUF Q4_K_M | +2,00 pp |
| MMLU-Pro | 226/280 | GGUF Q4_K_M | 2 aciertos menos que v4 (228/280), ~22% menos tokens de salida |
| HumanEval+ | 145/164 (88,4%) | GGUF Q6_K | +2,4 pp vs B0 emparejado (86,0%); candidato E3 con LoRA en runtime: 146/164 (89,0%) |

## Requisitos de hardware

- VRAM/unified memory estimada: el repositorio ocupa 32,80 GiB en 8 shards; se recomienda al menos 40-48 GB de memoria unificada para cargar el modelo con margen para el contexto.
- GPU recomendadas: Apple Silicon con memoria unificada amplia (Mac Studio M2/M3 Ultra, MacBook Pro M3/M4 Max con 48 GB o más). No está diseñado para GPUs NVIDIA en este formato; para NVIDIA existe la variante v5-Basalt NVFP4.
- Cabe en GPU de consumo: sí, en Apple Silicon de gama alta; no en GPUs consumer NVIDIA con este formato MLX.
- Opciones de despliegue: mlx-lm, OXIL, oMLX (según la model card); para GGUF, las variantes v5-Mixed-GGUF con 10 niveles y mmproj.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato/plataforma | Notas |
|---|---|---|---|---|---|
| Este modelo (v4 MLX 4-bit) | 35B MoE (~3B activos) | No disponible | Apache 2.0 | MLX safetensors, Apple Silicon | Multimodal, agente, MTP |
| Qwen4-35B-A3B (base) | 35B MoE (~3B activos) | No disponible | Apache 2.0 | Múltiples | Base sin ajuste de agente |
| Qwen4-35B-A3B-Pi-Agent-v5-Mixed-GGUF | 35B MoE | No disponible | Apache 2.0 | GGUF (10 niveles) | Misma familia, con benchmarks publicados |
| Qwen4-35B-A3B-Pi-Agent-v5-Basalt | 35B MoE | No disponible | Apache 2.0 | NVFP4, NVIDIA Blackwell | Variante para GPUs NVIDIA |

## Limitaciones y advertencias

- Los benchmarks publicados no se han medido sobre esta cuantización MLX 4-bit, sino sobre GGUF del mismo origen; el rendimiento real puede diferir.
- Idiomas limitados a chino e inglés; no hay datos sobre otros idiomas.
- Longitud de contexto no documentada, lo que dificulta planificar despliegues con ventanas largas.
- La cuantización 4-bit de expertos enrutados puede degradar calidad en tareas sensibles frente a Q6_K o BF16.
- Riesgo de alucinación inherente a modelos de lenguaje; no hay documentación sobre mitigaciones específicas.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte.
- El formato MLX restringe el despliegue a Apple Silicon; para otros entornos hay que usar las variantes GGUF o NVFP4.
- El recuento de parámetros no está verificado y el tamaño de pesos no debe inferirse de él.

## Enlaces

- Hugging Face: https://huggingface.co/Yanyun233/Qwen4-35B-A3B-Pi-Agent-v4-Standard-MLX-4bit
- Rama v4: https://huggingface.co/Yanyun233/Qwen4-35B-A3B-Pi-Agent-v5-Standard-MLX-4bit/tree/v4
- Variante GGUF: https://huggingface.co/Yanyun233/Qwen4-35B-A3B-Pi-Agent-v5-Mixed-GGUF
- Variante MLX Uncensored: https://huggingface.co/Yanyun233/Qwen4-35B-A3B-Pi-Agent-v5-Uncensored-MLX-4bit
- Variante NVIDIA Blackwell: https://huggingface.co/Yanyun233/Qwen4-35B-A3B-Pi-Agent-v5-Basalt
- Colección: https://huggingface.co/collections/Yanyun233/qwen4-35b-a3b-pi-agent-v50-swift-edition-6b20a95d15b6d7a0e23e18b7
- Repositorio GitHub: https://github.com/YanYunCY/qwen4-ultra-pi-agent
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- LoRA Pi-Agent: https://huggingface.co/jamesarslan/Qwen4-35B-A3B-Pi-Agent-LoRA
- LoRA AtomicChat: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Pi-LoRA
- Swift Qwen4: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
