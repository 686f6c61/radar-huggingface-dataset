# NekoPatsu/sd-forge-neo-BetterQuant

## Resumen

`sd-forge-neo-BetterQuant` es una extensión para SD WebUI Forge - Neo, desarrollada por NekoPatsu, que implementa cuantización en tiempo real durante la carga de checkpoints de difusión (DiT y UNet en safetensors BF16/FP16) sin conversión offline previa. No es un modelo de lenguaje sino una herramienta de infraestructura de inferencia: cada capa se comprime en GPU a medida que se carga, en formatos que van de FP8 e INT8 con ConvRot-256 hasta 3 bits por peso, FP4 nativo de Blackwell y variantes WxA16 en Triton.

El componente diferencial es la cobertura de hardware: los modos ConvRot y NVFP4 corren sobre el backend CUDA `comfy-kitchen` que ya viene incluido en Forge-Neo (sin necesidad de Triton ni bitsandbytes), desbloqueando TensorCores INT8 en RTX 20/30/40 y FP4 en RTX 50, mientras que los modos `w8a16-triton` y `w4a16-triton` ofrecen una ruta segura para GTX 16 sin TensorCores. Complementariamente, añade un selector compacto `LoRA Mode` con tres estrategias (Sync, Bypass y 16bit+) para aplicar LoRAs sobre pesos cuantizados sin pérdida sub-LSB de cuantización.

Es relevante ahora porque sustituye a la extensión anterior `sd-forge-neo-BetterLoRAforQuantized`, se integra sin editar el núcleo de Forge-Neo y cubre checkpoints Stable Diffusion, Flux, Anima, Moss-Image y Krea-2, además de convivir con la extensión hermana `sd-forge-neo-BetterGGUF`. Su licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Extensión de inferencia para SD WebUI Forge - Neo (no es un modelo; actúa sobre DiT/UNet, LoRAs y checkpoints Stable Diffusion, Flux, Anima, Moss-Image y Krea-2) |
| Parametros totales | no disponible (extensión, no modelo con pesos propios) |
| Parametros activos | no aplica |
| Longitud de contexto | no aplica |
| Tipos de cuantizacion | FP8 (`float8-e4m3fn`, `float8-e5m2`), INT8 per-channel + ConvRot-256, W6A8, W5A8, W4A8 y W3A8 agrupados + ConvRot-256, W4A4 ConvRot-256, NVFP4 (Blackwell E2M1), W8A16 y W4A16 en Triton (`gs=32`), `bnb-nf4` y `bnb-fp4` |
| Idiomas soportados | no disponibles (la interfaz y la documentación están en inglés y chino simplificado) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors BF16/FP16 (entrada); checkpoints GGUF y `.comfy_quant` se detectan y omiten; `.comfy_quant` como salida nativa cuantizada |

## Arquitectura y entrenamiento

No hay entrenamiento de un modelo neuronal: es una extensión de cuantización y gestión de LoRA. El flujo principal intercepta la carga de pesos BF16/FP16 y aplica cuantización en streaming capa por capa directamente en GPU, sin ficherose intermedias de conversión. El núcleo es la cuasi-rotación ConvRot-256 (rotación de canales de 256 muestras), que reduce la varianza de los pesos antes de cuantizarlos y permite representaciones agrupadas de 3 a 8 bits con estadísticas de activación en 8 bits (salvo W4A4). Los modos `nvfp4` aprovechan los TensorCores FP4 de Blackwell (SM ≥ 10.0) con cuantización bidimensional de activaciones; `int4-convrot` redirige automáticamente a `nvfp4` en SM 10++ y hace fallback en generaciones anteriores. Los modos Triton (`w8a16-triton` simétrico, `w4a16-triton` asimétrico con grupo `gs=32`) ejecutan dequantización en un único pase seguido de cuBLAS, sin `tl.dot` MMA, lo que evita la excepción `illegal instruction` en GTX 1650/1660.

En la parte de LoRA, el selector `LoRA Mode` sustituye los antiguos tres desplegables por uno solo con tres estrategias: `Sync LoRA` (fusión FP32 offline y recuantización en el formato nativo, promocionando GGUF a 16bit+), `Bypass LoRA` (deja intactos los pesos base en sus kernels cuantizados y evalúa el delta LoRA en espacio de activaciones mediante un `addmm_` fusionado sin asignación) y `16bit+ LoRA` (descuantiza la base a 16 bits y separa el delta del peso BF16, para DoRA, LoKr y LoHa). Las entradas antiguas de `config.json` con sufijos `(Synced LoRA)`, `(Bypassed LoRA)`, `(16-bit-up LoRA)` o `(fp16 LoRA)` se migran automáticamente al arrancar. Se omite también la doble cuantización sobre GGUF, FP8 y `.comfy_quant`.

## Capacidades

