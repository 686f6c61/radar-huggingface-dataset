# Xylolabs/Qwen3-4B-Base-MLX-6bit

## Resumen

Xylolabs/Qwen3-4B-Base-MLX-6bit es una cuantización en 6 bits, en formato MLX, del modelo base Qwen/Qwen3-4B-Base. El trabajo lo firma Xylolabs, que aplica una pipeline de cuantización GPTQ con precisión mixta (OBS/GPTQ) para reducir el espacio en disco a 3,366 GB manteniendo una divergencia KL muy baja respecto a la referencia en BF16. El modelo original procede del Qwen Team de Alibaba y tiene 4,0B parámetros (3,6B sin embeddings) con 36 capas y 32.768 tokens de contexto.

Su relevancia práctica está en el ecosistema Apple Silicon: MLX permite ejecutar modelos en memoria unificada de Macs con un rendimiento nativo que otras librerías no ofrecen. Con 6 bits, este checkpoint ocupa aproximadamente la mitad que la versión 8-bit y un 36% más que la 4-bit, situándose en un punto intermedio de compromiso entre fidelidad y huella de memoria.

Es importante señalar que es un modelo **base** (no instruct ni thinking): no está afinado para seguir instrucciones ni para concatenar plantillas de chat, aunque la pipeline del repo lo declare como "conversational" y admita generación de texto y conversación en el sentido técnico (continuar texto), no en el de asistente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen3), 36 capas, GQA (32 Q / 8 KV), qk layernorm |
| Parametros totales | 4,0B (3,6B sin embeddings) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | 6-bit affine con group_size=64 en proyecciones; embedding y lm_head en 8-bit; RMSNorm en BF16 |
| Idiomas soportados | 119 idiomas segun Qwen3 (el repo no publica lista detallada) |
| Licencia | apache-2.0 |
| Formato de pesos | MLX (safetensors) |
| Tamano en disco | 3,4 GB (repo completo) |
| Libreria | mlx-lm |
| Modelo base | Qwen/Qwen3-4B-Base (commit 906bfd4b4dc7) |

## Arquitectura y entrenamiento

La arquitectura del modelo base es un transformer causal denso de la familia Qwen3 con 36 capas y Grouped-Query Attention (32 cabezas de query, 8 de key/value). Introduce qk layernorm en todas las capas y se entrenó en tres fases: la primera con corpus general (36 billones de tokens en 119 idiomas), la segunda enfocada en razonamiento STEM y código, y la tercera extendiendo la longitud de secuencia hasta 32K tokens para potenciar el contexto largo. El ajuste de hiperparámetros siguió estudios de scaling laws específicos para modelos densos.

El checkpoint que nos ocupa **no ha sido reentrenado**: Xylolabs aplica una cuantización GPTQ (OBS-based) sobre el modelo base en BF16. La precisión se reparte de forma jerárquica: capas lineales de atención y MLP en 6-bit affine (grupo de 64), embeddings y lm_head (tied) en 8-bit, y pesos de RMSNorm en BF16 sin cuantizar. La pipeline reporta una divergencia KL en WikiText-2 (80×512) de 0,004360 y top-1 de 96,69%; en prosa held-out, KL 0,003641 y top-1 97,08%, con 7/7 en los checks de respuesta. Frente a la versión 4-bit del mismo autor (KL 0,027769, top-1 91,50%), el salto de calidad es sustancial.

## Capacidades

- Generación de texto de continuación sobre el corpus de preentrenamiento de Qwen3 (119 idiomas).
- Razonamiento lingüístico general, matemáticas y código como capacidades emergententes del preentrenamiento, sin afinado instruct.
- Contexto largo de hasta 32.768 tokens, útil para procesar documentos extensos en una sola pasada.
- Compatible con generación greedy/sampling en `mlx-lm`; la model card verifica 7/7 en checks de respuesta con decoding greedy.
- No incluye modo de razonamiento extendido (etiquetas think) ni plantillas de chat: es un modelo base.
- No soporta por sí mismo tool calling ni uso como agente sin un prompt post-entrenamiento posterior.
- No tiene capacidades de visión ni audio.

