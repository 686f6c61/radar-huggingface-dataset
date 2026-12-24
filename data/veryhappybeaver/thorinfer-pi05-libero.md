# VeryHappyBeaver/ThorInfer-pi05-libero

## Resumen

ThorInfer-pi05-libero es un paquete de pesos pre-empaquetados para el checkpoint `pi05_libero` de Physical Intelligence (entrenado sobre el dataset LIBERO), distribuidos por el autor VeryHappyBeaver dentro de su proyecto ThorInfer. El objetivo es ejecutar una política de robot tipo VLA (vision-language-action) sobre una NVIDIA Jetson AGX Thor con arquitectura Blackwell SM110, aprovechando las unidades de cuantizacion FP8 y NVFP4 de la plataforma para reducir la latencia de inferencia sin depender de Google Cloud Storage para descargar el checkpoint original.

El modelo subyacente es `pi0.5`, una política VLA que se construye sobre el backbone PaliGemma-3B (`google/paligemma-3b-pt-224`), transforma observaciones visuales y linguísticas en acciones de robot y genera secuencias de acciones mediante un proceso de denoising de tipo flow matching (10 pasos Euler, `action_horizon=10`). ThorInfer distribuye versiones cuantizadas y pre-empaquetadas del modelo: un pack FP8 de 3,42 GiB, un pack FP8+NVFP4 de 2,60 GiB, un pack combinado de 4,63 GiB y un pack completo de 11,41 GiB que incluye los pesos de referencia en PyTorch BF16 (`model.safetensors`, 6,74 GiB).

La relevancia radica en que es el primer conjunto de artefactos publicos verificado para `pi05_libero` sobre Jetson AGX Thor con cuantizacion nativa SM110, con medidos de latencia de extremo a extremo de 19,0 ms (52,6 Hz) en configuracion FP8+NVFP4 de 2 imagenes, frente a 243,5 ms (4,1 Hz) del baseline en PyTorch BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA basada en el backbone PaliGemma-3B con cabecera de accion (flow matching / denoising); cuantizacion nativa SM110 FP8 y NVFP4 |
| Parametros totales | no disponible explicitamente (el backbone es PaliGemma-3B; el repo completo pesa 12,3 GB y `model.safetensors` 6,74 GiB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 y NVFP4 (SM110), con pesos de referencia BF16 |
| Idiomas soportados | no disponible |
| Licencia | Gemma (pesos derivados de PaliGemma/Gemma); el codigo de inferencia ThorInfer bajo Apache-2.0 |
| Formato de pesos | safetensors (empaquetados por etapas: `encode_opt`, `prefill_opt`, `denoise_opt`, `prefill_nvfp4_opt`, `denoise_nvfp4_opt`), mas tokenizer `paligemma_tokenizer.model` |

## Arquitectura y entrenamiento

El modelo base es `pi05_libero`, checkpoint oficial de OpenPI mantenido por Physical Intelligence, construido sobre `google/paligemma-3b-pt-224` y afinado sobre el dataset `physical-intelligence/libero`. La política se organiza en tres etapas funcionales cuyos pesos se empaquetan por separado en este repositorio: una etapa `encode` (procesamiento de imagen y texto), una etapa `prefill` (contextualizacion multimodal) y una etapa `denoise` (generacion de acciones mediante un denoiser iterativo). El bucle de inferencia ejecuta 10 pasos Euler con `action_horizon=10`.

El repositorio no publica el detalle del proceso de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF/DPO), solo la referencia al dataset LIBERO y al checkpoint oficial de OpenPI. Lo especifico de esta publicacion es la reempaquetacion: los pesos se transforman a formatos nativos Blackwell SM110 (FP8 y NVFP4) con metadatos de calibracion alineados a 32 frames (`calibration_amax.safetensors`, `calibration_noise.safetensors`) y kernels en CUTE DSL, de modo que el runtime no necesita realizar cuantizacion al vuelo. El contenido completo no se ha podido inspeccionar porque la copia del listado de ficheros se interrumpe en el README proporcionado.

## Capacidades

- Generacion de acciones de robot a partir de observaciones visuales y contexto linguistico (pipeline `robotics`).
- Control en bucle cerrado de tareas manipulativas del benchmark LIBERO (spatial, object, goal, long).
- Acepta 2 o 3 imagenes por paso de replanificacion, segun configuracion (`IMAGE_COUNT=2` o `IMAGE_COUNT=3`).
- Razonamiento multimodal heredado del backbone PaliGemma-3B (procesamiento de imagenes y texto).
- Denoising iterativo de acciones con 10 pasos Euler y horizonte de accion de 10.
- Soporte para tool calling / function calling: no disponible (no es un modelo de chat general).
- Soporte de agentes y razonamiento multi-paso: la politica opera en bucle de replanificacion (`replan_steps=5` en las evaluaciones), pero no tiene capacidad de planificacion simbolica autonoma documentada.
- Multilingue: no disponible; la politica no expone idioma como dimension util.
- Modos especiales: cuantizacion nativa FP8, NVFP4, kernel CUTE DSL, soporte launcher para Jetson AGX Thor (SM110, Blackwell) y mirrors via `HF_ENDPOINT`.

