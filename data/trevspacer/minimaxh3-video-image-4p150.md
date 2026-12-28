# TrevSpacer/Minimaxh3-Video-Image-4p150

## Resumen

`TrevSpacer/Minimaxh3-Video-Image-4p150` es un paquete de despliegue e inferencia optimizado para ejecutar la familia de modelos generativos MiniMax H3 (`MiniMax-H3-Video` y `MiniMax-H3-Image`) sobre cuatro aceleradores Tenstorrent Blackhole P150 conectados en una mesh K4 en anillo (`MeshShape(1, 4)`, `FABRIC_1D_RING`). El autor es TrevSpacer y el repositorio no contiene pesos propios: es un motor de ejecución, scripts de operación y nodos para ComfyUI que consumen los modelos base `MiniMaxAI/MiniMax-H3` y `Comfy-Org/MiniMax-H3`.

El proyecto resuelve un problema muy concreto: servir simultáneamente los modelos de vídeo (`fl2va`, `t2va`, `ref2va`) e imagen (edición con hasta 16 referencias y resolución de 2,3 a 16 MP, incluido 4K) de la familia H3 en un único `MeshDevice(1, 4)`, compartiendo un codificador Qwen3-VL-32B tensor-parallel 4 sin duplicar pesos en memoria ni recargarlos entre peticiones. Según la model card, mantiene `10,12 GiB` por tarjeta de DRAM libre en reposo y entre `5,48` y `6,09 GiB` bajo estrés máximo, sobre `ttnn==0.81.1` y `tt-metal v0.81.1` sin modificar `tt_dit` aguas arriba.

La relevancia es operativa: ofrece una ruta de despliegue reproducible (API HTTP en `:8197` y `:8199`, nodos ComfyUI, scripts `h3-stack.sh`, cachés NVMe y puertas de calidad) para hardware Blackhole P150 de 150 W de TDP en configuración de 4 tarjetas, una alternativa distinta a las soluciones CUDA habituales. Los parámetros y el contexto del modelo generativo en sí no se detallan en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Motor de inferencia unificado sobre `MeshShape(1, 4)` K4 anillo; consume modelos MiniMax-H3 (vídeo e imagen) y un codificador Qwen3-VL-32B en TP=4 |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (KV prefix de Qwen3-VL retenido hasta 16.384 tokens segun `H3_QWEN_PREFIX_KV_RETAIN_MAX`) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | no disponible (repo de 0,0 GB; no se distribuyen pesos en este repositorio) |

## Arquitectura y entrenamiento

El repositorio no documenta el entrenamiento de los modelos MiniMax-H3: es un paquete de despliegue que carga los pesos publicados en `MiniMaxAI/MiniMax-H3` y `Comfy-Org/MiniMax-H3` y los ejecuta sobre el stack `ttnn`/`tt-metal` en su versión `0.81.1`. La topología de ejecución es una malla de cuatro Blackhole P150 en anillo completo con `FABRIC_1D_RING` y `num_links=2`, con el codificador multimodal Qwen3-VL-32B repartido en paralelismo tensorial 4 y ausencia de recarga de pesos entre peticiones.

Las innovaciones descritas en la model card son de sistema, no de arquitectura del modelo generativo: retención del prefijo KV del codificador hasta 16.384 tokens con política de expulsión (`max_retain_len=2048`) cuando el vídeo es muy pesado (`s_in >= 50.000`); cachés en disco NVMe por referencia (`img_ref`, `ref_aud`) con límites de bytes por espacio de nombres; escritura de metadatos `tEXt` en PNG con una implementación en Rust (`h3_fast_media`); y un conmutador de pila con guardas de inactividad, bloqueo de operador, enfriamiento anti-`thrash` y rechazo de render activo. También incluye un nodo extractor de fotograma entre planos, reintentos opcionales de puerta de calidad (`quality_gate_retries`, 0 a 3) y formatos de salida PNG, WebP y JPEG.

## Capacidades

