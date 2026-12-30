# TrevSpacer/Minimaxh3-Flux3-4p150

## Resumen

Minimaxh3-Flux3-4p150 es un repositorio de Hugging Face publicado por TrevSpacer (ID `TrevSpacer/Minimaxh3-Flux3-4p150`) asociado a un motor de inferencia unificado para cuatro aceleradores Tenstorrent Blackhole P150 K4 en anillo (`MeshShape(1,4)`, `FABRIC_1D_RING`, `num_links=2`, TDP de 150 W por tarjeta). La model card describe un stack que permite ejecutar de forma co-residente MiniMax H3 (vídeo e imagen con 16 referencias, 4-16 MP) y FLUX 3 sobre un único `MeshDevice(1,4)`, con conmutación entre stacks mediante `scripts/h3-stack.sh` y sin recarga de pesos dentro de cada stack.

El modelo se declara como text-to-image en el pipeline de Hugging Face y deriva de `MiniMaxAI/MiniMax-H3` y `Comfy-Org/MiniMax-H3`, con librería `minimax-h3`. La ficha disponible no ofrece número de parámetros, arquitectura detallada ni resultados de benchmarks: la información publicada se centra en la ingeniería del motor de ejecución (kernels L1 fusionados, cuantización TP=4, VAE de imagen de 24 capas, planificador multi-tenant y telemetría de hardware).

Es relevante ahora porque documenta optimizaciones muy concretas de despliegue sobre hardware no-GPU: `10.12-11.06 GiB/card` de DRAM libre, reducción del RSS del host de ComfyUI de `13.61 GiB` a `4.56 GiB` con `H3_VAE_WEIGHTS=skip`, y tiempos medidos de `2.46-2.56 s` para imagen de 4 MP y `11.34 s` para 16 MP 4K en el motor cocinado. No obstante, el repositorio de Hugging Face tiene 0 GB declarados, 0 descargas y 0 likes, por lo que no se puede verificar la disponibilidad de pesos publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (la model card describe kernels y pipelines del motor, no la arquitectura del modelo base) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (se menciona retencion de prefijo KV de Qwen3-VL hasta `16,384` tokens en el motor) |
| Tipos de cuantizacion | no disponible; la model card menciona blockings de matmul en BF16/FP32 y modo `pristine_bf16` y `pristine_bf16_hifi4` del VAE |
| Idiomas soportados | no disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | no disponible; el repo declara 0.0 GB y libreria `minimax-h3` |

Hardware objetivo declarado en la model card: 4× Tenstorrent Blackhole P150 K4, `MeshShape(1, 4)`, `FABRIC_1D_RING`, `num_links=2`, 150 W TDP de stock. Modelos base: `MiniMaxAI/MiniMax-H3` y `Comfy-Org/MiniMax-H3`.

## Arquitectura y entrenamiento

La model card no documenta la arquitectura del modelo generativo ni el entrenamiento. Lo que describe es un motor de inferencia sobre `ttnn==0.81.1` y `tt-metal v0.81.1` sin modificaciones a `tt_dit`, con kernels L1 fusionados (`FUSED_PIN_DB_TILES_BF16_DEST_REUSE = 152`, `<= 1,541,248 B`) y bloqueos de matmul TP=4 en `HiFi4` verificados como bit-exactos (`max_diff=0.000000`). Los bloqueos citados son `QKV=(8,8,8,4,1)`, `OUT=(8,6,8,2,2)` y `FC1/FC2=(8,8,8,1,4)` en el DiT, con una reduccion reportada de `-47.3 ms/eval`.

El VAE de imagen de 24 capas se lleva a `54.02 dB` (`+6.06 dB`, error medio de `0.250 px`, `0 B` de DRAM adicional). En paralelo se describe un modo `pristine_hifi4` (`33.65 dB`, `0 B` extra, conmutacion RPC de `3.4 ms`) y un modo `pristine_bf16` (`2.57x`) y `pristine_bf16_hifi4` (`35.31 dB`, `1.79x`). Tambien se indica la presencia de un modulo de prediccion MTP tipo EAGLE-2 de 9B en el titulo de la model card, aunque no se aportan detalles de entrenamiento, dataset ni tecnicas de alineacion. La unica mencion de un componente concreto de arquitectura es el prefijo KV de Qwen3-VL que retiene el motor.

