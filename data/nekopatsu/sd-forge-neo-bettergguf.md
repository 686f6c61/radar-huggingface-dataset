# NekoPatsu/sd-forge-neo-BetterGGUF

## Resumen

sd-forge-neo-BetterGGUF es una extensión de código abierto para Stable Diffusion WebUI Forge - Neo (la versión mantenida de Forge para modelos de difusión) que acelera la inferencia con modelos de difusión y text encoders en formato GGUF. El proyecto lo publica NekoPatsu en Hugging Face bajo el identificador `NekoPatsu/sd-forge-neo-BetterGGUF` y actúa como parche externo sin modificar el núcleo de Forge, repackando capas cuantizadas a formatos nativos WxA8/WxA16 en Triton.

El problema que resuelve es doble. Por un lado, la dequantización de GGUF en PyTorch es lenta y no aprovecha Tensor Cores; la extensión reempaqueta las capas de ≤8 bits a formatos `comfy_kitchen` WxA8 (INT8) con una sola copia en VRAM y deja las capas de >8 bits en WxA16 sin cuantizar más. Por otro lado, corrige un fallo de formas (shape mismatch) que aparece al aplicar LoRA/LoKr/DoRA sobre text encoders GGUF (por ejemplo `Q6_K` 840 vs 1024 en Qwen3-0.6B o T5-XXL).

Es relevante porque, según los benchmarks que publica el autor en una RTX 4070 de 12 GB con Anima baseV10 a 1024×1024 y 20 pasos Euler, reduce el tiempo total de 11,64 s (stock Forge sobre `Q4_K`) a 8,53–8,79 s (modo Fast), con un pico de 2,01 GiB de VRAM frente a 4,07 GiB en BF16. No es un modelo de lenguaje ni una red neuronal entrenada: es una capa de software/infraestructura de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: extension de inferencia (plugin/kernel Triton) para Stable Diffusion WebUI Forge - Neo sobre modelos de difusion GGUF (UNet/DiT y text encoders) |
| Parametros totales | no disponible (no es un modelo unico; depende del checkpoint GGUF cargado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica) |
| Tipos de cuantizacion | GGUF de 1 a 8 bits (Q2_K, Q3_K, Q4_0, Q4_1, Q4_K, Q5_0, Q5_1, Q5_K, Q6_K, Q8_0, IQ1–IQ4 incl. IQ4_NL e IQ4_XS, MXFP4, TQ1–TQ2) y BF16/F16/F32; repack interno a W3A8/W4A8/W5A8/W6A8/W8A8 y dequant WxA16 en 12 formatos |
| Idiomas soportados | no disponible (no aplica al kernel; hereda los del modelo de difusion y text encoder cargados) |
| Licencia | no disponible en la informacion proporcionada |
| Formato de pesos | GGUF (entrada); repack interno a `comfy_kitchen` WxA8 y decodificadores Triton WxA16 |
| Plataforma objetivo | Stable Diffusion WebUI Forge - Neo |
| Requisitos de GPU | `sm_75+` (RTX 20/30/40/50); benchmark verificado en RTX 4070 12 GB |
| Modelos compatibles citados | Anima (baseV10), Flux, text encoders GGUF tipo Qwen3-0.6B y T5-XXL |
| Dependencias destacadas | Triton, comfy-kitchen; funciona sin `--enable-triton-backend` |

## Arquitectura y entrenamiento

No hay entrenamiento ni arquitectura de red propia: BetterGGUF es un plugin que intercepta la carga de pesos GGUF y aplica enrutado por capa según el ancho de bit original. Las capas de 1–2 bits (Q2_K, IQ1–IQ2, TQ1–TQ2) se repackean a W3A8, las de 3 bits a W4A8, las de 4 y 5 bits a W5A8 (las de 4 bits con +1 bit de headroom; las de 5 bits en proporción 1:1), las de 6 bits a W6A8 y las de 8 bits a W8A8 (INT8-ConvRot). Las capas de más de 8 bits (BF16/F16/F32) permanecen en WxA16 y nunca se cuantizan a la baja. Tras el repack, los pesos GGUF originales se trasladan a RAM de CPU, de modo que en VRAM solo queda una copia del tensor.

