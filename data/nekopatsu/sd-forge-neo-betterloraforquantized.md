# NekoPatsu/sd-forge-neo-BetterLoRAforQuantized

## Resumen

sd-forge-neo-BetterLoRAforQuantized es una extensión para SD WebUI Forge - Neo, no un modelo de lenguaje generativo. La desarrolla el usuario NekoPatsu y se publica en Hugging Face bajo licencia Apache 2.0 el 23 de diciembre de 2026 (actualizada el 26 de diciembre de 2026). Su propósito es resolver dos pérdidas de precisión que aparecen al aplicar LoRAs sobre checkpoints cuantizados de difusión: la pérdida sub-LSB al fusionar y recuantizar en INT8, y la truncación de pesos en BF16 que introduce el parcheo online de LoRAs de Forge-Neo.

La extensión divide el tratamiento de LoRAs de "Diffusion in Low Bits" en tres modos explícitos: Synced LoRA (fusión offline en FP32 y recuantización), Bypassed LoRA (manto de pesos nativo cuantizado con cálculo del delta de LoRA en espacio de activaciones) y 16-bit-up LoRA (decuantización a 16 bits con delta separado del peso base). Cubre los cinco backends lineales de Forge-Neo (MixedPrecisionOps, ForgeOperations, ForgeOperationsFP8, ForgeOperationsBNB4bits y ForgeOperationsGGUF) y soporta cuantizaciones INT8 ConvRot, W6A8, W5A8, W4A8, W3A8, W4A4, FP8, MXFP8, NVFP4, BNB-NF4 y GGUF.

Es relevante ahora porque la cuantización agresiva de checkpoints de difusión (MOSS-Image, Anima, Krea-2, Flux.1d, Qwen-Image, Z-Image) se ha vuelto común para reducir VRAM, y las LoRAs quirúrgicas (Turbo, distill, estilo, personaje) requieren precisión que los flujos estándar de Forge-Neo no preservan. El paquete distribuido es un ZIP de menos de 10 KiB con la extensión, sin pesos de modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: extensión de software para SD WebUI Forge - Neo (no es un modelo) |
| Parametros totales | No disponible (no es un modelo) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 ConvRot, W6A8, W5A8, W4A8, W3A8, W4A4, SVDQ/SmoothQuant, FP8, MXFP8, NVFP4, BNB-NF4, BNB-FP4, GGUF, GGUF-NVFP4, BF16, FP16 |
| Idiomas soportados | No disponible (documentación en inglés y chino simplificado) |
| Licencia | Apache 2.0 |
| Formato de pesos | No aplica: paquete ZIP con código de extensión (< 10 KiB); no incluye pesos |

## Arquitectura y entrenamiento

No es un modelo entrenado, por lo que no hay datos de entrenamiento ni proceso de RLHF/DPO. La extensión implementa tres estrategias de aplicación de LoRA sobre pesos cuantizados:

- **Synced LoRA**: fusiona el delta de LoRA offline en FP32 sobre los pesos decuantizados, recuantiza y usa `online_lora = False`. Es el modo más rápido, pero pierde precisión sub-LSB con LoRAs de delta pequeño (por ejemplo, LoRAs Turbo con deltas de peso del ~0,1 %) cuando el paso de cuantización INT8 es del ~0,88 %.
- **Bypassed LoRA**: mantiene los pesos base en su kernel cuantizado nativo (`INT8 ConvRot`, `W6A8`, `W4A8`, `FP8`, `GGUF`, `BNB`) y calcula el delta de LoRA en el espacio de activaciones mediante `y = QuantizedLinear(x, W_q) + scale * (x @ down.T) @ up.T`, con las matrices A/B cacheadas en GPU y sin copias por paso. Elimina la pérdida sub-LSB de INT8 y evita la truncación a BF16 en pesos. Para adaptadores exóticos (DoRA, LoKr, LoHa) cae automáticamente a split-delta en 16 bits.
- **16-bit-up LoRA**: decuantiza los pesos base a 16 bits y mantiene el delta de LoRA separado del peso base en BF16 (`F.linear(x, W_16) + delta`), con lo que evita la truncación de mantisa de 7 bits de BF16 (paso del 0,78 %, que según el autor trunca ~71 % de los deltas quirúrgicos). Aporta +4,24 dB frente al `fp16 LoRA` de serie, según el autor.

