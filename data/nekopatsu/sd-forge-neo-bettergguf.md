# NekoPatsu/sd-forge-neo-BetterGGUF

## Resumen

sd-forge-neo-BetterGGUF es una extensión de aceleración y compatibilidad para Stable Diffusion WebUI Forge - Neo, desarrollada por el usuario NekoPatsu. No se trata de un modelo generativo en sí, sino de un conjunto de kernels y parches en Triton que sustituyen la descompresión GGUF estándar de PyTorch por decodificadores unificados de una sola pasada, con siete formatos de cuantización (WxA16, W8A8, W6A8, W5A8, W4A8, NVFP4 y W4A4) y ejecución nativa en Tensor Cores para GPUs RTX 20/30/40/50.

La propuesta principal es doble: por un lado, descompresión bit-exacta (`MaxAbsDiff = 0.000000`) de los 12 formatos GGUF habituales (Q2_K a Q8_0, IQ4_XS, IQ4_NL) entre 1,9 y 17,8 veces más rápida que PyTorch; por otro, ejecución de capas clave en INT8/INT4 con disciplina de copia única de VRAM, lo que en pruebas sobre Anima baseV10 en una RTX 4070 de 12 GiB reduce los 11,64 s de Forge estándar a 8,31 s (2,53 it/s) manteniendo 26,24 dB de PSNR respecto a Q4_K.

Su relevancia ahora reside en que Forge-Neo carece de kernels propios para cuantización sub-8 bits con Tensor Cores y en que las RTX 50 (Blackwell) han eliminado el MMA INT4 en favor de FP4 nativo, algo que esta extensión cubre mediante NVFP4. A esto se añaden correcciones automáticas de crashes de LoRA/LoKr/DoRA en text encoders GGUF y una aceleración específica para el GatedDeltaNet de Qwen3.5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Extension de inferencia (kernels Triton y parches Python) sobre Stable Diffusion WebUI Forge - Neo; no es un modelo con pesos propios |
| Parametros totales | No aplica (la extension no contiene pesos); los modelos cuantizados que procesa van desde Qwen3-0.6B hasta SD3.5-Large, SDXL, Flux.1/2, Anima, Wan, MOSS y Z-Image |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Lectura de GGUF: Q2_K, Q3_K, Q4_K, Q5_K, Q6_K, IQ4_XS, Q4_0, Q4_1, Q5_0, Q5_1, Q8_0, IQ4_NL; ejecucion: WxA16, W8A8, W6A8, W5A8, W4A8, W4A4, NVFP4 |
| Idiomas soportados | No disponible (la documentacion esta en ingles y chino simplificado; los modelos que procesa son multimodales de texto a imagen) |
| Licencia | No disponible |
| Formato de pesos | GGUF (cargado y reinterpretado por Forge-Neo); configuracion persistida en `better_gguf_settings.json` |

## Arquitectura y entrenamiento

No hay entrenamiento de un modelo: la extension opera sobre modelos ya entrenados y cuantizados en GGUF. Su nucleo es un conjunto de decodificadores Triton unificados que realizan la dequantizacion de los 12 formatos GGUF en una sola pasada con resultado bit-exacto (`MaxAbsDiff = 0.000000`) y sin necesidad de `--enable-triton-backend`. Sobre esta base implementa ejecucion en Tensor Cores mediante `comfy-kitchen` con diseños `W8A8`, `WxA8`, `W4A4` y, en SM >= 10.0, `NVFP4` con micro-escalas UE4M3 de 16 elementos (`~0,56 B/parámetro`).