- Generación de vídeo a partir de texto, imagen o referencias (`t2va`, `fl2va`, `ref2va`) con hasta 9 imágenes, 3 vídeos y 3 audios de referencia en la configuración `MAX-LOAD`.
- Generación de imagen texto-a-imagen y edición con hasta 16 referencias, en rangos de 2,3 a 16 MP (incluido 4K).
- Codificación de referencias conversacionales y visuales mediante Qwen3-VL-32B compartido entre tareas de vídeo e imagen.
- Edición de imagen por solo prompt con el prefijo KV retenido, con reducción del tiempo de codificación de texto de 3,84-4,47 s a 0,134-0,137 s según la model card.
- Caché de referencias en disco NVMe con bytes exactos (`max_abs_rgb_diff=0`) y reutilización tras reinicio.
- Nodos para ComfyUI (`TTMiniMaxH3ImageGenerate`, `TTMiniMaxH3StackSwitch`, `TTMiniMaxH3CinemaSampler`, `TTMiniMaxH3ExtractFrame`) y API HTTP con endpoints OpenAI como `GET /v1/models`.
- Conmutación explícita e implícita entre la pila H3 y FLUX 3 en el puerto `:8197` con guardas de inactividad y tokens de propietario.
- Subida y gestión de operaciones con limitación de concurrencia, drenaje de `SIGTERM` y barrido de huérfanos con `O_NOFOLLOW`.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Generación de vídeo corto con referencias visuales y de audio en un servidor de estudio: el motor admite `ref2va` con hasta 9 imágenes, 3 vídeos y 3 audios de referencia y mantiene el pico de DRAM en `5,48-6,09 GiB` por tarjeta, por lo que se puede encadenar varias peticiones sin reiniciar el proceso.
- Edición de imagen 4K por prompt: con el prefijo KV del codificador retenido y la caché LRU por referencia, las peticiones repetidas sobre las mismas 16 referencias se resuelven con lectura exacta desde disco (`0,0046 s` para 16 de 16 aciertos), apto para flujos de retoque iterativo.
- Integración en ComfyUI para equipos que ya trabajan con grafos: los nodos `TTMiniMaxH3ImageGenerate`, `TTMiniMaxH3ExtractFrame` y el conmutador de pila permiten encadenar generación de vídeo y extracción de fotogramas sin editar nodos oficiales.
- Servido de API compatible con clientes OpenAI: `GET /v1/models` y `/api/*` en `:8199` permiten conectar clientes existentes y evitar avisos de deprecación.
- Servidor multiusuario con gestión de calidad: `quality_gate_retries` permite repetir una generación que no pasa la puerta de calidad antes de devolverla, y el descubrimiento serial acotado evita avalanchas de concurrencia.
- Operación de un clúster compartido: `h3-stack.sh lock/unlock`, `status --deep` y `--h3-family-gate` verifican el estado de enlaces PCIe, errores AER y RPM de ventiladores antes de asignar el equipo a una petición.
- Validación de canal visual sin peso extra: el extractor de fotograma entre planos (`TTMiniMaxH3ExtractFrame`) sirve para revisar la coherencia de una secuencia sin ejecutar un segundo paso generativo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta métricas operativas del propio motor:

| Metrica | Valor reportado |
|---|---|
| DRAM libre en reposo | 10,12 GiB por tarjeta |
| DRAM libre bajo estrés máximo | 5,48-6,09 GiB por tarjeta |
| Codificación de prompt en `16-Ref @ 4 MP` | 0,134-0,137 s (antes 3,84-4,47 s) |
| Tiempo total de edición `16-Ref @ 4 MP` | 16,38 s (antes 20,36 s) |
| Aciertos de caché NVMe `16-Ref @ 4 MP` | 16/16 en 0,0046 s |
| RSS del host en ComfyUI con `H3_VAE_WEIGHTS=skip` | 4,56 GiB (antes 13,61 GiB; -9,05 GiB) |
| `--h3-family-gate` | 8/8 PASS en 143,69 s (v1.10.0) y 133,87 s (v1.8.0) |
| Convenciones de salida | WebP 9,88x menor que PNG; JPEG 7,80x menor |

## Requisitos de hardware

