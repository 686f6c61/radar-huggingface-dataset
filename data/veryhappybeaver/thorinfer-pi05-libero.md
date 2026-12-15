# VeryHappyBeaver/ThorInfer-pi05-libero

## Resumen

ThorInfer-pi05-libero es un paquete de pesos pre-empaquetados para inferencia en tiempo real del modelo de vision-lenguaje-accion (VLA) π0.5 de Physical Intelligence, adaptado y optimizado específicamente para la NVIDIA Jetson AGX Thor (arquitectura Blackwell, SM110). Lo publica el desarrollador VeryHappyBeaver como parte del proyecto ThorInfer, cuyo objetivo es ejecutar el checkpoint oficial `pi05_libero` de OpenPI en hardware embebido con cuantización FP8 nativa y kernels escritos con CUTE DSL.

El modelo se deriva de `google/paligemma-3b-pt-224` (un VLM de aproximadamente 3.000 millones de parámetros) y está especializado en tareas de manipulación robótica del benchmark LIBERO. Su relevancia radica en que reduce la latencia de extremo a extremo de 240 ms (4,2 Hz) en PyTorch BF16 a 27,8-32,2 ms (31-36 Hz) en FP8 sobre Jetson AGX Thor, manteniendo una similitud de acciones (coseno) de 0,9999 frente a la referencia BF16 y una tasa de éxito en LIBERO de en torno al 96 %, lo que habilita control robótico en bucle cerrado a frecuencias prácticas.

El repositorio incluye pesos FP8 por etapas (encode, prefill, denoise), metadatos de calibración, tokenizador PaliGemma y, en el paquete completo, los pesos de referencia en PyTorch BF16. El tamaño total del repositorio es de 10,9 GB, aunque el paquete rápido de inferencia ocupa 3,42 GiB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (vision-lenguaje-accion) basada en PaliGemma-3B (transformer) con cabecera de difusion para acciones (flujo de denoising Euler de 10 pasos) |
| Parametros totales | Aproximadamente 3.000 millones (heredados de PaliGemma-3B); no se detalla el desglose exacto |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP8 (SM110 nativo), BF16 (referencia PyTorch) |
| Idiomas soportados | No disponible (el modelo es de robotica; el tokenizador PaliGemma soporta multilingue pero no se detalla) |
| Licencia | Gemma Terms of Use para los pesos derivados de PaliGemma/Gemma; Apache-2.0 para el codigo de inferencia ThorInfer |
| Formato de pesos | safetensors (FP8 por etapas: encode_opt, prefill_opt, denoise_opt; BF16 model.safetensors en el paquete completo) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura π0.5 de Physical Intelligence: un backbone VLM PaliGemma-3B que procesa observaciones visuales (2 o 3 imagenes) y texto de instruccion, seguido de una cabecera de politica basada en difusion que genera secuencias de acciones mediante denoising iterativo (10 pasos Euler, `action_horizon=10`). El checkpoint original `pi05_libero` fue entrenado por Physical Intelligence sobre el dataset LIBERO para tareas de manipulacion, y este repositorio redistribuye esos pesos convertidos a FP8 para SM110.

La innovacion tecnica principal es el empaquetado hardware-nativo: los pesos se organizan en tres etapas (encode, prefill, denoise) con calibracion FP8 alineada a 32 fotogramas de entrenamiento de `physical-intelligence/libero`, disjuntos de las 40 observaciones de evaluacion. Los kernels se implementan con CUTE DSL para aprovechar las unidades FP8 de la Jetson AGX Thor. No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en el checkpoint original.

## Capacidades

- Generacion de acciones roboticas a partir de observaciones visuales e instrucciones en lenguaje natural (politica VLA).
- Razonamiento visuoespacial para manipulacion de objetos en entornos simulados LIBERO.
- Procesamiento de 2 o 3 imagenes por paso de inferencia (modos 2-Image y 3-Image configurables).
- Denoising de acciones con horizonte de 10 pasos y 10 iteraciones Euler.
- Control en bucle cerrado con replanificacion cada 5 pasos (`replan_steps=5`).
- Inferencia en tiempo real a 31-36 Hz sobre Jetson AGX Thor en modo MAXN.
- No se documentan capacidades de tool calling, agentes multi-paso, vision general, audio ni modo de razonamiento explicito.

## Casos de uso

- Control de robots manipuladores en simulacion LIBERO: el modelo genera secuencias de acciones a 31-36 Hz, suficiente para bucle cerrado con replanificacion cada 5 pasos, logrando tasas de exito del 96 % en las cuatro suites del benchmark.
- Despliegue en robotica embebida con NVIDIA Jetson AGX Thor: el paquete FP8 de 3,42 GiB cabe en la memoria del modulo y evita depender de Google Cloud Storage, con verificacion SHA-256 automatica.
- Investigacion en VLA sobre hardware Blackwell: sirve como referencia reproducible para comparar latencias entre PyTorch BF16 (240 ms), TensorRT FP8 (52,1 ms) y ThorInfer FP8 (27,8-32,2 ms).
- Prototipado de politicas de manipulacion con instrucciones en lenguaje natural: el backbone PaliGemma permite condicionar acciones con texto ademas de imagenes.
- Evaluacion de cuantizacion FP8 en modelos de robotica: los 40 casos de similitud coseno de acciones (minimo 0,999372-0,999793) permiten validar degradacion numerica frente a BF16.
- Integracion en pipelines de robotica con requisitos de baja latencia: los 27,8 ms de extremo a extremo en modo 2-Image habilitan control reactivo en tareas que requieren respuesta sub-50 ms.
- Benchmarking comparativo de backends de inferencia (PyTorch eager, TensorRT, ThorInfer) sobre el mismo checkpoint `pi05_libero`.

