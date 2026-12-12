# NidAll/ACE-Music-V1-Flash-Hybrid-W4A8-INT8

## Resumen

ACE Music V1 Flash Hybrid W4A8-INT8 es una cuantización mixta de precisión del modelo de generación musical ACE-Music-V1-Flash, publicada por el usuario NidAll. El objetivo no es otro que reducir el peso del checkpoint de aproximadamente 10 GB en BF16 a 5,24 GB manteniendo la fidelidad de síntesis de audio, aplicando una receta de cuantización distinta a cada componente según su cuello de botella en tiempo de ejecución. El modelo se distribuye como un único archivo safetensors listo para cargar en ComfyUI mediante un nodo `CheckpointLoaderSimple` estándar.

La arquitectura subyacente combina un backbone de lenguaje autorregresivo (derivado de Qwen3.5-2B-Base) con un Diffusion Transformer para la síntesis de audio, además de codificadores de texto y de letras y un VAE de audio. La innovación de esta ficha es la estrategia de cuantización híbrida: las 150 capas lineales del LM se empaquetan en W4A8 asimétrico con escalas de grupo en FP8, mientras que las tablas de embeddings y el DiT se mantienen en INT8 con rotación Hadamard (ConvRot-256) para preservar la calidad.

Es relevante para quienes quieran ejecutar generación musical en GPUs de consumo o con VRAM limitada, ya que reduce el tráfico de pesos activos del LM de 2,53 GB a 1,35 GB respecto al checkpoint INT8 oficial, y activa kernels GEMV fusionados (`mma_packed`) en ComfyUI. La licencia es comunitaria y específica del modelo base, no estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: LM autorregresivo (transformer denso, derivado de Qwen3.5-2B-Base) + Diffusion Transformer (DiT) para audio + VAE de audio |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A8 asimétrico (`asym_w4a8_int8`, group_size=16, convrot_groupsize=256, escalas FP8/FP32, codebook Lloyd-Max de 16 entradas) para capas LM; INT8 tensorwise con ConvRot-256 para embeddings y DiT; BF16/FP32 para VAE, normas y capas sensibles |
| Idiomas soportados | no disponible |
| Licencia | ace-music-v1-flash-community-license (licencia comunitaria del modelo base, enlazada en el repo de ACE-Music) |
| Formato de pesos | safetensors (diffusion-single-file, checkpoint único de 5,24 GB) |

## Arquitectura y entrenamiento

El modelo base ACE-Music-V1-Flash combina un LM autorregresivo con un Diffusion Transformer. El LM, derivado de Qwen3.5-2B-Base, tiene 24 capas y 150 proyecciones lineales, y genera la secuencia latente o simbólica que condiciona la difusión. El DiT sintetiza el audio final, apoyado por un VAE de audio, un codificador de prompt y un codificador de letras. Esta ficha no entrena ningún componente: es una cuantización post-entrenamiento aplicada directamente sobre los pesos BF16 oficiales.

La receta de cuantización es el elemento técnico diferencial. Las 150 lineales del LM se cuantizan a W4A8 con escalas de grupo FP8 (`s_rel`) y escala por canal FP32 (`s_channel`), refinadas por error cuadrático medio y con codebook Lloyd-Max de 16 entradas; la reconstrucción media alcanza coseno de 0,99739 y RMSE relativo de 0,07223. Las tablas de embeddings (`lm.embed_tokens`, `lyrics_encoder`, `prompt_encoder`) pasan a INT8 con ConvRot-256 (rotación Hadamard), con coseno superior a 0,99995. El DiT y los codificadores de texto se conservan del release INT8 ConvRot oficial de Comfy-Org, ya que las GEMM de gran M del DiT se ralentizan con W4A8 por el coste de desquantización en vuelo. Las proyecciones hermanas (`in_proj_qkv`+`in_proj_z`, `q/k/v_proj`, `gate/up_proj`) comparten codebook por capa para que `CombinedLinear.prepare()` las fusione y `optimize_for_gemv()` empaquete las 24 capas del LM en layout `mma_packed` en tiempo de ejecución.

## Capacidades

- Generación de música a partir de texto (text-to-audio) y de letras, con el pipeline `text-to-audio`.
- Generación de una partitura ABC intermedia opcional (modo with-ABC) o salto directo a audio (modo no-ABC).
- Condicionamiento por prompt textual y por letras mediante codificadores dedicados.
- Síntesis de audio completa vía VAE, preservado en precisión original.
- Integración nativa en ComfyUI como checkpoint de un solo archivo.
- Ajuste de velocidad y calidad mediante parámetros de workflow: `use_abc`, `loop_depth` y pasos del `KSampler`.
- No se documentan capacidades de tool calling, agentes, visión ni audio de entrada en la información disponible.

## Casos de uso

