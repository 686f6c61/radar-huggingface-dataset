# vanch007/WorldVerse-AR-MLX

## Resumen

WorldVerse-AR-MLX es una conversión cuantizada (4 bits y 8 bits) del modelo WorldVerse-AR de Yuppie1204, realizada por vanch007 para ejecutarse íntegramente en Apple Silicon mediante MLX y Metal. El modelo original es un world model de generación de vídeo a partir de imagen (image-to-video) con control de cámara, desarrollado por Tencent Hunyuan y CASIA, y construido sobre Wan2.1-I2V-14B con módulos adicionales de rayos de Plücker, RankRoPE, una rama de control de renderizado y una cabeza de salida PDD.

La relevancia de esta conversión radica en que permite ejecutar en un portátil Apple un modelo de vídeo de 14.000 millones de parámetros que originalmente requiere GPUs de centro de datos (el autor reporta 231,4 s por ejecución en una H20 y 35,3 s en 8× H20). El repositorio incluye pesos cuantizados, el encoder OpenCLIP ViT-H/14 en BF16, el decoder LightVAE Lite v1 de Wan2.1 y el manifiesto de arquitectura, junto con un runtime MLX propio.

El modelo no aporta idiomas ni benchmarks propios: su tarea es exclusivamente visual (image-to-video con cámara controlada) y su licencia es Apache 2.0 heredada del modelo base. No tiene descargas ni valoraciones registradas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) sobre Wan2.1-I2V-14B con RankRoPE, rayos de Plücker, rama de control de renderizado y cabeza de salida PDD; modelo de mundo autorregresivo de 4 pasos |
| Parametros totales | 14B (según la base Wan2.1-I2V-14B; no se detalla el recuento exacto de la conversión) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vídeo; ventana de frames configurable, no tokens de texto) |
| Tipos de cuantizacion | 4 bits y 8 bits, group size 64; cabezas sensibles y proyecciones de cámara mantenidas en BF16 |
| Idiomas soportados | No disponible (modelo visual; el texto de prompt se procesa con el tokenizador umT5 del modelo base) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); Q4 10,74 GB, Q8 19,03 GB; componentes auxiliares: clip_vision_bf16.safetensors (1,26 GB), lightvae-lite-wan21-decoder.safetensors (70,9 MB) |

## Arquitectura y entrenamiento

El modelo es un DiT derivado de Wan2.1-I2V-14B, al que se añaden rayos de Plücker para codificar la geometría de cámara, RankRoPE para la codificación posicional, una rama de control de renderizado (ControlBranch) y una cabeza de salida PDD. La inferencia se realiza en modo de streaming autorregresivo de 4 pasos, procesando fragmentos de frames (por ejemplo, bloques de 8 frames) con caché KV opcional (`kv_cache`) y delta de cámara (`cam_delta`). El encoder de imagen es OpenCLIP ViT-H/14 en BF16 con salida de 31 bloques.

El modelo base se publica bajo arXiv:2612.39578 (Tencent Hunyuan + CASIA). La conversión no aporta datos sobre el conjunto de entrenamiento (número de tokens o frames, composición del dataset, uso de RLHF/DPO), por lo que esos datos son no disponibles. La innovación técnica destacable de la conversión es la cuantización grupo 64 con preservación en BF16 de las cabezas y proyecciones de cámara: la paridad numérica reportada en `dit.blocks.0` frente a PyTorch FP32 es de coseno 0,999972 / PSNR 64,64 dB para BF16, 0,999941 / 61,49 dB para Q8 y 0,996937 / 44,26 dB para Q4. El decoder LightVAE Lite v1 aplica la resta `TLR.fold()` para `T=1`, lo que mejora la decodificación de 26,13 dB a 38,71 dB. También se incluye un motor 3DGS (RGB+ED) en Metal como proyecto asociado.

## Capacidades

- Generación de vídeo a partir de una imagen (image-to-video) en modo streaming autorregresivo.
- Control de cámara mediante rayos de Plücker y delta de cámara (`cam_delta`), con condicionamiento geométrico explícito.
- Generación visual en resolución 832×480 a 8 fps según los comandos de ejemplo del repositorio.
- Caché KV opcional para acelerar la generación de fragmentos consecutivos.
- Decodificación 3DGS (RGB+ED) mediante el motor Metal incluido en el repositorio asociado.
- No hay soporte documentado de tool calling, function calling, agentes, razonamiento multi-paso, matemáticas, código ni capacidades multilingües.

## Casos de uso

- Prototipado de world models en portátil: un investigador puede generar fragmentos de vídeo condicionados por cámara desde una imagen de escena sin acceso a GPUs, usando Q4 con `--no-kv-cache` en equipos de 32–36 GB.
- Generación de clips cortos con cámara controlada: el modelo acepta deltas de cámara y produce trayectos consistentes, útil para previsualizar encuadres o transiciones de plano sobre una imagen fija.
- Reconstrucción y renderizado 3DGS: el motor RGB+ED en Metal permite usar el modelo junto a reconstrucciones gaussianas para escenas interactivas.
- Demos locales en macOS: la integración con el runtime `worldverse_mlx.cli` facilita ejecutar una prueba de extremo a extremo en Apple Silicon (M3 Max 128 GB verificado) sin infraestructura cloud.
- Validación de paridad numérica de conversiones: los datos de coseno y PSNR permiten comprobar que la cuantización Q8 mantiene una fidelidad cercana al BF16 (61,49 dB frente a 64,64 dB).
- Investigación sobre modelos autorregresivos de vídeo: el modelo y su código permiten estudiar decodificación en 4 pasos, caché KV y condicionamiento geométrico en entornos de recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, FVD, FID u otros estándar) en la información disponible. Los únicos datos cuantitativos son de paridad numérica y de rendimiento en Apple M3 Max 128 GB:

