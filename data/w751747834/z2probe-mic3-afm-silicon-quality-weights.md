# W751747834/z2probe-mic3-afm-silicon-quality-weights

## Resumen

`W751747834/z2probe-mic3-afm-silicon-quality-weights` es un conjunto de tres adaptadores LoRA (formato PEFT) sobre el modelo base `Qwen/Qwen3.5-0.8B`, publicado por el equipo Z² Probe (Kun Zhao y Ziyi Wang, Universidad de Okayama, Japon) para el reto 1.12 (*Data quality*, Nanosurf Silicon WaveMode AFM) del hackathon Machine Learning for Microscopy 3 (MLM3). El modelo se concibe como un verificador de calidad de datos de microscopia de fuerza atomica (AFM) en modo WaveMode sobre obleas de silicio: dado un historial de mediciones de una sonda, debe estimar si el desgaste de la punta reduce la coherencia de las pendientes o si el ruido reduce el acuerdo entre pasadas.

Es relevante no por su rendimiento, sino por su caracter de **resultado negativo documentado y auditado**. El adaptador fallo un control preespecificado de eliminacion de evidencia (0/6 de abstencion en prompts con marcador `[missing]` en el fold de calibracion completa) y fue excluido de la evaluacion held-out en favor de un grader fisico sin pesos neuronales (`SiQual-Phys`, 72,1 ms en CPU). Los checkpoints se archivan como material reproducible de auditoria de calibracion, no como modelo listo para produccion.

El repo ocupa 0,1 GB y contiene tres snapshots `safetensors` de 10.822.656 parametros LoRA entrenables en FP32 cada uno (`r=16`, `alpha=32`, `dropout=0.0`), sin redistribuir los pesos del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer decoder-only (modelo base Qwen3.5-0.8B); `r=16`, `alpha=32`, `dropout=0.0` |
| Parametros totales | 10.822.656 parametros LoRA entrenables (FP32) por checkpoint; el modelo base no se incluye |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el procedimiento de auditoria usa padding fijo de 512 tokens) |
| Tipos de cuantizacion | No disponible; los pesos archivados son FP32 |
| Idiomas soportados | No disponibles (el prompt de auditoria esta en ingles) |
| Licencia | Apache-2.0 (solo pesos del adaptador; no se redistribuyen pesos del modelo base) |
| Formato de pesos | `safetensors` (diccionarios de parametros nombrados de `peft.get_peft_model(...)`), 3 ficheros de 43.343.800 bytes cada uno |

## Arquitectura y entrenamiento

El adaptador se aplica mediante PEFT (LoRA) sobre `Qwen/Qwen3.5-0.8B` fijado en el commit `2fc06364715b967f1860aea9cf38778875588b17`. Cada checkpoint comparte una etapa inicial de calibracion sintetica de 900 ejemplos (digest de estado `82c7a6dc89c5cc2dab867a3e3eaa9d8846cae06ee35905106047e2268402e091`, semilla 112), seguida de una etapa de ajuste fino especifica de fold con 100 ejemplos (semilla 113). La optimizacion usa una funcion objetivo de entropia cruzada anclada por KL mas termino de Brier sobre pares de opciones en orden invertido.

Los tres folds son: `Albert.safetensors` (leave-Albert-out: sintetico + Bob), `Bob.safetensors` (leave-Bob-out: sintetico + Albert) y `deployment.safetensors` (calibracion completa: sintetico + Albert + Bob, excluido de la evaluacion held-out). No entraron en entrenamiento ni calibracion los escaneos held-out `Clara` o `Diana` ni superficies simuladas no vistas. La innovacion metodologica destacable es la auditoria de abstencion: durante el ajuste se regularizo con el token literal `unavailable`, pero en la auditoria se sustituyo por un marcador no visto `[missing]` en `k = 2, 3, 4` visitas para las tareas `wear` y `detail`, en ambos ordenes de opcion, extrayendo diferencias de logit en los IDs de token `(16, 17)` tras `Answer [`.