## Benchmarks y rendimiento

| Backend (pi05_libero) | policy_e2e (MAXN) | model (MAXN) | Coseno de acciones (40 casos) | LIBERO bucle cerrado |
|---|---:|---:|---:|---:|
| PyTorch BF16 (eager) | 240,0 ms (4,2 Hz) | 236,4 ms | Referencia (1,000000) | 96,85 % (OpenPI) |
| NVIDIA TRT FP8 | 52,1 ms (19,2 Hz) | 51,3 ms | 0,999715 (min 0,999372) | No disponible |
| ThorInfer FP8 (3-Image) | 32,2 ms (31,1 Hz) | 31,6 ms | 0,999958 (min 0,999791) | 95,95 % / 96,90 % (media 96,43 %) |
| ThorInfer FP8 (2-Image) | 27,8 ms (36,0 Hz) | 27,2 ms | 0,999957 (min 0,999793) | 95,65 % / 96,50 % (media 96,08 %) |

Mediciones en MAXN de serie, 10 pasos Euler, `action_horizon=10`, media de 200 iteraciones. El coseno de acciones se evalua sobre 40 observaciones retenidas de LIBERO frente a PyTorch BF16 eager. LIBERO en bucle cerrado promedia 2 ejecuciones independientes (`replan_steps=5`, 4 suites x 10 tareas x 50 estados, `seed=7`).

## Requisitos de hardware

- VRAM/memoria: el paquete rapido FP8 ocupa 3,42 GiB en disco; el paquete completo con pesos BF16 ocupa aproximadamente 10,2 GiB. No se especifica el consumo de memoria en ejecucion, pero esta disenado para la memoria unificada de la Jetson AGX Thor.
- GPU objetivo: NVIDIA Jetson AGX Thor (Blackwell, SM110) en modo MAXN. Los kernels CUTE DSL y la cuantizacion FP8 son especificos de SM110.
- GPU consumer: no disponible; no se documenta compatibilidad con RTX 4090, A100, H100 ni otras arquitecturas. El empaquetado SM110 FP8 no es portable a GPUs sin soporte SM110.
- Opciones de despliegue: runtime propio ThorInfer (repositorio GitHub con scripts `download_weights.py`, `eval_cosine.py`, `infer_latency.py`), entorno `envs/optimized` gestionado con `uv`. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 27,8 ms (36,0 Hz) en 2-Image y 32,2 ms (31,1 Hz) en 3-Image para `policy_e2e` en MAXN; 31,6 ms y 27,2 ms respectivamente para el tiempo de modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento LIBERO | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThorInfer-pi05-libero (FP8) | ~3B (PaliGemma-3B) | No disponible | 96,08-96,43 % (bucle cerrado) | Gemma Terms + Apache-2.0 (codigo) | Hugging Face, 3,42 GiB (fast) |
| pi05_libero (OpenPI, BF16) | ~3B | No disponible | 96,85 % (OpenPI) | Apache-2.0 (checkpoint upstream) | Google Cloud Storage (`gs://openpi-assets`) |
| PaliGemma-3B-pt-224 (base) | ~3B | No disponible | No aplica (VLM general, no politica) | Gemma Terms of Use | Hugging Face (google/paligemma-3b-pt-224) |

No se dispone de datos de otros modelos VLA comparables (por ejemplo, OpenVLA o RT-2) en la informacion proporcionada.

## Limitaciones y advertencias

- Especificidad de hardware: los pesos FP8 y los kernels CUTE DSL estan optimizados para SM110 (Jetson AGX Thor); no hay evidencia de funcionamiento en otras GPU sin reempaquetado.
- Alcance de dominio: el modelo esta especializado en tareas LIBERO de manipulacion; no se documenta generalizacion a otros entornos roboticos o tareas fuera de ese benchmark.
- Licencia: los pesos derivados de PaliGemma/Gemma estan sujetos a los Google Gemma Terms of Use, que imponen restricciones adicionales para uso comercial frente a Apache-2.0. El codigo ThorInfer si es Apache-2.0.
- Riesgo de alucinacion: no se documenta, pero al ser una politica VLA las acciones generadas pueden ser incorrectas ante observaciones fuera de distribucion; la evaluacion se limita a 40 casos retenidos y al benchmark LIBERO.
- Contexto e idiomas: no se especifica longitud de contexto ni cobertura linguistica; el condicionamiento textual depende del tokenizador PaliGemma.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: proyecto muy reciente (creado el 10 de diciembre de 2026) sin validacion externa de la comunidad.
- Dependencia de metadatos de calibracion: la precision FP8 depende de `calibration_amax.safetensors` y `calibration_noise.safetensors` alineados a 32 fotogramas; su uso con datos fuera de esa distribucion puede degradar la similitud de acciones.
- No se documentan sesgos conocidos ni evaluaciones de robustez fuera de LIBERO.

## Enlaces

- Hugging Face: https://huggingface.co/VeryHappyBeaver/ThorInfer-pi05-libero
- Repositorio GitHub (codigo y documentacion): https://github.com/VeryHappyBeaver/ThorInfer
- Pagina del proyecto: https://veryhappybeaver.github.io/ThorInfer/
- Licencia ThorInfer (Apache-2.0): https://github.com/VeryHappyBeaver/ThorInfer/blob/master/LICENSE
- Google Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Checkpoint upstream OpenPI `pi05_libero`: `gs://openpi-assets/checkpoints/pi05_libero`
- Modelo base PaliGemma: https://huggingface.co/google/paligemma-3b-pt-224
- Dataset LIBERO: `physical-intelligence/libero` (commit `a4336d589d589045d1c56423ffdf3b88a0e19b1f`)
