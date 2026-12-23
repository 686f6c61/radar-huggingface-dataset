# SpacemiT/Laya-Multilingual-Pilot-322M

## Resumen

Laya-Multilingual-Pilot-322M es un checkpoint de clasificación de texto e intenciones publicado por SpacemiT, afinado a partir de `convaiinnovations/laya-multilingual` (arquitectura mmBERT-base, 322M de parámetros). Se distribuye exclusivamente en formato ONNX (FP32 y FP16) junto con el flujo de conversión XSlim y código de despliegue en C++17, orientado a las plataformas RISC-V con aceleradores de IA de SpacemiT (K3 y K1).

El modelo sigue el paradigma Laya de "System 1": un modelo de decisión no autorregresivo que, dado un estado en texto estructurado o plano y un conjunto de preguntas tipadas (`choice`, `score`, `noul`), devuelve decisiones discretas y probabilidades calibradas en un único pase directo, sin decodificación autorregresiva. Este checkpoint "pilot" está afinado específicamente para clasificación multilingüe de comandos e intenciones en robótica.

Su relevancia radica en que combina inferencia de baja latencia (un solo forward pass) con calibración de probabilidades y despliegue nativo en hardware RISC-V de bajo consumo, lo que lo hace apto para sistemas embebidos y robóticos donde no cabe un LLM generativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | mmBERT-base (transformer encoder, no autorregresivo, paradigma de decisión "System 1") |
| Parametros totales | 322M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP32 (opset 17) y FP16 (opset 20, convertido con SpacemiT XSlim) |
| Idiomas soportados | multilingüe: zh, en, ja, fr, es, de, ko |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`laya.fp32.onnx` 1,20 GiB; `laya.fp16.onnx` 614 MiB) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de tipo mmBERT-base con 322M de parámetros, entrenado en el marco no autorregresivo de Laya: en lugar de generar texto token a token, recibe una secuencia de entrada con marcadores de opción (`marker_pos`, `marker_mask`) y un tipo de pregunta (`qtype`: 0=choice, 1=score, 2=noul), y produce `logits` sobre las opciones y `act_logits` de activación en un único pase. La salida incluye probabilidades calibradas, lo que permite usar el modelo como clasificador con umbrales fiables.

El checkpoint deriva de `convaiinnovations/laya-multilingual` mediante fine-tuning para clasificación multilingüe de comandos e intenciones de robot. El repositorio incluye el flujo reproducible de conversión FP32→FP16 con `spacemit-com/xslim`, configuración de runtime para K3 (núcleos de IA 8–15, backend Default, 4 hilos) y K1 (núcleos 0–3), y un binario de inferencia C++17 (`laya_infer`) que carga el Execution Provider de SpacemiT vía la API Plugin EP de ONNX Runtime (>= 1.31.1). No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO.

## Capacidades

- Clasificación de intenciones y comandos multilingües (zh, en, ja, fr, es, de, ko) en un único forward pass.
- Decisión tipada con tres modalidades de pregunta: `choice` (selección entre opciones), `score` (puntuación) y `noul` (sin opción válida).
- Salida de probabilidades calibradas (`logits` y `act_logits`), apta para umbrales y decisiones sensibles a la confianza.
- Procesamiento de estado en texto estructurado o plano junto con preguntas tipadas.
- No autorregresivo: sin decodificación iterativa, con latencia predecible.
- Inferencia sobre ONNX Runtime con Execution Provider de SpacemiT en RISC-V (K3 y K1).
- No dispone de generación de texto libre, tool calling, agentes multi-paso ni capacidades de visión o audio según la información disponible.

## Casos de uso

