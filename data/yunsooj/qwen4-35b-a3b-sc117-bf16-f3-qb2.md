# yunsooJ/Qwen4-35B-A3B-SC117-BF16-F3-QB2

## Resumen

`yunsooJ/Qwen4-35B-A3B-SC117-BF16-F3-QB2` es un paquete de despliegue para Tenstorrent, no un modelo de pesos al uso: un contenedor `tt-model` v5.1 (esquema de manifiesto 5.1) que sirve una fusión sin pérdida de `Qwen/Qwen4-35B-A3B` en BF16 junto con dos adaptadores LoRA (abliteración P3 FP16 de SC117 y corrección multilingüe de LPFchan) y el cabezal especulativo DFlash2 de RadixArk, todo sobre hardware Tenstorrent Blackhole (QuietBox 2, 2x P300c, 4 ASIC, 480 núcleos Tensix, 128 GB GDDR6).

El interés del paquete es que mantiene rutas de 16 bits en las partes críticas (router y `lm_head` en BF16, activaciones de prefill en BFP8, densos en BFP8C de dos fases, expertos enrutados en BFP4C de cuatro offsets) y consigue encajar 1.052.672 tokens de contexto en 2.600/4.080 MiB por chip de GDDR6, con visión nativa de Qwen4 (ViT BF16 de 27 capas en CPU host, 3D M-RoPE) y caché de prefijos multiusuario en RAM host y NVMe.