La versión 2.1 añade `addmm_` sin asignaciones temporales y fusión horizontal multi-LoRA (3,52× más rápido con tres LoRAs apiladas: 0,174 ms a 0,050 ms), soporte completo de capas fusionadas de Flux.1d (3,1× más rápido y hasta 3,5 GB menos de VRAM), cobertura de los cinco backends lineales de Forge-Neo (incluidos `MixedPrecisionOps.Linear`, `ForgeOperationsFP8.Linear`, `ForgeOperationsBNB4bits.Linear` y `ForgeOperationsGGUF.Linear`), desbloqueo de `smooth_factor` en el modo Bypassed y caché de `delta_w_16` en FP32 para DoRA/LoKr/LoHa (9,7×–9,9× más rápido) con desalojo cuando se eliminan LoRAs.

## Capacidades

- Aplicación de LoRA sobre checkpoints cuantizados de difusión en SD WebUI Forge - Neo sin editar el núcleo (`Zero-core-edit`).
- Tres modos seleccionables por dtype de almacenamiento (`Automatic`, `float8-e4m3fn`, `float8-e5m2`, `bnb-nf4`, `bnb-fp4`): Synced, Bypassed, 16-bit-up.
- Migración automática de `config.json` y etiquetas de presets heredados al nuevo esquema de tres modos.
- Soporte de adaptadores estándar LoRA en modo Bypassed y de adaptadores exóticos (DoRA, LoKr, LoHa, LyCORIS) mediante split-delta 16-bit-up.
- Apilado multi-LoRA con fusión horizontal y escalas escalares pre-horneadas en FP32.
- Integración con `sd-forge-gguf-boost` para habilitar la caché de FP8 TensorCore en modo Bypassed y decuantización Triton de 12 formatos en 16-bit-up.
- Soporte específico de checkpoints Flux.1d en formato Diffusers, incluidos `dim=0` (QKV, linear1) y `dim=1` (SingleStreamBlock.linear2).
- Evaluación de LoRAs `linear2` con slicing de entrada (`15360 → 3072`) en espacio de rango bajo.
- Compatibilidad declarada con MOSS-Image, Anima y Krea-2, además de Flux.1d, FLUX.2, Qwen-Image y Z-Image en BF16.
- No aplica modelado generativo propio: la extensión modifica cómo se aplican adaptadores sobre checkpoints existentes.

## Casos de uso

- Generación de imágenes con checkpoints INT8 ConvRot y LoRAs Turbo: usar Bypassed LoRA mantiene los kernels INT8 nativos y evita la pérdida sub-LSB del paso INT8 (~0,88 %), con lo que las LoRAs de delta pequeño (~0,1 %) no se degradan.
- Pipelines de alta resolución con varias LoRAs apiladas: la fusión horizontal multi-LoRA y `addmm_` sin asignaciones reducen el tiempo del kernel bypass a 0,050 ms con tres LoRAs apiladas, útil en generación en lote con Turbo, estilo y personaje simultáneamente.
- Despliegue en GPU de consumo con cuantización agresiva: en una RTX 4070 de 12 GB, el modo Bypassed con MOSS-Image-Base int-balanced a 1024×1024 consume 5,15 GiB de VRAM y 7,44 s por imagen (con HaDeS Faithful 8 step), frente a 5,25 GiB y 9,47 s del modo 16-bit-up.
- Flux.1d en formato Diffusers con LoRAs de capas fusionadas: el slicing de `linear2` en espacio de rango bajo evita cachear la matriz completa, con 3,1× de aceleración (0,91 ms frente a 2,81 ms) y hasta 3,5 GB menos de VRAM.
- Inferencia con FP8 y activaciones con valores atípicos: en `ForgeOperationsFP8.Linear` la extensión precalcula intermedios LoRA compactos `[N, R]` antes del `clamp(..., out=input)` in-place de `fp8_linear`, con lo que las activaciones atípicas no corrompen la rama LoRA.
- Despliegue con checkpoints GGUF o BNB-NF4/FP4: el modo 16-bit-up cubre GGUF y NF4 con split-delta, y la sinergia con `sd-forge-gguf-boost` habilita FP8 TensorCore Cache en Bypassed.
- Uso de adaptadores LyCORIS (DoRA, LoKr, LoHa): la extensión cachea `delta_w_16` calculado en FP32 con 9,7×–9,9× de aceleración frente al cálculo por paso, con desalojo sin fugas al retirar LoRAs.
- Evaluación comparativa de fidelidad de LoRA: los datos PSNR y similitud latente frente a una referencia matemática exacta (BF16 + Split-Delta) permiten comparar modos de aplicación en un mismo hardware.

