# xpuenabler/GR00T-N1.7-3B-brils-seat-button-press-gcr5-recovery-v2-visual-mla100-mxq

## Resumen

GR00T-N1.7-3B-brils-seat-button-press-gcr5-recovery-v2-visual-mla100-mxq es un artefacto de despliegue en formato MXQ del modelo base GR00T-N1.7-3B, un modelo de tipo vision-language-action (VLA) orientado a robotica, afinado por el usuario xpuenabler sobre la tarea concreta de pulsar un boton de asiento en un entorno BRILLS. El modelo base pertenece a la familia GR00T de NVIDIA y aqui se distribuye compilado para el acelerador Mobilint MLA100 (ARIES, target `aries-rb`) mediante el compilador qbcompiler 1.4.1.

El repositorio no contiene pesos en safetensors ni GGUF, sino cuatro bloques MXQ precompilados (vision, language, encode y denoise_step) que suman aproximadamente 2,66 GB, junto con un paquete de artefactos de 19,5 GB para la fase de verificacion en el servidor MLA100. El modelo base tiene 3B parametros y una arquitectura de difusion de acciones con encoder de lenguaje, encoder visual y paso de denoising, coherente con el pipeline `robotics` de Hugging Face.

Su relevancia es acotada: se trata de un artefacto experimental, con 0 descargas y 0 likes, marcado explicitamente como no verificado en hardware MLA100 (`verified: false`). Es util como referencia para quien quiera reproducir el flujo de compilacion y despliegue de un VLA de NVIDIA en aceleradores NPU de Mobilint, no como modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (vision-language-action) con difusion de acciones; bloques separados vision, language, encode y denoise_step |
| Parametros totales | 3B (segun el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (longitudes de token observadas en calibracion: 194 y 195) |
| Tipos de cuantizacion | MXQ (formato propietario de Mobilint); cuantizacion con rotacion en el bloque language |
| Idiomas soportados | no disponible |
| Licencia | NVIDIA Open Model License (`nvidia-open-model-license`) |
| Formato de pesos | MXQ (4 bloques: vision 418 MB, language 819 MB, encode 205 MB, denoise_step 1.222 MB) |

## Arquitectura y entrenamiento

El modelo base GR00T-N1.7-3B es un modelo de robotica de tipo VLA que combina un encoder visual, un encoder de lenguaje y un modulo de generacion de acciones por difusion iterativa (denoise). El artefacto MXQ descompone esa arquitectura en cuatro subgrafos compilados de forma independiente: `vision` (417.845.979 bytes), `language` (819.499.955 bytes, con archivo de rotacion `.rotation.npy`), `encode` (205.489.369 bytes) y `denoise_step` (1.221.964.355 bytes). La compilacion se realizo con qbcompiler 1.4.1 en una GPU RTX 3090, con tiempos de 7m12s (encode), 33m56s (language), 96m36s (denoise_step) y 50m26s (vision), y picos de VRAM de entre 10.357 y 23.821 MiB sobre 24.576 MiB disponibles.

El afinamiento del modelo base se realizo sobre el dataset `geonmin-kim/brils-seat-button-press-gcr5-pressend-hold-recovery-v2` (tag `v3.0`, revision `4ef9f72`), centrado en la tarea de pulsar y mantener un boton de asiento con recuperacion. La calibracion para la cuantizacion MXQ uso 320 frames de ese dataset (5 instrucciones x 64, distribuidas por progreso de trayectoria y episodios), con 640 muestras para vision, 320 para language, 320 para encode y 1.280 para denoise_step. No se dispone de informacion sobre el numero total de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de acciones roboticas a partir de observaciones visuales e instrucciones en lenguaje natural (politica VLA).
- Control de tareas de manipulacion especificas: pulsacion y mantenimiento de un boton de asiento con recuperacion ante fallos.
- Procesamiento de observaciones visuales mediante el bloque `vision` y de instrucciones mediante el bloque `language`.
- Generacion iterativa de acciones mediante el bloque `denoise_step` (difusion).
- Ejecucion en acelerador NPU Mobilint MLA100 (ARIES) tras la fase de verificacion en servidor.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales: no se documentan modos de pensamiento, vision generativa ni audio.

## Casos de uso

- Investigacion en robotica de manipulacion: el modelo sirve como politica de referencia para la tarea de pulsar y mantener un boton de asiento en simulacion Isaac Sim, permitiendo comparar el comportamiento del checkpoint afinado con el modelo base.
- Despliegue en NPU Mobilint MLA100: el paquete MXQ permite ejecutar el VLA en el acelerador ARIES una vez completada la verificacion del servidor, reduciendo la dependencia de GPU en el borde.
- Reproduccion del flujo de compilacion VLA a MXQ: los scripts `brils/*.sh` y los logs de compilacion sirven como plantilla para compilar otros checkpoints GR00T con qbcompiler 1.4.1.
- Validacion de cuantizacion: los informes de error de cuantizacion incluidos en `mxq_brils_gcr5_v2visual/` permiten evaluar el impacto de la cuantizacion MXQ frente a la politica de referencia en GPU (coseno minimo >= 0,9 por bloque).
- Benchmark de latencia en NPU: el script `part2_latency.sh` permite medir latencia de inferencia del VLA en MLA100 y compararla con la ejecucion en CPU/GPU.
- Integracion en pipelines de robotica industrial: como politica de control de bajo nivel para tareas de pulsacion de botones en entornos simulados o reales, siempre que se valide la licencia y el hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos de rendimiento son los tiempos de compilacion y los picos de memoria GPU durante la generacion de los MXQ (encode 7m12s, language 33m56s, denoise_step 96m36s, vision 50m26s; pico maximo 23.821 MiB en vision). No hay metricas de precision de tarea, tasa de exito ni latencia de inferencia en MLA100.

## Requisitos de hardware

- VRAM para compilacion (GPU, RTX 3090): entre 10.357 y 23.821 MiB segun el bloque; el bloque `vision` es el mas exigente y roza los 24 GB.
- VRAM para inferencia: no disponible (el destino es NPU MLA100, no GPU).
- GPU recomendadas para compilacion: RTX 3090 (24 GB) es el minimo documentado; se recomienda A100 o H100 para mayor margen.
- Cabe en GPU consumer: si, en RTX 3090 para compilacion; para inferencia el destino es la NPU MLA100.
- Opciones de despliegue: Mobilint MLA100 con el repositorio `xpu-vla-for-mla100` (scripts `check_npu.sh`, `setup_env.sh`, `part2_unpack.sh`, `part2_verify_brils.sh`, `part2_action_compare_brils.sh`, `part2_latency.sh`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible; se mide con `part2_latency.sh` tras la verificacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Estado |
|---|---|---|---|---|---|
| GR00T-N1.7-3B-brils-seat-button-press-gcr5-recovery-v2-visual-mla100-mxq (este) | 3B | no disponible | MXQ (Mobilint) | NVIDIA Open Model License | No verificado en MLA100 |
| GR00T-N1.7-3B-brils-seat-button-press-gcr5-recovery-v2-visual (base) | 3B | no disponible | safetensors | NVIDIA Open Model License | Checkpoint de entrenamiento |
| GR00T-N1.7-3B (familia NVIDIA) | 3B | no disponible | safetensors | NVIDIA Open Model License | Modelo base general de robotica |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Estado experimental: el manifiesto marca `verified: false`; el artefacto es solo la Parte 1 (compilacion en GPU) y no se ha verificado en hardware MLA100. Es obligatorio ejecutar la Parte 2 en el servidor MLA100 antes de usarlo.
- Licencia: NVIDIA Open Model License, con condiciones de uso comercial que deben revisarse; no es una licencia permisiva tipo Apache 2.0.
- Tarea muy especifica: el afinamiento cubre unicamente la pulsacion y mantenimiento de un boton de asiento en el entorno BRILLS; no es un modelo generalista.
- Riesgo de alucinacion y sesgos: no disponible; no hay evaluaciones publicadas.
- Compatibilidad de codigo: el codigo GR00T incluido es mas antiguo que el usado en entrenamiento y rechaza la clave `strict_action_padding_mask`; se aplica `processor_config.compat.json` como parche.
- Conflictos en servidor: si hay otro conjunto MXQ de la familia `brils` (por ejemplo `-pressend`) en el mismo servidor, hay que mover sus logs `gr00t/logs/part1/` antes de descomprimir.
- Pasos no aplicables: los pasos LIBERO 2-4, 2-8 y 2-9 del manual no aplican porque el simulador de este modelo es Isaac Sim.
- Idiomas: no disponibles; no se documenta soporte multilingue.
- Repositorio con 0 descargas y 0 likes: sin validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/xpuenabler/GR00T-N1.7-3B-brils-seat-button-press-gcr5-recovery-v2-visual-mla100-mxq
- Modelo base: https://huggingface.co/xpuenabler/GR00T-N1.7-3B-brils-seat-button-press-gcr5-recovery-v2-visual
- Dataset de entrenamiento: https://huggingface.co/datasets/geonmin-kim/brils-seat-button-press-gcr5-pressend-hold-recovery-v2
- Repositorio de despliegue: `nota-github/xpu-vla-for-mla100` (referenciado en la model card)
- Licencia: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