## Casos de uso

- Manipulacion de laboratorio en LIBERO: el modelo se usa directamente sobre las cuatro suites del benchmark (spatial, object, goal, long) para evaluar politicas de robot; con FP8+NVFP4 alcanza 96,68 % de media en bucle cerrado, apto para ciclos de investigacion con Jetson AGX Thor.
- Bucle de control en tiempo real a 20-50 Hz: la latencia de 19,0 ms (52,6 Hz) con IMAGE_COUNT=2 permite integrarlo como politica reactiva en robots de pinza paralela en los que el controlador necesita una nueva accion cada 20-40 ms.
- Prototipado en embarcado (edge robotics): con el pack NVFP4 (2,60 GiB) cabe en el almacenamiento y memoria disponible de una Jetson AGX Thor sin descargar los 6,74 GiB del BF16, util para desplegar en campo sin acceso a GCS.
- Comparativa reproducible de cuantizaciones: el repositorio incluye fixtures de `task_00` y scripts `eval_cosine.py` / `infer_latency.py` para medir la fidelidad de las acciones frente al BF16 de referencia; sirve para validar nuevas tecnicas de cuantizacion en un pipeline de investigacion.
- Integracion en pipelines de robotica de investigacion: sirve como checkpoint de partida sobre el que afinar con datos propios (por ejemplo, agarres nuevos) manteniendo el formato SM110 pre-empaquetado, lo que evita re-calibrar en cada iteracion.
- Demostraciones interactivas en Jetson: la pagina del proyecto y el repo incluyen scripts para latencia y evaluacion de cosine, adecuados para demos de investigacion o articulos tecnicos con numeros reproducibles en la misma maquina.
- Analisis de robustez de politicas VLA: con `IMAGE_COUNT=2` vs `3` y las variantes FP8 / NVFP4 se puede estudiar el compromiso entre precision de acciones (cosine 0,9997 con NVFP4 frente a 0,9999 con FP8) y throughput (52,6 frente a 35,9 Hz).

## Benchmarks y rendimiento

Datos medidos en Jetson AGX Thor con MAXN (10 pasos Euler, `action_horizon=10`, media de 200 iteraciones). La columna LIBERO closed-loop corresponde a la media de dos ejecuciones independientes (`replan_steps=5`, 4 suites × 10 tareas × 50 estados, `seed=7`).

| Backend (`pi05_libero`) | `policy_e2e` (MAXN) | `model` (MAXN) | 40-Case Action Cosine | LIBERO closed-loop |
|---|---:|---:|---:|---:|
| PyTorch BF16 (eager) | 243,5 ms (4,1 Hz) | 239,3 ms | Ref (1,000000) | 96,85 % (OpenPI) |
| NVIDIA TRT FP8 (oficial) | 54,0 ms (18,5 Hz) | 53,0 ms | ~0,9995 (NV oficial) | no disponible |
| NVIDIA TRT FP8+NVFP4 (oficial) | 48,8 ms (20,5 Hz) | 48,1 ms | ~0,99 (NV oficial) | no disponible |
| ThorInfer FP8 (3 imagenes) | 32,5 ms (30,8 Hz) | 31,8 ms | 0,999958 (min 0,999791) | 95,95 % / 96,90 % (med. 96,43 %) |
| ThorInfer FP8 (2 imagenes) | 27,9 ms (35,9 Hz) | 27,4 ms | 0,999957 (min 0,999793) | 95,65 % / 96,50 % (med. 96,08 %) |
| ThorInfer FP8+NVFP4 (3 imagenes) | 23,6 ms (42,3 Hz) | 22,7 ms | 0,999776 (min 0,999281) | no disponible |
| ThorInfer FP8+NVFP4 (2 imagenes) | 19,0 ms (52,6 Hz) | 18,3 ms | 0,999754 (min 0,999325) | 96,55 % / 96,80 % (med. 96,68 %) |

No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible; el modelo es una politica de robotica y no se evalua como modelo de lenguaje generico en esta publicacion.

## Requisitos de hardware