Su relevancia es de nicho pero específica: permite ejecutar un MoE de 35B totales con contexto de 1M y visión sobre aceleradores Tenstorrent, fuera del ecosistema NVIDIA/ROCm, con perfiles conmutables para priorizar exactitud, velocidad o concurrencia (Batch=2). El repositorio de Hugging Face ocupa 0,3 GB porque los pesos no están incluidos en la imagen: se descargan en el primer arranque.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención híbrida: atención, GDN, QSA y expertos compartidos; visión ViT de 27 capas en BF16 (3D M-RoPE) |
| Parametros totales | 35B (según nomenclatura del modelo base Qwen4-35B-A3B) |
| Parametros activos | 3B (según nomenclatura A3B; no se detalla el reparto exacto) |
| Longitud de contexto | 1.052.672 tokens (1M) en perfil por defecto; perfil alternativo de 512k con Batch=2 |
| Tipos de cuantizacion | Router y `lm_head` BF16; activaciones de prefill BFP8; tensores densos BFP8C (HiFi2, 2 fases); expertos enrutados BFP4C (4 offsets); DFlash2 `hp`/`lm_head` BF16; KV en BFP8 (perfil `ctx-1m-b2-f7`) |
| Idiomas soportados | No disponible (el paquete incluye una LoRA de corrección multilingüe, pero no se listan idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | Contenedor OCI `tt-model` v5.1 con descarga de checkpoints HF (BF16 safetensors de `Qwen/Qwen4-35B-A3B`, LoRA GGUF FP16 `P3-LoRA-r2-F16.gguf`, LoRA Multilingual-Fix, DFlash2); overlay de expertos empaquetado en `/weight-cache` |

## Arquitectura y entrenamiento

El paquete parte de `Qwen/Qwen4-35B-A3B` (revisión `c06f0c19`), un MoE de 40 capas con 35B parámetros totales y 3B activos, que combina capas de atención con GDN (gated delta network), QSA y expertos compartidos. Sobre esa base se fusionan dos adaptadores: la LoRA de abliteración `Qwen4-35B-A3B-abliterated-P3-LoRA-r2-F16.gguf` de SC117 (65,87 MiB, rango 2 en FP16, revisión `4506910f`, SHA-256 `bd882a47`), aplicada a 78 proyecciones de escritura del residual stream con permutación inversa exacta de cabezas V en las 20 matrices `ssm_out`, y la LoRA `LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA` (Global v3.2, revisión `b34eb577`, 17,7 MiB) sobre `lm_head`. La fusión se hace en FP32 con un único redondeo a BF16, de modo que no hay doble cuantización de 3/4 bits en ningún tensor denso.

La innovación técnica está en el empaquetado para Tenstorrent: overlay de expertos BFP4C con 4 offsets óptimos por capa, empaquetado una sola vez (~2,5 minutos) y persistido en `/weight-cache`; decodificación especulativa con DFlash2 (`RadixArk/Qwen4-35B-A3B-Dflash2`, revisión `cb9d9b21`) en BF16; y visión nativa mediante un sidecar ViT en CPU host que no consume GDDR6. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento en un MoE de 35B con 3B activos, servido en BF16/BFP8.
- Procesamiento de imagen y texto (`pipeline_tag: image-text-to-text`): visión nativa de Qwen4 con ViT de 27 capas y 3D M-RoPE (T/H/W) para prompts con `image_url` en formato OpenAI.
- Contexto de hasta 1.052.672 tokens, con caché de prefijos multiusuario en 128 GiB de RAM host y 128 GiB de NVMe con LRU asíncrono.
- Cola de servicio con afinidad de prefijo, SJF y aging, `max_queue=64`, y telemetría `cached_tokens` compatible con OpenAI.
- Decodificación especulativa DFlash2 con cabezal BF16.
- Servidor HTTP propio en el puerto 20000 (o el siguiente libre) y perfiles conmutables: `ctx-1m-f3-dflash16` (por defecto), `ctx-1m-f3-dflash16-compact`, `ctx-1m-f3-strict-exact`, `ctx-1m-f7-extreme`, `ctx-512k-b2-f3` y `ctx-1m-b2-f7`.
- No se documenta soporte explícito de tool calling, function calling ni agentes multi-paso en la información disponible.

## Casos de uso

- Análisis de documentos extensos: con 1M de contexto se pueden cargar contratos, informes o repositorios completos en una sola petición, y la caché de prefijos en RAM/NVMe evita reprocesar el mismo documento en consultas sucesivas.
- Asistente multimodal sobre capturas y diagramas: la visión nativa con 3D M-RoPE permite enviar imágenes junto a texto en el mismo prompt OpenAI, útil para soporte técnico con capturas de pantalla o revisión de diagramas de arquitectura.
- Servicio multiusuario con prompts compartidos: la cola con afinidad de prefijo y SJF, junto con la caché de 128 GiB, está pensada para varios usuarios que reutilizan system prompts largos o el mismo corpus, reduciendo el coste de prefill.
- Evaluación de modelos abliterados: el paquete aplica la LoRA de abliteración P3 sobre 78 proyecciones y 20 matrices `ssm_out`, lo que permite estudiar el efecto de la abliteración en un MoE de 35B con rutas de precisión controladas.
- Corrección multilingüe de `lm_head`: la LoRA Global v3.2 sobre el cabezal de salida sirve para comparar la calidad multilingüe antes y después de la corrección sin tocar el resto de pesos.
- Despliegue en hardware no NVIDIA: el contenedor `tt serve` / `tt-model serve` permite servir el modelo en QuietBox 2 (2x P300c) con un solo comando, útil en entornos con aceleradores Tenstorrent y sin GPUs NVIDIA.
- Investigación de decodificación especulativa: DFlash2 en BF16 con `--lm-head bf16` permite medir el impacto de la especulación sobre un MoE de 35B en hardware Blackhole.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Los únicos datos de rendimiento son de despliegue: ocupación de 2.600/4.080 MiB por chip de GDDR6 con 1M de contexto (1.480 MiB de margen), empaquetado inicial de ~2,5 minutos, reinicios en caliente de ~15-20 segundos y compilación de kernels de varios minutos en el primer arranque.

## Requisitos de hardware

- Hardware objetivo: Tenstorrent QuietBox 2 (`p300x2`), con 2x P300c, 4 ASIC Blackhole, 480 núcleos Tensix y 128 GB GDDR6.
- VRAM/GDDR6: 2.600 MiB por chip en el perfil por defecto con 1M de contexto, sobre 4.080 MiB disponibles por chip.
- No es un paquete para GPU consumer (RTX 4090, etc.): la imagen OCI y los kernels están compilados para Tenstorrent Blackhole.
- Memoria host: 128 GiB de RAM para la caché de prefijos en el perfil completo; el perfil `ctx-1m-f3-dflash16-compact` está pensado para 64 GiB de RAM y 64 GiB de NVMe.
- Despliegue: `tt serve yunsooJ/Qwen4-35B-A3B-SC117-BF16-F3-QB2` (requiere Tenstorrent CLI y Docker) o `tt-model serve` sin el CLI; servidor HTTP en el puerto 20000.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `yunsooJ/Qwen4-35B-A3B-SC117-BF16-F3-QB2` | 35B totales / 3B activos | 1.052.672 tokens | Tenstorrent p300x2 (Blackhole) | apache-2.0 | Contenedor `tt-model` v5.1 en HF |
| `Qwen/Qwen4-35B-A3B` (base) | 35B totales / 3B activos | No disponible | GPU convencional | No disponible | Checkpoints BF16 en HF |
| `SC117/Qwen4-35B-A3B-abliterated-UD-GGUF` | 35B totales / 3B activos | No disponible | GPU/CPU vía GGUF | No disponible | GGUF en HF |
| `LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA` | LoRA sobre 35B-A3B | No disponible | Según modelo base | No disponible | LoRA en HF |

Los tres modelos comparables son las fuentes de las que se compone el paquete; no se dispone de datos de benchmarks para establecer diferencias de rendimiento entre ellos.

## Limitaciones y advertencias

- El paquete está atado a hardware Tenstorrent Blackhole y a la imagen `tt-model` v5.1: no se puede ejecutar en GPU NVIDIA, AMD ni en CPU convencional.
- Los pesos no están en la imagen (repo de 0,3 GB): el primer arranque descarga los checkpoints fijados por revisión y requiere acceso a Hugging Face y ~2,5 minutos de empaquetado.
- La LoRA de abliteración modifica 78 proyecciones del residual stream y 20 matrices `ssm_out`; el comportamiento resultante puede diferir del modelo base y no se documentan evaluaciones de seguridad ni de calidad tras la fusión.
- No se listan idiomas soportados ni se cuantifica la mejora de la LoRA multilingüe.
- No hay datos de benchmarks, latencia ni throughput, por lo que no se puede validar el rendimiento en producción.
- Riesgo de alucinación y sesgos: no documentados en la información disponible.
- La licencia apache-2.0 se declara para el paquete, pero no se detallan las licencias de los adaptadores LoRA ni del cabezal DFlash2 de terceros.
- El contexto de 1M depende del perfil y de la memoria disponible; el perfil `ctx-1m-b2-f7` con Batch=2 usa KV en BFP8, con menor precisión.
- La visión se ejecuta en un sidecar de CPU host (ViT BF16 de 27 capas), por lo que añade latencia de CPU y depende de que el host tenga recursos suficientes.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/yunsooJ/Qwen4-35B-A3B-SC117-BF16-F3-QB2
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- LoRA de abliteración (SC117): https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
- LoRA multilingüe (LPFchan): https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Cabezal especulativo DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Tenstorrent tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Tenstorrent CLI (prerrequisitos): https://github.com/tenstorrent/tt-cli/blob/main/docs/prerequisites.md
- tenstorrent/tt-lab: https://github.com/tenstorrent/tt-lab
- changh95/Qwen4-35B-A3B-p300x2: https://github.com/changh95/Qwen4-35B-A3B-p300x2