- Clasificación de comandos de robot en producción: el modelo recibe la transcripción del usuario (por ejemplo, "请把桌上的水杯拿过来") y devuelve la intención (`fetch`) con probabilidad calibrada, en un solo pase, lo que permite integrarlo en el bucle de control con latencia determinista.
- Enrutado de intenciones en asistentes de voz multilingües: al soportar siete idiomas, un mismo endpoint puede clasificar la intención del usuario sin modelos separados por idioma.
- Despliegue en robótica embebida con RISC-V: los pesos FP16 (614 MiB) y el binario C++17 `laya_infer` permiten ejecutar inferencia en placas SpacemiT K3/K1 sin GPU, usando los núcleos de IA dedicados.
- Filtrado y moderación de peticiones: la modalidad `noul` permite detectar entradas que no corresponden a ninguna acción válida antes de pasar a un sistema generativo.
- Puntuación y priorización de opciones: la modalidad `score` sirve para ordenar candidatos (por ejemplo, destinos o acciones) con probabilidades calibradas en pipelines de planificación.
- Evaluación de precisión en dispositivo: el repositorio incluye `evaluate.py`, suites de casos (`cases/`) y tests unitarios para validar la precisión del modelo tras la conversión FP16 en el hardware objetivo.
- Integración en SDK de intenciones: mediante `IntentEngine` de `spacemit-com/model-zoo-intent` se puede incorporar la clasificación como componente de un SDK multi-backend C++/Python.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 614 MiB para los pesos FP16 y 1,20 GiB para FP32, más el overhead del runtime ONNX.
- Hardware objetivo: plataformas SpacemiT K3 (núcleos de IA A100 en CPUs 8–15) y K1 (CPUs 0–3), con Execution Provider `libonnxruntime_ep_spacemit.so` y `libspert.so.1`.
- No está orientado a GPU; no se documentan requisitos para A100, H100 ni RTX 4090.
- Opciones de despliegue: ONNX Runtime >= 1.31.1 con Plugin EP de SpacemiT, binario C++17 `laya_infer` y evaluador Python `evaluate.py`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Configuración recomendada en K3: 4 hilos en los núcleos 8–11, backend Default (`configs/K3/runtime.json`).
- Latencia y throughput: no disponibles en la información proporcionada; el script de inferencia admite `--warmup` y `--runs` para medirlos.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada. Como referencia estructural, el propio repositorio cita el modelo base `convaiinnovations/laya-multilingual` (misma arquitectura mmBERT-base de 322M, sin el fine-tuning específico para comandos de robot) y la línea de modelos de decisión Laya/Vega descrita en el preprint asociado.

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Laya-Multilingual-Pilot-322M | 322M | no disponible | ONNX FP32/FP16 | Apache-2.0 | Fine-tune para intenciones de robot en RISC-V |
| convaiinnovations/laya-multilingual | 322M | no disponible | no disponible | no disponible | Modelo base del que deriva |
| Laya/Vega (línea del preprint) | no disponible | no disponible | no disponible | no disponible | Modelos de decisión no autorregresivos con probabilidades calibradas |

## Limitaciones y advertencias

- Es un modelo de clasificación/decisión, no un generador: no produce texto libre ni mantiene conversaciones multi-turno.
- La longitud máxima de contexto no está documentada; secuencias más largas que el límite del encoder mmBERT-base podrían truncarse.
- Riesgo de alucinación no aplicable en el sentido generativo, pero sí existe riesgo de clasificación errónea cuando la intención queda fuera de las opciones definidas; la modalidad `noul` mitiga parcialmente este caso.
- Sesgos conocidos: no se documentan en la información disponible; al ser multilingüe, la precisión puede variar entre los siete idiomas soportados.
- El despliegue depende de componentes externos de SpacemiT (ONNX Runtime modificado, Plugin EP, Spine Runtime) que no se incluyen en el repositorio.
- El modelo está optimizado para K3/K1; en otras plataformas requeriría ONNX Runtime estándar sin el EP de SpacemiT, con rendimiento no garantizado.
- Licencia Apache-2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de licencia.
- El checkpoint es "pilot" y no se han publicado métricas de precisión ni benchmarks en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/SpacemiT/Laya-Multilingual-Pilot-322M
- Modelo base: https://huggingface.co/convaiinnovations/laya-multilingual
- Preprint asociado (DOI): https://doi.org/10.20944/preprints202611.0781.v1
- ONNX Runtime de SpacemiT: https://github.com/spacemit-com/onnxruntime
- SpacemiT Execution Provider: https://github.com/spacemit-com/spacemit-ep
- SpacemiT Spine Runtime: https://github.com/spacemit-com/spine-runtime
- SDK de intenciones: https://github.com/spacemit-com/model-zoo-intent