- GPU objetivo: NVIDIA Jetson AGX Thor con arquitectura Blackwell SM110. Las variantes FP8/NVFP4 dependen de las unidades especificas de esta plataforma.
- VRAM estimada: no disponible de forma explicita. Como referencia de peso en disco: pack NVFP4 2,60 GiB, pack FP8 3,42 GiB, pack combinado 4,63 GiB y pack completo con BF16 ~11,41 GiB (mas 6,74 GiB de `model.safetensors`).
- GPU de consumo: no. La arquitectura SM110 es propia de Jetson AGX Thor; no hay soporte documentado en RTX 4090, A100 u H100 dentro de este repositorio.
- Opciones de despliegue: scripts propios de ThorInfer (`scripts/download_weights.py`, `scripts/eval_cosine.py`, `scripts/infer_latency.py`) sobre un entorno uv con `envs/optimized`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput (MAXN): de 4,1 Hz en BF16 eager hasta 52,6 Hz en FP8+NVFP4 con 2 imagenes; el mejor equilibrio de fidelidad/throughput es FP8+NVFP4 2 imagenes (cosine 0,999754, LIBERO 96,68 %).
- Verificacion automatica de SHA-256 al descargar y soporte de mirror mediante `HF_ENDPOINT`.

## Comparativa con modelos similares

| Modelo | Tamano / base | Contexto | Rendimiento LIBERO | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThorInfer-pi05-libero (este) | PaliGemma-3B + cabecera de accion, pretrained SM110 | no disponible | 96,68 % (FP8+NVFP4, 2 imagenes, medicion local) | Gemma (pesos) / Apache-2.0 (codigo) | Hugging Face + GitHub |
| OpenPI `pi05_libero` (upstream) | PaliGemma-3B + cabecera de accion, BF16 | no disponible | 96,85 % (referencia) | OpenPI / Physical Intelligence | Google Cloud Storage |
| `pi0` / `pi0-fast` de Physical Intelligence | VLA sobre PaliGemma-3B (familia pi0) | no disponible | no disponible en la informacion proporcionada | Physical Intelligence / OpenPI | GitHub openpi |
| NVIDIA TRT `openpi_on_thor` (referencia) | Mismo `pi05_libero` en TensorRT | no disponible | no disponible | NVIDIA / jetson-ai-lab | jetson-ai-lab tutorial |

No se dispone de datos publicados en el repositorio sobre modelos de la misma categoria comparables fuera del ecosistema OpenPI, por lo que la comparativa se limita a las variantes del propio checkpoint y al cierre de TensorRT de NVIDIA.

## Limitaciones y advertencias

- El modelo esta especializado en el benchmark LIBERO y en tareas de manipulacion con el conjunto de datos `physical-intelligence/libero`; el rendimiento fuera de ese dominio (robots distintos, sensores distintos) no esta documentado.
- Los pesos cuantizados (FP8, NVFP4) introducen una perdida de fidelidad frente al BF16: la cosine minima reportada baja a 0,999281 en FP8+NVFP4 3 imagenes, y el LIBERO closed-loop de NVFP4 2 imagenes (96,68 %) es ligeramente inferior al del BF16 (96,85 %).
- Riesgo de alucinacion en el sentido de acciones no validas fisicamente: no hay filtro de seguridad ni de factibilidad documentado en las instrucciones de inferencia.
- Licencia dual: los pesos derivados de PaliGemma/Gemma se rigen por los Gemma Terms of Use, con obligaciones y restricciones de uso comercial que deben consultarse; solo el codigo ThorInfer es Apache-2.0.
- Requiere Jetson AGX Thor con SM110 y kernels CUTE DSL; no hay pesos GGUF ni soporte para GPU de consumo, lo que limita severamente la portabilidad.
- El repositorio no documenta longitudes de contexto, idiomas, ni el detalle del dataset de calibracion (solo `32-frame calibration metadata`); estos campos quedan como no disponibles.
- El paquete esta orientado a investigacion y produccion en embarcado: no incluye mecanismos de seguridad, telemetria ni controladores de robot completos; el usuario debe aportar el stack de control.
- El listado de ficheros del repositorio esta incompleto en la informacion proporcionada (se corta en `fixtures/libero_spatial/task_00/...`), de modo que puede haber artefactos adicionales no reflejados aqui.

## Enlaces

- Hugging Face: https://huggingface.co/VeryHappyBeaver/ThorInfer-pi05-libero
- Repositorio GitHub del proyecto: https://github.com/VeryHappyBeaver/ThorInfer
- Pagina interactiva del proyecto: https://veryhappybeaver.github.io/ThorInfer/
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- Checkpoint upstream (OpenPI, GCS): `gs://openpi-assets/checkpoints/pi05_libero`
- Referencia OpenPI: https://github.com/Physical-Intelligence/openpi
- Resultados LIBERO oficiales de OpenPI: https://github.com/Physical-Intelligence/openpi/blob/215abfb217dbac7d5f1273282331b9b1866c0479/examples/libero/README.md#results
- Tutorial NVIDIA Jetson AI Lab (openpi_on_thor): https://www.jetson-ai-lab.com/tutorials/openpi_on_thor/#performance
- Modelo base PaliGemma: https://huggingface.co/google/paligemma-3b-pt-224
- Dataset LIBERO: https://huggingface.co/datasets/physical-intelligence/libero