La extension selecciona el kernel por ancho de bits (1-2b, 3b, 4b, 5b, 6b, 8b) y aplica bloqueos de proteccion a cuatro grupos de capas clave del DiT: `FFN Down-Proj`, `FFN Up/Gate`, `Self/Joint Attn` y `Cross-Attn`. Las capas de mas de 8 bits (BF16/F16/F32) y las de `M < 512` (text encoders GGUF y `adaln` del DiT) permanecen en WxA16 bit-exacto. La deteccion de rol de capa se realiza con `named_modules()` y un respaldo geometrico independiente de la arquitectura (`in >= 2x out` → `down_proj`, `out >= 2x in` → `up_proj`), con guardas para capas no alineadas a 256 (por ejemplo, SD3.5-Large con 2432 o SDXL con 640), GPU sin Tensor Cores (GTX 16, Volta SM 7.0, Pascal), ROCm y ZLUDA.

Adicionalmente incluye una ruta matematica de inversa triangular que sustituye el bucle secuencial de 63 pasos de Python del `GatedDeltaNet` de Qwen3.5, con un ahorro medido de unos 134 ms por prompt en RTX 4070, y un parche en `ModelPatcher.add_patches` que promueve claves `ParameterGGUF` a `online_mode=True` para evitar errores de forma (por ejemplo, 840 frente a 1024) al stackear LoRA/LoKr/DoRA sobre text encoders GGUF.

## Capacidades

- Descompresion GGUF bit-exacta y acelerada en Triton para 12 formatos, con ganancias de 1,9× a 17,8× frente a PyTorch.
- Ejecucion nativa con Tensor Cores en INT8/INT4 (W8A8, W6A8, W5A8, W4A8, W4A4) y NVFP4 en RTX 50 (Blackwell, SM >= 10.0).
- Enrutado automatico NVFP4 → W4A4/W4A8 en RTX 20/30/40 para evitar emulacion software lenta.
- Presets fijos (`Compat`, `Fast`, `Custom`) con bloqueo o desbloqueo de los seis selectores por ancho de bits y de los cuatro grupos de capas clave del DiT.
- Disciplina de copia unica de VRAM: los pesos GGUF crudos se trasladan a RAM del sistema tras la conversion.
- Correccion automatica de crashes de forma en LoRA, LoKr y DoRA aplicados a text encoders GGUF.
- Aceleracion exacta de `GatedDeltaNet` en text encoders Qwen3.5 GGUF.
- Compatibilidad con el parche complementario `sd-forge-neo-BetterOnlineQuant` (`Bypass LoRA`) para mantener kernels WxA8/W8A8 nativos con LoRAs apiladas.
- Interruptor en la cabecera de la interfaz (`InputAccordion`) que desactiva la extension y restaura el comportamiento estandar de Forge-Neo.
- Persistencia automatica de la configuracion personalizada entre reinicios.

## Casos de uso

- Generacion de imagenes en VRAM limitada: modelos como Anima, Flux o SDXL cuantizados en Q4_K caben en GPUs de 8-12 GiB (1,85 GiB de pico medidos con `Compat` en RTX 4070) manteniendo resultados bit-exactos frente a la descompresion estandar, lo que permite retrocompatibilidad total con semillas y prompts existentes.
- Aceleracion en produccion de pipelines de difusion 1024×1024 a 20 pasos: el preset `Fast` pasa de 11,64 s a 8,31 s (2,53 it/s) sin reentrenar ni cambiar los pesos GGUF, util en granjas de inferencia con muchas peticiones concurrentes.
- Uso de LoRAs con text encoders GGUF: el parche de `add_patches` evita el fallo de forma típico en T5-XXL y Qwen3-0.6B cuantizados, habilitando estilos o personajes sobre pipelines con encoder cuantizado.
- Despliegue en Blackwell (RTX 50): lanzamiento nativo de pesos de 4 bits mediante NVFP4 con micro-escalas UE4M3, con enrutado automatico y sin emulacion software cuando se selecciona W4A4.
- Entornos heterogeneos con GPUs antiguas o aceleradores no NVIDIA: las guardas desactivan MMA INT8/INT4 en GTX 16, Volta, Pascal, ROCm y ZLUDA, manteniendo la ruta WxA16 sin Tensor Cores en lugar de fallar.
- Flujos con Qwen3.5 como text encoder de imagen: la sustitucion del bucle secuencial de 63 pasos del `GatedDeltaNet` por inversa triangular recorta unos 134 ms por prompt con resultado matematicamente identico.
- Investigacion comparativa de cuantizacion: los modos `Custom` permiten medir de forma aislada el efecto de cada ancho de bits y de cada bloqueo de capa (por ejemplo, `W5A8` con `Down-Proj` en WxA16 frente a `Down-Proj >= W8A8`) usando las mismas metricas PSNR y LatCos.

