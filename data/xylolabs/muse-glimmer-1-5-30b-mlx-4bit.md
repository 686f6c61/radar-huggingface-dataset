# Xylolabs/Muse-Glimmer-1.5-30B-MLX-4bit

## Resumen

Muse-Glimmer-1.5-30B-MLX-4bit es una cuantizacion de 4 bits en formato MLX del modelo multimodal Muse-Glimmer-1.5-30B, publicado por Xylolabs a partir de los pesos de Meta Superintelligence Labs (Apache 2.0). El modelo base es un transformer causal denso de aproximadamente 29,6B parametros con un encoder de percepcion ViT-G/14 de unos 1,8B, disenado para flujos de trabajo agenticos y generacion de codigo, con soporte nativo de entradas de texto, imagen y video y una ventana de contexto de 1M+ tokens.

La cuantizacion reduce el peso de los pesos del language model a 4 bits con group size 64 y escalas BF16, manteniendo los 809 tensores del encoder de vision, adaptador y proyeccion en BF16. El resultado ocupa 19,5 GB, lo que permite ejecutarlo en Apple Silicon con 24 GB o mas de memoria unificada mediante `mlx-vlm` y `mlx-lm`. Es relevante porque ofrece un checkpoint multimodal de gran contexto ejecutable en hardware de consumo, con datos de degradacion medidos frente a BF16 (KL medio 0,036 y 93,13% de acuerdo top-1).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con encoder de percepcion ViT-G/14 |
| Parametros totales | ~29,6B (incluye encoder de vision) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1M+ tokens |
| Tipos de cuantizacion | 4 bits (group size 64, escalas BF16); existen variantes 3, 6 y 8 bits del mismo autor |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (4-bit), encoder de vision en BF16 |
| Dimension oculta | 6656 |
| Capas | 52 |
| Patron de atencion | [Local, Local, Local, Global] repetido; sliding window de 2048 |
| Cabezas de atencion (Q / KV) | 32 / 2 (GQA 16:1), head dim 128 |
| FFN | SwiGLU, dimension intermedia 19.968 |
| Codificacion posicional | RoPE (theta = 500.000), solo en capas locales |
| Vocabulario | 202.048 (200.000 BPE + 2.048 especiales) |
| Tokens visuales maximos por imagen | 4.096 |
| Modalidades | Entrada: texto + imagen + video; salida: texto |
| Fecha de corte de conocimiento | 2026-02-28 |
| Tamano del repo | 19,5 GB |

## Arquitectura y entrenamiento

El language model es un transformer causal denso de 52 capas con atencion alterna local/global (tres capas locales por cada capa global), sliding window de 2048 tokens, atencion con compuerta (gated attention) y GQA con ratio 16:1. RoPE con theta 500.000 se aplica solo en las capas locales. El encoder de percepcion es un ViT-G/14 de 50 capas, anchura 1536 y patch size 14, con aproximadamente 1,8B de parametros; admite hasta 4096 tokens visuales por imagen y tambien video. El modelo base se entreno con datos multimodales de fuentes publicas, de terceros y de productos de Meta, con corte de conocimiento en febrero de 2026.

Segun la model card del modelo base, la version 1.5 incorpora entrenamiento con contexto extendido (1M+ tokens), destilacion con conciencia de cuantizacion (QAD) para dos esquemas cuantizados y decodificacion especulativa para acelerar la inferencia local. La cuantizacion MLX de Xylolabs aplica 4 bits con group size 64 y escalas BF16 sobre los pesos del language model, dejando intactos los 809 tensores del encoder de vision, adaptador y proyeccion. No se detalla en la informacion disponible el numero de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en modo conversacional.
- Generacion y edicion de codigo, con enfasis declarado en tareas de programacion complejas.
- Flujos agenticos multi-paso y uso de herramientas (tool calling), con trazas de razonamiento y secuencias de llamadas mas concisas que en la version 1.0.
- Comprension multimodal: entrada de imagen y video, salida de texto.
- Manejo de contexto largo de 1M+ tokens para tareas de codigo y agentes de larga duracion.
- Decodificacion especulativa en hardware compatible para acelerar la inferencia local.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente de programacion en local: con 1M+ tokens de contexto puede cargar repositorios completos o historiales largos de conversacion y resolver tareas de refactorizacion y depuracion sin salir de una maquina Apple Silicon de 24 GB.
- Agentes autonomos multi-paso: el soporte de tool calling y las trazas de razonamiento reducidas permiten orquestar cadenas de llamadas a APIs con menor coste computacional por tarea.
- Analisis de documentos con imagenes: la entrada multimodal (hasta 4096 tokens visuales por imagen) sirve para extraer informacion de capturas, diagramas o documentos escaneados y responder preguntas sobre ellos.
- Revision de video: al aceptar video como entrada, puede resumir o localizar eventos en grabaciones, util en control de calidad o analisis de sesiones.
- Atencion al cliente con contexto largo: la ventana de 1M+ tokens permite mantener historiales extensos de conversacion y documentacion de producto en el mismo prompt.
- Pipelines de CI/CD asistidos: integrado via `mlx-vlm` en scripts locales, puede generar parches, revisar diffs o redactar mensajes de commit con conocimiento del contexto del repositorio.
- Prototipado multimodal sin GPU dedicada: al caber en memoria unificada de 24 GB, es adecuado para equipos que quieren probar cargas image-text-to-text sin infraestructura CUDA.