## Capacidades

- Generacion de imagen a partir de texto, en el pipeline declarado `text-to-image`.
- Edicion y composicion de imagen con hasta 16 referencias (`16-Ref`) y resoluciones de 4 a 16 MP, segun los tiempos reportados (4 MP en `2.46-2.56 s`; 16 MP 4K en `11.34 s`).
- Generacion de video Turbo (variantes `pristine_hifi4` y `pristine_bf16_hifi4`; aparecen configuraciones de `73f 10st` y `16st`).
- Conmutacion entre stacks `h3image` y `flux3` sobre el mismo dispositivo mediante `scripts/h3-stack.sh` y la API `POST /stack` de `h3_video_api.py`.
- Planificador de cola multi-tenant (`h3_queue_scheduler.py`, `comfyui/tt_minimax_h3/queue_gate.py`) con alternancia justa de turnos y persistencia en SQLite.
- Telemetria pasiva de PCIe, AER y ventiladores via sysfs en los endpoints `:8197`, `:8199` y `/metrics`.
- Formatos de salida `png` (por defecto), `webp` (`9.88x` mas pequeno) y `jpeg` (`7.80x` mas pequeno) en `:8199`.
- Soporte de ComfyUI mediante nodos `TTMiniMaxH3ImageGenerate`, `TTMiniMaxH3StackSwitch`, `TTMiniMaxH3CinemaSampler` y `TTMiniMaxH3ExtractFrame`.
- Tool calling, agentes, razonamiento multilingue o capacidades de audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Edicion de imagen con muchas referencias en produccion: el motor reporta `16-Ref @ 4 MP` con un tiempo de `qwen_s` de `0.134-0.137 s` (reduccion de `28.6-32.5x`) y `total_s` de `16.38 s`, lo que permite flujos de composicion con alta fidelidad de las referencias.
- Pipelines de generacion de imagen en ComfyUI: los nodos propios y la eliminacion de advertencias de deprecacion en las llamadas HTTP a `/api/*` facilitan el despliegue sobre instalaciones existentes de ComfyUI.
- Generacion de video de corta duracion en local: el modo `pristine_hifi4` reporta `62.79 s` para `73f 10st` y `112.66 s` para `16st`, util para prototipado de planos cortos sin salir del equipo.
- Evaluacion de imagenes de alta resolucion: `16 MP 4K` en `11.34 s` permite validar composiciones en resolucion de impresion o de poster antes de enviar a un pipeline de retoque.
- Servicio multiusuario con cola compartida: el planificador con alternancia justa y registro WAL SQLite evita que un usuario acapare el acelerador en un servidor compartido de cuatro P150.
- Monitorizacion y guardas operativas: la telemetria pasiva de enlace PCIe (`< 16.0 GT/s` o `< x16` falla el `hw_safety`) y de `aer_nonfatal > 0` sirve para alertas de salud del nodo en produccion.
- Conmutacion de modelos sin reinicio: el endpoint `POST /stack` con bloqueo de operador, cooldown y rechazo de render activo permite alternar entre generacion de imagen y FLUX 3 en el mismo chasis.
- Reduccion de huella en el host: `H3_VAE_WEIGHTS=skip` baja el RSS de ComfyUI de `13.61 GiB` a `4.56 GiB`, util en nodos con memoria de sistema limitada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks del modelo (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los unicos datos numericos publicados son de ingenieria del motor y de calidad de reconstruccion del VAE:

| Metrica | Valor reportado |
|---|---|
| PSNR de VAE de imagen, modo `HiFi4+BF16-act` (24 capas) | `54.02 dB` (`+6.06 dB`, error medio `0.250 px`) |
| PSNR de VAE, modo `pristine_hifi4` | `33.65 dB` |
| PSNR de VAE, modo `pristine_bf16_hifi4` | `35.31 dB` |
| DRAM libre por tarjeta | `10.12-11.06 GiB/card` |
| Latencia de matmul DiT | `-47.3 ms/eval` |
| Tiempo de conmutacion de stack (RPC) | `3.4 ms` |
| Arranque en frio con 7 formas precalentadas | `14.98 s` |
| Imagen 4 MP (caliente, `:8199`) | `2.46-2.56 s` |
| Imagen 16 MP 4K | `11.34 s` |
| Video `73f 10st` / `16st` (`pristine_hifi4`) | `62.79 s` / `112.66 s` |
| Peticion de edicion `16-Ref @ 4 MP`, `qwen_s` | `0.134-0.137 s` |
| RSS del host en ComfyUI con `H3_VAE_WEIGHTS=skip` | `13.61 -> 4.56 GiB` |

## Requisitos de hardware

- Acelerador objetivo: 4× Tenstorrent Blackhole P150 K4 en anillo (`MeshShape(1, 4)`, `FABRIC_1D_RING`, `num_links=2`), con TDP de stock de 150 W por tarjeta.
- DRAM por tarjeta: la model card reporta `10.12-11.06 GiB/card` libres, sin datos de la asignacion total.
- Requisitos de enlace: el test `hw_safety` falla si el enlace PCIe es inferior a `16.0 GT/s`, inferior a `x16` o si `aer_nonfatal > 0`.
- Software: `ttnn==0.81.1` y `tt-metal v0.81.1`, sin reconstruccion de wheels y sin ediciones a `tt_dit`.
- VRAM en GPU: no aplica; no hay informacion sobre ejecucion en GPU NVIDIA o AMD.
- Opciones de despliegue: script `scripts/h3-stack.sh` (`lock`, `unlock`, `status --deep`), API en los puertos `:8197` y `:8199`, nodos para ComfyUI en `:8188`, y cache en disco opcional `NvmeTensorDiskCache` para referencias de imagen y audio.
- Latencia y throughput: los tiempos citados en la seccion de benchmarks son los unicos disponibles; el throughput sostenido no esta publicado.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni datos de rendimiento de terceros. Los unicos repositorios relacionados mencionados son variantes del mismo autor para otras configuraciones de hardware (`tt-minimax-h3-3p150` para 2×-3× P150 y `tt-flux3-1p150` para 1× P150 con FLUX 3), no alternativas de la misma categoria funcional.

## Limitaciones y advertencias

- El repositorio de Hugging Face declara un tamano de `0.0 GB`, 0 descargas y 0 likes; no se puede confirmar que los pesos esten publicados en esa URL.
- Los idiomas soportados no estan disponibles, por lo que no se puede asumir cobertura multilingue.
- No hay documentacion de dataset, regimen de entrenamiento, alineacion ni evaluaciones de sesgo; el riesgo de alucinacion en entornos de imagen a texto no esta cuantificado.
- Los datos publicados son cifras de ingenieria medidas por el autor; no se acompanan de metodologia reproducible, semillas ni scripts de evaluacion en la informacion disponible.
- El stack depende de versiones muy concretas de `ttnn` y `tt-metal` (`0.81.1`); cualquier actualizacion de la cadena de herramientas puede romper los bloqueos afinados.
- La conmutacion de stack exige que no haya renders activos y falla en cerrado ante errores de sonda; requiere conocimiento operativo del bloqueo (`lock`) y del cooldown (`H3_STACK_SWITCH_COOLDOWN_S=60`).
- La licencia Apache-2.0 permite uso comercial, pero el modelo base (`MiniMaxAI/MiniMax-H3`, `Comfy-Org/MiniMax-H3`) puede tener condiciones adicionales que no se detallan en la informacion disponible y deben verificarse antes de produccion.
- El hardware requerido (4× P150) no es de consumo general; no hay datos sobre ejecucion en GPUs de consumo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/TrevSpacer/Minimaxh3-Flux3-4p150
- Repositorio GitHub (`v1.19.0`): https://github.com/TrevSpacer/Minimaxh3-Flux3-4p150
- Variante 2×-3× P150: https://github.com/TrevSpacer/tt-minimax-h3-3p150
- Variante 1× P150 con FLUX 3: https://github.com/TrevSpacer/tt-flux3-1p150
- Perfil del autor: https://github.com/TrevSpacer
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Modelo base (Comfy-Org): https://huggingface.co/Comfy-Org/MiniMax-H3
- Licencia: https://huggingface.co/TrevSpacer/Minimaxh3-Flux3-4p150/blob/main/LICENSE
