# TrevSpacer/Minimaxh3-Flux3-4p150

## Resumen

TrevSpacer/Minimaxh3-Flux3-4p150 es un repositorio de integración y despliegue, no un modelo entrenado desde cero: empaqueta y adapta MiniMax-H3 (en sus variantes de imagen y vídeo) junto con FLUX 3 Image Klein, Qwen3-VL-32B y un decodificador especulativo EAGLE-2 sobre un motor unificado para 4 aceleradores Tenstorrent Blackhole P150 en malla K4 (`MeshDevice(1, 4)`, `FABRIC_1D_RING`, paquetes de 4352 B, TDP de 150 W). Lo publica el usuario TrevSpacer y deriva de los modelos base `MiniMaxAI/MiniMax-H3` y `Comfy-Org/MiniMax-H3`. El problema que resuelve es la orquestación conjunta de varios modelos generativos de imagen, vídeo, audio y visión sobre hardware Tenstorrent con memoria muy limitada por tarjeta, incluyendo conmutación entre dos pilas completas sin reiniciar el proceso.

La pila `h3image` aloja MiniMax-H3-Image (hasta 16 referencias, 4–16 MP), MiniMax-H3-Video (`fl2va`/`ref2va`), un codificador Qwen3-VL-32B compartido con tensor parallel 4 (sin duplicar el encoder, `0 GiB` de overhead), un VAE de vídeo de 36 capas con data parallel 4 y un VAE de imagen de 24 capas con data parallel 4. En modo todo residente quedan 10.119,5 MiB libres por tarjeta en reposo y entre 5.610 y 6.238 MiB por tarjeta bajo carga simultánea (`16-Ref 4K + 243f + ref2va B2`), con un máximo de 72,3 °C. La pila `flux3` coaloja MiniMax H3 Video, Qwen3-VL-32B, FLUX 3 Image Klein 5.6B y un MTP EAGLE-2 de Qwen3.5 9B con 11.062,3 MiB libres por tarjeta.

Es relevante ahora porque muestra un patrón realista de despliegue multimodelo en aceleradores no-GPU con gestor de conmutación protegido contra concurrencia (códigos HTTP 409, 423 y 429), caché NVMe de referencias y pesos, y métricas pasivas de telemetría PCIe/AER. La versión documentada es v1.13.0, publicada el 24 de diciembre de 2026 y actualizada el 27 de diciembre de 2026; el repositorio de Hugging Face pesa 0,0 GB y no tiene descargas ni likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pila de inferencia unificada sobre 4x Tenstorrent Blackhole P150 (`MeshDevice(1, 4)`, `FABRIC_1D_RING`, `num_links=2`); componentes subyacentes no detallados por completo, con atención dispersa y decodificación especulativa citadas en etiquetas |
| Parametros totales | No disponible de forma agregada; componentes citados: Qwen3-VL-32B (encoder compartido), FLUX 3 Image Klein 5.6B, MTP EAGLE-2 de Qwen3.5 9B, VAE de vídeo de 36 capas, VAE de imagen de 24 capas |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (se menciona `pristine_bf16` como precisión de referencia) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | No disponible como formato único; se citan flatbuffers en NVMe/caché y paquetes de 4352 B para PCIe |

## Arquitectura y entrenamiento

El repositorio no describe un entrenamiento propio, sino un motor de inferencia que combina modelos preentrenados. La pieza central es una malla K4 de 4 Blackhole P150 expuesta como un único `MeshDevice(1, 4)` con topología `FABRIC_1D_RING` y paquetes de 4352 B, que el autor justifica como óptimos frente a 8192 B. Sobre esa malla se ejecutan dos pilas seleccionables en caliente: `h3image` y `flux3`. La primera coaloja MiniMax-H3-Image (4–16 MP, hasta 16 referencias), MiniMax-H3-Video, Qwen3-VL-32B con TP=4, VAE de vídeo 36L con DP=4 y VAE de imagen 24L con DP=4; la segunda sustituye el bloque de imagen por FLUX 3 Image Klein 5.6B y añade un decodificador especulativo MTP EAGLE-2 de 9B sobre Qwen3.5.

El control de memoria y la latencia se abordan con mecanismos explícitos: modo B opcional `--dit-ram-swap` que libera +4.880,9 MiB por tarjeta con recarga DMA por PCIe de 0,499 s; preload en host de flatbuffers NVMe que reduce el arranque con `--alt-ckpt` de 65,31 s a 22,23 s (2,94x); hidratación en segundo plano de `ProgramCache` con `--warmup-h3-shapes` en 9,09 s sin coste de arranque; y caché NVMe con seguridad reforzada (BLAKE2b, LRU, `O_NOFOLLOW`, `dir_fd` con permisos `0o700`). Las etiquetas del repositorio mencionan además atención dispersa (`sparse_sdpa_hifi2` en el bloque de audio, con +6,10 dB de SI-SDR y estéreo restaurado) y decodificación especulativa. No se documentan volúmenes de datos de entrenamiento, composición de dataset ni fases de RLHF/DPO, dado que se trata de una adaptación de despliegue.