## Benchmarks y rendimiento

Los datos verificados por el autor se miden en RTX 4070 de 12 GiB con Anima baseV10, resolucion 1024×1024 y 20 pasos de Euler:

| Configuracion | Total 20 pasos | Velocidad estable | VRAM pico | PSNR vs BF16 | PSNR vs Q4_K stock (LatCos) |
|---|---:|---:|---:|---:|---:|
| BF16 nativo (`anima_baseV10.safetensors`) | 10,73 s | 1,91 it/s | 4,07 GiB | referencia | — |
| Q4_K, Forge stock (`Off`) | 11,64 s | 1,72 it/s | 1,85 GiB | 20,38 dB | infinito (1,00000) |
| Q4_K, `Compat` (WxA16 Triton, por defecto) | 10,70 s | 1,87 it/s | 1,85 GiB | 20,38 dB (bit-exacto) | infinito (1,00000) |
| Q4_K, MMQ GGML directo (`Q4_K x Q8_1` Triton) | 32,19 s | 0,72 it/s | 2,08 GiB | 15,59 dB | 21,79 dB (0,97799) |
| Q4_K, `Fast` (4 grupos de capas clave >= W8A8) | 8,31 s | 2,53 it/s | 2,44 GiB | 20,33 dB | 26,24 dB (0,97934) |
| Q4_K, `Custom` (W5A8 + Down-Proj >= W8A8) | 8,44 s | 2,50 it/s | 2,07 GiB | 19,77 dB | 22,37 dB (0,93768) |
| Q4_K, `Custom` (W5A8 + Down-Proj WxA16) | 9,23 s | 2,27 it/s | 1,92 GiB | 20,34 dB | 22,22 dB (0,93839) |
| Q4_K, `Custom` (todo W5A8, todo desbloqueado) | 8,49 s | 2,51 it/s | 2,00 GiB | 19,55 dB | 21,57 dB (0,91428) |
| Q4_K + LoRA, Forge stock | 13,22 s | 1,52 it/s | 1,85 GiB | — | — |
| Q4_K + LoRA, `Custom W5A8` + LoRA con bypass | 10,44 s | 2,03 it/s | 2,14 GiB | — | — |

El PSNR de 15,59 dB de MMQ directo procede de una version anterior de la medicion, con la misma semilla y prompt, segun indica el propio autor.

## Requisitos de hardware

- VRAM: con `Compat` (WxA16) el pico medido es 1,85 GiB para Q4_K sobre Anima a 1024×1024; con `Fast` sube a 2,44 GiB y con `Custom W5A8` se mantiene entre 1,92 y 2,14 GiB, frente a 4,07 GiB del BF16 nativo.
- GPUs con Tensor Cores: RTX 20/30/40 ejecutan INT8/INT4 nativo; RTX 50 (Blackwell, SM >= 10.0) ejecutan NVFP4 nativo. La formalizacion fisica de `sm120` esta pendiente de pruebas de la comunidad segun el propio autor.
- GPUs sin Tensor Cores: GTX 16, Volta (SM 7.0), Pascal, ROCm y ZLUDA se desvian automaticamente a WxA16 sin Tensor Cores.
- Consumo de GPU de gama alta: no se han publicado mediciones para A100 o H100; la extension se centra en GPUs consumer.
- Capas no alineadas a 256 (SD3.5-Large 2432, SDXL 640) se enrutan a INT8 por canal o a WxA16.
- Despliegue: integrado en Stable Diffusion WebUI Forge - Neo; no hay soporte documentado para vLLM, llama.cpp u Ollama, dado que no es un motor de LLM sino una extension de Forge.
- Latencia y rendimiento: entre 1,87 y 2,53 it/s en RTX 4070 segun preset, con ahorro adicional de unos 134 ms por prompt en el `GatedDeltaNet` de Qwen3.5 GGUF.

