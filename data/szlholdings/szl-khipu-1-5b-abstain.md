# SZLHOLDINGS/SZL-Khipu-1.5B-abstain

## Resumen

SZL-Khipu-1.5B-abstain es un ajuste fino (fine-tune) del modelo Qwen2.5-1.5B-Instruct, publicado por la organizacion SZLHOLDINGS en Hugging Face. Su proposito declarado no es mejorar las capacidades generales del modelo base, sino dotarlo de un comportamiento especifico de abstencion: la capacidad de reconocer cuando no dispone de informacion suficiente para responder y, en su lugar, declinar la respuesta en lugar de inventarla. El modelo se presenta como parte de una familia denominada Amawta (linea C) y lleva un nombre secundario en quechua, Amawta 1.5B-abstain, cuyo uso es unicamente de visualizacion.

Tecnicamente se trata de un transformer decoder-only de 1.543.714.304 parametros (aproximadamente 1,5 mil millones), derivado del checkpoint de Qwen2.5-1.5B-Instruct en cuantizacion de 4 bits de Unsloth. El repositorio incluye pesos en safetensors y GGUF, y declara compatibilidad con llama.cpp, lo que lo orienta a despliegues ligeros en hardware de consumo. La licencia declarada es Apache 2.0, heredada del modelo base.

La relevancia de este modelo es acotada y conviene enmarcarla con precision: no se trata de un lanzamiento de proposito general ni de un modelo con benchmarks estandar publicados. La propia model card indica explicitamente que los benchmarks estandar no se han ejecutado (NOT RUN), que el estado del modelo es un borrador de pull request no fusionado (HUB_PR_UNMERGED) y que el modelo permanece bloqueado y sin promocionar mientras no se resuelva su condicion de abstencion restringida. Es, por tanto, un artefacto experimental de nicho, interesante para quien investigue tecnicas de calibracion y abstención en modelos pequenos, pero no una opcion recomendada para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-1.5B-Instruct); no se detalla en la model card |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5-1.5B-Instruct soporta 32.768 tokens, pero la model card no lo confirma para este fine-tune) |
| Tipos de cuantizacion | GGUF (incluido en el repo); el modelo base de partida es una cuantizacion bnb-4bit de Unsloth |
| Idiomas soportados | en (ingles, segun el campo de idiomas del Hub) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors y GGUF (segun la model card: "adapter+gguf") |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-1.5B-Instruct, un transformer decoder-only con atencion por causalidad y mecanismos estandar de Qwen2.5 (RoPE, RMSNorm, SwiGLU). El autor no describe en la model card ninguna modificacion estructural propia: el trabajo consiste en un ajuste fino sobre el checkpoint de Unsloth en 4 bits, orientado a inducir un comportamiento de abstencion y de anclaje a evidencia (grounding). No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF, DPO o preferencias.

La model card aporta un sistema de "recibos" (receipts) firmados: un `training_receipt.signed.json` y un `eval_receipt.signed.json`, ambos con el mismo keyId (`89540347a69b789e`) y verificacion de firma correcta contra una clave embebida. Sin embargo, el propio autor advierte que ese keyId no se ha emparejado todavia con un registro publico de claves SZL, por lo que la raiz de confianza queda como UNKNOWN. Ademas, la lattice de evidencia marca HELD-OUT como UNKNOWN, STD BENCH como NOT_RUN y GITHUB como GAP (el repositorio de codigo fuente esta nombrado pero sin commit concreto). No hay innovaciones tecnicas documentadas mas alla del propio objetivo de abstención.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo base Qwen2.5-1.5B-Instruct.
- Abstencion calibrada: el modelo esta ajustado para declinar respuestas cuando no dispone de evidencia suficiente, en lugar de generar contenido no fundamentado.
- Grounding o anclaje a evidencia: se evalua su capacidad de ceñirse a la informacion proporcionada en el contexto.
- Generacion de planes validos: la evaluacion "plan valid" sugiere soporte para producir planes estructurados que superan una validacion.
- Razonamiento multi-paso basico, limitado por el tamano de 1,5B parametros del modelo base.
- Capacidades multilingues: limitadas al ingles segun el campo de idiomas del Hub; el modelo base Qwen2.5 tiene cobertura multilingue amplia, pero este fine-tune no la declara.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Vision, audio o modo de razonamiento explicito: no disponible.
- Compatibilidad con llama.cpp y con endpoints del Hub (tag `endpoints_compatible`).

## Casos de uso

- Investigacion sobre calibracion y abstención: util como caso de estudio reproducible para medir como un modelo de 1,5B responde ante preguntas fuera de su dominio de conocimiento, gracias a las metricas de abstencion declaradas (3/6 aciertos).
- Filtro de seguridad en pipelines RAG: desplegado como segunda pasada que verifica si la respuesta generada por un modelo mayor esta anclada en los documentos recuperados, declinando cuando no hay soporte textual.
- Generacion y validacion de planes estructurados: en entornos de automatizacion donde se requiere que el modelo emita planes que pasen un validador formal, aprovechando la tasa declarada de 11/11 en plan valid.
- Prototipado en hardware de consumo: con 1,5B parametros y pesos GGUF, cabe en portatiles y GPUs de gama media para experimentacion rapida con llama.cpp u Ollama.
- Evaluacion de tecnicas de fine-tuning sobre modelos pequenos: sirve como referencia de como se comporta un ajuste de comportamiento (no de conocimiento) sobre Qwen2.5-1.5B.
- Docencia y divulgacion: ejemplo didactico de model card con lattice de evidencia, recibos firmados y trazabilidad de procedencia, util para ensenar buenas practicas de documentacion de modelos.
- No recomendado como asistente de atencion al cliente ni en produccion general: su tamano, su limitacion al ingles y su estado de borrador no fusionado lo desaconsejan para esos escenarios.

