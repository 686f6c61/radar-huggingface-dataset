# OpenTensorLab/Qwen4-35B-A3B-GPTQ

## Resumen

Qwen4-35B-A3B-GPTQ es una cuantización W4A16 (pesos de 4 bits, activaciones de 16 bits) en formato GPTQ del modelo multimodal Qwen/Qwen4-35B-A3B, publicada por OpenTensorLab. El modelo base es un Mixture-of-Experts de Qwen con 35.000 millones de parámetros totales y 3.000 millones activos por token, además de una tabla de embeddings léxicos N-gram PLE de 20.000 millones y una capa de Multi-Token Prediction (MTP) de 2.000 millones que se mantienen en BF16.

La cuantización se ha generado con Intel AutoRound en modo RTN (Round-To-Nearest) de una sola iteración (`iters=1`), sin el ajuste fino multi-iteración SignRound, sobre 30.760 de las 31.434 capas lineales: todos los expertos enrutados de las 40 capas MoE (256 expertos por capa) y las 10 capas de Qwen Sparse Attention (QSA). El resto de componentes críticos (encoder visual, capas de atención lineal Gated DeltaNet, expertos compartidos, routers, indexadores de atención dispersa, embeddings PLE y cabeza MTP) permanecen en BF16 para preservar precisión y compatibilidad con los kernels.

Su relevancia práctica es que reduce el peso en GPU a unos 25,84 GiB en un único acelerador (frente al modelo base en BF16), habilitando despliegue en una sola RTX PRO 600 con 54,24 GiB de caché KV en fp8 y decodificación especulativa MTP verificada a 300-400 tok/s en un solo stream. Requiere, eso sí, una imagen de vLLM específica (`vllm/vllm-openai:qwen4`) con soporte para Qwen4 MoE + QSA + PLE.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido con Qwen Sparse Attention (QSA), Gated DeltaNet (atención lineal), Manifold-Constrained Hyper-Connections y Multi-Token Prediction (MTP) |
| Parametros totales | 35.000 millones (35B) en el modelo base; más 20B de embedding N-gram PLE y 2B de capa MTP |
| Parametros activos | 3.000 millones (3B) por token |
| Longitud de contexto | Hasta 32k tokens en la configuración de servicio verificada (la longitud máxima nativa del modelo base no está indicada en la información disponible) |
| Tipos de cuantizacion | W4A16 GPTQ (RTN, `group_size=128`, `sym=True`, layout `auto_gptq`); componentes críticos preservados en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (formato GPTQ compatible con vLLM; librería `transformers`) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con 40 capas de mezcla de expertos, 256 expertos enrutados por capa y 3B parámetros activos por token. Combina tres mecanismos de atención y modelado destacables: Qwen Sparse Attention (QSA) en 10 capas, con indexadores de atención dispersa; capas de atención lineal Gated DeltaNet; y Manifold-Constrained Hyper-Connections para la mezcla de representaciones residuales. Adicionalmente incorpora una tabla de Parameterized Lexical Embedding (PLE) de 10 millones de entradas N-gram (20B parámetros) y una cabeza de Multi-Token Prediction (MTP) de 2B parámetros usada para decodificación especulativa.

La cuantización de OpenTensorLab se aplica sobre los expertos enrutados (`gate_proj`, `up_proj`, `down_proj`) de las 40 capas MoE y sobre las proyecciones `q_proj`, `k_proj`, `v_proj` y `o_proj` de las 10 capas QSA, con calibración sobre `NeelNanda/pile-10k` (256 muestras, secuencia de 2.048 tokens). Los pesos MTP se sincronizaron con la versión más reciente del modelo base (`Update MTP weights (1207)`). No se dispone de información sobre el número de tokens de entrenamiento del modelo base, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto multimodal: la pipeline es `image-text-to-text`, por lo que acepta entradas de imagen y texto (encoder visual en BF16).
- Razonamiento con modo de pensamiento configurable: `reasoning_effort` admite los valores `xhigh`, `high`, `low` y `off`, con separación entre `reasoning_content` y contenido de respuesta final.
- Tool calling / function calling: soportado en vLLM con `--enable-auto-tool-choice` y `--tool-call-parser qwen4`.
- Razonamiento multi-paso y agentes: el parser de razonamiento (`--reasoning-parser qwen4`) y el modo de pensamiento persistente (`preserve_thinking`) facilitan flujos agénticos.
- Decodificación especulativa con MTP: aceptación media verificada de 2,39-2,85 tokens por paso con `num_speculative_tokens=3`.
- Atención dispersa y lineal: QSA y Gated DeltaNet habilitan contexto largo (32k) con coste reducido de caché KV.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Atención al cliente multimodal: el modelo puede procesar capturas de pantalla o fotos de producto junto con texto en conversaciones multi-turno, con hasta 32k tokens de contexto y 57,6x de concurrencia a esa longitud en la configuración verificada.
- Generación de código en producción: soporta tool calling y parsing de razonamiento en vLLM, lo que permite integrarlo en pipelines de CI/CD como asistente de revisión de código o generador de parches con llamadas a herramientas.
- Agentes autónomos multi-paso: el modo de pensamiento con `reasoning_effort` ajustable y la decodificación especulativa MTP (300-400 tok/s en un solo stream) reducen la latencia en bucles agénticos largos.
- Análisis de documentos con imágenes: extracción y razonamiento sobre documentos escaneados, gráficos o diagramas gracias al encoder visual preservado en BF16 y al contexto de 32k.
- Asistente de razonamiento con control de coste: el modo `reasoning_effort="off"` con parámetros de muestreo específicos (temperature 0.7, top_p 0.8) permite respuestas rápidas para consultas simples y activar el modo alto solo cuando se requiere.
- Servicio de inferencia de alto rendimiento en un solo acelerador: la huella de 25,84 GiB de pesos y 54,24 GiB de caché KV en fp8 permite servir el modelo a decenas de usuarios concurrentes en una única GPU de 96 GB.
- Investigación sobre cuantización de MoE: el repositorio documenta la asignación exacta de capas cuantizadas frente a preservadas en BF16, sirviendo como referencia reproducible para estudiar el impacto de RTN en modelos MoE con atención dispersa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Los únicos datos de rendimiento proporcionados son de servicio: en una RTX PRO 600 con `--gpu-memory-utilization 0.90` y `--max-model-len 32k`, se miden 25,84 GiB de pesos más memoria no-Torch, 5,29 GiB de pico de activación y CUDA graphs, 54,24 GiB de caché KV en fp8 (1.843.200 tokens, 57,60x de concurrencia a 32k), y 300-400 tok/s en un solo stream con MTP (`num_speculative_tokens=3`, aceptación media de 2,39-2,85 tokens por paso).