## Benchmarks y rendimiento

Los datos disponibles provienen del autor, medidos en una RTX 4070 de 12 GB con BF16 y sobre MOSS-Image-Base int-balanced más la LoRA HaDeS Faithful de 8 pasos a 1024×1024, en 4 escenas no vistas. La referencia es el cálculo exacto BF16 + Split-Delta, sin truncación de pesos BF16.

| Modo | Tiempo en caliente | VRAM pico | PSNR frente a exacto | Cos. latente |
|---|---|---|---|---|
| Automatic (Bypassed LoRA) | 7,44 s | 5,15 GiB | 20,74 dB | 0,9222 |
| Automatic (16-bit-up LoRA) | 9,47 s | 5,25 GiB | 19,73 dB | 0,9156 |
| Automatic (Synced LoRA) | 5,75 s | 4,9 GiB (dato truncado en la model card) | no disponible | no disponible |

Datos adicionales declarados por el autor:

| Escenario | Métrica | Valor |
|---|---|---|
| Kernel bypass con 3 LoRAs apiladas | Latencia | 0,174 ms a 0,050 ms (3,52×) |
| LoRA `linear2` de Flux.1d (15360 → 3072) | Latencia | 0,91 ms frente a 2,81 ms (3,1×) |
| LoRA `linear2` de Flux.1d | Ahorro de VRAM | Hasta 3,5 GB |
| Adaptadores DoRA/LoKr/LoHa | Aceleración | 9,7×–9,9× |
| 16-bit-up frente a `fp16 LoRA` de serie | Ganancia de calidad | +4,24 dB |

Nota: PSNR y similitud de latente miden fidelidad frente a la referencia exacta, no calidad absoluta de imagen. Los tiempos del modo Synced corresponden a un valor de VRAM de 4,9 GiB cuyo dígito final aparece truncado en la model card.

## Requisitos de hardware

- VRAM estimada: no está tabulada de forma general. Las mediciones publicadas indican 5,15 GiB (Bypassed) y 5,25 GiB (16-bit-up) con MOSS-Image-Base int-balanced a 1024×1024 en una RTX 4070 de 12 GB; el modo Synced usa ligeramente menos (4,9 GiB, dato truncado).
- GPU recomendadas: RTX 4070 de 12 GB (hardware de referencia del autor). El soporte de Tensor Cores INT8 y FP8 es relevante para los modos Bypassed y FP8; no se publican pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, con al menos 12 GB de VRAM en el caso medido. No se especifican requisitos mínimos para cuantizaciones más agresivas (W4A8, W4A4, BNB-NF4).
- Opciones de despliegue: SD WebUI Forge - Neo como entorno anfitrión, con la extensión colocada en `extensions/sd-forge-neo-BetterLoRAforQuantized/`. Integración opcional con `sd-forge-gguf-boost`. No aplica vLLM, llama.cpp ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: 7,44 s por imagen a 1024×1024 con 8 pasos en modo Bypassed y 9,47 s en 16-bit-up, sobre RTX 4070 de 12 GB y MOSS-Image-Base int-balanced.
- SO y dependencias: no disponibles.

## Comparativa con modelos similares

