# NidAll/ACE-Music-V1-Flash-Hybrid-W4A8-INT8

## Resumen

ACE-Music-V1-Flash-Hybrid-W4A8-INT8 es una cuantizacion mixta de un solo archivo (single-file) del modelo ACE-Music-V1-Flash, orientada a su uso directo en ComfyUI. El modelo base es un sistema de generacion de musica a partir de texto (text-to-music) que combina un backbone de lenguaje autorregresivo (LM) con un Diffusion Transformer (DiT) y un VAE de audio, todo empaquetado en un checkpoint de 5,24 GB en formato safetensors.

Lo relevante de esta version es su receta de cuantizacion heterogenea: en lugar de aplicar 4 bits de forma uniforme, cada componente usa la precision que mejor se ajusta a su cuello de botella en tiempo de ejecucion. El backbone LM (150 capas lineales) se cuantiza a W4A8 con escalas FP8 por grupo y codebook Lloyd-Max de 16 entradas, mientras que las tablas de embeddings, el DiT y los codificadores de texto se mantienen en INT8 con ConvRot-256, y el VAE y las capas sensibles conservan su precision original.

El resultado es una reduccion del peso activo del LM de aproximadamente 2,53 GB (checkpoint INT8 oficial) a unos 1,35 GB, lo que facilita la inferencia en GPUs con poca VRAM sin sacrificar la fidelidad de sintesis de audio del DiT. El modelo se distribuye bajo la licencia comunitaria de ACE Music V1 Flash.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: LM autorregresivo + Diffusion Transformer (DiT) + VAE de audio |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A8 (asym_w4a8_int8) en el LM; INT8 tensorwise con ConvRot-256 en embeddings, DiT y text encoders; BF16/FP32 en VAE y capas sensibles |
| Idiomas soportados | no disponible |
| Licencia | ace-music-v1-flash-community-license (other) |
| Formato de pesos | safetensors (single-file, 5,24 GB) |

## Arquitectura y entrenamiento

El modelo base ACE-Music-V1-Flash combina tres bloques: un backbone de lenguaje autorregresivo con 24 capas (`lm.layers`, 150 proyecciones lineales) que procesa texto y letras, un Diffusion Transformer que genera el audio, y un VAE de audio que decodifica la salida. La cuantizacion de esta version respeta esa division: el LM se empaqueta en W4A8 (`group_size=16`, `convrot_groupsize=256`, escalas FP8 `s_rel` y FP32 `s_channel`, codebook Lloyd-Max de 16 entradas con refinamiento MSE desde los pesos BF16 originales), mientras que el DiT y los text encoders se toman verbatim del release oficial INT8 ConvRot de Comfy-Org.

La justificacion tecnica de la receta es que la decodificacion del LM con `M=1` token esta limitada por el ancho de banda de memoria, por lo que empaquetar los pesos a 4 bits reduce a la mitad el trafico activo y activa los kernels GEMV fusionados `mma_packed` de `comfy-kitchen`. En cambio, las GEMM del DiT con `M` grande se degradan con W4A8/W5A8/W6A8 por el coste de descompresion en vuelo, de ahi que se mantenga en INT8. Las proyecciones hermanas (`in_proj_qkv`+`in_proj_z`, `q_proj`+`k_proj`+`v_proj`, `gate_proj`+`up_proj`) comparten codebooks por capa para que `CombinedLinear.prepare()` las fusione al 100 % y `optimize_for_gemv()` empaquete las 24 capas del LM en layout `mma_packed`.

Las metricas de reconstruccion reportadas por el autor son: `cos = 0.99739` y `rel_rmse = 0.07223` en las 150 lineales del LM; `cos = 0.999956` en `lm.embed_tokens`; `cos = 0.999961` en `lyrics_encoder.embed_tokens`; y `cos = 0.999960` en `prompt_encoder.embed_tokens`. No se detallan datos de entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO) en la informacion disponible.

## Capacidades

- Generacion de musica a partir de texto (text-to-music) y de texto a audio.
- Generacion con letras: el modelo incluye un `lyrics_encoder` dedicado.
- Generacion de partitura ABC intermedia (modo con-ABC) o salto de ese paso (modo no-ABC) para una respuesta mas rapida.
- Control de profundidad de bucle del LM (`loop_depth`, por defecto 2, reducible a 1 para acelerar).
- Muestreo del DiT con `KSampler` configurable en pasos (10-12 pasos mantienen calidad cercana a 15).
- Integracion nativa en ComfyUI mediante `CheckpointLoaderSimple` y flujos oficiales de ACE Music V1 Flash.
- Soporte de cuantizacion mixta con kernels fusionados (`asym_w4a8_int8`, `int8_tensorwise` ConvRot) en `MixedPrecisionOps` de ComfyUI.
- No se documentan capacidades de tool calling, agentes, vision, audio de entrada ni razonamiento multi-paso.

## Casos de uso

