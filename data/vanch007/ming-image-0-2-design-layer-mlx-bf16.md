# vanch007/Ming-Image-0.2-Design-Layer-mlx-bf16

## Resumen

Ming-Image-0.2-Design-Layer-mlx-bf16 es una conversion al framework MLX de Apple Silicon del modelo inclusionAI/Ming-Image-0.2-Design-Layer, un sistema de generacion de imagenes de tipo image-text-to-image especializado en descomposicion por capas (layer decomposition) de disenos graficos. El autor de la conversion es vanch007, que mantiene el port en github.com/vanch007/mlx-ming-image-design-layer. No se trata de un lanzamiento oficial de inclusionAI, sino de una adaptacion de los pesos originales para su ejecucion nativa en hardware Apple con Metal.

El modelo resuelve un problema concreto: dado un poster o diseno grafico de entrada, lo descompone en multiples capas RGBA independientes (por ejemplo, 6 capas) que pueden manipularse por separado para tareas de rigging de personajes, edicion grafica o produccion de assets. Combina un MLLM (modelo multimodal de lenguaje) en BF16 con arquitectura MoE, un DiT (Diffusion Transformer) precasteado a BF16, un conector Qwen2 en FP32 y un VAE causal 3D RGBA, siguiendo la estructura del checkpoint original.