| Sistema | Tipo | Modos de LoRA sobre cuantizado | Cuantizaciones cubiertas | Licencia | Estado |
|---|---|---|---|---|---|
| sd-forge-neo-BetterLoRAforQuantized | Extensión para Forge-Neo | Synced, Bypassed, 16-bit-up | INT8 ConvRot, W6A8, W5A8, W4A8, W3A8, W4A4, FP8, MXFP8, NVFP4, BNB-NF4/FP4, GGUF, BF16/FP16 | Apache 2.0 | Publicada en Hugging Face, 1 like, 0 descargas |
| `OnlineLoRAPatch` y `fp16 LoRA` de serie en Forge-Neo | Funcionalidad nativa | Online (decuantiza a BF16 por paso) y fusión FP16 | INT8 y FP8 en configuraciones de Forge-Neo | La del propio proyecto Forge-Neo | Integrado en el núcleo |
| `sd-forge-gguf-boost` | Extensión complementaria | No aplica | GGUF, GGUF-NVFP4 | No disponible | Citado en la model card como sinérgico |
| Bibliotecas de inferencia para LLM cuantizados (llama.cpp, vLLM) | Motor de inferencia | No aplica | GGUF, AWQ, GPTQ, FP8 | No disponible | No aplicable al caso de uso |

No hay comparativas contra otras extensiones de manejo de LoRA en forja de difusión distintas de las funcionalidades nativas del propio Forge-Neo.

## Limitaciones y advertencias

- El paquete pesa menos de 10 KiB y contiene solo el código de la extensión; no incluye pesos de modelo, por lo que su utilidad depende de un checkpoint de difusión y de Forge-Neo instalados por separado.
- Los benchmarks son del propio autor, en una única GPU (RTX 4070 de 12 GB) y sobre un caso concreto (MOSS-Image-Base int-balanced con HaDeS Faithful 8 step); no hay validación independiente ni replicación en otras GPU o checkpoints.
- El dato de VRAM del modo Synced aparece truncado en la model card (4,9 GiB), de modo que no se puede citar con precisión.
- Los modos Bypassed y 16-bit-up requieren kernels nativos de cuantización disponibles (INT8, FP8 TensorCore, BNB 4 bits, GGUF); en hardware sin soporte Tensor Core o sin los kernels correspondientes el beneficio de velocidad puede no materializarse.
- Los adaptadores exóticos (DoRA, LoKr, LoHa, LyCORIS) no usan la ruta Bypassed y caen a split-delta 16-bit-up, con mayor consumo de memoria.
- El soporte de `MixedPrecisionOps.Linear` incluye entradas pre-cacheadas en `_MP_OPS_CACHE`, detalle específico de implementación de Forge-Neo que puede divergir en versiones futuras.
- La extensión declara `Zero-core-edit`, pero depende de las interfaces internas de Forge-Neo (`MixedPrecisionOps`, `ForgeOperations`, `ForgeOperationsFP8`, `ForgeOperationsBNB4bits`, `ForgeOperationsGGUF`); un cambio de API en el núcleo puede romperla.
- No se documentan requisitos de sistema operativo, versiones de Python, PyTorch, Triton ni CUDA.
- La licencia Apache 2.0 permite uso comercial, pero no se detallan cláusulas sobre redistribución de los checkpoints cuantizados con los que se combine la extensión.
- Al aplicarse sobre modelos de difusión, persisten los sesgos y riesgos del checkpoint subyacente y de las LoRAs empleadas; la extensión no los atenúa.
- El soporte multilingüe no aplica al ser una extensión de software.

## Enlaces

- Hugging Face: https://huggingface.co/NekoPatsu/sd-forge-neo-BetterLoRAforQuantized
- Model card en chino simplificado: ./README_zh.md (ruta relativa dentro del repositorio)
- Repositorio descargable: `sd-forge-neo-BetterLoRAforQuantized.zip` (incluido en la model card)
- Extensión sinérgica citada: `sd-forge-gguf-boost` (no se proporciona URL)
- No se proporcionan enlaces a papers, blogs, demos ni repositorios adicionales en la información disponible.