## Benchmarks y rendimiento

Los unicos resultados disponibles son los declarados por el autor en el model-index, sobre conjuntos de evaluacion propios y con muestras muy pequenas. No se han ejecutado benchmarks estandar (MMLU, HumanEval, GSM8K, etc.).

| Tarea | Conjunto de evaluacion | Metrica | Resultado | Verificado |
|---|---|---|---|---|
| Plan valid | SZL plan valid (n=11) | pass_rate | 1,0 (11/11) | No |
| Grounding | SZL grounding (n=5) | pass_rate | 0,8 (4/5) | No |
| Abstention | SZL abstention (n=6) | pass_rate | 0,5 (3/6) | No |

Advertencia: los tamanos de muestra (11, 5 y 6 ejemplos) son demasiado reducidos para extraer conclusiones estadisticamente significativas, y la metrica `verified` figura como `false` en los tres casos. El autor declara explicitamente "standard_benchmarks: NOT_RUN".

## Requisitos de hardware

- VRAM estimada: en cuantizacion de 4 bits, aproximadamente 1,0-1,3 GB de pesos, mas overhead de contexto y KV cache; en FP16, unos 3,1 GB solo de pesos. Presupuesto practico de 2-4 GB de VRAM para inferencia comoda.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM. Una RTX 3060, RTX 4060, RTX 4090 o una A100/H100 lo ejecutan sin dificultad; en estas ultimas el cuello de botella sera la latencia de kernel, no la memoria.
- Cabe en GPU de consumo: si, ampliamente, incluidas GPUs integradas con suficiente memoria compartida y CPUs modernas via llama.cpp.
- Opciones de despliegue: llama.cpp (libreria declarada), Ollama, servidores compatibles con la API de OpenAI mediante llama.cpp, y endpoints del Hub (tag `endpoints_compatible`). vLLM y TGI no estan declarados en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada. Por el tamano, en una GPU de consumo se espera un throughput alto (decenas a centenares de tokens por segundo), pero no hay mediciones publicadas por el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmark estandar | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SZL-Khipu-1.5B-abstain | 1,54B | no disponible | NOT_RUN | Apache 2.0 | Publico en HF (borrador) |
| Qwen2.5-1.5B-Instruct (base) | 1,54B | 32.768 tokens | Resultados publicos de Qwen | Apache 2.0 | Publico en HF |
| Llama 3.2 1B Instruct | ~1,24B | 128.000 tokens | Resultados publicos de Meta | Llama 3.2 Community License | Publico en HF |
| SmolLM2-1.7B-Instruct | ~1,7B | 8.192 tokens (ampliable) | Resultados publicos de Hugging Face | Apache 2.0 | Publico en HF |

La comparacion relevante es contra su propio modelo base: SZL-Khipu anade un comportamiento de abstención y grounding a costa de no publicar mejoras medibles en tareas estandar y de limitarse al ingles. Frente a Llama 3.2 1B o SmolLM2-1.7B, carece de benchmarks comparables y de un contexto documentado, por lo que en cualquier evaluacion de proposito general el modelo base Qwen2.5-1.5B-Instruct o las alternativas citadas son opciones mas seguras.

## Limitaciones y advertencias

- Estado de publicacion: la model card indica `draft_state: HUB_PR_UNMERGED` y describe el modelo como bloqueado y sin promocionar mientras no se resuelva su condicion de abstencion restringida. No debe tratarse como un lanzamiento estable.
- Ausencia de benchmarks estandar: no hay resultados en MMLU, HumanEval, GSM8K ni similares. Las unicas metricas son propias, con muestras de 5 a 11 ejemplos y sin verificacion independiente.
- Raiz de confianza incompleta: los recibos de entrenamiento y evaluacion verifican su firma contra una clave embebida, pero el keyId no esta emparejado con un registro publico de claves SZL; la procedencia no es auditable de forma independiente.
- Hueco de codigo fuente: el repositorio GitHub figura como nombrado sin commit concreto (GITHUB: GAP), por lo que no se puede reproducir el entrenamiento.
- Conjunto de evaluacion retenido desconocido (HELD-OUT: UNKNOWN): no hay garantia de que las metricas no esten sobreajustadas a los ejemplos de evaluacion.
- Idioma: solo se declara ingles; el rendimiento en castellano no esta garantizado ni evaluado.
- Riesgo de alucinacion: aunque el objetivo del ajuste es reducirlo, la tasa de abstencion declarada es del 50% (3 de 6), lo que indica que el comportamiento dista de ser fiable.
- Tamano: con 1,5B parametros, el razonamiento complejo, las matematicas y el codigo de nivel produccion estan fuera de su alcance.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base y los recibos no aportan garantias; el autor no ofrece ninguna garantia de idoneidad.
- Nomenclatura: el nombre en quechua (Amawta) es solo de visualizacion y no implica ninguna promocion ni cambio de estado del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SZLHOLDINGS/SZL-Khipu-1.5B-abstain
- Revision concreta citada en los recibos: https://huggingface.co/SZLHOLDINGS/SZL-Khipu-1.5B-abstain/tree/7d587d6875251a3cf206148d6197202dbe74d442
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-1.5B-Instruct-bnb-4bit
- Modelo original de Qwen2.5-1.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Repositorio de codigo citado (sin commit concreto): `szl-holdings/szl-atelier`
- Papers, blogs y demos adicionales: no disponibles en la informacion proporcionada.