- Generación musical en GPUs de consumo: el checkpoint de 5,24 GB y el LM activo de 1,35 GB permiten cargar el modelo en tarjetas de 8-12 GB con `--enable-dynamic-vram`, algo inviable con los 10 GB en BF16.
- Producción de bandas sonoras para vídeo corto: el modo no-ABC (`use_abc = false`) elimina la generación intermedia de partitura y acelera el turnaround, adecuado para pipelines que necesitan muchos clips cortos.
- Iteración rápida en estudio: con `KSampler` a 10-12 pasos (frente a 15) se mantiene PSNR superior a 33-36 dB, lo que permite probar variaciones de prompt con latencia reducida.
- Prototipado de aplicaciones musicales en ComfyUI: al cargarse con `CheckpointLoaderSimple` en cualquier workflow oficial de ACE Music V1 Flash, se integra sin cambios en grafos existentes.
- Despliegue en entornos con VRAM ajustada y generaciones consecutivas: DynamicVRAM mantiene el LM residente entre generaciones sin spill, útil en servicios que encadenan peticiones.
- Investigación sobre cuantización mixta: la receta W4A8 LM + INT8 DiT sirve como referencia reproducible para estudiar el equilibrio precisión/velocidad en modelos híbridos LM+DiT.
- Generación con letras: el codificador de letras en INT8 ConvRot permite condicionar la síntesis por texto cantado con una pérdida de reconstrucción mínima (coseno 0,999961).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo aporta métricas de reconstrucción de la cuantización y de calidad de muestreo:

| Metrica | Valor |
|---|---|
| Coseno medio LM lineales (W4A8) | 0,99739 |
| RMSE relativo LM lineales (W4A8) | 0,07223 |
| Coseno `lm.embed_tokens` (INT8 ConvRot) | 0,999956 |
| Coseno `lyrics_encoder.embed_tokens` | 0,999961 |
| Coseno `prompt_encoder.embed_tokens` | 0,999960 |
| PSNR a 10 pasos de muestreo | > 33 dB |
| PSNR a 12 pasos de muestreo | > 36 dB |

## Requisitos de hardware

- VRAM estimada: el checkpoint ocupa 5,24 GB en disco; los pesos activos del LM son 1,35 GB y el DiT más codificadores unos 2,38 GB, por lo que la inferencia completa requiere aproximadamente 6-8 GB de VRAM según el modo y el tamaño de lote.
- GPU recomendadas: no se especifican modelos concretos en la información disponible. Por el tamaño, cabría en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080 y RTX 4090; en A100/H100 sobraría VRAM.
- Cabe en GPU de consumo: sí, con `--enable-dynamic-vram` para GPUs de VRAM baja.
- Opciones de despliegue: ComfyUI con soporte nativo de `ACE-Music-V1-Flash` y `comfy-kitchen` (`asym_w4a8_int8` e `int8_tensorwise` ConvRot integrados en `MixedPrecisionOps`). No se documentan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles. Se indica cualitativamente que el W4A8 reduce casi a la mitad el tráfico de pesos del LM en decodificación con M=1 y que `loop_depth = 1` ejecuta 24 visitas de capa por token frente a 32.

## Comparativa con modelos similares

| Modelo | Tamano | Pesos activos LM | Precision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ACE Music V1 Flash Hybrid W4A8-INT8 (esta ficha) | 5,24 GB | ~1,35 GB | W4A8 LM + INT8 DiT/embeddings | Comunitaria ACE Music | Hugging Face (NidAll) |
| ACE Music V1 Flash oficial INT8 ConvRot (Comfy-Org) | 6,92 GB | ~2,53 GB | INT8 ConvRot uniforme | Comunitaria ACE Music | Hugging Face (Comfy-Org) |
| ACE Music V1 Flash BF16 upstream | ~10,0 GB | ~3,77 GB | BF16 | Comunitaria ACE Music | Hugging Face (ACE-Music) |

No se dispone de datos de benchmarks comparativos entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La licencia es la `ace-music-v1-flash-community-license`, no una licencia open source estándar; hay que revisar sus términos antes de uso comercial.
- Es una cuantización post-entrenamiento: introduce pérdida de calidad medible (coseno 0,99739 en las lineales del LM), aunque el autor la califica de mínima.
- En modo with-ABC con ComfyUI estándar, el slicing de `lm.embed_tokens` dequantiza la porción del embedding durante la proyección de logits ABC, lo que penaliza el rendimiento; el camino totalmente cuantizado solo se garantiza en modo no-ABC y en generación de `plan`.
- El modelo requiere una revisión reciente de ComfyUI con soporte de `asym_w4a8_int8` e `int8_tensorwise` ConvRot; versiones antiguas no cargarán el checkpoint.
- No se documentan idiomas soportados, sesgos, tasas de alucinación ni limitaciones de contexto.
- No se ofrecen datos de latencia ni throughput, por lo que el rendimiento en producción debe medirse empíricamente.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria adicional.

## Enlaces

- Hugging Face (esta ficha): https://huggingface.co/NidAll/ACE-Music-V1-Flash-Hybrid-W4A8-INT8
- Modelo base: https://huggingface.co/ACE-Music/ACE-Music-V1-Flash
- Release INT8 ConvRot oficial: https://huggingface.co/Comfy-Org/ACE-Music-V1-Flash
- Licencia: https://huggingface.co/ACE-Music/ACE-Music-V1-Flash/blob/main/LICENSE
