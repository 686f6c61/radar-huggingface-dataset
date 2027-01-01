# NekoPatsu/sd-forge-neo-EXL-Loader

## Resumen

`sd-forge-neo-EXL-Loader` es una extension independiente para Stable Diffusion WebUI Forge - Neo desarrollada por NekoPatsu que permite cargar y ejecutar de forma nativa modelos cuantizados con ExLlamaV3 (EXL3) empaquetados en archivos `.safetensors` con pesos `.trellis`. No es un modelo de lenguaje en si, sino el cargador que habilita la inferencia de modelos de difusion DiT/UNet, text encoders y parches de vision encoder (VL) cuantizados en formato EXL3 dentro de Forge-Neo, sin necesidad de editar el nucleo de Forge ni de compiladores C++/CUDA.

La pieza tecnica central son sus kernels EXL3 implementados integramente en Triton, con exactitud bit a bit frente a `exllamav3` oficial y un rendimiento de hasta 452 GB/s de ancho de banda DRAM (94 % del pico) en una RTX 4070 con GDDR6. Incluye tres modos de ejecucion configurables por CLI (`--exl3dit 1/2/3` y `--exl3te 1/2/3`) que permiten desde priorizar velocidad con tensor cores INT8 hasta forzar precision A16/FP32 por capa.

Es relevante ahora porque desbloquea en Forge-Neo un ecosistema creciente de modelos de difusion cuantizados a 1-8 bpw (Anima, FLUX.1, FLUX.2, MOSS-Image, Krea-2, Qwen-Image, Z-Image, entre otros) y text encoders Qwen3/Qwen3-VL/Gemma2/T5, con soporte completo de LoRA y convivencia sin conflictos con otros cargadores de cuantizacion del mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Extension para Stable Diffusion WebUI Forge - Neo; kernels EXL3 en Triton puro (soporta DiT/UNet, text encoders y vision encoders) |
| Parametros totales | No disponible (el cargador no tiene parametros propios; los modelos cargados varian desde 1.45 GiB hasta 8.98 GiB en disco segun el modelo) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | EXL3 trellis: enteros de 1 a 8 bpw y medios bits fraccionales 1.5 / 2.5 / 3.5 bpw; tres codebooks (`mul1`, `mcg`, `3inst`); modos de computo A8 (INT8 TC), A16/FP32 y WxA16/WxA32 |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | `.safetensors` con pesos `.trellis` (EXL3) |

## Arquitectura y entrenamiento

El repositorio contiene una extension de codigo, no un modelo entrenado, por lo que no hay datos de entrenamiento ni proceso de RLHF/DPO. Arquitectonicamente, la extension sustituye las operaciones lineales de Forge-Neo por una implementacion `ForgeOperationsEXL3` que ejecuta kernels EXL3 escritos integramente en Triton. Los kernels cubren todas las matrices trellis EXL3 enteras (1-8 bpw) y de medio bit fraccional (1.5/2.5/3.5 bpw) sobre los tres codebooks, con exactitud bit a bit verificada contra `exllamav3`.

El sistema ofrece tres modos por CLI: el modo 1 ejecuta todas las capas `mul1` elegibles mediante tensor cores INT8 de dominio rotado con cuatro tiles y cero sesgo, alcanzando hasta 190 TOPS en RTX 4070 (1,27x mas rapido que BF16 nativo en Anima); el modo 2 (por defecto) aplica enrutado adaptativo entre INT8 TC y A16 puro sin reglas especificas por arquitectura, permitiendo sobrescribir mediante metadatos `int8_cutoff_bpw` y `a16_protect_layers_json`; el modo 3 fuerza kernel fusionado 128x128 en A16/FP32 en todas las capas, con fallback automatico a WxA16/WxA32 en GPUs sin tensor cores. Ademas implementa un camino rapido de alta precision para matrices pequenas (M pequena) con kernel fusionado de dos lanzamientos y `F.linear` de cuBLAS, y mantiene los `embed_tokens` grandes en RAM de CPU mediante un anillo de decodificacion bajo demanda.

## Capacidades

- Carga de modelos de difusion DiT/UNet cuantizados en EXL3 en 13 arquitecturas de Forge-Neo: Anima, FLUX.1, FLUX.2, MOSS-Image, Krea-2, Qwen-Image, Qwen-Image 2.1, Z-Image, Lumina 2, Wan 2.1, Chroma, PiD y SDXL/SD.
- Carga de text encoders cuantizados: Qwen3.5-9B (con parche VL de QKV separado y offload perezoso a CPU), Qwen3 (0.6B/4B/8B), Qwen3-VL (4B/8B), Qwen2.5-VL, Gemma2-2B y T5/UMT5.
- Soporte de vision encoders (VL) mediante parches separados.
- Soporte completo de LoRA, con modo online seguro forzado en modelos EXL3 y evaluacion mediante bypass en espacio de activaciones con `addmm_` fusionado; fallback a pesos completos para `DoRA`, `LoKr` y `LoHa`.
- Convivencia sin conflictos con `sd-forge-neo-BetterOnlineQuant` y `sd-forge-neo-BetterGGUF` en cualquier orden de carga.
- Instalacion automatica de Triton mediante `preload.py` e `install.py` con el flag `--triton`.
- Compatibilidad con modelos mixtos BF16/INT8/GGUF (por ejemplo, Qwen3-0.6B combinado con EXL3 en `llm_adapter` de Anima).
- Optimizacion de memoria: `embed_tokens` residentes en CPU (0 MB de VRAM GPU) con decodificacion de filas activas bajo demanda.

## Casos de uso

