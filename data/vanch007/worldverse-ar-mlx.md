# vanch007/WorldVerse-AR-MLX

## Resumen

WorldVerse-AR-MLX es la conversión cuantizada a 4 bits (grupo de 64) del modelo WorldVerse-AR de Yuppie1204/WorldVerse (Tencent Hunyuan + CASIA, Apache-2.0), un modelo del mundo auto-regresivo para generación de vídeo imagen-a-vídeo con control de cámara. Parte de Wan2.1-I2V-14B como base DiT y le añade rayos de Plücker, RankRoPE, una rama de control de renderizado y una cabeza de salida PDD para producir trayectorias de cámara y vídeo coherente en streaming con apenas 4 pasos de muestreo.

La conversión la firma vanch007 y está pensada exclusivamente para Apple Silicon mediante el framework MLX sobre Metal, con un runtime propio (worldverse-mlx) que incluye un motor 3DGS RGB+ED. El repositorio ocupa 12,1 GB y contiene el DiT cuantizado en Q4 (10,74 GB), el codificador OpenCLIP ViT-H/14 en BF16 y un decoder LightVAE Lite v1 de Wan2.1; los ficheros estándar de Wan2.1 (umt5_xxl, tokenizador y VAE) deben descargarse aparte.

Su relevancia radica en que permite ejecutar un modelo del mundo controlado por cámara de escala 14B sobre ordenadores con chip Apple Silicon, algo imposible con la versión original en PyTorch, a cambio de un coste de cómputo elevado (del orden de minutos por fragmento de 8 fotogramas en un M3 Max).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT basada en Wan2.1-I2V-14B con rama de control de renderizado, RankRoPE, rayos de Plücker y cabeza PDD (salida auto-regresiva) |
| Parametros totales | No disponible (la base subyacente es Wan2.1-I2V-14B; el número exacto de parámetros de WorldVerse-AR no figura en la información proporcionada) |
| Parametros activos | No disponible (no es un MoE según la información disponible) |
| Longitud de contexto | No disponible (modelo autoregresivo por fragmentos; la ventana se gestiona mediante kv_cache y hasta 23 fotogramas de prefijo en el ejemplo medido) |
| Tipos de cuantizacion | Q4 (4 bits, group_size=64) incluida en el repo; Q8 (8 bits, group_size=64) reproducible localmente desde el modelo original; BF16 para cabezas sensibles y proyecciones de cámara |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); incluye worldverse_ar_q4.safetensors, clip_vision_bf16.safetensors, lightvae-lite-wan21-decoder.safetensors y quant_meta_q4.json |

## Arquitectura y entrenamiento

WorldVerse-AR se construye sobre el DiT de Wan2.1-I2V-14B, al que añade varias innovaciones para el modelado del mundo y el control de cámara: rayos de Plücker como condición geométrica, RankRoPE para codificar la posición de la cámara en la atención, una rama de control de renderizado (ControlBranch) y una cabeza de salida PDD que permite generar en streaming autoregresivamente en solo 4 pasos. La variante MLX reproduce esta arquitectura en Metal y cuantiza el DiT y la ControlBranch a Q4 con grupo de 64, manteniendo en BF16 las cabezas sensibles y las proyecciones de cámara. El codificador de imagen es OpenCLIP ViT-H/14 en BF16 (31 bloques de salida) y el decoder es LightVAE Lite v1 de Wan2.1.

No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF/DPO. La model card solo referencia el paper arXiv:2612.39578 y atribuye el desarrollo a Tencent Hunyuan y CASIA. La conversión MLX verifica paridad numérica respecto a PyTorch FP32 en el bloque dit.blocks.0 (coseno 0,999972 y PSNR 64,64 dB en BF16; coseno 0,999941 y PSNR 61,49 dB en Q8; coseno 0,996937 y PSNR 44,26 dB en Q4) y aplica en el loader de LightVAE Lite v1 una corrección exacta TLR.fold() para decodificación con T=1 (mejora de 26,13 dB a 38,71 dB).

## Capacidades