- Hardware objetivo: 4x Tenstorrent Blackhole P150 en malla K4 (`MeshShape(1, 4)`, `FABRIC_1D_RING`, `num_links=2`), con TDP de 150 W por tarjeta.
- No es un despliegue sobre GPU CUDA: el stack depende de `ttnn==0.81.1` y `tt-metal v0.81.1`.
- Memoria: reserva mínima observada de 5,48-6,09 GiB por tarjeta bajo carga; 10,12 GiB por tarjeta en reposo; 5.500 MiB por tarjeta como suelo de DRAM del prefijo KV retenido.
- Almacenamiento: caché NVMe opcional con límites de 8 GiB para `qwen_vit` y 2 GiB para el resto de espacios de nombres; se recomienda ejecutar `h3-stack.sh cache --prune-stale`.
- Memoria del host: 4,56 GiB de RSS tras activar `H3_VAE_WEIGHTS=skip`, que omite 548 tensores del VAE de vídeo (unos 9,68 GiB en FP32, preparados en 0,034 s).
- Red y periféricos: verificar enlaces PCIe a 16,0 GT/s o más y ancho x16, y ausencia de errores AER no fatales, condiciones que la puerta `hw_safety` comprueba y hace fallar.
- Despliegue: nodos de ComfyUI, servidor HTTP en `:8197` y `:8199`, scripts `h3-stack.sh` y servicio de despacho `h3-img-dispatcher`; no se documentan vLLM, llama.cpp ni TGI.
- Latencia y throughput: la model card reporta latencias de la fase de codificación de texto; no hay datos de fotogramas por segundo ni de peticiones por segundo.

## Comparativa con modelos similares

No disponible en la informacion proporcionada. No se ofrecen datos de modelos alternativos con los que comparar parametros, contexto, licencia o rendimiento.

## Limitaciones y advertencias

- El repositorio tiene 0 descargas y 0 likes y fue creado el 25 de diciembre de 2026: es un paquete muy reciente y sin adopción pública demostrada.
- El tamaño del repositorio es de 0,0 GB, por lo que no contiene pesos; es necesario obtener los modelos base `MiniMaxAI/MiniMax-H3` y `Comfy-Org/MiniMax-H3` por separado.
- Licencia Apache-2.0 declarada para este paquete; no se especifica la licencia de los modelos base consumidos, que debe verificarse aparte antes de uso comercial.
- La documentación no detalla idiomas soportados, sesgos conocidos, riesgo de alucinación ni calidad de salida verificada fuera de las puertas internas.
- La dependencia de versiones fijas (`ttnn==0.81.1`, `tt-metal v0.81.1`) y del formato de malla K4 limita la portabilidad a otras configuraciones o a GPU convencionales.
- Las métricas de rendimiento provienen únicamente de la model card del autor, sin reproducción independiente publicada.
- La arquitectura, cuantización y tamaño de los modelos generativos no están documentados en la ficha, lo que impide evaluar coste computacional teórico y requisitos de memoria en mallas distintas.
- El aviso de la propia model card sobre la gestión de cachés NVMe obliga a vigilar cuotas de disco y a ejecutar limpiezas; un uso intensivo de referencias puede agotar el espacio definido.
- Los protocolos de seguridad del servidor (tokens de propietario, bloqueos con `O_NOFOLLOW`) dependen de su configuración correcta; una puesta en marcha sin revisar deja los puertos expuestos.

## Enlaces

- Hugging Face: https://huggingface.co/TrevSpacer/Minimaxh3-Video-Image-4p150
- Repositorio GitHub v1.10.0: https://github.com/TrevSpacer/Minimaxh3-Video-Image-4p150
- Repositorio hermano de vídeo y FLUX 3: https://github.com/TrevSpacer/Minimaxh3-Flux3-4p150
- Repositorio de 2x-3x P150: https://github.com/TrevSpacer/tt-minimax-h3-3p150
- Perfil del autor en GitHub: https://github.com/TrevSpacer
- Modelo base MiniMaxAI/MiniMax-H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Modelo base Comfy-Org/MiniMax-H3: https://huggingface.co/Comfy-Org/MiniMax-H3
- Catalogado Tenstorrent: https://huggingface.co/TrevSpacer/Minimaxh3-Video-Image-4p150