- Generacion de musica de fondo para video y podcast: el checkpoint se carga en ComfyUI y se usa en cualquier flujo oficial de ACE Music V1 Flash, produciendo pistas a partir de prompts de texto con el DiT en INT8 para preservar fidelidad.
- Prototipado rapido de ideas musicales en GPUs de gama media: el peso activo del LM (~1,35 GB) y el total de 5,24 GB permiten cargar el modelo en tarjetas consumer con 8-12 GB de VRAM usando `--enable-dynamic-vram`.
- Iteracion creativa acelerada: activando `use_abc = false` y `loop_depth = 1` se reduce el tiempo de respuesta para explorar variaciones de prompt antes de una generacion final con calidad completa.
- Produccion de bandas sonoras con letra: el `lyrics_encoder` permite condicionar la generacion con letras, util para demos de canciones o jingles.
- Integracion en pipelines de contenido automatizado: al ser un single-file safetensors con `CheckpointLoaderSimple`, se puede encadenar en flujos de ComfyUI que generen audio y lo pasen a nodos de postprocesado o exportacion.
- Despliegue en entornos con VRAM limitada: la receta hibrida reduce el trafico de memoria del LM a la mitad respecto al checkpoint INT8 oficial, lo que hace viable la inferencia en GPUs donde el BF16 (~10 GB) no cabria.
- Evaluacion comparativa de cuantizaciones: sirve como referencia para medir el impacto de W4A8 en el LM frente a INT8 puro, con metricas de reconstruccion publicadas por componente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta metricas de reconstruccion de pesos tras la cuantizacion (similitud coseno y RMSE relativo por componente) y PSNR del muestreo del DiT a distintos numeros de pasos (`> 33 dB` a 10 pasos, `> 36 dB` a 12 pasos frente a 15 pasos).

| Metrica | Valor |
|---|---|
| Coseno medio LM (150 lineales) | 0,99739 |
| RMSE relativo LM | 0,07223 |
| Coseno `lm.embed_tokens` | 0,999956 |
| Coseno `lyrics_encoder.embed_tokens` | 0,999961 |
| Coseno `prompt_encoder.embed_tokens` | 0,999960 |
| PSNR DiT a 10 pasos | > 33 dB |
| PSNR DiT a 12 pasos | > 36 dB |

## Requisitos de hardware

- VRAM estimada: el checkpoint completo ocupa 5,24 GB en disco; el peso activo del LM es de ~1,35 GB. Con `--enable-dynamic-vram` el LM permanece residente entre generaciones consecutivas sin spill.
- GPU recomendadas: no se especifican modelos concretos en la informacion disponible. Por tamano, el checkpoint cabe en GPUs consumer con 8-12 GB de VRAM (por ejemplo, RTX 3060 12 GB, RTX 4070, RTX 4090) y en GPUs de datacenter (A100, H100) con margen amplio.
- Cabe en GPU consumer: si, segun el tamano del checkpoint y el modo de carga dinamica de ComfyUI.
- Opciones de despliegue: ComfyUI (nativo, con `comfy-kitchen` y `MixedPrecisionOps`); no se documentan otros runtimes (vLLM, llama.cpp, Ollama, TGI) para este checkpoint.
- Latencia y throughput: no disponibles. El autor indica que `use_abc = false`, `loop_depth = 1` y `steps = 10-12` aceleran la generacion, pero sin cifras absolutas.

## Comparativa con modelos similares

| Modelo | Tamano | Precision | Peso activo LM | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ACE-Music-V1-Flash (BF16 upstream) | ~10,0 GB | BF16 | ~3,77 GB | ace-music-v1-flash-community-license | Hugging Face |
| ACE-Music-V1-Flash INT8 ConvRot (Comfy-Org) | 6,92 GB | INT8 + embeddings BF16 | ~2,53 GB | ace-music-v1-flash-community-license | Hugging Face |
| Este checkpoint hibrido | 5,24 GB | W4A8 LM + INT8 ConvRot DiT/embeddings | ~1,35 GB | ace-music-v1-flash-community-license | Hugging Face |
| Otros modelos text-to-music | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La cuantizacion W4A8 introduce perdida de reconstruccion en el LM (`cos = 0,99739`, `rel_rmse = 0,07223`), mayor que la de los embeddings en INT8; puede afectar a la fidelidad de prompts y letras complejos.
- En modo con-ABC (`use_abc = true`), el ComfyUI estandar hace slicing de `weight[:STOPS[0]]` sobre `lm.embed_tokens`, lo que provoca descompresion de la porcion del embedding durante la proyeccion de logits ABC salvo que se corte directamente como `QuantizedTensor`. El modo no-ABC y la generacion de `plan` si ejecutan la ruta cuantizada completa en ComfyUI estandar.
- Requiere una revision reciente de ComfyUI con soporte nativo de ACE-Music-V1-Flash y `comfy-kitchen`; versiones antiguas no cargaran el checkpoint correctamente.
- La licencia es `ace-music-v1-flash-community-license` (categoria "other"), no una licencia open source estandar; hay que revisar sus terminos antes de uso comercial.
- No se documentan idiomas soportados, sesgos conocidos ni tasas de alucinacion en la informacion disponible.
- El modelo base no publica datos de entrenamiento (tokens, composicion del dataset, alineamiento), lo que limita la evaluacion de riesgos de sesgo.
- La informacion sobre requisitos de hardware y rendimiento es cualitativa; no hay cifras de latencia o throughput verificables.

## Enlaces

- Hugging Face (este checkpoint): https://huggingface.co/NidAll/ACE-Music-V1-Flash-Hybrid-W4A8-INT8
- Modelo base: https://huggingface.co/ACE-Music/ACE-Music-V1-Flash
- Release INT8 ConvRot de Comfy-Org: https://huggingface.co/Comfy-Org/ACE-Music-V1-Flash
- Licencia: https://huggingface.co/ACE-Music/ACE-Music-V1-Flash/blob/main/LICENSE
