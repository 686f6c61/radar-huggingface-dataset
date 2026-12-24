# NekoPatsu/sd-forge-neo-BetterLoRAforQuantized

## Resumen

`sd-forge-neo-BetterLoRAforQuantized` no es un modelo de lenguaje, sino una extensión de código para SD WebUI Forge - Neo que mejora la aplicación de LoRAs sobre checkpoints de difusión cuantizados. La publica el usuario NekoPatsu bajo licencia Apache 2.0 y se distribuye como un archivo ZIP de menos de 10 KiB que se extrae en el directorio `extensions/` de Forge-Neo, sin modificar el núcleo de la aplicación.

El problema que resuelve es doble. Por un lado, al fusionar LoRAs pequeños (por ejemplo, LoRAs Turbo con deltas de peso de en torno al 0,1 %) y recuantizar a INT8, se pierde precisión por debajo del bit menos significativo (paso de cuantización de aproximadamente el 0,88 %). Por otro, el `OnlineLoRAPatch` de Forge-Neo deconvierte los pesos cuantizados a bfloat16 en cada paso, lo que anula la aceleración de los Tensor Cores INT8 y, además, trunca alrededor del 71 % de los deltas de LoRA quirúrgicos debido a la mantisa de 7 bits de bfloat16 (paso del 0,78 %).

La extensión divide el manejo de LoRAs de `Diffusion in Low Bits` en tres modos explícitos (Synced LoRA, Bypassed LoRA y 16-bit-up LoRA) para checkpoints cuantizados en INT8 ConvRot, W6A8, W5A8, W4A8, W4A4, FP8, GGUF y BNB, así como para modelos BF16, con migración automática de configuraciones y presets heredados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (extension de software para SD WebUI Forge - Neo; no es un modelo neuronal) |
| Parametros totales | No disponible (no es un modelo) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 ConvRot, W6A8, W5A8, W4A8, W4A4, FP8 (float8-e4m3fn, float8-e5m2), GGUF, BNB (bnb-nf4, bnb-fp4), BF16 |
| Idiomas soportados | No disponible (documentacion en ingles y chino simplificado) |
| Licencia | Apache 2.0 |
| Formato de pesos | No aplica (archivo ZIP de extension Python, < 10 KiB) |

## Arquitectura y entrenamiento

No se trata de un modelo entrenado, sino de una extensión de inferencia escrita en Python que se integra en el flujo de carga de LoRAs de SD WebUI Forge - Neo. El componente principal es `scripts/better_lora_for_quantized.py`, que intercepta la gestión de LoRAs en el selector `Diffusion in Low Bits` sin editar el código del núcleo.

Los tres modos implementados son los siguientes. `Synced LoRA` realiza una fusión offline en FP32 y recuantiza en los pesos cuantizados nativos (`online_lora = False`). `Bypassed LoRA` mantiene los pesos base al 100 % en los kernels cuantizados nativos y calcula los LoRAs estándar en el espacio de activaciones mediante `y = QuantizedLinear(x, W_q) + scale * (x @ down.T) @ up.T`, con las matrices A/B cacheadas en GPU y sin copias por paso; para adaptadores DoRA, LoKr y LoHa hace un fallback automático a 16-bit-up con delta separado. `16-bit-up LoRA` deconvierte los pesos base a 16 bits y calcula los deltas separados de los pesos base BF16 (`F.linear(x, W_16) + delta`), lo que elimina el truncado de 7 bits de BF16 y evita el riesgo de desbordamiento de FP16.

La extensión también gestiona la migración automática de `config.json` heredados y de las etiquetas de preset existentes.

## Capacidades

