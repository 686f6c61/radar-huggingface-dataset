# RedHatAI/Qwen4-35B-A3B-NVFP4-MoNe20

## Resumen

Qwen4-35B-A3B-NVFP4-MoNe20 es una version comprimida del modelo multimodal Qwen/Qwen4-35B-A3B, desarrollada por Red Hat AI en colaboracion con Alibaba Cloud, Nebius Group y Nvidia. El modelo combina cuantizacion NVFP4 en los expertos enrutados, cuantizacion FP8 por bloques en las capas de atencion y en los expertos compartidos, y poda estructurada de expertos mediante MoNE (Mixture of Novices and Experts) con una tasa de esparsidad del 20 %.

El problema que resuelve es doble: por un lado reduce el tamano del checkpoint (41 GB frente a los pesos en bf16) y, sobre todo, disminuye el numero de expertos completos que se ejecutan en tiempo de inferencia, lo que se traduce en mayor throughput y en la posibilidad de alojar el modelo en menos GPU o de liberar memoria para la cache KV. El modelo base es de tipo MoE con 37.512.669.843 parametros totales segun los metadatos del Hub, soporta entrada de texto, imagen y video, y declara una ventana de contexto de 262.144 tokens en la configuracion de despliegue recomendada con vLLM.

Es relevante ahora porque ilustra una tendencia de la segunda mitad de 2026: los modelos abiertos se distribuyen ya no solo cuantizados en 4 o 8 bits, sino con poda estructural de expertos orientada al coste de inferencia. La ficha se publica el 25 de diciembre de 2026 con licencia Apache 2.0 y con pesos en safetensors comprimidos consumibles directamente por vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4MoeForConditionalGeneration (MoE, transformer multimodal) |
| Parametros totales | 37.512.669.843 (metadatos del Hub; el nombre comercial indica 35B-A3B) |
| Parametros activos | no disponible (el nombre indica A3B, es decir, del orden de 3.000 millones activos, sin cifra oficial en la model card) |
| Longitud de contexto | 262.144 tokens (valor configurado en el ejemplo de `vllm serve`) |
| Tipos de cuantizacion | NVFP4 en expertos enrutados; FP8 por bloques en atencion y expertos compartidos; esparsidad MoNE del 20 % en expertos enrutados |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors); consumible por vLLM y transformers |
| Entrada / salida | Entrada: texto, imagen y video. Salida: texto |
| Framework de compresion | LLM-Compressor (`MoNePruningModifier(sparsity=0.20)`) |
| Modo de razonamiento | Etiquetas think, con `reasoning_effort` configurable (ejemplo con `xhigh`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen4MoeForConditionalGeneration del checkpoint Qwen/Qwen4-35B-A3B: un transformer de mezcla de expertos con expertos enrutados y expertos compartidos, con capacidad de procesar texto, imagen y video. Sobre ese modelo base se ha aplicado una receta one-shot de LLM-Compressor combinando NVFP4 en los expertos enrutados con FP8 por bloques en las lineares de atencion y en los expertos compartidos, evitando reentrenamiento.

La innovacion central es MoNE, descrito en el articulo arXiv:2507.00390 (ICLR 2026). El metodo calibra el modelo y sustituye un subconjunto de expertos por aproximaciones de bajo coste ("novices"), de modo que, a diferencia de REAP, no solo reduce el numero de expertos almacenados, sino que decreje el numero de expertos completos que se ejecutan en cada token, con la consiguiente mejora de throughput y de huella de memoria. La calibracion se hizo con dos conjuntos: RazorCal (2.048 muestras, 2.226.489 tokens) y las trazas de SWE-smith sobre el modelo (124 muestras, 2.500.064 tokens), lo que explica la fuerte recuperacion en tareas agenticas y de razonamiento frente a la perdida en tareas de conocimiento.

## Capacidades

- Generacion de texto multimodal: consume texto, imagen y video, y produce texto.
- Razonamiento avanzado con modo de pensamiento activable mediante etiquetas think y un parametro `reasoning_effort` que, segun el ejemplo oficial, admite al menos el nivel `xhigh`.
- Excelente comportamiento en tareas de ingenieria de software y agentes, como respalda el 99 % de recuperacion en SWE-bench Verified frente al modelo base.
- Soporte de tool calling y function calling, con parser especifico `qwen4` y `--enable-auto-tool-choice` en vLLM.
- Razonamiento multistep y flujos agenticos, con parser de razonamiento `qwen4`.
- Capacidades de conocimiento general con una penalizacion apreciable (92 % de recuperacion en MMLU-Pro).
- Caching de prefijos habilitado en el despliegue oficial, util en conversaciones largas.
- Capacidades multilingues: no disponibles en la model card; no se puede confirmar el conjunto de idiomas soportados.

## Casos de uso

- Agentes de ingenieria de software automatizada: el modelo alcanza un 74,2 % en SWE-bench Verified, practicamente el mismo resultado que el base (75,0 %), y se ha calibrado con trazas SWE-smith, por lo que es una opcion razonable para pipelines de resolucion de issues y parcheo de repositorios.
- Asistentes de programacion con tool calling en produccion: el soporte nativo de function calling con parser `qwen4` facilita integrarlo en editores e IDEs que ejecuten herramientas y terminales.
- Razonamiento cientifico y tecnico: el modelo supera ligeramente al base en GPQA Diamond (86,9 % frente a 85,9 %), lo que lo hace adecuado para preguntas de dominio de multiples pasos.
- Despliegue en infraestructura reducida: gracias a MoNE y a NVFP4, el checkpoint se sirve con `--tensor-parallel-size 1` en configuracion oficial, algo relevante para equipos con pocas GPU o presupuesto limitado.
- Analisis de contenido multimodal: la pipeline `image-text-to-text` y la entrada de imagen y video permiten clasificar o resumir material visual junto con instrucciones textuales.
- Conversaciones de contexto largo con cache de prefijos: la ventana de 262.144 tokens junto con `--enable-prefix-caching` permite sistemas de documentacion tecnica extensa con reutilizacion de prefijos entre consultas.
- Evaluacion comparativa de tecnicas de compresion: el modelo viene acompanado de receta reproducible en LLM-Compressor, por lo que sirve como referencia experimental para investigadores que comparan REAP, MoNE y otras podas de MoE.

## Benchmarks y rendimiento

Los datos publicados por el autor comparan la version comprimida con el modelo base:

| Benchmark | Qwen/Qwen4-35B-A3B | RedHatAI/Qwen4-35B-A3B-NVFP4-MoNe20 | Recuperacion |
|---|---:|---:|---:|
| GPQA Diamond (pass@1) | 85,9 % | 86,9 % | 101,0 % |
| MMLU-Pro (pass@1) | 85,6 % | 78,8 % | 92,0 % |
| SWE-bench Verified (pass@1) | 75,0 % | 74,2 % | 99,0 % |

No se publican datos de throughput ni de latencia en la informacion disponible. El autor indica que el objetivo de regresion era recuperar el 95 % en tareas agenticas y el 90 % en el resto; se cumple en SWE-bench Verified y se supera en GPQA, mientras que MMLU-Pro se queda cerca del umbral.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio ocupa 41,0 GB, lo que sirve como cota aproximada del espacio minimo de pesos.
- El ejemplo oficial de `vllm serve` usa `--tensor-parallel-size 1`, lo que indica que el autor considera viable ejecutar el modelo en una sola GPU con el entorno vLLM actualizado.
- GPU recomendadas: no disponibles en la model card. NVFP4 requiere soporte de formatos de 4 bits NVIDIA, por lo que la familia de referencia es NVIDIA (Blackwell y generaciones con soporte NVFP4); no hay lista oficial de tarjetas.
- Encaje en GPU consumer: no confirmado en la informacion proporcionada; 41 GB de pesos no entran en tarjetas de 24 o 32 GB sin fragmentar el modelo o cuantizar mas agresivamente.
- Opciones de despliegue: vLLM con los cambios del PR vLLM#77731 (instrucciones de instalacion incluidas en la model card) y transformers. No se mencionan llama.cpp, Ollama ni TGI.
- Configuracion de despliegue sugerida: `--max-model-len 262144`, `--enable-prefix-caching`, parsers `qwen4` de razonamiento y de tool calling, y `--default-chat-template-kwargs` con `enable_thinking` y `reasoning_effort: xhigh`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento relevante | Disponibilidad |
|---|---|---|---|---|---|
| RedHatAI/Qwen4-35B-A3B-NVFP4-MoNe20 | 37,5 M (metadatos Hub), MoE A3B | 262.144 | Apache 2.0 | GPQA 86,9 %; MMLU-Pro 78,8 %; SWE-bench Verified 74,2 % | Hugging Face, safetensors, vLLM |
| Qwen/Qwen4-35B-A3B | no disponible | no disponible | Apache 2.0 | GPQA 85,9 %; MMLU-Pro 85,6 %; SWE-bench Verified 75,0 % | Hugging Face |
| Qwen/Qwen4-35B-A3B-NVFP4 (referenciado en el script) | no disponible | no disponible | no disponible | no disponible | referenciado en el script de compresion |
| REAP y otras podas de expertos | no disponible | no disponible | no disponible | no disponible | discutido como alternativa frente a MoNE |

La comparativa directa mas fiable es contra el propio modelo base; no hay datos en la informacion proporcionada sobre otros modelos de la misma categoria.

## Limitaciones y advertencias

- Sensibilidad a la mezcla de calibracion: el propio autor advierte que MoNE depende del dataset de calibracion; con la mezcla usada se prioriza agentica y razonamiento, con una perdida apreciable en conocimiento (MMLU-Pro cae 6,8 puntos absolutos).
- La recuperacion del 90 % en MMLU-Pro no alcanza el 90 % declarado; no supera el umbral y debe considerarse un riesgo en aplicaciones intensivas en conocimiento factual.
- No se documentan sesgos, idiomas soportados ni datos de entrenamiento del modelo base en la informacion disponible.
- Riesgo de alucinacion: no cuantificado para esta version; al ser una version comprimida, la deriva puede ser mayor en dominios no representados en la calibracion.
- Licencia Apache 2.0, sin restricciones comerciales explicitas indicadas en la model card; conviene revisar las condiciones del modelo base Qwen/Qwen4-35B-A3B.
- Requiere una version de vLLM con el PR 77731 aplicado para un rendimiento optimo; versiones sin esos cambios pueden ofrecer un rendimiento inferior o no soportar el formato.
- El aviso de la model card indica que NVFP4 exige kernels y hardware compatibles; no se garantiza funcionamiento fuera de esa familia.
- El repo tiene solo 3 descargas y 0 likes en el momento de la consulta: es una version muy reciente (publicada el 25 de diciembre de 2026), con poca validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RedHatAI/Qwen4-35B-A3B-NVFP4-MoNe20
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Articulo MoNE (ICLR 2026): https://arxiv.org/abs/2507.00390
- Articulo RAZOR: https://arxiv.org/abs/2609.30465
- Articulo SWE-smith: https://arxiv.org/abs/2504.21798
- PR de LLM-Compressor con los scripts: https://github.com/vllm-project/llm-compressor/pull/3745
- PR de vLLM para soporte MoNE: https://github.com/vllm-project/vllm/pull/77731
- Dataset de calibracion RazorCal: https://huggingface.co/datasets/inference-optimization/RazorCal
- Dataset de calibracion de trazas SWE-smith: https://huggingface.co/datasets/inference-optimization/Qwen4-35B-A3B-swesmith-traces
- Web de Red Hat AI: https://www.redhat.com/en/artificial-intelligence
- Organizacion Nebius en Hugging Face: https://huggingface.co/nebius
- Organizacion Nvidia en Hugging Face: https://huggingface.co/nvidia
