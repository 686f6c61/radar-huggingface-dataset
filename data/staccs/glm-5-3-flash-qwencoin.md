# staccs/GLM-5.3-Flash-Qwencoin

## Resumen

GLM-5.3-Flash-Qwencoin es una distribucion derivada del modelo multimodal `zai-org/GLM-5.3-Flash`, publicada por el usuario `staccs` bajo el paraguas de su flota "QwenCoin". No es un reentrenamiento ni un ajuste fino: se trata de una cuantizacion a FP8 (E4M3) de los pesos originales a la que se anade un shard adicional de circuitos de consenso (`model-qwencoin-circuits.safetensors`) con tensores de hash SHA-256, matrices QWork/1 en INT16 y metadatos de herramientas. El modelo base conserva sus 321.323 millones de parametros y su naturaleza image-text-to-text.

La relevancia de esta ficha es doble. Por un lado, documenta un ejemplo de empaquetado de pesos con indexado dual seguro para loaders estandar (vLLM, SGLang, Transformers) sin romper la carga del modelo base. Por otro, evidencia un patron problematico: el autor mezcla infraestructura de verificacion criptografica y "consenso" con afirmaciones no verificables, y la propia model card reconoce que no se ha generado ni un solo token desde los checkpoints de su motor TensorFold. La informacion sobre arquitectura interna del modelo base (hidden size, numero de capas, contexto) no esta disponible en el repositorio.