## Capacidades

- Generación de imagen texto-a-imagen con MiniMax-H3-Image (4–16 MP) y FLUX 3 Image Klein.
- Edición o síntesis condicionada por referencias: hasta 16 imágenes de referencia (`16-Ref 4 MP`, `16-Ref 4K`) con caché LRU por referencia.
- Generación de vídeo texto-a-vídeo e imagen-a-vídeo (`fl2va` y `ref2va`), con hasta 243 fotogramas citados y lotes de 1 a 4.
- Generación de audio dentro del pipeline de vídeo, con normalización opcional a -16 LUFS y `audio_mode` (`inherit`/`apg`/`cfg`), `DEFAULT_CFG_AUDIO = 2.5` con APG.
- Comprensión visual mediante Qwen3-VL-32B compartido entre pilas, sin duplicar el encoder.
- Decodificación especulativa EAGLE-2 (MTP de Qwen3.5 9B) en la pila `flux3`.
- Conmutación de pila en caliente (`GET`/`POST :8197/stack`) con rechazo de peticiones por render activo (409), bloqueo de operador (423) y enfriamiento anti-thrash (429).
- API compatible con OpenAI en `GET /v1/models` y `GET /capabilities`, además de endpoints por servicio (`:8197`, `:8198`, `:8199`, `h6.sock`).
- Trabajos asíncronos con progreso en vivo por WebSocket RFC 6455 y cancelación a mitad de paso (0,26 s en `:8197`, 0,450 s en cancelación por contención triple).
- Nodos de integración con ComfyUI (`TTMiniMaxH3ImageGenerate`, `TTMiniMaxH3StackSwitch`, `tt_flux3_ultra`) y soporte de workflows `v0.50`.

## Casos de uso

- Servicio de imagen con identidad consistente: las plantillas 08..11 y la caché de referencias permiten fijar hasta 16 imágenes de referencia y reutilizarlas entre peticiones; el cálculo de embeddings de referencia baja a 0,0046 s (577x) tras reinicio, lo que hace viable un catálogo de marcas o personajes con coste de codificación despreciable.
- Vídeo con audio sincronizado: el VAE de audio BigVGAN se valida con SNR=124,34 dB y PCC=1,000000000 y una tasa AAC estéreo de 256 kbps; útil para generar clips de menos de 250 fotogramas con pista de audio coherente en un solo paso del pipeline.
- Edición de vídeo por referencia (`ref2va`): el hot-swap en caliente `fl2va <-> ref2va` en 0,55–0,63 s con error máximo 0,0 permite atender flujos que alternan entre generar desde texto y desde una imagen de referencia sin recargar el modelo.
- Orquestación de dos dominios creativos en un solo nodo: la conmutación entre `h3image` y `flux3` con rechazo 409 evita corromper renders en curso cuando llegan peticiones de otra pila; encaja en plataformas que alternan campañas de vídeo y de imagen.
- Integración con ComfyUI para producción artística: los nodos nativos y el auto-switch en `TTMiniMaxH3ImageGenerate` permiten que un workflow lance el tipo de render adecuado sin editar el grafo; en el ejemplo documentado, WF07 tarda 18,86 s con 16 referencias a 4 MP.
- Despliegue en nodos de borde con memoria restringida: con 10,1–11,1 GiB libres por tarjeta en reposo y modo `--dit-ram-swap` de +4.880,9 MiB, es un patrón aplicable a racks con un único nodo de inferencia generativa compartido por varios usuarios.
- Telemetría y seguridad operativa: los endpoints `/metrics` expuestos en `:8197` y `:8199` más `h3-stack.sh status --deep` y las puertas `h3-family-gate` permiten monitorizar PCIe/AER, temperatura y estado de la pila en servicio gestionado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad estandarizados (MMLU, HumanEval, GSM8K ni equivalentes de generación visual) en la informacion disponible. Sí se aportan medidas internas de ingeniería:

| Medida | Resultado |
|---|---|
| Memoria libre en reposo (pila `h3image`, modo A) | 10.119,5 MiB por tarjeta |
| Memoria libre bajo carga simultánea | 5.610–6.238 MiB por tarjeta |
| Temperatura máxima bajo carga | <= 72,3 °C |
| Memoria libre en reposo (pila `flux3`) | 11.062,3 MiB por tarjeta |
| Liberación con `--dit-ram-swap` | +4.880,9 MiB por tarjeta, recarga DMA 0,499 s |
| `16-Ref @ 4 MP` HiFi2 | 15,88 s en caliente / 28,62 s en frío (mejora de 2,53x–2,98x) |
| ComfyUI WF07 (16 refs, 4 MP) | 18,86 s |
| Imagen 2560x1600 | 21,52 s |
| `16-Ref 4K` | 36,16 s |
| Lote de imagen 4 MP, n=2 | 3,60 s (1,80 s/imagen) |
| Codificación de referencia tras reinicio | 0,0046 s (577x), error máximo 0 |
| Poscondicionamiento `141f` 3 vídeos `ref2va` | 51,14 s -> 5,50 s (9,3x), PCC=1,0 |
| Arranque con `--alt-ckpt` | 65,31 s -> 22,23 s (2,94x) |
| Hidratación de `ProgramCache` | 9,09 s en segundo plano, 0 s de coste de arranque |
| Cancelación a mitad de render | 0,26 s (`:8197 /jobs`) |
| Puerta `--h3-family-gate` v1.13.0 | 8/8 PASS en 133,87 s |