## Casos de uso

- **Ajuste fino (fine-tuning) en Apple Silicon**: como modelo base y a 6 bits, es un arranque ligero para experimentar con LoRA en Macs con 16–32 GB de memoria unificada, reduciendo el coste de prototipado frente a un 7B–8B en BF16.
- **Generación de texto continuado sobre corpus hispanohablantes**: para tareas de autocompletado o generación de muestras de prosa en español, donde 119 idiomas del preentrenamiento aportan cobertura.
- **Procesamiento de documentos largos en local**: 32K de contexto permiten resumir o extraer información de contratos, informes o transcripciones de forma íntegra en una sola inferencia, sin necesidad de un servidor GPU.
- **Prototipado de pipelines NLP antes de desplegar en producción**: sirve para validar prompts, preprocesado y flujos de integración con un checkpoint que ocupa 3,4 GB y corre en un portátil.
- **Evaluación comparativa de cuantizaciones**: el propio autor publica variantes de 3, 4, 6 y 8 bits; este 6-bit sirve como referencia para medir el trade-off KL/tamaño en tareas propias.
- **Investigación en mecánica de cuantización**: la precisión mixta (6-bit en lineales, 8-bit en embedding, BF16 en norm) es un caso documentado para estudiar sensibilidad de capas al ruido de cuantización.
- **Generación de datos sintéticos de entrenamiento**: un modelo base de 4B puede producir muestras de texto que luego se filtran y usan para otros fines, aunque con las salvaguardas típicas sobre sesgos y huella del autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks clásicos (MMLU, HumanEval, GSM8K) en la información disponible para este checkpoint cuantizado. La model card sí incluye una tabla de fidelidad respecto a la referencia BF16:

| Cuantizacion | Tamano (GB) | WikiText-2 KL | Top-1 | Held-out KL | Top-1 | Check de respuesta |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 6-bit (este) | 3,366 | 0,004360 | 96,69% | 0,003641 | 97,08% | 7/7 |
| Xylolabs MLX 8-bit | 4,274 | 0,002198 | 97,20% | 0,002210 | 97,24% | - |
| Xylolabs MLX 4-bit | 2,482 | 0,027769 | 91,50% | 0,020365 | 92,55% | 7/7 |
| Xylolabs MLX 3-bit | 1,713 | 0,219173 | 76,92% | 0,173488 | 78,52% | 7/7 |

Los KL se miden respecto a la referencia PyTorch BF16 (evaluada en fp16) sobre WikiText-2 (80×512) y prosa held-out (40×512). Para benchmarks de razonamiento o código del Qwen3-4B-Base original, la model card remite al blog de Qwen3 y al informe técnico arXiv:2505.09388.

## Requisitos de hardware

- **VRAM/memoria unificada**: el repo ocupa 3,4 GB en disco; en inferencia, añadiendo overhead de KV cache (8 cabezas KV × 36 capas × 32K contexto), se recomienda al menos 6–8 GB de memoria unificada para contexto largo. Para contextos cortos (2K) cabe en 4–5 GB.
- **GPU recomendadas**: el formato MLX está pensado para Apple Silicon. Funciona de forma nativa en chips Apple M1, M2, M3 y M4 en Macs con 16 GB o más de memoria unificada. No está destinado a GPUs NVIDIA/AMD (para eso habría que usar el modelo base en otro formato, p. ej. GGUF o safetensors BF16).
- **Consumer GPU (NVIDIA)**: no aplica directamente, porque los pesos MLX no son cargables en CUDA sin recuantización; alternativamente, el Qwen3-4B-Base original en BF16 (~8 GB) cabe en RTX 4070 Ti/4080/4090 y en A100 40GB.
- **Opciones de despliegue**: `mlx-lm` (recomendado, con `mlx_lm.generate`), y servidor `mlx_lm.server` para endpoints HTTP locales. Para otras plataformas, usar el repositorio base Qwen/Qwen3-4B-Base en transformers, vLLM, llama.cpp u Ollama con la cuantización equivalente (Q4/Q6 GGUF).
- **Latencia y throughput**: no se publican valores medidos. En un M1 Pro/M2 Pro con mlx-lm y 6-bit, caben esperar tasas de generación en el orden de 30–60 tokens/s para prompts cortos, pero esto no está verificado por la model card y debe medirse en el hardware objetivo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs MLX 6-bit (este) | 4,0B | 32.768 | MLX 6-bit | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-4B-Base (original) | 4,0B | 32.768 | safetensors BF16 | Apache-2.0 | Hugging Face |
| Xylolabs MLX 8-bit | 4,0B | 32.768 | MLX 8-bit | Apache-2.0 | Hugging Face |
| Xylolabs MLX 4-bit | 4,0B | 32.768 | MLX 4-bit | Apache-2.0 | Hugging Face |

