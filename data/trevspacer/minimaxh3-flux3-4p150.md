# TrevSpacer/Minimaxh3-Flux3-4p150

## Resumen

TrevSpacer/Minimaxh3-Flux3-4p150 es un paquete de despliegue y pesos publicado en Hugging Face por el desarrollador TrevSpacer, orientado a ejecutar una familia de modelos generativos (MiniMax-H3 en sus variantes de imagen y vídeo, junto con FLUX 3 Klein y Qwen3-VL-32B como codificador) sobre un mesh de cuatro aceleradores Tenstorrent Blackhole P150. El repositorio se presenta como un "motor unificado 4x P150 K4 Mesh" con dos pilas seleccionables sobre un único `MeshDevice(1,4)`: una pila H3 (imagen y vídeo MiniMax-H3, más Qwen3-VL-32B compartido y VAEs de imagen y vídeo) y una pila de vídeo más FLUX 3.

El modelo base declarado es Comfy-Org/MiniMax-H3 y MiniMaxAI/MiniMax-H3, con etiquetas que apuntan a generación texto-a-imagen, texto-a-vídeo e imagen-a-vídeo, atención dispersa y decodificación especulativa. La relevancia actual reside en que se trata de una integración de inferencia sobre hardware no convencional (Tenstorrent, no GPU NVIDIA), con gestión de memoria por tarjeta, colas multi-tenant y conmutación de pilas en caliente.

El repositorio de Hugging Face figura con tamaño 0.0 GB, 0 descargas y 0 likes, y no incluye información sobre parámetros, contexto ni idiomas. La mayor parte de los datos técnicos disponibles proviene de la model card y de las notas de versión del repositorio de GitHub asociado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (la model card cita atención dispersa y decodificación especulativa; el modelo base es MiniMax-H3) |
| Parametros totales | no disponible (se mencionan componentes concretos: Qwen3-VL-32B como codificador, FLUX 3 Image Klein 5.6B, Qwen3.5 9B EAGLE-2 MTP, VAE de vídeo de 36 capas y VAE de imagen de 24 capas) |
| Parametros activos | no disponible |
| Longitud de contexto | 16.384 tokens en la caché KV de prefijo de Qwen3-VL (dato de la model card) |
| Tipos de cuantizacion | no disponible (se mencionan precisiones HiFi4 y BF16 en el DiT y los VAE, no cuantizaciones del modelo base) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (la model card menciona safetensors en cachés NVMe y flatbuffers de tt-metal) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna de MiniMax-H3 ni el proceso de entrenamiento del modelo base. La model card del repositorio de TrevSpacer se centra en la pila de inferencia: un mesh de cuatro aceleradores Tenstorrent Blackhole P150 (`MeshDevice(1,4)`, `FABRIC_1D_RING`, `num_links=2`, paquetes de 4352 B, TDP de 150 W), con dos configuraciones seleccionables. La pila `h3image` co-aloja MiniMax-H3-Image (hasta 16 referencias, 4–16 MP), MiniMax-H3-Video (`fl2va`/`ref2va`), un Qwen3-VL-32B compartido con paralelismo tensorial TP=4, un VAE de vídeo de 36 capas con DP=4 y un VAE de imagen de 24 capas con DP=4. La pila `flux3` co-aloja MiniMax-H3-Video, Qwen3-VL-32B, FLUX 3 Image Klein 5.6B y un Qwen3.5 9B con EAGLE-2 MTP.

Entre las innovaciones técnicas documentadas destacan el modo "all-resident" con 10.119,5 MiB libres por tarjeta en reposo, un modo opcional de intercambio a RAM (`--dit-ram-swap`) que libera 4.880,9 MiB por tarjeta con recarga DMA por PCIe en 0,499 s, la retención de caché KV de prefijo de Qwen3-VL hasta 16.384 tokens, el intercambio en caliente de LoRA en tiempo de ejecución en menos de 0,8 s y una caché NVMe para `img_ref` y `ref_aud` con una tasa de acierto de 16/16 tras reinicio. No se han publicado datos sobre el corpus de entrenamiento, el número de tokens ni si hubo RLHF o DPO.

## Capacidades