- Generacion de imagenes con difusion en GPUs de consumo: modelos Anima de 1,45-2,05 GiB en formato EXL3 Compact permiten ejecutar pipelines de texto a imagen en tarjetas con 8-12 GB de VRAM.
- Modelos de difusion de gran tamano (Krea-2 12,8B en 6,78-8,98 GiB) en GPUs de 16-24 GB, donde la cuantizacion EXL3 reduce huella de memoria sin perdida bit a bit respecto a `exllamav3`.
- Edicion y ajuste fino ligero con LoRA sobre modelos cuantizados EXL3 sin descomprimir a precision completa, gracias al bypass en espacio de activaciones.
- Despliegue multi-arquitectura en un unico entorno Forge-Neo: un mismo cargador sirve Anima, FLUX, Qwen-Image, Z-Image, SDXL, etc., sin editar el nucleo de Forge.
- Text encoders cuantizados en pipelines de difusion: Qwen3-VL o T5/UMT5 comprimidos reducen la VRAM del encoder mientras se mantiene fidelidad de prompt.
- Convivencia de stacks de cuantizacion en produccion: entornos que mezclan modelos EXL3, GGUF y online quant sin conflictos ni reordenacion de carga.
- Ejecucion en GPUs antiguas sin tensor cores: el modo 3 con fallback WxA16/WxA32 permite seguir usando modelos EXL3 en hardware legacy.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card recoge mediciones internas de rendimiento del cargador: hasta 452 GB/s de ancho de banda DRAM (94 % del pico) en RTX 4070 con GDDR6, hasta 190 TOPS en INT8 TC en RTX 4070, 1,27x mas rapido que BF16 nativo en Anima en modo 1, y latencias por capa: `adaln` M=1 en 0,050 ms, `cross_kv` M=512 en 0,126 ms y TE qkv 4096x4096 en 0,375 ms.

## Requisitos de hardware

- VRAM estimada: depende del modelo cuantizado cargado (1,45 GiB a 8,98 GiB en disco para los DiT listados); los text encoders y VL anaden VRAM segun su tamano (Qwen3.5-9B, Qwen3-VL 4B/8B, etc.).
- GPU recomendadas: RTX 4070 (mediciones de referencia del autor), GPUs con tensor cores INT8 para modo 1 y 2; GPUs sin tensor cores usan fallback WxA16/WxA32 en modo 3.
- Cabe en GPU de consumo: si, los modelos Anima Compact (1,45-2,05 GiB) y MOSS-Image (3,84 GiB) caben en GPUs de 8-12 GB; Krea-2 CompactPlus (8,98 GiB) requiere 12-16 GB o mas.
- Opciones de despliegue: Stable Diffusion WebUI Forge - Neo con la extension instalada; instalacion de Triton via `preload.py` e `install.py` con `--triton`.
- Latencia y throughput estimados: `adaln` M=1 en 0,050 ms, `cross_kv` M=512 en 0,126 ms, TE qkv 4096x4096 en 0,375 ms; hasta 452 GB/s DRAM y 190 TOPS INT8 TC en RTX 4070.

## Comparativa con modelos similares

| Criterio | sd-forge-neo-EXL-Loader | sd-forge-neo-BetterOnlineQuant | sd-forge-neo-BetterGGUF |
|---|---|---|---|
| Funcion | Cargador EXL3 (ExLlamaV3) en Triton | Cuantizacion online en Forge-Neo | Cargador GGUF en Forge-Neo |
| Formato de pesos | `.safetensors` + `.trellis` | Cuantizacion en carga | GGUF |
| Compatibilidad | Convive con ambos | Convive con EXL3 | Convive con EXL3 |
| Licencia | No disponible | No disponible | No disponible |

No hay datos de benchmarks publicados que permitan comparar rendimiento numerico frente a cargadores alternativos.

## Limitaciones y advertencias

- Licencia no especificada en la informacion disponible: no se puede confirmar el uso comercial sin consultar el repositorio.
- La extension depende de Triton y de Forge-Neo; no es portable a otros frontends (ComfyUI, A1111 clasico, Diffusers) segun la informacion disponible.
- El rendimiento en modo 1 y 2 depende de tensor cores INT8; GPUs sin tensor cores caen al modo 3 con menor throughput.
- El modo 2 usa heuristicas de proteccion (capas sensibles en A16) que pueden no ser optimas para arquitecturas no documentadas; existe la posibilidad de sobrescritura via metadatos.
- El soporte LoRA completo cubre LoRA estandar; `DoRA`, `LoKr` y `LoHa` requieren fallback a pesos completos, con mayor consumo de memoria.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion ni limitaciones de idioma porque el repositorio no es un modelo linguistico entrenado.
- La decodificacion de `embed_tokens` en CPU puede anadir latencia en prompts muy largos con vocabularios grandes.

## Enlaces

- Hugging Face: https://huggingface.co/NekoPatsu/sd-forge-neo-EXL-Loader
- Repositorio relacionado (Anima Dynamic Quant): https://huggingface.co/NekoPatsu/Anima-Dynamic-Quant-ComfyUI
- Repositorio relacionado (MOSS-Image Dynamic Quant): https://huggingface.co/NekoPatsu/MOSS-Image-Dynamic-Quant
- Repositorio relacionado (Krea-2 Dynamic Quant): https://huggingface.co/NekoPatsu/Krea-2-Dynamic-Quant
- Extension relacionada (BetterOnlineQuant): https://huggingface.co/NekoPatsu/sd-forge-neo-BetterOnlineQuant
- Extension relacionada (BetterGGUF): https://huggingface.co/NekoPatsu/sd-forge-neo-BetterGGUF
