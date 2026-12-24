# vanch007/Ming-Image-0.2-Design-Layer-mlx-bf16

## Resumen

Ming-Image-0.2-Design-Layer-mlx-bf16 es la conversion para Apple Silicon (MLX) del modelo inclusionAI/Ming-Image-0.2-Design-Layer, un modelo de generacion de imagen condicionada por texto e imagen orientado a descomposicion en capas de diseno grafico. Lo publica vanch007 en Hugging Face y no es un lanzamiento oficial de inclusionAI. El modelo resuelve una tarea concreta dentro del pipeline de generacion visual: a partir de una imagen (por ejemplo, un poster) y un prompt, descompone el resultado en varias capas RGBA independientes, lo que permite editar, animar o componer cada elemento por separado en lugar de trabajar sobre un unico plano rasterizado.

La arquitectura combina un MLLM MoE (identificado como bailingmm_moe_v2_lite), un DiT para la difusion, un conector Qwen2, cabezas de condicionamiento y un VAE causal 3D con salida RGBA. La conversion conserva el mismo diseno de carpetas que el checkpoint original y distribuye los pesos en safetensors en bfloat16 para el MLLM y el DiT, con conector, cabezas y VAE en precision FP32 o cargados como FP32. El repositorio ocupa 52,9 GB.

Su relevancia actual es practica: permite ejecutar localmente en Mac con Apple Silicon un modelo de segmentacion generativa por capas con paridad numerica verificada frente a la implementacion upstream de PyTorch sobre MPS, algo util para disenadores y desarrolladores que trabajan con character rigging, edicion de pósters o pipelines de diseno asistido por IA sin depender de GPUs NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLLM MoE (bailingmm_moe_v2_lite) + DiT + conector Qwen2 + cabezas de condicionamiento + VAE causal 3D RGBA |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 nativo; cuantizacion de expertos MoE a 8 bits en carga (`--expert-bits 8`) y opcion de DiT a 8 bits (`--dit-bits 8`) |
| Idiomas soportados | no disponible |
| Licencia | MIT (pesos © inclusionAI; port bajo MIT) |
| Formato de pesos | safetensors (diseño de claves original, cargable por MLX) |

## Arquitectura y entrenamiento

El modelo se articula como un pipeline de difusion condicionada por texto e imagen. Un MLLM MoE procesa el prompt y la imagen de entrada para generar representaciones de condicionamiento, que un conector Qwen2 en FP32 adapta antes de pasar al DiT, encargado del proceso de denoising. La salida se decodifica mediante un VAE causal 3D con canal alfa (RGBA), lo que permite que cada capa generada tenga transparencia independiente. Las cabezas de condicionamiento (`mlp/`) permanecen en FP32, al igual que el conector.

La conversion de vanch007 no modifica el entrenamiento del modelo original: solo transforma los pesos a un formato cargable por MLX y predistribuye los shards del DiT ya convertidos a bfloat16. La model card no documenta el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. El VAE y el conector derivan, segun el autor del port, del VAE de Qwen-Image y de Qwen2-1.5B (Apache-2.0) tal como se empaquetaron en el modelo original.

La innovacion destacable de este port es la gestion de memoria por etapas ("stage freeing"): liberar el MLLM antes de ejecutar el DiT reduce el pico de memoria. Segun la model card, con BF16 por defecto y liberacion de etapas el resultado es bit a bit identico a una ejecucion que mantiene ambos modelos residentes.

## Capacidades

- Generacion de imagen condicionada por texto e imagen con salida en un numero configurable de capas RGBA (en el ejemplo publicado, 6 capas).
- Descomposicion por capas de piezas de diseno grafico: posters, ilustraciones y elementos con transparencia.
- Edicion y recomposicion por capa, pensada para flujos de character rigging y animacion.
- Salida con canal alfa real (IoU de alfa medible por capa), no una mascara binaria aproximada.
- Control de la generacion mediante prompt textual, resolucion y semilla.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso; el modelo esta orientado exclusivamente a la tarea image-text-to-image.
- Capacidades multilingues del MLLM: no disponibles en la model card.

## Casos de uso

- Descomposicion de posters en capas editables: dado un poster existente y un prompt que enumere las capas deseadas, el modelo genera seis (o N) capas RGBA que un disenador puede reordenar en Figma o Photoshop sin volver a dibujar elementos.
- Character rigging y animacion 2D: al separar personaje, accesorios y fondo en capas con alfa, un estudio puede animar cada componente con esqueletos o desplazamientos independientes, evitando recortes manuales.
- Edicion selectiva de composiciones promocionales: en lugar de regenerar una imagen completa, se desecompone en capas y se modifica solo la capa afectada (por ejemplo, la tipografia o un producto), manteniendo el resto consistente.
- Prototipado rapido de key visuales en agencias: genera variantes por capa para explorar paletas, fondos o tipografias antes de producir la pieza final, todo en local sobre un Mac con Apple Silicon.
- Generacion de recursos para videojuegos o UI: separacion de sprites y elementos de interfaz con transparencia real y alpha IoU verificado, util como entrada a motores que componen por capa.
- Flujos offline en estaciones de trabajo Mac: el port MLX permite ejecutar el pipeline sin GPU NVIDIA, con 34,2 GiB de pico de memoria en BF16 o 26,5 GiB con expertos a 8 bits sobre una M3 Max de 128 GB, adecuado para equipos de diseno con hardware Apple.

## Benchmarks y rendimiento