- Aplicación de LoRAs sobre checkpoints cuantizados sin pérdida de precisión por debajo del LSB de INT8.
- Cálculo de LoRAs en espacio de activaciones con pesos base cuantizados intactos (modo Bypassed LoRA).
- Cálculo de LoRAs en 16 bits con deltas separados de los pesos base BF16 (modo 16-bit-up LoRA).
- Compatibilidad con adaptadores estándar y con adaptadores exóticos (DoRA, LoHa, LoKr, LyCORIS) mediante fallback automático.
- Compatibilidad con múltiples formatos de cuantización: INT8 ConvRot, W6A8, W5A8, W4A8, W4A4, FP8 (e4m3fn y e5m2), GGUF y BNB (nf4 y fp4).
- Migración automática de configuraciones y presets heredados.
- Integración sin edición del núcleo de Forge-Neo (instalación por extracción en `extensions/`).
- Nota del autor: en ComfyUI no se necesita la extensión porque ya existe el nodo integrado `Load LoRA (Bypass, Model Only)`.

## Casos de uso

- Generación de imágenes con checkpoints INT8 y LoRAs Turbo pequeños: el modo `Bypassed LoRA` evita tanto la pérdida sub-LSB de INT8 como el truncado de BF16, con un PSNR de 20,74 dB frente a los 15,49 dB del modo `fp16 LoRA` original en el benchmark del autor.
- Flujos de trabajo diarios en Forge-Neo con MOSS-Image, Anima o Krea-2 cuantizados: el modo `Bypassed LoRA` es el recomendado por el autor como opción por defecto para checkpoints `int-quality`, `int-balanced` e `int-compact`.
- Aplicación de LoRAs de estilo o de personaje sobre modelos cuantizados: el cálculo en espacio de activaciones conserva la fidelidad de los deltas sin deconverter los pesos base.
- Uso de adaptadores DoRA, LoHa, LoKr o LyCORIS sobre modelos cuantizados: el fallback automático a 16-bit-up con delta separado mantiene la precisión sin desbordamiento FP16.
- Inferencia con restricciones de VRAM: el modo `Synced LoRA` reduce el pico a 4,97 GiB en el benchmark del autor (RTX 4070, 1024×1024), frente a 9,41 GiB del merge BF16 estándar.
- Integración en pipelines de generación de imágenes que combinan checkpoints GGUF o BNB con LoRAs: el modo 16-bit-up LoRA cubre estos formatos y los checkpoints BF16 exactos.
- Evaluación comparativa de modos de LoRA en cuantización: los tres modos permiten medir el compromiso entre velocidad, VRAM y fidelidad (PSNR y similitud coseno latente) sobre el mismo checkpoint.

## Benchmarks y rendimiento

Datos publicados por el autor en el benchmark `MOSS-Image-Base int-balanced` + `HaDeS Faithful 8steps`, RTX 4070, resolución 1024×1024, sobre 4 escenas no vistas y comparados con la referencia `True Exact Math` (BF16 + Split-Delta, sin truncado de pesos BF16):

| Modo | Tiempo en caliente | VRAM pico | PSNR vs Exact | Latent Cos |
|---|---|---|---|---|
| Automatic (Bypassed LoRA) | 7,44 s | 5,15 GiB | 20,74 dB | 0,9222 |
| Automatic (16-bit-up LoRA) | 9,47 s | 5,25 GiB | 19,73 dB | 0,9156 |
| Automatic (Synced LoRA) | 5,75 s | 4,97 GiB | 19,21 dB | 0,8917 |
| Upstream Automatic (fp16 LoRA) | 10,37 s | 5,22 GiB | 15,49 dB | 0,7752 |
| Upstream BF16 + Standard Merge | 13,44 s | 9,41 GiB | 15,04 dB | 0,7596 |

El autor indica que en arquitecturas sin activaciones de entrada `situ` fusionadas, como Anima y Krea-2, el modo `Bypassed LoRA` funciona con una sobrecarga prácticamente nula frente a `Synced LoRA`. También señala una mejora de +4,24 dB del modo 16-bit-up frente al `fp16 LoRA` original, con mayor velocidad.

## Requisitos de hardware