Hay además un umbral dependiente de la dimensión M: las capas de DiT con M ≥ 512 (compute-bound) usan WxA8 nativo de una sola copia, mientras que los text encoders GGUF (M = 1–256) y las capas `adaln` del DiT usan decodificadores Triton WxA16 de 12 formatos, que según el autor son entre 1,3× y 2,2× más rápidos a M pequeño y no requieren repack. El modo Compat (`All WxA16`) usa un kernel Triton unificado sin coste extra de VRAM y con igualdad bit a bit (MaxAbsDiff = 0,000000) en los 12 formatos GGUF, con un rendimiento de dequantización entre 1,9× y 17,8× superior a PyTorch. La justificación técnica que da el autor para no usar MMQ GGML directo `Q4_K × Q8_1` en Triton puro es que el stride de superbloque de 144 bytes (no potencia de dos) y el desempacado de escalas cada 32 elementos dentro del bucle K atascan las pipelines de TensorCore MMA, resultando en 0,72 it/s frente a 2,44–2,51 it/s del repack WxA8.

El plugin también modifica `ModelPatcher.add_patches` para promover las claves `ParameterGGUF` a `online_mode=True` al aplicar LoRA/LoKr/DoRA sobre text encoders GGUF, aunque el UNet principal esté en modo `Synced` o `BF16`. Se recomienda combinarlo con `sd-forge-neo-BetterLoRAforQuantized` (modo Bypassed LoRA) para mantener activos los kernels WxA8 nativos con LoRAs apiladas.

## Capacidades

- Aceleración de inferencia de modelos de difusión GGUF dentro de Stable Diffusion WebUI Forge - Neo, sin editar el núcleo.
- Repack automático por ancho de bit a formatos WxA8 nativos de Tensor Core con disciplina de una sola copia en VRAM.
- Decodificación WxA16 bit-exacta en Triton para 12 formatos GGUF (Q2_K, Q3_K, Q4_K, Q5_K, Q6_K, IQ4_XS, Q4_0, Q4_1, Q5_0, Q5_1, Q8_0, IQ4_NL).
- Enrutado por dimensión M: WxA8 para capas con M ≥ 512 y WxA16 para M bajo.
- Corrección automática de errores de forma de LoRA/LoKr/DoRA sobre text encoders GGUF (caso citado: Q6_K 840 vs 1024 en Qwen3-0.6B y T5-XXL).
- Controles en la interfaz: activar/desactivar BetterGGUF, modo de aceleración (Fast / Compat / Off), reserva mínima de VRAM libre (por defecto 1024 MiB), restaurar GGUF tras la generación, registro de estadísticas en consola, limpiar/restaurar GGUF ahora y refrescar estadísticas.
- Compatibilidad declarada con Anima y Flux y con text encoders GGUF; funcionamiento sin el flag `--enable-triton-backend`.

## Casos de uso

- Generación de imágenes en GPUs de gama media con modelos GGUF: en una RTX 4070 12 GB con Anima baseV10 a 1024×1024 y 20 pasos, el modo Fast baja de 11,64 s a 8,53–8,79 s frente a stock Forge sobre Q4_K, con 2,01 GiB de pico de VRAM. Es adecuado porque el repack mantiene solo una copia en VRAM y evita penalizaciones de banda de memoria.
- LoRAs apiladas sobre checkpoints cuantizados: combinado con `sd-forge-neo-BetterLoRAforQuantized` en modo Bypassed LoRA, mantiene los kernels WxA8 activos; en el caso Q4_K + LoRA Reduce de 13,22 s (stock) a 10,44 s. Resulta útil cuando se itera estilos con varias LoRAs.
- Text encoders GGUF con LoRA en Flux o Qwen/T5: la promoción automática a `online_mode=True` evita los crashes de forma (Q6_K 840 vs 1024) que aparecen con TE GGUF; se usa al cargar T5-XXL o Qwen3-0.6B cuantizado.
- Pipelines de generación por lotes o atendidas con presupuesto de VRAM: el control de reserva mínima (1024 MiB) y la restauración de pesos GGUF tras la generación permiten convivir con otras cargas en la misma GPU.
- Despliegue en nodos con RTX 20/30 (`sm_75+`): los kernels Triton no requieren compilación C++ ni bloqueo a ABI de CUDA/PyTorch, lo que simplifica el mantenimiento del entorno en máquinas heterogéneas.
- Flujos donde prima la fidelidad bit a bit: el modo Compat (`All WxA16`) da MaxAbsDiff 0 y PSNR frente a BF16 de 15,84 dB, idéntico a stock Forge, a cambio de 10,62 s (1,89 it/s).
- Investigación comparativa de cuantizaciones: los modos Fast/Compat/Off permiten aislar el efecto del repack frente a MMQ GGML (que rinde 32,19 s con 21,79 dB de PSNR respecto a stock Q4_K, frente a 17,04 dB del modo Fast).