- Generación de imagen a partir de texto (pipeline declarado en Hugging Face: text-to-image).
- Generación de vídeo a partir de texto (text-to-video) e imagen-a-vídeo (image-to-video), con variantes `fl2va` y `ref2va`.
- Generación de imagen condicionada por hasta 16 referencias en resoluciones de 4 a 16 MP.
- Escalado de resolución 2K mediante SeedVR2-7B y TT-USDU-Video (documentado a partir de la versión 1.21.0).
- Intercambio en caliente de LoRA en tiempo de ejecución, con 12 plantillas activas en ComfyUI y 17 kernels LoRA en C++.
- Control de precisión del DiT y los VAE (HiFi4 y BF16) mediante perfiles seleccionables.
- Planificación multi-tenant de colas (`h3_queue_scheduler.py`, `queue_gate.py`) y conmutación de pilas en caliente (`h3image` <-> `flux3`) con rechazo por render activo (HTTP 409).
- Compatibilidad con nodos de ComfyUI (`TTMiniMaxH3ImageGenerate`, `TTMiniMaxH3ExtractFrame`, `TTMiniMaxH3CinemaSampler`, `TTMiniMaxH3StackSwitch`).
- Capacidades de tool calling o agentes: no disponible.

## Casos de uso

- Generación de imágenes publicitarias con control de referencias: el modelo admite hasta 16 imágenes de referencia a 4–16 MP, por lo que resulta adecuado para flujos de diseño de producto en los que se fija el estilo o el objeto de referencia y se generan variantes fieles con una caché NVMe de referencias que acierta 16/16 tras reinicio.
- Producción de clips de vídeo a partir de una imagen fija: las variantes `fl2va` y `ref2va` permiten animar una imagen de referencia con 73 fotogramas y 10 pasos, con un tiempo de 62,79 s por tarjeta en el perfil `pristine_hifi4`.
- Pipelines de ComfyUI en estaciones de trabajo con aceleradores Tenstorrent: los nodos personalizados y la píldora de estado en la interfaz permiten integrar el motor en flujos visuales sin reescribir los grafos para CUDA.
- Superresolución 2K de material generado: SeedVR2-7B Hero 2K alcanza PSNR=41,46 dB con 73 fotogramas en 73,0 s por tarjeta, y TT-USDU-Video Fast 2K resuelve los mismos fotogramas en 46,0–54,2 s.
- Servicio multi-tenant con colas de inferencia: el planificador de colas con puerta de admisión permite atender a varios inquilinos sobre el mismo mesh de cuatro P150, con seguimiento de trabajos por modelo.
- Automatización de calidad con reintentos: el nodo `TTMiniMaxH3CinemaSampler` incluye `quality_gate_retries` para repetir generaciones cuando la salida no alcanza el umbral de calidad, útil en lotes nocturnos de contenido.
- Restauración de memoria y operaciones en producción: los scripts `h3-stack.sh status --deep`, `maintain` y `cache --prune-stale` permiten monitorizar telemetría de PCIe, AER y ventiladores y recuperar espacio en disco (documentado: 72,21 GiB recuperados en una operación).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de modelos (MMLU, HumanEval, GSM8K y similares) en la informacion disponible. La model card únicamente aporta métricas de la pila de inferencia:

| Metrica | Valor |
|---|---|
| PSNR SeedVR2-7B Hero 2K (73 fotogramas) | 41,46 dB |
| Latencia SeedVR2-7B Hero 2K (73 fotogramas) | 73,0 s por tarjeta |
| PSNR TT-USDU-Video Fast 2K (73 fotogramas) | 35,31 dB en modo `pristine_bf16` |
| Latencia TT-USDU-Video Fast 2K (73 fotogramas) | 46,0–54,2 s |
| PSNR VAE de imagen HiFi4+BF16-act | 54,02 dB |
| Latencia VAE de imagen (4 MP / 16 MP) | 2,46–2,56 s / 11,34 s |
| Acierto de caché NVMe de referencias (16-Ref 4 MP tras reinicio) | 16/16, `ref_enc` 0,0046 s |
| Recarga DMA desde RAM (`--dit-ram-swap`) | 0,499 s |
| Intercambio en caliente de LoRA | menos de 0,8 s |
| Pruebas automatizadas de la pila H3 | 392/392 pytest y 9/9 Rust |
| Puerto libre en reposo (modo A all-resident) | 10.119,5 MiB por tarjeta |

## Requisitos de hardware