- Cuantización en streaming en la carga para checkpoints DiT/UNet BF16 y FP16, sin dependencias adicionales en los siete modos ConvRot y NVFP4 (backend `comfy-kitchen` CUDA incluido en Forge-Neo).
- Selección automática de modo recomendado según generación de GPU: RTX 50 Blackwell, RTX 20/30/40, GTX 16 sin TensorCores.
- Aprovechamiento de TensorCores INT8 nativos en SM 7.5 a 8.9 (2× de throughput frente a FP8 stock en RTX 20/30) y FP4 en SM 10.0.
- Ruta Triton sin MMA para GTX 16 (zero `bitsandbytes`, zero crashes por `illegal instruction`).
- Carga de checkpoints `bnb-nf4` y `bnb-fp4` heredados de bitsandbytes (streaming o pre-cuantizados).
- Tres modos de LoRA: fusión síncrona, bypass en espacio de activaciones y base desquantizada a 16 bits para adaptadores exóticos.
- Compatibilidad con LoRAs estándar y con DoRA, LoKr y LoHa en modo `16bit+ LoRA`.
- Interoperación con GGUF mediante `Automatic` (sin recuantizar) y con la extensión hermana `sd-forge-neo-BetterGGUF`.
- Migración automática de configuraciones antiguas de Forge.

## Casos de uso

- **Enrutado automático por hardware en granjas mixtas**: la tabla del autor indica qué modo usar en cada generación (por ejemplo, `w4a8-convrot` en RTX 20/30/40 o `nvfp4` en RTX 50), lo que permite desplegar el mismo flujo de trabajo en equipos heterogéneos fijando el modo por perfil de tarjeta.
- **Generación de imágenes en GPUs de consumo con VRAM reducida**: los modos `w5a8-convrot` (~0,72 B/parámetro) y `w3a8-convrot` (~0,48 B/parámetro) permiten cargar checkpoints DiT grandes en GPUs de 8 a 12 GB sin reconvertir pesos previamente.
- **Producción con checkpoints heredados cuantizados**: el modo `Automatic` detecta GGUF y `.comfy_quant` y los salta, de modo que los pipelines existentes no se ven afectados al instalar la extensión.
- **Aplicación de LoRAs sobre bases cuantizadas sin re-quantizar**: con `Bypass LoRA` el delta se calcula en espacio de activaciones con un `addmm_` fusionado, eliminando la pérdida sub-LSB y la truncación BF16, con velocidad cercana a la de una fusión síncrona.
- **Ajuste fino quirúrgico con adaptadores exóticos**: `16bit+ LoRA` desquantiza la base a 16 bits y separa el delta del peso BF16, adecuado para DoRA, LoKr, LoHa o LoRAs de bajo rango que no toleran la truncación.
- **Trabajo en tarjetas GTX 16 sin TensorCores**: los modos `w8a16-triton` y `w4a16-triton` evitan el uso de MMA en Triton y prescinden de bitsandbytes, permitiendo usar GTX 1650 y 1660 sin errores de instrucción ilegal.
- **Migración de instalaciones existentes**: las configuraciones con sufijos heredados (`(Synced LoRA)`, `(Bypassed LoRA)`, `(16-bit-up LoRA)`, `(fp16 LoRA)`) se traducen automáticamente a los nuevos modos al arrancar.

## Benchmarks y rendimiento

Los únicos datos publicados son la verificación del autor en una RTX 4070, sobre un bloque DiT FFN de 1024×3072 → 12288 en BF16:

| Formato | SNR frente a BF16 | Velocidad frente a `bnb-nf4` | Bypass / 16bit+ LoRA (cos_sim) |
|---|---|---|---|
| `w8a16-triton` (`gs=32`) | 44,0 dB (FP16: 45,4 dB) | ~1,0× (M pequeño: 1,86×) | 0,99999 / 0,99998 |
| `w4a8-convrot` (`gs=16`) | 22,7 dB | 1,65× más rápido (más rápido que BF16) | 0,99999 / 0,99988 |
| `w4a16-triton` (`gs=32`) | 21,6 dB | 1,06× | 0,99999 / 0,99997 |
| `bnb-nf4` (`gs=64`) | 20,0 dB | referencia | no disponible |

Otros datos del README: `w4a8-convrot` es 1,65× más rápido y tiene +2,7 dB de SNR respecto a `bnb-nf4`; `w4a16-triton` mejora +1,55 dB de SNR frente a `bnb-nf4`; `int8-convrot` se sitúa en el rango de ~34 a 46 dB sobre una base cuantizada (el eje del bloque inferior del README puede estar cortado en los datos proporcionados). El modo `w3a8-convrot` se detalla únicamente como opción de compresión extrema.

## Requisitos de hardware

