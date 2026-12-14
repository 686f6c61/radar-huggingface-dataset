# wiltodelta/raiw-text-rewriter-9b-GGUF

## Resumen

RAIW Factual AI Text Humanizer 9B es un modelo de reescritura de texto especializado en transformar prosa generada por IA en texto con cadencia humana, preservando la fidelidad factual y los datos numericos. Lo desarrolla wiltodelta y deriva de Qwen/Qwen3.5-9B (licencia Apache-2.0), afinado mediante DPO (la model card lo identifica como `qwen35-9b-v7-dpo`). Esta ficha cubre la distribucion GGUF oficial, publicada para Ollama, llama.cpp y LM Studio.

El modelo resuelve un problema concreto: la deteccion de texto generado por IA por parte de clasificadores como GPTZero. En lugar de parafrasear libremente (lo que degrada la informacion), aplica una transferencia de estilo factual: reescribe la forma manteniendo el contenido. Segun el autor, conserva el 98.3% de los numeros exactos y logra un 93.9% de aprobacion en un juez LLM estricto de fidelidad factual sobre 115 muestras en 9 idiomas.

Es relevante por su enfoque multilingue (EN, RU, DE, FR, ES, PT, ZH, JA, KO) y por cubrir 35 dominios (cotidiano, empresarial, legal, tecnico y texto largo) en un solo paso. El repositorio GGUF incluye cuantizaciones Q4_K_M (5.3 GiB) y Q8_0 (8.9 GiB), lo que permite ejecutarlo en hardware de consumo. El tamano del repo es de 60.8 GB en total.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen/Qwen3.5-9B), ajustado con DPO |
| Parametros totales | 9B (segun denominacion del modelo; recuento no verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 4096 tokens (recomendado en la model card) |
| Tipos de cuantizacion | Q4_K_M (4-bit), Q8_0 (8-bit); tambien bf16 y MLX 4-bit en repos hermanos |
| Idiomas soportados | en, ru, de, fr, es, pt, zh, ja, ko |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp, Ollama, LM Studio); bf16 y MLX en repos relacionados |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer de 9B parametros bajo licencia Apache-2.0. Sobre esa base se aplica un ajuste especifico de reescritura de estilo con DPO (version `qwen35-9b-v7-dpo`), orientado a producir cadencia humana sin alterar el contenido factual. La model card describe la tarea como "factual style transfer": separar la forma del contenido y reescribir solo la primera.

El entrenamiento se evalua sobre un benchmark propio retenido de 35 dominios y 9 idiomas (`raiw-text-115-9lang-v6`). La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni el proceso de RLHF previo; esos datos no estan disponibles. Entre las particularidades tecnicas destacan: inferencia en un solo paso (1 shot), plantilla ChatML con thinking desactivado (`enable_thinking=false`), temperatura recomendada de 0.85 y top_p de 0.92.

## Capacidades

- Reescritura de texto generado por IA hacia estilo humano en un solo paso, en 9 idiomas.
- Transferencia de estilo factual: preserva numeros exactos (98.3% segun el autor) y fidelidad factual estricta (93.9%).
- Cobertura de 35 dominios: cotidiano, empresarial, legal, tecnico y texto largo.
- Reduccion de la probabilidad de deteccion por clasificadores de IA (GPTZero 5.0b: 95.5% Human, probabilidad mediana de IA de 0.0001, segun el autor).
- Multilingue: ingles, ruso, aleman, frances, espanol, portugues, chino, japones y coreano.
- Soporte de plantilla ChatML con modo thinking desactivable.
- Capacidad conversacional (pipeline text-generation, tag conversational).
- No se documentan capacidades de tool calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Humanizacion de articulos y blogs: reescribir borradores generados por IA para publicacion editorial, manteniendo cifras y datos citados gracias a la fidelidad numerica del 98.3%.
- Adaptacion de documentacion tecnica: reescribir manuales y guias en varios idiomas (EN, DE, FR, ES) conservando terminos y valores exactos, adecuado por su cobertura de dominios tecnicos.
- Localizacion de contenido de marketing: transformar copys generados en ingles a un tono natural en espanol, portugues o frances sin perder mensajes clave.
- Redaccion legal y corporativa: reescribir informes y contratos generados por IA con cadencia humana, apoyandose en la fidelidad factual para no alterar clausulas ni cifras.
- Preprocesado en pipelines de contenido: integrar el GGUF via Ollama o llama.cpp para humanizar lotes de texto antes de su publicacion, con despliegue en hardware de consumo (Q4_K_M en 8 GB+ de VRAM/RAM).
- Investigacion sobre deteccion de IA: usar el modelo como referencia para estudiar la robustez de clasificadores como GPTZero frente a reescrituras factuales.
- Generacion de texto largo: reescribir articulos extensos en un solo paso dentro de la ventana de 4096 tokens recomendada.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados de forma independiente):