## Benchmarks y rendimiento

Datos publicados por el autor, RTX 4070 12 GB, Anima baseV10, 1024×1024, 20 pasos Euler:

| Configuracion | 20 pasos total | Velocidad estable | VRAM pico | PSNR vs BF16 | PSNR vs stock Q4_K (LatCos) |
|---|---:|---:|---:|---:|---:|
| BF16 nativo (`anima_baseV10.safetensors`) | 10,73 s | 1,91 it/s | 4,07 GiB | referencia | no disponible |
| Q4_K — stock Forge (Off) | 11,64 s | 1,72 it/s | 1,85 GiB | 15,84 dB | ∞ (1,00000) |
| Q4_K — Compat (`All WxA16` Triton) | 10,62 s | 1,89 it/s | 1,85 GiB | 15,84 dB (bit-exact) | ∞ (1,00000) |
| Q4_K — MMQ GGML directo (`Q4_K × Q8_1` Triton) | 32,19 s | 0,72 it/s | 2,08 GiB | 15,59 dB | 21,79 dB (0,97799) |
| Q4_K — Fast (≤8-bit WxA8, 1 copia) | 8,53–8,79 s (en caliente ~8,0 s) | 2,44–2,51 it/s | 2,01 GiB | 14,67 dB | 17,04 dB (0,91428) |
| Q4_K + LoRA — stock Forge | 13,22 s | 1,52 it/s | 1,85 GiB | 12,86 dB | no disponible |
| Q4_K + LoRA — Fast + Bypassed LoRA | 10,44 s | 2,03 it/s | 2,14 GiB | 12,52 dB | no disponible |
| IQ4_XS + LoRA — Fast + Bypassed LoRA | 10,37 s | 2,06 it/s | 2,14 GiB | 14,11 dB | no disponible |

Datos de fidelidad del repack citados en la model card: Q4_K a W5A8 con coseno 0,9991; Q3_K a W4A8 con 0,9973; Q6_K a W6A8 con 0,9997; Q8_0 a W8A8 con 0,99991. No se publican benchmarks de dequantización en cifras absolutas más allá del rango 1,9×–17,8× frente a PyTorch y 1,3×–2,0× (mencionado como 1,3×–2,2×) en M bajo, ni resultados frente a Difusores fuera de este equipo de prueba.

## Requisitos de hardware

- GPU con `sm_75` o superior: RTX 20/30/40/50. El benchmark de referencia se hizo en una RTX 4070 de 12 GB.
- VRAM estimada en el caso medido (Anima baseV10, 1024×1024): 2,01 GiB de pico en Fast con Q4_K; 1,85 GiB en Compat/stock; 4,07 GiB en BF16; 2,14 GiB con LoRA activa. Cabe holgadamente en GPUs de consumo de 8 GB o más, y en 6 GB con el modo Compat; no se publican medidas para esos tamaños.
- Reserva mínima configurable de VRAM libre: 1024 MiB por defecto.
- El repack mueve los pesos GGUF originales a RAM de CPU: es necesario disponer de RAM del sistema suficiente para mantener el checkpoint GGUF mientras se genera (cifra no publicada).
- Opciones de despliegue: Stable Diffusion WebUI Forge - Neo, instalación desde la interfaz de extensiones (Extensiones → Instalar desde URL) o clonando el repositorio en la carpeta `extensions`; reinicio de la interfaz tras instalar. Funciona sin `--enable-triton-backend`.
- Latencia y rendimiento: 2,44–2,51 it/s estables en Fast con Q4_K (20 pasos en 8,53–8,79 s, ~8,0 s en caliente) frente a 1,72 it/s del stock.