## Capacidades

- Clasificacion binaria de calidad de datos AFM WaveMode sobre silicio (deteccion de desgaste progresivo de punta y de perdida de detalle fino) a partir de un historial de mediciones.
- Razonamiento sobre series de metricas fisicas (`coherentSq`, `noise`, `lag`, `coherence`, `cutoff`, `gradient`, `slowGradient`, `radius`, `echo`, `localFRC`) presentadas en un bloque `<session_state>`.
- Formato de respuesta restringido a un numero de opcion (`[1]` o `[2]`), con evaluacion de probabilidad calibrada.
- Rechazo de ruido puro: 50/50 en los tres folds con probabilidad maxima de 0,133.
- No dispone de tool calling, capacidades de agente, vision, audio ni modo de razonamiento extendido en el ambito documentado.
- No hay evidencia de capacidades multilingues; el unico prompt documentado esta en ingles.

## Casos de uso

- **Auditoria de calibracion de modelos verificadores**: el caso de uso principal es reproducir el fallo de abstencion con `load_adapter.py --checkpoint deployment.safetensors --verify-empty` y comparar las probabilidades esperadas (0,608 a 0,693) frente al rango de abstencion `[0,45, 0,55]`. Sirve para estudiar por que un verificador con AUROC 1,000 en validacion no generaliza a evidencia ausente.
- **Investigacion sobre controles de eliminacion de evidencia**: los tres folds permiten analizar el efecto de sustituir un token de regularizacion (`unavailable`) por un marcador no visto (`[missing]`) en tareas de clasificacion con opciones.
- **Reproducibilidad de resultados negativos en hackathons**: el repositorio archiva digests SHA-256, semillas y el procedimiento exacto para replicar los logits emparejados en CPU con `make verify-stats`, sin necesidad de cargar el modelo base.
- **Referencia para diseno de graders fisicos**: documenta el contraste entre un grader determinista sin pesos (`SiQual-Phys`, 72,1 ms en CPU) y un verificador neuronal de 10,8 M de parametros LoRA, util para justificar arquitecturas ligeras en metrologia.
- **Estudio de anclaje KL y Brier en ajuste fino de LLM pequenos**: la combinacion de entropia cruzada anclada por KL con objetivo de Brier sobre pares de opciones invertidas es replicable con los hiperparametros documentados (`r=16`, `alpha=32`, 900 + 100 ejemplos).
- **Docencia en evaluacion de modelos**: ejemplo concreto de un modelo que supera controles internos (AUROC 1,000, Brier 2,99e-18, 0/144 inversiones de orden reales) y aun asi falla un control externo preespecificado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los unicos datos de evaluacion son controles internos del propio reto:

| Metrica | Albert (leave-Albert-out) | Bob (leave-Bob-out) | deployment (calibracion completa) |
|---|---|---|---|
| Control de ruido puro (`< 0,25`) | 50/50 | 50/50 | 50/50 (max 0,133) |
| Control de evidencia vacia `[missing]` (`[0,45, 0,55]`) | 0/6 FAIL | 3/6 FAIL | 0/6 FAIL |
| Probabilidades esperadas en 6 prompts vacios (`wear k=2,3,4; detail k=2,3,4`) | 0,593; 0,622; 0,637; 0,651; 0,651; 0,679 | 0,516; 0,500; 0,516; 0,693; 0,665; 0,693 | 0,608; 0,637; 0,637; 0,679; 0,665; 0,693 |
| AUROC en validacion | No disponible por fold | No disponible por fold | 1,000 |
| Brier en validacion | No disponible por fold | No disponible por fold | 2,99e-18 |
| Inversiones de orden reales | No disponible por fold | No disponible por fold | 0/144 |

Nota del autor: los tres folds evaluan los mismos 6 prompts vacios y 50 prompts de ruido puro, por lo que son diagnosticos a nivel de fold y no muestras independientes agrupadas.