- **VRAM estimada por modo**: FP8 ~1,00 B/parámetro; `int8-convrot` ~1,02 B/parámetro; `w6a8-convrot` ~0,85; `w5a8-convrot` ~0,72; `w4a8-convrot` ~0,60; `w3a8-convrot` ~0,48; `int4-convrot` y `nvfp4` ~0,56; `w8a16-triton` ~1,06; `w4a16-triton` ~0,625; `bnb-nf4`/`bnb-fp4` ~0,56.
- **GPU recomendadas**: RTX 50 Blackwell (SM ≥ 10,0) para `nvfp4` o cualquiera de los modos ConvRot; RTX 20/30/40 (SM 7,5 a 8,9) para `int8-convrot`, `w6a8-convrot`, `w5a8-convrot`, `w4a8-convrot` o `int4-convrot`; GTX 16 (SM 7,5) para `w8a16-triton`, `w4a16-triton` o `bnb-nf4`. El README no menciona A100, H100 ni requisitos de servidor.
- **GPUs de consumo**: los modos `w5a8-convrot` y `w3a8-convrot` están pensados para el rango de 8 a 12 GB; los resultados medidos corresponden a una RTX 4070.
- **Despliegue**: SD WebUI Forge - Neo con `comfy-kitchen` incluido; Triton y bitsandbytes son opcionales y la interfaz los oculta si no están instalados. Compatible con `sd-forge-neo-BetterGGUF`.
- **Latencia y throughput**: respecto a `bnb-nf4`, `w4a8-convrot` es 1,65× más rápido y `w4a16-triton` ronda 1,0–1,06×; `w8a16-triton` llega a 1,86× en lotes pequeños. No hay mediciones de latencia absoluta.

## Comparativa con modelos similares

| Herramienta | Enfoque | Formatos | Hardware destacado | Licencia | Estado |
|---|---|---|---|---|---|
| `sd-forge-neo-BetterQuant` (NekoPatsu) | Cuantización en streaming + modos LoRA | FP8, INT8, W6A8, W5A8, W4A8, W3A8, W4A4, NVFP4, W8A16, W4A16, BnB | GTX 16 a RTX 50; TensorCores INT8 y FP4 | Apache 2.0 | 0 descargas, 0 likes en Hugging Face |
| `sd-forge-neo-BetterLoRAforQuantized` (NekoPatsu) | Predecesora, solo gestión de LoRA sobre pesos cuantizados | no disponible | Cubre menos generaciones, según el autor | no disponible | Sustituida por BetterQuant |
| `sd-forge-neo-BetterGGUF` (NekoPatsu) | Carga de checkpoints GGUF | GGUF | no disponible | no disponible | Extensión hermana, se complementa con BetterQuant |
| Cuantización FP8 nativa de Forge | Conversión a FP8 stock | FP8 | RTX 40/50 | no disponible | Alternativa integrada; según el autor, menos precisa que ConvRot INT8/WxA8 en RTX 20/30 |

## Limitaciones y advertencias

- No es un modelo sino una extensión: no produce imágenes por sí misma y requiere una instalación de SD WebUI Forge - Neo con checkpoints DiT/UNet compatibles.
- No se ha publicado evaluación sobre benchmarks de imagen (FID, CLIP, etc.) ni comparativas de calidad percibida fuera del SNR del bloque FFN y la similitud coseno de LoRA; los datos de la RTX 4070 son del propio autor.
- Sin datos de idiomas, sesgos ni uso comercial específico más allá de la licencia Apache 2.0.
- El modelo está recién creado (0 descargas, 0 likes) y, aunque el README menciona verificación en RTX 4070 y sm 7.5 a 10.0, no hay pruebas independientes publicadas.
- `nvfp4` solo rinde en SM ≥ 10.0 y hace fallback en generaciones anteriores; `int4-convrot` se redirige a `nvfp4` en RTX 50, por lo que el comportamiento depende de la tarjeta.
- Los modos Triton y bitsandbytes son opcionales y desaparecen de la interfaz si no están instalados.
- Los checkpoints GGUF, FP8 y `.comfy_quant` se omiten automáticamente; la conversión de GGUF a otro formato no está soportada por esta extensión y debe hacerse con `sd-forge-neo-BetterGGUF`.
- El bloque inferior del README (`bnb-nf4 gs=64 20.0...`) aparece truncado en la información disponible; los valores SNN/R y velocidades de `bnb-nf4` además de su referencia no se pueden confirmar.

## Enlaces

- Hugging Face: https://huggingface.co/NekoPatsu/sd-forge-neo-BetterQuant
- Model card en chino simplificado (enlace citado en el README): ./README_zh.md
- Extensión predecesora: https://huggingface.co/NekoPatsu/sd-forge-neo-BetterLoRAforQuantized
- Extensión hermana: https://huggingface.co/NekoPatsu/sd-forge-neo-BetterGGUF