- Generación de vídeo imagen-a-vídeo con control explícito de cámara (trayectorias 3D expresadas como rayos de Plücker).
- Generación auto-regresiva en streaming por fragmentos (por ejemplo, 8 fotogramas por chunk) con gestión de caché KV opcional.
- Muestreo rápido en apenas 4 pasos por fragmento gracias a la cabeza PDD, frente a los muestreos multi-paso habituales en difusión.
- Soporte de un motor 3DGS RGB+ED en el runtime companion worldverse-mlx para renderizar y componer la escena.
- Gestión de contexto visual largo mediante prefijos de referencia (se han medido configuraciones con hasta 23 fotogramas de prefijo y 7 referencias adicionales).
- Ejecución exclusiva en Apple Silicon mediante MLX/Metal, con soporte de precisión Q4 y Q8.
- No se menciona soporte de tool calling, agentes, matemáticas, código ni capacidades multilingües en la información disponible.

## Casos de uso

- Previsualización de escenas 3D en Mac: un artista puede generar un plano de vídeo con movimiento de cámara controlado a partir de una imagen de referencia y un guion de cámara, usando el runtime worldverse-mlx sobre un M3 Max de 128 GB con Q4 y kv_cache.
- Prototipado de vídeo generativo en local sin GPU NVIDIA: la conversión MLX permite experimentar con un modelo del mundo de 14B en portátiles Apple Silicon, útil para investigación y docencia donde no hay acceso a clústeres H20/A100.
- Generación de secuencias por lotes para animáticas: con el modo auto-regresivo en fragmentos de 8 fotogramas y caché de cámara, se pueden encadenar planos manteniendo coherencia de la escena (la model card mide 40 fotogramas en 64,4 minutos en M3 Max 128 GB).
- Renderizado híbrido con 3DGS: el motor RGB+ED del runtime companion permite combinar las gaussianas reconstruidas con los fotogramas generados para afinar la consistencia geométrica de una escena.
- Investigación en modelos del mundo y control de cámara: la paridad numérica verificada frente a PyTorch (coseno 0,9969 en Q4) permite reproducir experimentos del paper arXiv:2612.39578 en hardware Apple.
- Demostraciones y apps interactivas de bajo presupuesto: al no requerir GPU dedicada, se puede integrar en flujos de trabajo de estudio en macOS para generar clips cortos (832x480, 8 fps) a partir de una sola imagen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card sí aporta métricas de paridad numérica y de rendimiento en inferencia:

| Precision | Coseno (dit.blocks.0 vs PyTorch FP32) | PSNR (dB) |
|---|---:|---:|
| bf16 (referencia sin cuantizar) | 0,999972 | 64,64 |
| q8 (group_size=64) | 0,999941 | 61,49 |
| q4 (group_size=64) | 0,996937 | 44,26 |

Mediciones en Apple M3 Max 128 GB con resolución 832x480, escena classroom_one_loop_ar y 7 referencias extra:

| Configuración | Chunk 1 (8f) DiT | Pico de RAM MLX | Swap |
|---|---:|---:|---:|
| Q4 + kv_cache + cam_delta | 327,78 s | 28,543 GiB | 0,0 MiB |
| Q4 + --no-kv-cache + cache_cam_delta=False | 480,77 s | 15,461 GiB | 0,0 MiB |
| Q8 + kv_cache + cam_delta | 334,08 s (73 s/paso) | 36,260 GiB | 0,0 MiB |

Estado estacionario con 23 fotogramas de prefijo, Q4 + kv_cache y cache_cam_delta=False: 48,47 GiB de pico y entre 741,30 y 784,80 s por fragmento de 8 fotogramas en los chunks 4 y 5. Para 40 fotogramas (chunks 1-5) se midieron 3.862,62 s (64,4 minutos); extrapolando a 80 fotogramas, unas 2,05 horas. Como referencia, el modelo original rinde 35,3 s en 8x H20 y 231,4 s en 1x H20. El autor indica que el cuello de botella en portátiles es el cómputo.

## Requisitos de hardware

