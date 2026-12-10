# rohithbojja/qwen3.5-9b-sob-soup

## Resumen

qwen3.5-9b-sob-soup es un ajuste fino (fine-tune) del modelo Qwen/Qwen3.5-9B orientado especificamente a la generacion de salidas estructuradas en JSON y a la extraccion de informacion. Lo desarrolla el usuario rohithbojja y se distribuye bajo licencia Apache 2.0, aunque con acceso restringido (gated) en Hugging Face. El modelo parte de la arquitectura Qwen3-Next del modelo base y conserva sus 8.955.384.320 parametros (aproximadamente 9 mil millones).

El problema que aborda es concreto: garantizar que la respuesta de un LLM cumpla un esquema JSON con tipos correctos, rutas completas y valores fieles al texto de entrada. Para ello se ha ajustado sobre el dataset SOB (Structured Output Benchmark) de InterfazeAI, complementado con datos derivados de HotpotQA. El resultado declarado por el autor es una tasa de validez JSON del 99,89 % y una precision de valores del 87,24 % en el split de test de SOB.

Es relevante ahora porque la mayoria de los pipelines de agentes y de extraccion de datos dependen de que el modelo emita JSON parseable de forma consistente; un modelo de 9B especializado en esta tarea puede sustituir a modelos mucho mayores en ese rol concreto, con menor coste de inferencia y sin necesidad de tecnicas de constrained decoding en todos los casos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Qwen3-Next (modelo base Qwen/Qwen3.5-9B) |
| Parametros totales | 8.955.384.320 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el tag long-context sugiere ventana extendida, sin cifra publicada) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el autor evalua en bf16) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 17,9 GB |
| Acceso | restringido (gated), requiere aceptar condiciones |
| Libreria | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen3-Next del modelo base Qwen/Qwen3.5-9B, un transformer de aproximadamente 9 mil millones de parametros. El autor lo describe con los tags qwen3_next y qwen3.5, y lo evalua con un "bf16 Qwen3-Next repack", lo que confirma que la topologia subyacente es la de Qwen3-Next sin cambios estructurales; el ajuste es de pesos, no de arquitectura.

El entrenamiento es un fine-tune supervisado sobre el dataset interfaze-ai/sob (Structured Output Benchmark) y sobre datos derivados de hotpotqa/hotpot_qa. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron fases de RLHF o DPO. La innovacion principal es la especializacion: el modelo se optimiza para producir objetos JSON que respeten un esquema dado, con rutas completas, tipos correctos y valores literales extraidos del contexto, en lugar de para conversacion general.

## Capacidades

- Generacion de texto conversacional, heredada del modelo base Qwen3.5-9B.
- Salida estructurada en JSON: genera objetos que cumplen un esquema, con una tasa de validez declarada del 99,89 % en SOB.
- Extraccion de informacion: recupera valores del texto de entrada y los mapea a las rutas del esquema, con fidelidad declarada del 91,55 %.
- Cumplimiento de tipos: respeta tipos de dato (cadenas, numeros, booleanos, arrays, objetos anidados) con una metrica de type safety del 99,89 %.
- Cobertura de estructura: rellena las rutas exigidas por el esquema con una cobertura declarada del 99,26 %.
- Razonamiento multi-paso sobre documentos largos, segun el tag long-context y el uso de datos de HotpotQA (preguntas multi-salto).
- Capacidades multilingues: limitadas al ingles segun el campo de idiomas.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Extraccion de datos de contratos y facturas: el modelo recibe el texto del documento y un esquema JSON con campos como importe, fecha, partes y clausulas, y devuelve el objeto relleno. Es adecuado porque su metrica de fidelidad (91,55 %) penaliza valores inventados y su validez JSON es practicamente total.
- Pipelines de agentes con function calling: cuando el orquestador exige que la llamada a herramienta sea un JSON parseable, un modelo con 99,89 % de JSON pass rate reduce los reintentos y los fallos de parseo en produccion.
- Enriquecimiento de registros en ETL: dado un lote de textos no estructurados, el modelo genera registros con esquema fijo listos para insertar en una base de datos, con tipos garantizados al 99,89 %.
- Analisis de documentacion tecnica y papers: extraccion de entidades, relaciones y metadatos a partir de textos largos, apoyandose en el tag long-context y en el entrenamiento con datos multi-salto de HotpotQA.
- Normalizacion de respuestas de APIs heterogeneas: mapear respuestas de distintos proveedores a un esquema comun, usando la cobertura de estructura (99,26 %) para no dejar rutas vacias.
- Generacion de formularios y configuraciones: producir configuraciones YAML o JSON validas contra un esquema en herramientas internas, donde un error de sintaxis rompe el despliegue.
- Preprocesado para RAG: convertir fragmentos recuperados en objetos estructurados (titulo, seccion, afirmacion, fuente) antes de indexarlos, lo que mejora la trazabilidad de las citas.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de test de SOB (Structured Output Benchmark), text only, evaluados con el runner de InterfazeAI (vLLM 0.17.0, repack bf16 de Qwen3-Next). Metricas ponderadas por complejidad; el campo verified es false en todas.