La relevancia actual radica en que permite ejecutar este pipeline de descomposicion grafica en Macs con Apple Silicon sin depender de CUDA, con paridad numerica verificada frente a la implementacion upstream en torch MPS BF16 (PSNR RGBA de 47,5 a 49,5 dB y coseno de latentes superior a 0,999 en la muestra publicada). El repositorio ocupa 52,9 GB y la licencia de los pesos es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLLM MoE (bailingmm_moe_v2_lite) + DiT + conector Qwen2 + VAE causal 3D RGBA |
| Parametros totales | no disponible |
| Parametros activos | no disponible (arquitectura MoE, sin cifra publicada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 por defecto; cuantizacion en carga de expertos MoE a 8 bits (`--expert-bits 8`) y DiT a 8 bits opcional (`--dit-bits 8`) |
| Idiomas soportados | no disponible |
| Licencia | MIT (pesos, © inclusionAI); codigo del port MIT |
| Formato de pesos | safetensors (cargables por MLX, layout de claves original) |

Precision por componente segun la model card: MLLM BF16, DiT BF16, conector FP32, fichero VAE BF16 (cargado como FP32), cabezas FP32.

## Arquitectura y entrenamiento

El modelo es un pipeline multimodal compuesto por varias piezas. El nucleo de comprension es un MLLM con arquitectura MoE (identificada en los tags como bailingmm_moe_v2_lite), que procesa la imagen de entrada y el prompt de texto. La generacion de imagen corre a cargo de un DiT (Diffusion Transformer) que opera sobre latentes, y un conector basado en Qwen2-1.5B traduce las representaciones del MLLM al espacio del DiT. La salida se decodifica con un VAE causal 3D que produce capas RGBA, lo que permite generar transparencia y multiples capas separadas en lugar de una unica imagen plana.

La model card no documenta el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO; esos datos no estan disponibles en la informacion proporcionada. La innovacion tecnica destacable de esta conversion es la descomposicion por capas con salida RGBA y la estrategia de liberacion de etapas (stage freeing) que permite mantener el consumo de memoria controlado sin alterar el resultado: el modo BF16 por defecto con liberacion de etapas es bit-identico a una ejecucion que mantiene los modelos residentes. El repositorio incluye ademas un esquema de cuantizacion de expertos MoE en tiempo de carga, sin pack separado de 8 bits.

## Capacidades

- Generacion de imagenes condicionada por texto e imagen (pipeline image-text-to-image).
- Descomposicion de disenos graficos en multiples capas RGBA (por ejemplo, 6 capas) con canal alfa independiente por capa.
- Rigging de personajes: separacion de elementos para animacion o manipulacion posterior.
- Comprension multimodal de la imagen de entrada mediante el MLLM subyacente.
- Control de resolucion y semilla en la generacion (parametros `--resolution` y `--seed` en el CLI).
- Ejecucion nativa en Apple Silicon mediante MLX y Metal.
- Soporte de cuantizacion parcial en carga para reducir huella de memoria.
- No se documenta soporte de tool calling, agentes, audio ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Produccion de assets graficos por capas: a partir de un poster se generan capas RGBA separadas que un disenador puede editar individualmente en herramientas como Photoshop o Figma, evitando el recorte manual.
- Rigging de personajes para animacion: la descomposicion separa cuerpo, elementos decorativos y fondo en capas con alfa, lo que facilita el montaje de esqueletos y la animacion por partes.
- Edicion selectiva de disenos: al disponer de capas independientes, se puede recolorear, mover o sustituir un elemento sin regenerar la imagen completa.
- Prototipado en equipos con Mac: desarrolladores y disenadores que trabajan en Apple Silicon pueden ejecutar el pipeline localmente sin GPU NVIDIA, usando MLX y el CLI incluido.
- Investigacion en generacion por capas: el modelo sirve como base para experimentos de descomposicion semantica y evaluacion de metodos de layer decomposition, con paridad numerica verificada frente a la implementacion torch.
- Automatizacion de pipelines de diseno grafico: integracion del CLI en scripts por lotes para procesar catalogos de posters y generar capas de forma reproducible con semilla fija.
- Evaluacion comparativa de backends: util para medir diferencias numericas entre MLX y torch MPS usando las metricas publicadas (coseno de latentes, PSNR RGBA, IoU de alfa).

## Benchmarks y rendimiento

La model card publica metricas de paridad frente a la implementacion upstream en torch MPS BF16 sobre una muestra de poster navideno, 6 capas, 544x448, esquema de 12 pasos (11 pasos de DiT), CFG 2.0, en un M3 Max de 128 GB (2026-12-04).

| Ejecucion | RSS proceso | Huella pico | MLX pico (LLM / DiT) | Coseno latentes min / medio | PSNR RGBA min / medio | IoU alfa min / medio |
|---|---:|---:|---:|---:|---:|---:|
| BF16 por defecto, etapas liberadas | 5,24 GiB | 34,2 GiB | 32,79 / 14,16 GiB | 0,99918 / 0,99938 | 47,5 / 49,5 dB | 0,940 / 0,982 |
| `--expert-bits 8`, liberadas | 5,65 GiB | 26,5 GiB | 20,93 / 14,16 GiB | 0,99911 / 0,99937 | 46,95 / 49,44 dB | 0,946 / 0,983 |
| Expertos 8 + `--dit-bits 8`, liberadas | 5,24 GiB | 28,1 GiB | 20,93 / 13,61 GiB | 0,99906 / 0,99926 | 46,97 / 48,86 dB | 0,939 / 0,980 |

Metricas de condicionamiento frente a un dump FP32 upstream: cap_feats cos 0,99543 (expertos 8 bits 0,99576); cap_feats_2 cos 0,99898 (8 bits 0,99899). Los tiempos de reloj de pared extremo a extremo no se publican por la variabilidad de la maquina. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Huella de memoria pico medida: 34,2 GiB en BF16 por defecto; 26,5 GiB con expertos a 8 bits; 28,1 GiB con expertos y DiT a 8 bits (M3 Max, 128 GB).
- Memoria unificada recomendada: al menos 36 GB para el modo BF16 por defecto y alrededor de 32 GB con cuantizacion de expertos, segun las cifras de huella pico publicadas.
- Hardware objetivo: Apple Silicon con Metal (la conversion es MLX). No se documenta soporte para GPU NVIDIA, AMD ni CPU x86 en esta conversion.
- GPU dedicadas (A100, H100, RTX 4090): no aplicables a esta conversion MLX; para esas plataformas habria que usar el checkpoint upstream en torch.
- Despliegue: CLI `scripts/run_e2e.py` del repositorio github.com/vanch007/mlx-ming-image-design-layer, con entorno `uv` y Python 3.13. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia y throughput: no publicados (la model card indica que los tiempos extremo a extremo no se incluyen por varianza de sesion).

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Salida | Licencia | Plataforma |
|---|---|---|---|---|---|---|
| Ming-Image-0.2-Design-Layer-mlx-bf16 (esta ficha) | MLLM MoE + DiT + VAE | no disponible | no disponible | Capas RGBA | MIT | Apple Silicon (MLX) |
| inclusionAI/Ming-Image-0.2-Design-Layer | MLLM MoE + DiT + VAE | no disponible | no disponible | Capas RGBA | MIT | torch (upstream) |
| Qwen-Image (VAE y conector reutilizados) | Modelo de imagen | no disponible | no disponible | Imagen | Apache-2.0 (componentes) | multiplataforma |

La informacion disponible no incluye datos de rendimiento de modelos alternativos comparables en la tarea de layer decomposition, por lo que la comparativa cuantitativa no esta disponible. La diferencia principal entre esta conversion y el checkpoint upstream es el backend de ejecucion (MLX frente a torch) y la precision precasteada del DiT a BF16; los pesos y la licencia son los mismos.

## Limitaciones y advertencias

- No es un lanzamiento oficial de inclusionAI; es una conversion de terceros, por lo que el soporte y las garantias dependen del autor del port.
- Solo funciona en Apple Silicon con MLX; no es portable a CUDA ni a CPU x86 sin reconvertir.
- El repositorio ocupa 52,9 GB, lo que exige espacio en disco considerable y memoria unificada alta para ejecutar en BF16.
- Las metricas de paridad se limitan a una unica muestra publicada (poster navideno, 6 capas, 544x448); no hay validacion sobre un conjunto amplio de casos.
- No se documentan sesgos conocidos, tasas de alucinacion ni cobertura idiomatica; esos datos no estan disponibles.
- La cuantizacion a 8 bits de expertos y DiT reduce la huella pero introduce pequenas desviaciones numericas (PSNR RGBA minimo baja de 47,5 a 46,95 dB en el caso de expertos a 8 bits).
- La licencia MIT de los pesos permite uso comercial, pero el VAE y el conector derivan de componentes de Qwen-Image y Qwen2-1.5B bajo Apache-2.0, cuyas condiciones deben respetarse por separado.
- No se publican latencias ni throughput, lo que dificulta planificar despliegues en produccion con requisitos de tiempo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vanch007/Ming-Image-0.2-Design-Layer-mlx-bf16
- Modelo base: https://huggingface.co/inclusionAI/Ming-Image-0.2-Design-Layer
- Repositorio del port: https://github.com/vanch007/mlx-ming-image-design-layer
- Framework MLX: https://github.com/ml-explore/mlx