Frente a alternativas de tamaño similar orientadas a Apple Silicon, no se han encontrado comparativas publicadas en la información disponible; el propio autor ofrece las variantes 4-bit y 8-bit como rivales directos, y ahí el 6-bit queda en zona intermedia: mejor fidelidad que el 4-bit (KL ~6× menor) a cambio de +0,9 GB en disco, y peor fidelidad que el 8-bit (KL ~2× mayor) con -0,9 GB de ahorro.

## Limitaciones y advertencias

- **Es un modelo base**: no está afinado para chat ni para instrucciones; usarlo con plantillas de conversación o como asistente sin post-entrenamiento da comportamientos pobres.
- **Riesgo de alucinación**: como todo LLM causal sin RLHF, inventa contenido verosímil sin señalización explícita.
- **Sesgos**: el corpus de preentrenamiento de Qwen3 (36B tokens) hereda sesgos de internet; no hay evaluación de sesgos en el repo.
- **Cuantización GPTQ con precisión mixta**: el embedding y el lm_head son más precisos que el resto, pero las capas lineales tienen group_size=64 en 6-bit; para tareas que dependen de detalles finos de representación (matemáticas exactas, generación de código con nombres de API), la pérdida de fidelidad frente a 8-bit puede notarse.
- **Ecosistema cerrado a Apple Silicon**: los pesos MLX no cargan en transformers, vLLM ni llama.cpp estándar; portar a otras plataformas exige reconvertir o volver al base.
- **Idiomas**: la model card no detalla lista, solo 119 idiomas declarados para Qwen3 en general; el rendimiento en español no está medido específicamente.
- **Licencia Apache-2.0**: permite uso comercial, redistribución y modificación, con atribución; sin embargo, la licencia no incluye garantías y la atribución al autor original (Qwen Team) debe conservarse.
- **No verificado por terceros**: no hay resultados de benchmarks independientes ni descargas masivas (514 descargas, 0 likes al momento de redactar) que permitan extraer conclusiones sobre robustez en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Base-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Variante 8-bit: https://huggingface.co/Xylolabs/Qwen3-4B-Base-MLX-8bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Qwen3-4B-Base-MLX-4bit
- Variante 3-bit: https://huggingface.co/Xylolabs/Qwen3-4B-Base-MLX-3bit/tree/31a9273c0ae59c7efb97d0e4a666245184259e91
- Guía de reproducción (Model Zoo): https://modelzoo.xylolabs.com/m/qwen3-4b-base-mlx-6bit/
- Librería mlx-lm: https://github.com/ml-explore/mlx-lm
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- GitHub de Qwen3: https://github.com/QwenLM/Qwen3
- Documentación: https://qwen.readthedocs.io/en/latest/
- Informe técnico: https://arxiv.org/abs/2505.09388
- Repositorio de la pipeline GPTQ: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: https://huggingface.co/Xylolabs/Qwen3-4B-Base-MLX-6bit/blob/main/BENCHMARKS.md