## Comparativa con modelos similares

| Alternativa | Que hace | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Forge-Neo stock (descompresion PyTorch) | Descompresion GGUF estandar | No aplica | No disponible | No disponible | Incluido en Forge-Neo |
| MMQ GGML directo (Triton, `Q4_K x Q8_1`) | Ejecucion INT4/INT8 mediante kernels GGML | No aplica | No disponible | No disponible | Implementacion previa al parche |
| `sd-forge-neo-BetterOnlineQuant` (NekoPatsu) | Bypass de LoRA para conservar kernels WxA8/W8A8 | No aplica | No disponible | No disponible | Hugging Face, complementaria a esta extension |

No se dispone de una comparativa con modelos generativos de pesos porque sd-forge-neo-BetterGGUF es una capa de inferencia y no un modelo; la comparacion pertinente es frente a las rutas de descompresion y ejecucion de Forge-Neo.

## Limitaciones y advertencias

- La licencia no esta declarada en la model card, por lo que no puede asumirse uso comercial libre; conviene verificar el repositorio antes de incorporarlo a produccion.
- La extension no es un modelo: no genera contenido por si sola y requiere un checkpoint GGUF valido y Forge-Neo compatible.
- El soporte NVFP4 en `sm120` es experimental segun el propio autor: las matematicas, el layout y las guardas estan verificadas contra la referencia eager de `comfy-kitchen`, pero el rendimiento fisico en RTX 50 esta pendiente de validacion de la comunidad.
- Todas las mediciones publicadas corresponden a una unica configuracion (RTX 4070, Anima baseV10, 1024×1024, 20 pasos); no hay datos para A100/H100 ni para resoluciones, samplers o modelos distintos.
- El preset `Fast` sacrifica algo de fidelidad frente a `Compat` (20,33 dB frente a 20,38 dB de PSNR en BF16, y 26,24 dB frente a 20,38 dB en Q4_K stock): las cifras no son directamente comparables a efectos de valorar calidad, pero la extension altera ligeramente la salida al pasar a ejecucion INT8/INT4.
- El modo `Custom` puede degradar la calidad si se desbloquean todos los grupos de capas clave (PSNR frente a Q4_K stock de 21,57 dB en W5A8 completo) o si se elige un ancho de bits inferior a Q8A8 en capas sensibles como `Down-Proj`.
- El parche de text encoders Qwen3.5 solo se aplica a capas GGUF; no tiene efecto en modelos no cuantizados ni en otros backends.
- La extension depende de `comfy-kitchen` y de Triton, y esta orientada a NVIDIA CUDA: en ROCm y ZLUDA se degrada a WxA16 sin Tensor Cores.
- Existen guardas para capas no alineadas a 256, pero en esos casos no se aplica la aceleracion completa, con lo que el beneficio puede reducirse en modelos como SD3.5-Large o SDXL.
- No hay informacion sobre sesgos, datos de entrenamiento ni evaluaciones de idioma, al no tratarse de un modelo generativo con pesos propios.

## Enlaces

- Hugging Face: https://huggingface.co/NekoPatsu/sd-forge-neo-BetterGGUF
- Extension complementaria `sd-forge-neo-BetterOnlineQuant`: https://huggingface.co/NekoPatsu/sd-forge-neo-BetterOnlineQuant
- Documentacion en chino simplificado: `README_zh.md` en el mismo repositorio de Hugging Face
- `comfy-kitchen` (referencia de `TensorCoreNVFP4Layout`): no se proporciona enlace en la informacion disponible
- No se han encontrado papers, blogs ni demostraciones adicionales en la informacion proporcionada