## Benchmarks y rendimiento

La model card de la cuantizacion publica metricas de fidelidad frente a BF16 (WikiText-2, chat y texto reservado, chunks de 512 tokens, medido en NVIDIA GB10):

| Build | Pesos (GB) | KL medio | Top-1 medio | Check de 7 prompts |
|---|---:|---:|---:|---:|
| Xylolabs MLX 3-bit | 16,033 | 0,124522 | 87,11% | 7/7 |
| Xylolabs MLX 4-bit (este repo) | 19,514 | 0,036091 | 93,13% | 7/7 |
| Xylolabs MLX 6-bit | 26,478 | 0,004168 | 97,79% | 7/7 |
| Xylolabs MLX 8-bit | 33,441 | 0,001223 | 98,26% | 7/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 19,5 GB de pesos en 4 bits; el autor recomienda Apple Silicon con 24 GB o mas de memoria unificada.
- GPU recomendadas: Apple Silicon (M-series) con 24 GB+ de memoria unificada. La medicion de fidelidad se hizo en NVIDIA GB10, pero el formato MLX esta orientado a Apple Silicon.
- Cabe en GPU de consumo: si, en Mac con 24 GB o mas; no esta pensado para GPUs NVIDIA de consumo con el runtime MLX.
- Opciones de despliegue: `mlx-vlm` y `mlx-lm` (comando `python -m mlx_vlm.generate`). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput: no disponibles. La model card del modelo base menciona decodificacion especulativa y QAD para acelerar la inferencia local, sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Formato |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-MLX-4bit | ~29,6B | 1M+ | Si (imagen, video) | Apache 2.0 | MLX 4-bit |
| Muse-Glimmer-1.5-30B-MLX-3bit | ~29,6B | 1M+ | Si | Apache 2.0 | MLX 3-bit (16,0 GB) |
| Muse-Glimmer-1.5-30B-MLX-6bit | ~29,6B | 1M+ | Si | Apache 2.0 | MLX 6-bit (26,5 GB) |
| Muse-Glimmer-1.5-30B (BF16) | ~29,6B | 1M+ | Si | Apache 2.0 | BF16 |

No se dispone de datos de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 4 bits introduce degradacion medible: KL medio de 0,036 y 93,13% de acuerdo top-1 frente a BF16; para tareas sensibles a precision puede ser preferible la variante de 6 u 8 bits.
- Riesgo de alucinacion no cuantificado en la informacion disponible; el corte de conocimiento es 2026-02-28, por lo que hechos posteriores no estan cubiertos.
- Idiomas soportados no disponibles: no se puede garantizar calidad multilingue sin evaluacion propia.
- Licencia Apache 2.0 en los pesos upstream, pero el repositorio incluye un `USAGE_POLICY.md` adicional que conviene revisar antes de uso comercial.
- El modelo base indica que el soporte nativo en motores upstream aun no estaba disponible y remite a una guia temporal de inicio; la integracion en herramientas de produccion puede requerir pasos manuales.
- El checkpoint esta en formato MLX, por lo que no es directamente ejecutable en stacks CUDA (vLLM, TGI) sin conversion.
- El recuento de parametros del repositorio no esta verificado y no debe usarse para inferir tamano de pesos ni VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-MLX-4bit
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Coleccion Muse Glimmer 1.5: https://huggingface.co/collections/meta-models/muse-glimmer-15
- Guia de inicio: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
- Variante 3-bit: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-MLX-3bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-MLX-6bit
- Variante 8-bit: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-MLX-8bit
- Paper del encoder de percepcion: https://arxiv.org/abs/2504.13181
- Paper adicional citado en tags: https://arxiv.org/abs/2609.19969
- Blog de QAD (NVIDIA): https://developer.nvidia.com/blog/how-quantization-aware-training-enables-low-
- Repositorio del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
