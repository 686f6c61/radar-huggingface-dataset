# Xylolabs/Qwen3-8B-Base-MLX-6bit

## Resumen

Xylolabs/Qwen3-8B-Base-MLX-6bit es una cuantizacion de 6 bits en formato MLX del modelo base Qwen3-8B-Base de Qwen (Alibaba), publicada por Xylolabs. El modelo original es un transformer causal denso de 8,2 mil millones de parametros (6,95 mil millones sin embeddings) con 36 capas y una ventana de contexto de 32.768 tokens. Esta version cuantizada empaqueta los pesos en safetensors para su ejecucion con la libreria mlx-lm, disenada para hardware de Apple (Apple Silicon).

El modelo base Qwen3-8B-Base fue preentrenado sobre 36 billones de tokens en 119 idiomas, con un mix de datos de codigo, STEM, razonamiento, libros y datos multilingues y sinteticos. La cuantizacion de Xylolabs aplica un esquema mixto: capas de atencion y MLP en 6 bits con grupo de cuantizacion de 64, embeddings y lm_head en 8 bits, y pesos RMSNorm en BF16.

La relevancia de esta ficha reside en que ofrece un punto de equilibrio entre tamano en disco (6,967 GB, frente a los 8,703 GB de la variante de 8 bits y los 4,997 GB de la de 4 bits) y fidelidad respecto al modelo PyTorch BF16 de referencia, medida en divergencia KL y acuerdo top-1 sobre WikiText-2 y texto no visto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (familia Qwen3), con GQA y qk layernorm |
| Parametros totales | 8,2 mil millones (6,95 mil millones sin embeddings) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | 6 bits en atencion y MLP (group_size=64), 8 bits en embeddings y lm_head (group_size=64), RMSNorm en BF16 |
| Idiomas soportados | No disponible en la informacion de esta ficha (el modelo base Qwen3 se entrena en 119 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors MLX (libreria mlx); tamano del repo: 7,0 GB |

## Arquitectura y entrenamiento

El modelo subyacente, Qwen3-8B-Base, es un transformer causal denso con 36 capas, 32 cabezas de atencion para Q y 8 para KV (GQA), y qk layernorm en todas las capas. Fue preentrenado en tres fases: una primera fase de modelado de lenguaje general y conocimiento, una segunda centrada en razonamiento STEM, codigo y razonamiento logico, y una tercera que extiende las secuencias de entrenamiento hasta 32.000 tokens para mejorar la comprension de contexto largo. El corpus de preentrenamiento alcanza los 36 billones de tokens en 119 idiomas, con datos de codigo, STEM, razonamiento, libros, contenido multilingue y datos sinteticos. Los hiperparametros se ajustaron mediante estudios de scaling law especificos para modelos densos.

Esta version concreta no modifica la arquitectura: es una conversion y cuantizacion de los pesos del modelo base (commit `49e3418fbbbc`) mediante un esquema OBS/GPTQ implementado en MLX. La precision se organiza por grupos de capas: `embed_tokens` y `lm_head` (no atados) en 8 bits afines con grupo de 64, proyecciones de atencion (`q,k,v,o`) y de MLP (`gate,up,down`) en 6 bits afines con grupo de 64, y pesos RMSNorm en BF16. No se documenta en esta ficha ningun proceso de RLHF, DPO ni fine-tuning posterior: se trata del checkpoint base (pretraining), no de la variante instruct o thinking.

## Capacidades

- Generacion de texto autoregresiva en modo completion puro (modelo base, no ajustado para instrucciones).
- Razonamiento y conocimiento general adquiridos en el preentrenamiento sobre 36 billones de tokens.
- Capacidad de codigo y matrices STEM gracias al mix de datos de las fases 2 y 3 del preentrenamiento.
- Procesamiento de contexto largo de hasta 32.768 tokens, extendido durante la fase 3 de entrenamiento.
- Ejecucion local en Apple Silicon mediante mlx-lm, con generacion greedy y muestreada.
- No se documenta en la informacion disponible soporte de tool calling, function calling, agentes, vision, audio ni modo thinking para esta variante base.
- Multilingue segun el modelo original (119 idiomas en preentrenamiento), aunque los idiomas concretos no estan listados en la ficha.

## Casos de uso

- Experimentacion y prototipado en Mac con Apple Silicon: ejecutar `mlx_lm.generate` para evaluar completions de un modelo de 8B sin salir del ecosistema MLX; la cuantizacion de 6 bits reduce el peso en disco a 6,967 GB manteniendo un acuerdo top-1 del 96,67% respecto a BF16.
- Fine-tuning o LoRA local como punto de partida: al ser un checkpoint base con licencia Apache 2.0 y pesos MLX, sirve como base para adaptaciones especificas de dominio en portatiles o equipos de escritorio con memoria unificada amplia (16-32 GB).
- Comparacion de fidelidad de cuantizaciones: usar este modelo frente a las variantes de 8, 4 y 3 bits de Xylolabs para medir el compromiso entre tamano y divergencia KL en un corpus propio.
- Generacion de texto en pipelines offline de MLX: integracion en scripts de procesamiento por lotes o generacion de continuaciones en entornos de investigacion sin GPU dedicada.
- Evaluacion de modelos base en benchmarks propios: al ser el checkpoint de preentrenamiento sin ajuste instruccional, es adecuado para medir capacidad pura de modelado de lenguaje y completions sobre WikiText-2 o corpus propios.
- Base para investigacion sobre cuantizacion OBS/GPTQ en MLX: la precision map documentada permite reproducir y comparar el impacto de 6 bits con group_size=64 frente a esquemas alternativos.

## Benchmarks y rendimiento

Los datos de fidelidad frente al modelo PyTorch BF16 de referencia (8 bits evaluado en fp16) se midieron en WikiText-2 (80x512) y en texto no visto (40x512). El chequeo de completions greedy en mlx-lm da 7/7 para el BF16.

| Cuantizacion | Tamano (GB) | WikiText-2 KL | Top-1 | Texto no visto KL | Top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 6-bit | 6,967 | 0,004402 | 96,67% | 0,002395 | 97,52% |
| Xylolabs MLX 8-bit | 8,703 | 0,003066 | 95,96% | 0,001345 | 97,83% |
| Xylolabs MLX 4-bit | 4,997 | 0,028978 | 92,09% | 0,018921 | 93,77% |
| Xylolabs MLX 3-bit | 3,531 | 0,140719 | 82,96% | 0,101262 | 85,29% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible para esta version cuantizada.

## Requisitos de hardware

- Entorno objetivo: Apple Silicon con MLX y la libreria mlx-lm (no es ejecutable con llama.cpp, vLLM ni TGI en su formato actual).
- Peso en disco y en memoria: 6,967 GB para la variante de 6 bits; la de 8 bits ocupa 8,703 GB y la de 4 bits 4,997 GB.
- Memoria unificada estimada: los pesos de 6,967 GB mas el overhead de inferencia (KV cache para hasta 32.768 tokens, buffers de ejecucion y activaciones); no se proporcionan cifras de pico de memoria en la documentacion disponible.
- Equipos compatibles: Mac con Apple Silicon (M-series) con memoria unificada suficiente; no se documentan GPUs NVIDIA o AMD porque el formato es MLX.
- Opciones de despliegue: mlx-lm (`pip install mlx-lm`; `mlx_lm.generate --model Xylolabs/Qwen3-8B-Base-MLX-6bit --prompt "Hello"`). No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato |
|---|---|---:|---|---|---|
| Xylolabs/Qwen3-8B-Base-MLX-6bit (esta ficha) | 8,2 B | 32.768 | 6-bit (atencion/MLP) + 8-bit (embeddings) | Apache 2.0 | Safetensors MLX |
| Xylolabs/Qwen3-8B-Base-MLX-8bit | 8,2 B | 32.768 | 8-bit | Apache 2.0 | Safetensors MLX |
| Xylolabs/Qwen3-8B-Base-MLX-4bit | 8,2 B | 32.768 | 4-bit | Apache 2.0 | Safetensors MLX |
| Qwen/Qwen3-8B-Base | 8,2 B | 32.768 | BF16 | Apache 2.0 | Safetensors (transformers) |

## Limitaciones y advertencias

- Es el checkpoint de preentrenamiento (base), no la variante instruct ni thinking: no sigue instrucciones de forma fiable sin ajuste o prompt de completions.
- Riesgo de alucinacion inherente al preentrenamiento con 36 billones de tokens, agravado por la cuantizacion a 6 bits (KL de 0,004402 en WikiText-2 y 0,002395 en texto no visto respecto a BF16); la divergencia crece de forma notable en 4 bits (KL 0,028978) y especialmente en 3 bits (0,140719).
- La cuantizacion introduce perdida de acuerdo top-1 del 3,33% en WikiText-2 frente a BF16.
- Solo es ejecutable en el ecosistema MLX (Apple Silicon); no hay compatibilidad documentada con GPUs NVIDIA ni con motores de inferencia como vLLM o llama.cpp.
- Los idiomas soportados no estan listados en la informacion de esta ficha; la cobertura de 119 idiomas corresponde al modelo original y no se documenta una evaluacion especifica tras la cuantizacion.
- Licencia Apache 2.0: permite uso comercial con atribucion y cumplimiento de los terminos; al derivar de Qwen/Qwen3-8B-Base se mantienen las obligaciones de la licencia original.
- No se publican benchmarks estandar (MMLU, HumanEval, GSM8K) ni cifras de latencia o throughput, por lo que no hay evidencia de rendimiento en tareas downstream para esta cuantizacion concreta.
- El tamano del recuento de parametros de la ficha de Hugging Face no esta verificado y no debe usarse para inferir tamano de pesos ni VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-8B-Base-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B-Base
- Variante 8-bit: https://huggingface.co/Xylolabs/Qwen3-8B-Base-MLX-8bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Qwen3-8B-Base-MLX-4bit
- Variante 3-bit: https://huggingface.co/Xylolabs/Qwen3-8B-Base-MLX-3bit/tree/31b66f115e325e376b8efe188793805ae78b9b5d
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-8b-base-mlx-6bit/
- ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio del esquema de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Qwen3 Technical Report (arXiv): https://arxiv.org/abs/2505.09388
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- Repositorio Qwen3: https://github.com/QwenLM/Qwen3
- Documentacion de Qwen: https://qwen.readthedocs.io/en/latest/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