## Requisitos de hardware

- **VRAM estimada**: el adaptador LoRA en FP32 ocupa 43.343.800 bytes (unos 41,3 MiB) por checkpoint; el modelo base Qwen3.5-0.8B debe cargarse aparte, pero no se dispone de datos de VRAM del base en la informacion proporcionada.
- **GPU recomendadas**: no disponible. El procedimiento de auditoria documentado se ejecuta en CPU; los logits emparejados se reproducen en CPU.
- **Consumer GPU**: no disponible; el repo no documenta requisitos de GPU.
- **Opciones de despliegue**: el autor proporciona `load_adapter.py`, que verifica digests SHA-256 y exige claves, formas y dtypes exactos de los 10.822.656 pesos LoRA FP32. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: el grader fisico alternativo `SiQual-Phys` corre en 72,1 ms en CPU y no requiere pesos neuronales; la latencia del adaptador LoRA no esta documentada.

## Comparativa con modelos similares

No disponible. No se han documentado modelos comparables en la informacion proporcionada. Como referencia estructural, el unico elemento contrastable es el grader fisico `SiQual-Phys` del mismo equipo, que no usa pesos neuronales y se ejecuta en 72,1 ms en CPU, frente a este adaptador LoRA de 10,8 M de parametros que fue excluido de la evaluacion held-out.

## Limitaciones y advertencias

- **Resultado negativo explicito**: los tres checkpoints fallan el control de abstencion con evidencia vacia (0/6, 3/6 y 0/6). El fold `deployment.safetensors` fue excluido de la evaluacion held-out; el nombre no implica aprobacion para produccion.
- **No es un modelo de proposito general**: solo se ha entrenado y auditado para la tarea de verificacion de calidad de datos AFM WaveMode sobre silicio del reto 1.12 de MLM3.
- **Riesgo de alucinacion en evidencia ausente**: el modelo asigna probabilidades de 0,608 a 0,693 a la clase positiva cuando no hay evidencia, es decir, no se abstiene y sesga hacia la deteccion de desgaste o perdida de detalle.
- **Generalizacion al marcador no visto**: el ajuste uso el token `unavailable` y la auditoria uso `[missing]`; el fallo sugiere dependencia del token de regularizacion, no una capacidad real de abstenerse.
- **Dependencia del modelo base**: los checkpoints son adaptadores PEFT que requieren `Qwen/Qwen3.5-0.8B` en el commit `2fc06364715b967f1860aea9cf38778875588b17`; no se redistribuyen pesos base.
- **Licencia**: Apache-2.0 para los pesos del adaptador; el codigo del repositorio asociado se distribuye bajo MIT. No hay restricciones comerciales adicionales documentadas, pero el uso en produccion no esta respaldado por evaluacion held-out.
- **Idiomas y contexto**: no hay datos de idiomas soportados ni de longitud de contexto; el unico prompt documentado esta en ingles y con padding fijo de 512 tokens.
- **Datos de benchmarks ausentes**: no hay MMLU, HumanEval, GSM8K ni comparativas con modelos de la misma categoria.

## Enlaces

- Hugging Face: https://huggingface.co/W751747834/z2probe-mic3-afm-silicon-quality-weights
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Repositorio de codigo (MIT): https://github.com/wong-ziyi/z2probe-mic3-afm-silicon-quality
- Informe de 2 paginas (PDF): https://github.com/wong-ziyi/z2probe-mic3-afm-silicon-quality/blob/main/submission/challenge_1_12/summary_2page_public.pdf
- Video de recorrido de 2 minutos (v1.0.1): https://github.com/wong-ziyi/z2probe-mic3-afm-silicon-quality/releases/tag/v1.0.1
- Panel interactivo de revision: https://www.wong-ziyi.com/z2probe-mic3-afm-silicon-quality/