| Metrica | Valor |
|---|---|
| Value accuracy (ponderada) | 0,8724 |
| Faithfulness (ponderada) | 0,9155 |
| JSON pass rate (ponderada) | 0,9989 |
| Path recall (ponderada) | 0,9939 |
| Structure coverage (ponderada) | 0,9926 |
| Type safety (ponderada) | 0,9989 |
| Perfect response rate (ponderada) | 0,5962 |
| Overall (media simple de las 7 metricas, text only) | 0,9098 |
| Overall (formula del leaderboard, entrada text-only: media x 5000/5324) | 0,8544 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni de otras tareas generales para este ajuste.

## Requisitos de hardware

- VRAM estimada en bf16: unos 18 GB solo para pesos (8,96 mil millones de parametros a 2 bytes), mas overhead de activaciones y cache KV; en la practica, 24 GB o mas para contexto largo.
- VRAM estimada en cuantizacion de 8 bits: en torno a 9-10 GB de pesos.
- VRAM estimada en cuantizacion de 4 bits: en torno a 5-6 GB de pesos, mas cache KV.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para despliegue en bf16; RTX 4090 (24 GB) para bf16 con contexto moderado o para 8 bits con contexto largo.
- Cabe en GPU de consumo: si, en RTX 4090 y RTX 3090 en 8 o 4 bits; en 16 GB (RTX 4080, 4070 Ti Super) solo con cuantizacion de 4 bits y contexto reducido.
- Opciones de despliegue: vLLM (usado por el autor en la evaluacion), TGI, transformers con accelerate, llama.cpp y Ollama si se generan pesos GGUF (no se confirma su publicacion en la informacion disponible).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Acceso |
|---|---|---|---|---|---|
| qwen3.5-9b-sob-soup | 8,96 B | no disponible | JSON estructurado y extraccion | apache-2.0 | gated |
| Qwen/Qwen3.5-9B (base) | ~9 B | no disponible | proposito general | no disponible | no disponible |
| Modelos generales de ~7-9 B | 7-9 B | variable | proposito general | variable | publico |

La comparacion cuantitativa con alternativas no esta disponible: no se han publicado en la informacion proporcionada resultados de otros modelos sobre SOB, y las metricas de este ajuste no son trasladables a benchmarks generales como MMLU o HumanEval.

## Limitaciones y advertencias

- Entrenado y evaluado solo en ingles; el rendimiento en castellano u otros idiomas no esta caracterizado.
- Las metricas de benchmark son declaradas por el autor y no estan verificadas de forma independiente (verified: false).
- La tasa de respuestas perfectas es del 59,62 %: en torno al 40 % de las respuestas contienen al menos un error (valor incorrecto, ruta omitida o tipo erroneo) aunque el JSON sea valido.
- Riesgo de alucinacion en valores: la fidelidad del 91,55 % implica que una parte de los valores extraidos puede no estar respaldada por el texto de entrada; conviene validar contra la fuente en dominios sensibles.
- Acceso restringido: requiere aceptar condiciones en Hugging Face, lo que puede complicar la automatizacion de descargas en CI/CD.
- El repositorio ocupa 17,9 GB, coherente con pesos en bf16; no se confirma la disponibilidad de cuantizaciones oficiales.
- Sin datos publicados sobre longitud de contexto efectiva, soporte de tool calling ni comportamiento en modo thinking; no deben asumirse.
- Al ser un fine-tune especializado, puede degradar el rendimiento en conversacion general respecto al modelo base.
- La licencia Apache 2.0 permite uso comercial, pero las condiciones del acceso gated en Hugging Face deben revisarse antes de redistribuir.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rohithbojja/qwen3.5-9b-sob-soup
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset SOB: https://huggingface.co/datasets/interfaze-ai/sob
- Dataset HotpotQA: https://huggingface.co/datasets/hotpotqa/hotpot_qa
- Runner y script de evaluacion de SOB: https://github.com/InterfazeAI/sob