- Aceleradores: un mesh de cuatro Tenstorrent Blackhole P150 (`MeshDevice(1,4)`, `FABRIC_1D_RING`, `num_links=2`). No se plantea ejecución sobre GPU NVIDIA en la documentación disponible.
- Consumo: 150 W de TDP por tarjeta en configuración de fábrica; temperatura máxima registrada de 72,3 °C bajo carga simultánea.
- Memoria: 10.119,5 MiB libres por tarjeta en reposo (modo A) y 5.610–6.238 MiB libres bajo carga simultánea de 16 referencias a 4K, 243 fotogramas y `ref2va` B2.
- Modo de intercambio a RAM: `--dit-ram-swap` libera 4.880,9 MiB adicionales por tarjeta con una recarga DMA de 0,499 s.
- Pila alternativa `flux3`: 11.062,3 MiB de DRAM libres por tarjeta al co-alojar MiniMax-H3-Video, Qwen3-VL-32B, FLUX 3 Klein 5.6B y Qwen3.5 9B EAGLE-2 MTP.
- Opciones de despliegue: no se mencionan vLLM, llama.cpp ni Ollama. El despliegue se apoya en la librería `minimax-h3`, `ttnn`, los scripts `h3-stack.sh` y `h3_queue_scheduler.py`, y nodos de ComfyUI. No se documenta la VRAM estimada para cuantizaciones del modelo base.
- Latencia y throughput de los modelos base de MiniMax-H3: no disponibles. Las latencias documentadas corresponden a los componentes de la pila (VAEs, escaladores y codificador).

## Comparativa con modelos similares

| Modelo | Contexto | Codificador compartido | Licencia | Hardware objetivo | Disponibilidad |
|---|---|---|---|---|---|
| TrevSpacer/Minimaxh3-Flux3-4p150 | 16.384 tokens (KV de Qwen3-VL) | Qwen3-VL-32B con TP=4 | apache-2.0 | 4x Tenstorrent Blackhole P150 | Repo HF con 0 descargas y 0 likes; código en GitHub |
| MiniMaxAI/MiniMax-H3 | no disponible | no disponible | no disponible | no disponible | citado como modelo base |
| Comfy-Org/MiniMax-H3 | no disponible | no disponible | no disponible | no disponible (orientado a ComfyUI) | citado como modelo base |
| FLUX 3 Image Klein 5.6B | no disponible | no disponible | no disponible | no disponible | co-alojado en la pila `flux3` |

## Limitaciones y advertencias

- El repositorio de Hugging Face tiene tamaño 0.0 GB, 0 descargas y 0 likes: los pesos podrían no estar alojados en el propio repositorio y residir en la caché local del desarrollador o en GitHub. Conviene verificar la disponibilidad real antes de usarlo en producción.
- La model card se orienta a la ingeniería de la pila de inferencia sobre hardware Tenstorrent, no a las propiedades del modelo generativo. No hay documentación sobre sesgos, composición de datos ni seguridad de contenido de MiniMax-H3.
- La arquitectura exacta, los parámetros totales y el contexto máximo del modelo base no se publican en la información disponible: no se pueden asumir como conocidos.
- Los idiomas soportados no están documentados, por lo que la cobertura multilingüe de las peticiones no se puede garantizar.
- La licencia del paquete es Apache 2.0, pero la licencia, los términos y las condiciones de uso de los modelos base (MiniMaxAI/MiniMax-H3, Comfy-Org/MiniMax-H3, Qwen3-VL-32B y FLUX 3 Klein) no se especifican aquí y deben revisarse por separado para uso comercial.
- La compatibilidad está restringida al ecosistema `ttnn` y `tt-metal`: no hay soporte declarado para vLLM, TGI, llama.cpp ni Ollama. El tamaño del repo indica que no hay pesos en formato GGUF.
- Riesgo de alucinación en las imágenes y vídeos generados: el modelo admite caras y referencias de hasta 16 imágenes, pero no se documentan mecanismos de moderación de salidas.
- La generación de vídeo exige memoria sostenida (5.610–6.238 MiB libres por tarjeta bajo carga); ejecutar en paralelo con la pila `flux3` requiere conmutación de pila, con rechazo HTTP 409 si hay un render activo.

## Enlaces

- Hugging Face: https://huggingface.co/TrevSpacer/Minimaxh3-Flux3-4p150
- Repositorio GitHub: https://github.com/TrevSpacer/Minimaxh3-Flux3-4p150
- Release v1.22.0: https://github.com/TrevSpacer/Minimaxh3-Flux3-4p150/releases/tag/v1.22.0
- Repositorio hermano 2x–3x P150: https://github.com/TrevSpacer/tt-minimax-h3-3p150
- Modelo base MiniMax-H3 (Comfy-Org): MiniMaxAI/MiniMax-H3 y Comfy-Org/MiniMax-H3 (no se ha encontrado una URL directa en la búsqueda web)