El modelo se distribuye unicamente en safetensors FP8 (305,8 GiB en 62 shards), sin versiones GGUF ni cuantizaciones de menor precision, lo que lo hace inaccesible para hardware de consumo. Los idiomas declarados son ingles y chino, y la licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Glm5NextForConditionalGeneration` (`model_type: glm5_next`) |
| Parametros totales | 321.323.031.390 (321,3 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la model card indica que no hay config de atencion utilizable en el repo ni en el base) |
| Tipos de cuantizacion | FP8 (E4M3) unicamente; sin GGUF ni otras precisiones |
| Idiomas soportados | ingles, chino |
| Licencia | MIT |
| Formato de pesos | safetensors (62 shards, 305,8 GiB) + shard de circuitos `model-qwencoin-circuits.safetensors` (505,08 MiB) |
| Tamano del repo | 333,9 GB |
| Hidden size / capas / vocab | no disponible |
| Tensor count | 76.360 tensores unificados (76.108 base + 252 circuitos) |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo base es `Glm5NextForConditionalGeneration`, una arquitectura multimodal de tipo image-text-to-text de la familia GLM. No se dispone de informacion sobre el numero de capas, dimension oculta, mecanismo de atencion ni estrategia de entrenamiento (tokens, composicion del dataset, RLHF/DPO) en la informacion proporcionada. El repositorio no incluye `config.json` con esos campos rellenos: la propia model card los marca como `n/a`.

La intervencion de `staccs` consiste en cuantizar los pesos base a FP8 E4M3 sin modificar bits del modelo original ("0 bits modified" sobre los 76.108 tensores base) y anadir un shard de 252 tensores no cuantizados que implementan "circuitos de consenso": 164 tensores `sha256.*` en F32/I32, 72 tensores `qwork.v1.*` en INT16 y 16 tensores `qwencoin.aichat_fyi.*`. El empaquetado usa un indexado dual (`model.safetensors.index.json` para el base, `qwencoin-circuits.safetensors.index.json` para los circuitos) para que vLLM, SGLang y Transformers carguen el modelo base sin claves inesperadas. Se anade tambien una plantilla de chat "baked" (`qwen_hermes` / `qwen_hermes_json`) con 50 herramientas Qwencoin y aichat.fyi y sintaxis de tool calling tipo `<tool_call>`. No hay innovaciones de decodificacion, atencion lineal ni SSM documentadas.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Procesamiento de imagen y texto (pipeline image-text-to-text).
- Tool calling / function calling mediante plantilla de chat con sintaxis `<tool_call>{"name":...,"arguments":...}</tool_call>` y 50 herramientas predefinidas.
- Razonamiento multi-paso y agentico segun el diseno del modelo base (no verificable con datos del repo).
- Capacidades de "verificacion" criptografica de trazas de razonamiento mediante el shard de circuitos (SHA-256, QWork/1), de valor practico no demostrado.
- No se documentan capacidades de audio ni modo thinking explicito.

## Casos de uso

- Investigacion sobre empaquetado de pesos: sirve como referencia tecnica de como separar pesos base y artefactos auxiliares con indexado dual para no romper loaders estandar como vLLM o SGLang.
- Auditoria de integridad de modelos: el shard SHA-256 permite estudiar tecnicas de verificacion bit-exacta de tensores en pipelines de distribucion de modelos.
- Despliegue multimodal en ingles y chino: el modelo base puede usarse para tareas de descripcion de imagenes y dialogo multimodal, siempre que se disponga de hardware con al menos 306 GiB de VRAM para FP8.
- Tool calling en asistentes: la plantilla de chat con sintaxis de herramientas permite integrar el modelo en orquestadores de agentes que esperen formato Qwen/Hermes.
- Evaluacion comparativa de cuantizaciones FP8: util para medir la perdida de calidad de FP8 E4M3 frente a BF16 en un modelo de 321 mil millones de parametros.
- Estudio critico de model cards: caso de analisis de afirmaciones no verificables (consenso, circuitos, "warrant shards") en publicaciones de Hugging Face.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye un "Qualification Receipt" con veredicto `PASS` sobre los circuitos, pero no reporta metricas de calidad del modelo (MMLU, HumanEval, GSM8K ni similares).

## Requisitos de hardware

- VRAM estimada para inferencia: 305,8 GiB solo para pesos en FP8; el KV cache no se pudo dimensionar por falta de config de atencion.
- GPU recomendadas: no cabe en ninguna GPU consumer ni en una sola A100/H100 de 80 GB. Requiere multiples aceleradores (por ejemplo, 4x H100 80 GB o 8x A100 80 GB) en configuracion tensor-parallel.
- Consumer GPU: no cabe en RTX 4090 (24 GB) ni en GPUs de 36 GB. Tampoco en un Strix Halo de 128 GB (pool HIP medido de 107,87 GiB).
- Opciones de despliegue: Transformers y vLLM con safetensors FP8. No hay GGUF, por lo que llama.cpp y Ollama no son viables con este repo. SGLang es compatible con el layout de indexado dual.
- TensorFold (ROCm, MLX, MPS): anunciado como "coming", con PRs abiertos (#4, #5, #6) y sin ningun token generado aun desde sus checkpoints.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| GLM-5.3-Flash-Qwencoin | 321,3 mil M | no disponible | MIT | safetensors FP8 | Derivado con shard de circuitos; sin benchmarks |
| zai-org/GLM-5.3-Flash (base) | 321,3 mil M | no disponible | no disponible en esta ficha | safetensors | Modelo original de zai-org; misma arquitectura |
| Alternativas de ~300B multimodales | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la informacion proporcionada |

No se dispone de informacion suficiente para comparar con alternativas concretas de la misma categoria con datos contrastados.

## Limitaciones y advertencias

- La model card reconoce que no se ha generado ningun token desde los checkpoints del motor TensorFold; las capacidades de "consenso" y "warrant shard" no estan demostradas.
- El shard `model-qwencoin-circuits.safetensors` no esta cubierto por ningun manifiesto `qwencoin-circuits.json` (estado "pending bake").
- No hay config de atencion utilizable, por lo que no se puede dimensionar el KV cache ni confirmar la longitud de contexto real.
- Solo disponible en FP8: sin GGUF ni cuantizaciones de 4/8 bits, lo que excluye su uso en hardware de consumo.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta documentado.
- Riesgo de alucinacion inherente a un LLM de este tamano; no hay evaluaciones publicadas que lo cuantifiquen.
- La licencia MIT se aplica al empaquetado, pero conviene verificar la licencia del modelo base `zai-org/GLM-5.3-Flash` antes de uso comercial.
- El repositorio mezcla infraestructura criptografica y afirmaciones de "consenso" sin respaldo empirico; tratarlo con cautela en produccion.
- Solo 152 descargas y 0 likes en el momento de la consulta: baja validacion comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/GLM-5.3-Flash-Qwencoin
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash
- Motor TensorFold: https://github.com/staccDOTsol/TensorFold
- PRs de TensorFold: https://github.com/staccDOTsol/TensorFold/pull/4 , https://github.com/staccDOTsol/TensorFold/pull/5 , https://github.com/staccDOTsol/TensorFold/pull/6
- Especificaciones Leanify: https://github.com/staccDOTsol/qwencoin/tree/main/leanify/spec
- Trazas Leanify: https://huggingface.co/datasets/staccs/leanify-1-samples
- Kernel y recibos: https://huggingface.co/staccs/Leanify-1-Kernel