La model card no publica benchmarks clasicos (MMLU, HumanEval, GSM8K, FID, CLIP score). Lo que si se proporciona es una comparacion de paridad numerica frente a la ejecucion upstream en PyTorch MPS BF16, sobre el sample christmas_poster (6 capas, 544×448, 12 pasos de schedule, CFG 2.0) en una M3 Max de 128 GB, con ruido inyectado del lado de PyTorch:

| Ejecucion | Pico footprint | MLX pico LLM / DiT | Cos latente (min / media) | PSNR RGBA (min / media) | IoU alfa (min / media) |
|---|---:|---:|---:|---:|---:|
| BF16 por defecto, etapas liberadas | 34,2 GiB | 32,79 / 14,16 GiB | 0,99918 / 0,99938 | 47,5 / 49,5 dB | 0,940 / 0,982 |
| `--expert-bits 8`, etapas liberadas | 26,5 GiB | 20,93 / 14,16 GiB | 0,99911 / 0,99937 | 46,95 / 49,44 dB | 0,946 / 0,983 |
| Expertos 8 bits + `--dit-bits 8` | 28,1 GiB | 20,93 / 13,61 GiB | 0,99906 / 0,99926 | 46,97 / 48,86 dB | 0,939 / 0,980 |

RSS del proceso macOS: 5,24 GiB (BF16), 5,65 GiB (expertos 8 bits) y 5,24 GiB (expertos 8 + DiT 8). Los tiempos end-to-end no se publican por la variacion entre sesiones. La model card confirma que el BF16 por defecto con liberacion de etapas es bit a bit identico a mantener los modelos residentes.

## Requisitos de hardware

- Plataforma: exclusivamente Apple Silicon con MLX (el autor ha verificado sobre una M3 Max de 128 GB). No hay soporte documentado para CUDA, ROCm ni CPU pura.
- Pico de memoria en BF16 con liberacion de etapas: 34,2 GiB de footprint de proceso; la parte del MLLM alcanza 32,79 GiB de pico y el DiT 14,16 GiB.
- Reduccion de memoria: con `--expert-bits 8` el pico baja a 26,5 GiB (MLLM a 20,93 GiB); con expertos y DiT a 8 bits, 28,1 GiB.
- Encaje en hardware: no encaja en Mac con 32 GB unificados para la ejecucion completa; con 8 bits de expertos la memoria unificada recomendada estaria alrededor de 32 GB o superior, y 64 GB o mas para trabajar con comodidad en BF16. El autor ha validado sobre 128 GB. Por debajo de ese rango no hay datos publicados de encaje.
- Tamano en disco: el repositorio ocupa 52,9 GB; la cuantizacion de expertos a 8 bits se hace en carga, no existe un empaquetado 8 bits separado que reduzca el disco.
- Despliegue: script `scripts/run_e2e.py` del repositorio github.com/vanch007/mlx-ming-image-design-layer, con entorno `uv` y Python 3.13. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Plataforma | Salida por capas | Licencia | Disponible |
|---|---|---|---|---|---|---|
| Ming-Image-0.2-Design-Layer-mlx-bf16 | no disponible | safetensors BF16 (MLX) | Apple Silicon (MLX) | Si, RGBA multicapa | MIT | Si (Hugging Face) |
| inclusionAI/Ming-Image-0.2-Design-Layer | no disponible | safetensors | PyTorch (MPS/CUDA) | Si, RGBA multicapa | MIT | Si (upstream) |
| Alternativas de descomposicion en capas | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han identificado en la informacion proporcionada otros modelos equivalentes de descomposicion de diseno grafico por capas con salida RGBA; la comparativa relevante es entre este port MLX y su checkpoint upstream, con paridad numerica verificada (coseno de latente > 0,999 y PSNR RGBA > 47 dB en las tres configuraciones medidas).

## Limitaciones y advertencias

- No es un lanzamiento oficial de inclusionAI: el mantenimiento del port corresponde a vanch007 y puede quedar desactualizado frente al upstream.
- La ejecucion esta limitada a Apple Silicon con MLX; no hay conversiones GGUF ni soporte CUDA documentado.
- Con expertos a 8 bits y DiT a 8 bits, la paridad empeora ligeramente: PSNR RGBA minimo baja a 46,97 dB y el IoU de alfa minimo a 0,939, frente a 47,5 dB y 0,940 en BF16.
- El modelo esta orientado solo a image-text-to-image; no es un modelo de conversacion, razonamiento ni codigo, y no documenta tool calling ni agentes.
- Riesgo de alucinacion: no hay informacion sobre sesgos del MLLM ni sobre fidelidad semantica de las capas generadas; la descomposicion en capas es generativa y puede omitir o mezclar elementos.
- Idiomas soportados del condicionamiento textual: no disponibles.
- Licencia MIT en pesos y port, pero el VAE y el conector derivan de Qwen-Image y Qwen2-1.5B bajo Apache-2.0; revisar las condiciones de atribucion en uso comercial.
- Los tiempos end-to-end no estan publicados y el propio autor advierte de variabilidad por sesion, por lo que no hay datos de latencia para planificar produccion.
- El repositorio de pesos ocupa 52,9 GB aunque se cuantifiquen expertos en carga; la cuantizacion no reduce el almacenamiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/vanch007/Ming-Image-0.2-Design-Layer-mlx-bf16
- Checkpoint upstream: https://huggingface.co/inclusionAI/Ming-Image-0.2-Design-Layer
- Codigo del port: https://github.com/vanch007/mlx-ming-image-design-layer
- Perfil del autor en Hugging Face: https://huggingface.co/vanch007
- Perfil del autor en X: https://x.com/vanchYe