- Solo Apple Silicon (sin soporte para Mac Intel).
- 16 GB / 18 GB con Chrome abierto: no recomendado por swap intenso.
- 24 GB: solo pruebas del chunk 1 y con Chrome cerrado.
- 32-36 GB: nivel de entrada con --no-kv-cache (unos 15,5 GiB de pico en Q4).
- 64 GB: permite ventana completa con Q4 + kv_cache (28,5 GiB en el chunk 1).
- 128 GB o más: configuración de referencia verificada (M3 Max 128 GB).
- Con prefijos largos (23 fotogramas) y Q4 + kv_cache, el pico de RAM MLX alcanza los 48,47 GiB, por lo que conviene 64 GB o más.
- Opciones de despliegue: runtime propio worldverse-mlx (línea de comandos PYTHONPATH=. python3 -m worldverse_mlx.cli) sobre MLX/Metal. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato MLX.
- Latencia: 327,78 s por chunk de 8 fotogramas en Q4 + kv_cache (M3 Max 128 GB); 480,77 s sin kv_cache; 334,08 s en Q8 con kv_cache.
- Throughput estimado: aproximadamente 40 fotogramas en 64,4 minutos en estado transitorio; unos 741-785 s por chunk de 8 fotogramas en estado estacionario con 23 fotogramas de prefijo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WorldVerse-AR-MLX (Q4) | Base Wan2.1-I2V-14B; total exacto no disponible | Streaming por fragmentos; kv_cache opcional, 23 fotogramas de prefijo medidos | 327,78 s por chunk de 8f en M3 Max 128 GB; coseno 0,996937 vs FP32 | Apache 2.0 | Hugging Face (vanch007/WorldVerse-AR-MLX) y GitHub worldverse-mlx |
| WorldVerse-AR (original, Yuppie1204) | Base Wan2.1-I2V-14B | Igual arquitectura | 35,3 s en 8x H20; 231,4 s en 1x H20 (referencia de la model card) | Apache 2.0 | Hugging Face (Yuppie1204/WorldVerse-AR) |
| Wan2.1-I2V-14B (modelo base) | 14B | No disponible en la información proporcionada | No disponible | Apache 2.0 | Hugging Face (base de WorldVision-AR) |
| lightx2v/LightVAE Lite v1 | Decoder auxiliar | N/A | 38,71 dB tras TLR.fold() en T=1 | Apache 2.0 | Hugging Face (lightx2v/LightVAE) |

No se dispone de datos de benchmarks comparativos frente a otros modelos de mundo o generadores de vídeo (como CogVideoX, Mochi o similares) en la información proporcionada.

## Limitaciones y advertencias

- Requiere Apple Silicon; no funciona en Mac Intel.
- El consumo de memoria es considerable: con prefijos largos se alcanzan 48,47 GiB, por lo que configuraciones de 16-24 GB son impracticables en producción.
- La cuantización a Q4 reduce la fidelidad numérica (coseno 0,996937 y PSNR 44,26 dB frente a 0,999972 y 64,64 dB en BF16), lo que puede afectar a la calidad visual en planos largos.
- El rendimiento en portátiles es muy lento frente al modelo original en GPU (minutos por chunk frente a segundos en H20).
- Dependencia de componentes externos no incluidos en el repo (umt5_xxl, tokenizador y VAE de Wan2.1), que deben descargarse y verificarse.
- Los pesos Q8 no se alojan en el repositorio; hay que generarlos localmente con el script de conversión.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de los modelos base (Wan2.1, OpenCLIP, LightVAE) por si imponen restricciones adicionales.
- Riesgo de alucinación y coherencia geométrica no cuantificado en la información disponible.
- No hay soporte documentado de tool calling, agentes ni capacidades multilingües.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/vanch007/WorldVerse-AR-MLX
- Modelo base en Hugging Face: https://huggingface.co/Yuppie1204/WorldVerse-AR
- Repositorio de código del runtime MLX: https://github.com/vanch007/worldverse-mlx
- Paper arXiv: https://arxiv.org/abs/2612.39578
- Proyecto YuxueYang1204/WorldVerse (referenciado): https://github.com/YuxueYang1204/WorldVerse
- Decoder LightVAE: https://huggingface.co/lightx2v/LightVAE