| Metrica | Dataset | Resultado |
|---|---|---|
| Strict LLM Fact Judge Pass Rate (9 idiomas, N=115) | raiw-text-115-9lang-v6 | 93.9% |
| Exact Numeric Fidelity (9 idiomas, N=115) | raiw-text-115-9lang-v6 | 98.3% |
| Live GPTZero 5.0b Human Rate (12 dominios EN, N=22) | Benchmark v6 | 95.5% (21/22), probabilidad mediana de IA 0.0001 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: Q4_K_M (5.3 GiB) requiere 8 GB o mas; Q8_0 (8.9 GiB) requiere 12 GB o mas (segun la model card).
- Cabe en GPU de consumo: si, con Q4_K_M en tarjetas de 8 GB o mas (por ejemplo, RTX 3060 Ti, RTX 4060, RTX 3070) y con Q8_0 en 12 GB o mas (RTX 4070, RTX 3080 Ti).
- GPU de datacenter (A100, H100) no son necesarias para estas cuantizaciones; el modelo esta pensado para inferencia local.
- Opciones de despliegue: Ollama (`ollama run hf.co/wiltodelta/raiw-text-rewriter-9b-GGUF:Q4_K_M`), llama.cpp y LM Studio. Tambien existe una version MLX 4-bit (4.69 GiB) para Apple Silicon.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| RAIW Text Rewriter 9B (esta ficha) | 9B | 4096 tokens | Humanizacion factual multilingue (9 idiomas) | Apache-2.0 | GGUF, bf16, MLX |
| RAIW Text Rewriter 4B (mismo autor) | 4B | no disponible | Humanizacion factual, version compacta (2.6 GiB) | Apache-2.0 | GGUF |
| Qwen3.5-9B (modelo base) | 9B | no disponible | Modelo generalista de texto | Apache-2.0 | safetensors, GGUF |

No se dispone de datos de benchmarks comparativos con otros humanizadores en la informacion proporcionada.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y no estan verificados de forma independiente (`verified: false`).
- El benchmark de GPTZero se limita a 22 muestras en ingles; la extrapolacion a otros idiomas o a clasificadores distintos no esta validada.
- Riesgo de alucinacion y de alteracion sutil del contenido al reescribir; la fidelidad del 93.9% implica que una parte de las muestras puede no superar el juez factual estricto.
- Ventana de contexto recomendada de solo 4096 tokens; textos mas largos requieren troceado.
- El uso orientado a eludir detectores de IA puede tener implicaciones eticas, academicas y legales segun el contexto de aplicacion.
- La licencia Apache-2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.5-9B.
- No se documentan sesgos especificos; al derivar de un modelo generalista, puede heredar sesgos del modelo base.
- El recuento de parametros (9B) procede de la denominacion del modelo y no ha sido verificado.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/wiltodelta/raiw-text-rewriter-9b-GGUF
- Modelo base (bf16 y benchmarks): https://huggingface.co/wiltodelta/raiw-text-rewriter-9b
- Repositorio espejo: https://huggingface.co/wiltodelta/ai-text-humanizer
- Version MLX 4-bit: https://huggingface.co/wiltodelta/raiw-text-rewriter-9b-mlx-4bit
- Version compacta 4B GGUF: https://huggingface.co/wiltodelta/raiw-text-rewriter-4b-GGUF
- GitHub (CLI y ejemplos): https://github.com/wiltodelta/ai-text-humanizer
- Modelo base subyacente: https://huggingface.co/Qwen/Qwen3.5-9B