## Requisitos de hardware

- VRAM para pesos: aproximadamente 25,84 GiB en GPU con la cuantización W4A16 y la tabla PLE N-gram fijada en RAM del host; el repositorio ocupa 67,5 GB en disco.
- VRAM total en la configuración verificada: 25,84 GiB (pesos) + 5,29 GiB (activación y CUDA graphs) + 54,24 GiB (caché KV fp8) sobre una GPU de 96 GB (RTX PRO 600) con utilización del 90 %.
- GPU recomendadas: RTX PRO 600 (configuración verificada); para contexto y concurrencia reducidos, el peso de 25,84 GiB encaja en GPUs de 32 GB o superiores, aunque no se han publicado mediciones para esas configuraciones.
- GPU de consumo: no cabe en GPUs consumer de 24 GB (RTX 4090) por el tamaño de pesos; no hay datos de despliegue en GPUs consumer de 32 GB.
- Opciones de despliegue: vLLM exclusivamente, con la imagen `vllm/vllm-openai:qwen4` (las versiones estables de vLLM no incluyen `Qwen4MoeForConditionalGeneration` / `Qwen4Exp`); requiere `--dtype bfloat16` porque el kernel QSA lanza `NotImplementedError` en float16. No se mencionan soporte en llama.cpp, Ollama ni TGI.
- Latencia y throughput: 300-400 tok/s de generación en un solo stream con decodificación especulativa MTP.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| OpenTensorLab/Qwen4-35B-A3B-GPTQ | 35B (+20B PLE, +2B MTP) | 3B | 32k en servicio verificado | W4A16 GPTQ (RTN) | Apache 2.0 | Hugging Face, requiere vLLM `qwen4` |
| Qwen/Qwen4-35B-A3B (base) | 35B (+20B PLE, +2B MTP) | 3B | No disponible | BF16 | Apache 2.0 | Hugging Face |
| Alternativas de otros fabricantes | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

Solo se dispone de datos del modelo base del que deriva esta cuantización; no hay información en la documentación proporcionada sobre modelos comparables de otros fabricantes con arquitectura MoE de tamaño similar.

## Limitaciones y advertencias

- La cuantización usa RTN de una sola iteración (`iters=1`) sin optimización SignRound multi-iteración, por lo que la pérdida de precisión frente al modelo base puede ser mayor que en cuantizaciones GPTQ calibradas con más iteraciones; no se han publicado evaluaciones de calidad que lo cuantifiquen.
- Requiere obligatoriamente vLLM con soporte Qwen4 MoE + QSA + PLE (`vllm/vllm-openai:qwen4`); las versiones estables actuales fallan al cargar el modelo.
- `--dtype bfloat16` es obligatorio: el kernel QSA lanza `NotImplementedError` si se carga en float16.
- La tabla PLE N-gram de 10 millones de entradas se fija en RAM del host, por lo que el despliegue necesita memoria de CPU suficiente además de la VRAM.
- Los idiomas soportados no están documentados en la información disponible.
- No hay benchmarks publicados que permitan verificar la degradación de capacidades (razonamiento, código, visión) tras la cuantización.
- El riesgo de alucinación y los sesgos del modelo base no están documentados en la información proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los componentes preservados en BF16 heredan las condiciones de Qwen/Qwen4-35B-A3B.
- El repositorio tiene 67,5 GB, muy superior al peso en GPU, por lo que el almacenamiento y la descarga requieren planificación.

## Enlaces

- Hugging Face: https://huggingface.co/OpenTensorLab/Qwen4-35B-A3B-GPTQ
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Intel AutoRound: https://github.com/intel/auto-round
- Paper de referencia GPTQ: https://arxiv.org/abs/2309.05516
- Dataset de calibración: https://huggingface.co/datasets/NeelNanda/pile-10k