- VRAM estimada: en el benchmark del autor, entre 4,97 GiB (Synced LoRA) y 5,25 GiB (16-bit-up LoRA) de pico para MOSS-Image-Base int-balanced a 1024×1024; el merge BF16 estándar requiere 9,41 GiB.
- GPU recomendadas: el benchmark se realizó en una RTX 4070; no se publican datos para A100, H100 ni otras GPU.
- Cabe en GPU de consumo: sí, según el benchmark en RTX 4070 con 5,15 GiB de pico en el modo Bypassed LoRA.
- Opciones de despliegue: SD WebUI Forge - Neo (instalación de la extensión en `extensions/`); en ComfyUI se usa el nodo integrado `Load LoRA (Bypass, Model Only)`.
- Latencia y throughput: tiempos en caliente de 5,75 s (Synced), 7,44 s (Bypassed) y 9,47 s (16-bit-up) por imagen a 1024×1024 en RTX 4070 según el benchmark del autor.

## Comparativa con modelos similares

| Opcion | Mecanismo | Tiempo (s) | VRAM pico (GiB) | PSNR (dB) | Licencia |
|---|---|---|---|---|---|
| Bypassed LoRA (esta extension) | LoRA en espacio de activaciones sobre kernels cuantizados | 7,44 | 5,15 | 20,74 | Apache 2.0 |
| 16-bit-up LoRA (esta extension) | Base en 16 bits con delta separado | 9,47 | 5,25 | 19,73 | Apache 2.0 |
| Synced LoRA (esta extension) | Fusion offline FP32 y recuantizacion | 5,75 | 4,97 | 19,21 | Apache 2.0 |
| Upstream Automatic (fp16 LoRA) de Forge-Neo | Deconversion a BF16 por paso con truncado | 10,37 | 5,22 | 15,49 | No disponible |
| Upstream BF16 + Standard Merge | Merge estandar en BF16 | 13,44 | 9,41 | 15,04 | No disponible |
| Nodo `Load LoRA (Bypass, Model Only)` de ComfyUI | Bypass de LoRA en espacio de activaciones | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- No es un modelo de IA: no genera texto, codigo ni imagenes por si mismo; solo modifica como se aplican LoRAs en Forge-Neo.
- La extension solo funciona con SD WebUI Forge - Neo; en ComfyUI el autor remite al nodo integrado y no se distribuye extension propia.
- El benchmark publicado corresponde a un unico checkpoint (MOSS-Image-Base int-balanced), una unica GPU (RTX 4070) y cuatro escenas; no hay datos para otros modelos, resoluciones o hardware.
- El modo `Synced LoRA` presenta deriva sub-LSB en LoRAs Turbo quirurgicos muy pequenos, segun el propio autor.
- El modo `Bypassed LoRA` hace fallback automatico a 16-bit-up para DoRA, LoKr y LoHa, con el coste de velocidad asociado.
- En arquitecturas sin activaciones `situ` fusionadas (Anima, Krea-2) la ventaja de velocidad de Bypassed LoRA frente a Synced LoRA es practicamente nula segun el autor.
- La licencia Apache 2.0 cubre la extension; los checkpoints y LoRAs sobre los que se aplique tienen sus propias licencias que deben verificarse por separado.
- El repositorio no incluye pesos ni codigo fuente descomprimido en la informacion disponible; el contenido se distribuye como ZIP de menos de 10 KiB.
- No hay datos publicados de sesgos, alucinacion ni idiomas porque no es un modelo de lenguaje.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/NekoPatsu/sd-forge-neo-BetterLoRAforQuantized
- Krea-2 Dynamic Quant (Raw & Turbo): https://huggingface.co/NekoPatsu/Krea-2-Dynamic-Quant
- MOSS-Image Dynamic Quant (Base & SFT): https://huggingface.co/NekoPatsu/MOSS-Image-Dynamic-Quant
- Anima Dynamic Quant V2 (2B & 2.9B): https://huggingface.co/NekoPatsu/Anima-Dynamic-Quant-ComfyUI
- Fast 2D Pixel Decoder (Wan2.1 / Qwen / Krea-2): https://huggingface.co/NekoPatsu/QwenVAE-to-PixelDecoder