## Comparativa con modelos similares

No hay alternativas publicadas con datos comparables en la información disponible; la comparación se hace contra modos de ejecución del propio stack:

| Modo / stack | 20 pasos | it/s | VRAM pico | Fidelidad | Repack / compilacion |
|---|---:|---:|---:|---|---|
| Stock Forge (Off) | 11,64 s | 1,72 | 1,85 GiB | referencia | no |
| Compat (`All WxA16` Triton) | 10,62 s | 1,89 | 1,85 GiB | bit-exacta (MaxAbsDiff 0) | no |
| Fast (≤8-bit WxA8) | 8,53–8,79 s | 2,44–2,51 | 2,01 GiB | cos 0,9991 en Q4_K | sí (una vez por carga) |
| MMQ GGML directo (`Q4_K × Q8_1` Triton) | 32,19 s | 0,72 | 2,08 GiB | 17,04 dB (LatCos) | no |
| BF16 nativo (sin GGUF) | 10,73 s | 1,91 | 4,07 GiB | referencia | no |

Enlace relacionado del mismo autor, `sd-forge-neo-BetterLoRAforQuantized`, para el que no se dispone de especificaciones independientes más allá de su mención en la model card.

## Limitaciones y advertencias

- Licencia no disponible en la información proporcionada: no se puede confirmar que el uso comercial esté permitido. Verificar el fichero de licencia del repositorio antes de integrarlo en producción.
- Solo es válido dentro de Stable Diffusion WebUI Forge - Neo y over extensions que llamen a `ModelPatcher.add_patches`; no es un kernel independiente ni soporta otros frontends (ComfyUI, Automatic1111 clásico, etc.) sin trabajo adicional.
- El modo Fast no es bit-exacto: en Q4_K con Anima el PSNR frente a BF16 cae de 15,84 dB a 14,67 dB y la similitud latente frente a stock baja a 0,91428. Si se necesita fidelidad exacta, hay que usar Compat (`All WxA16`).
- El enrutado por umbral M ≥ 512 asume modelos DiT con capas de ese tamaño; en arquitecturas con dimensiones M distintas el reparto entre WxA8 y WxA16 puede no ser el óptimo. No hay datos publicados al respecto.
- El repack inicial consume tiempo y requiere RAM de CPU mientras se conservan los tensores GGUF; el coste se paga en la primera carga y no se ha publicado el tiempo exacto.
- Las cifras de rendimiento proceden de una única configuración (RTX 4070 12 GB, Anima baseV10, 1024×1024, 20 pasos Euler); no hay datos para Flux ni para otros GPUs más allá del rango `sm_75+`.
- El proyecto tiene 0 descargas y 1 like en el momento de la consulta y se creó el 2026-12-26, con última actualización el mismo día: es una publicación nueva y sin historial de uso en producción.
- No se publican datos sobre sesgos de los modelos de difusión subyacentes; cualquier riesgo de sesgo o alucinación visual proviene del checkpoint GGUF original, no de la extensión.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/NekoPatsu/sd-forge-neo-BetterGGUF
- Version en chino de la model card (referenciada como `./README_zh.md`): https://huggingface.co/NekoPatsu/sd-forge-neo-BetterGGUF/blob/main/README_zh.md
- Extensión relacionada del autor: https://huggingface.co/NekoPatsu/sd-forge-neo-BetterLoRAforQuantized
- Paper, blog, demo o repositorio adicional: no disponible en la informacion proporcionada.