## Requisitos de hardware

- Hardware objetivo específico: 4 aceleradores Tenstorrent Blackhole P150 en configuración de malla K4 (`FABRIC_1D_RING`, `num_links=2`, paquetes de 4352 B, TDP de 150 W por tarjeta).
- No se documenta despliegue en GPU NVIDIA o AMD. No hay datos de VRAM equivalente ni de cuantización GGUF.
- Presupuesto de memoria por tarjeta: en torno a 10–11 GiB libres en reposo y 5,6–6,2 GiB bajo carga simultánea con los dos VAE, el encoder Qwen3-VL-32B, MiniMax-H3-Image, MiniMax-H3-Video y FLUX 3.
- Modos de memoria: modo A todo residente y modo B con `--dit-ram-swap`; además `--image-ckpt` activa automáticamente el swap de RAM (11,14 GiB libres por tarjeta, sin OOM en las pruebas citadas).
- Opciones de despliegue: servicios HTTP locales en `:8197` (control de pila y cola de trabajos), `:8198` (Qwen3-VL-32B), `:8199` (MiniMax-H3-Image), socket `h6.sock` para vídeo; nodos de ComfyUI 0.50; scripts `h3-stack.sh` para `lock/unlock`, `status --deep` y `cache`.
- Aceleración adicional: preload de flatbuffers NVMe en memoria host, caché de pesos con `h3_weight_cache.py` (5,28x más rápido en arranque en frío), preload de `img_ref` y `ref_aud`, y decodificación PNG en Rust (`h3_fast_media`) solapada con el render.
- Latencia y throughput: ver la tabla de la sección de benchmarks; las cifras documentadas son de la configuración de 4 P150 y no deben extrapolarse a otro hardware.

## Comparativa con modelos similares

No disponible. El repositorio no ofrece comparativas frente a otros motores de despliegue ni frente a otras combinaciones de modelos; los únicos términos de referencia son sus propias versiones anteriores y el repositorio hermano de 2x–3x P150 (`TrevSpacer/tt-minimax-h3-3p150`), que no se detalla en la información disponible.

## Limitaciones y advertencias

- El repositorio tiene 0,0 GB de tamaño, 0 descargas y 0 likes, y el README constituye prácticamente toda la documentación; no hay pesos publicados en Hugging Face según los campos disponibles.
- No se documentan datos de sesgo, evaluación de alucinación, cobertura de idiomas ni métricas de calidad de generación; la ficha no puede certificar calidad de imagen, vídeo o audio más allá de las medidas internas del autor.
- La licencia Apache-2.0 cubre el repositorio, pero los modelos base (`MiniMaxAI/MiniMax-H3`, `Comfy-Org/MiniMax-H3`), FLUX 3 Klein, Qwen3-VL-32B y Qwen3.5 EAGLE-2 pueden tener condiciones propias que deben revisarse antes de uso comercial.
- El hardware requerido es exótico (4x Blackhole P150 con malla K4) y la pila depende de `ttnn` y de compilaciones específicas; no hay garantía de portabilidad.
- Las cifras de rendimiento provienen de versiones concretas (v1.9.0–v1.13.0) y de una configuración fija; cambios de carga de trabajo (por ejemplo, 243 fotogramas con 16 referencias 4K simultáneas) llevan la memoria libre a los mínimos documentados.
- La conmutación de pila se protege con códigos 409, 423 y 429 y token de propietario en loopback con permisos 0600; clientes remotos mal configurados recibirán rechazos y deben gestionar el enfriamiento anti-thrash.
- Los endpoints expuestos en `:8197`/`:8199` deben aislarse en red; aunque se citan endurecimientos (`/saudit`, `O_NOFOLLOW`, `dir_fd`, `0o700`, límites por namespace), no hay auditoría externa publicada.
- La ficha se redacta a partir de la información del repositorio y de la model card; no se ha ejecutado la pila para verificar las cifras.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/TrevSpacer/Minimaxh3-Flux3-4p150
- Código fuente: https://github.com/TrevSpacer/Minimaxh3-Flux3-4p150
- Release v1.13.0: https://github.com/TrevSpacer/Minimaxh3-Flux3-4p150/releases/tag/v1.13.0
- Repositorio hermano 2x–3x P150: https://github.com/TrevSpacer/tt-minimax-h3-3p150
- Perfil del autor: https://github.com/TrevSpacer
- Modelo base 1: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Modelo base 2: https://huggingface.co/Comfy-Org/MiniMax-H3