| Configuracion | Chunk 1 (8f) DiT | Pico RAM MLX | Swap |
|---|---:|---:|---:|
| Q4 + kv_cache + cam_delta | 327,78 s | 28,543 GiB | 0,0 MiB |
| Q4 + --no-kv-cache + cache_cam_delta=False | 480,77 s | 15,461 GiB | 0,0 MiB |
| Q8 + kv_cache + cam_delta | 334,08 s (73 s/paso) | 36,260 GiB | 0,0 MiB |

| Precision (dit.blocks.0 vs PyTorch FP32) | Coseno | PSNR (dB) |
|---|---:|---:|
| bf16 (referencia sin cuantizar) | 0,999972 | 64,64 |
| q8 (group_size=64) | 0,999941 | 61,49 |
| q4 (group_size=64) | 0,996937 | 44,26 |

Estados estables medidos: 23 frames de prefijo de estado estacionario con Q4 + kv_cache (`cache_cam_delta=False`) alcanzan 48,47 GiB de pico en MLX y 741,30–784,80 s por bloque de 8 frames en los bloques 4–5; 40 frames (bloques 1–5) tardan 3.862,62 s (64,4 min); 80 frames se extrapolan a unas 2,05 h. La referencia upstream es de 231,4 s en una H20 y 35,3 s en 8× H20.

## Requisitos de hardware

- Exclusivo de Apple Silicon; no hay soporte para Mac Intel.
- VRAM/alojamiento de memoria estimado: 15,461 GiB con Q4 sin caché KV en el primer bloque; 28,543 GiB con Q4 + kv_cache + cam_delta; 36,260 GiB con Q8 + kv_cache + cam_delta; 48,47 GiB en estado estacionario con 23 frames de prefijo.
- Memoria unificada recomendada: 16 GB / 18 GB no recomendado (swap intensivo); 24 GB solo para validación del primer bloque cerrando Chrome; 32–36 GB como nivel de entrada con `--no-kv-cache`; 64 GB para la ventana completa con Q4 + kv_cache; 128 GB o más como referencia verificada (M3 Max).
- GPU recomendadas: Apple M3 Max 128 GB (baseline verificado); GPU NVIDIA H20 como referencia upstream (231,4 s en una unidad, 35,3 s en 8× H20).
- No cabe en GPU de consumo NVIDIA con la cuantización actual; en Apple Silicon cabe desde 32–36 GB en configuración reducida.
- Opciones de despliegue: runtime propio `worldverse-mlx` (`python3 -m worldverse_mlx.cli`); no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI (es un modelo de vídeo, no de texto).
- Latencia y throughput: 327,78 s (Q4 + kv_cache) y 480,77 s (Q4 sin caché) por bloque de 8 frames en el primer bloque; 741,30–784,80 s por bloque de 8 frames en estado estacionario; 73 s por paso en Q8.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Licencia | Disponibilidad |
|---|---|---|---|---|
| WorldVerse-AR-MLX (esta ficha) | 14B (según base) | Bloques de frames configurables | Apache 2.0 | Hugging Face + runtime MLX |
| Yuppie1204/WorldVerse-AR (base) | 14B (según base) | Igual que la conversión | Apache 2.0 | Hugging Face (PyTorch) |
| Wan2.1-I2V-14B | 14B | Modelo de image-to-video sin rama de control de renderizado | No disponible en la información proporcionada | Referencia de arquitectura citada |

No se dispone en la información proporcionada de benchmarks comparativos ni de otros modelos de world model con control de cámara para una comparación cuantitativa.

## Limitaciones y advertencias

- Exclusivo de Apple Silicon: no funciona en macOS Intel ni en GPU NVIDIA con este repositorio.
- Requisitos de memoria elevados: en equipos de 16–24 GB el uso de swap es severo; solo el primer bloque es viable en 24 GB.
- Rendimiento muy inferior al upstream en hardware de centro de datos: minutos por bloque de 8 frames en portátil frente a 35,3 s en 8× H20.
- La cuantización Q4 reduce la fidelidad numérica a PSNR 44,26 dB y coseno 0,996937 en `dit.blocks.0`; para aplicaciones sensibles a la fidelidad geométrica conviene Q8 o BF16.
- El estado estacionario con 23 frames de prefijo requiere 48,47 GiB y tiempos de 741–785 s por bloque de 8 frames, lo que limita secuencias largas (2,05 h extrapoladas para 80 frames).
- El modelo es visual y no tiene capacidades de texto, código, tool calling ni multilingüismo documentadas; los idiomas figuran como no disponibles.
- Licencia Apache 2.0 heredada: se debe conservar la atribución al modelo base (Tencent Hunyuan + CASIA) y al decoder LightVAE (lightx2v).
- No hay benchmarks de calidad visual publicados en la información disponible; no se puede evaluar objetivamente la calidad del vídeo generado frente a alternativas.
- El proyecto tiene 0 descargas y 0 valoraciones en el momento de la consulta; su madurez y soporte comunitario son limitados.

## Enlaces

- [vanch007/WorldVerse-AR-MLX en Hugging Face](https://huggingface.co/vanch007/WorldVerse-AR-MLX)
- [Yuppie1204/WorldVerse-AR (modelo base)](https://huggingface.co/Yuppie1204/WorldVerse-AR)
- [Repositorio worldverse-mlx (runtime MLX y motor 3DGS)](https://github.com/vanch007/worldverse-mlx)
- [arXiv:2612.39578](https://arxiv.org/abs/2612.39578)
- [lightx2v/LightVAE (decoder Lite v1 Wan2.1)](https://huggingface.co/lightx2v/LightVAE)
