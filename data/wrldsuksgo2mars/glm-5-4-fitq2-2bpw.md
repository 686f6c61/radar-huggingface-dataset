# wrldsuksgo2mars/GLM-5.4-FITQ2-2bpw

## Resumen

GLM-5.4-FITQ2-2bpw es una cuantizacion en formato FITQ 2.0 (1,98 bits por peso de media) del modelo multimodal zai-org/GLM-5.4-BF16, publicada por el usuario wrldsuksgo2mars. El modelo base es un transformer de arquitectura mixture-of-experts (MoE) con 54.427.041.528 parametros totales, torre de vision y una capa MTP (multi-token prediction) incluida. La cuantizacion comprime las matrices del modelo de lenguaje a una media de 1,98 bpw (1,94 bpw en los expertos enrutados), lo que reduce el peso en GPU a 189,56 GiB frente al BF16 original.

El problema que resuelve es el de servir un modelo MoE de gran tamano en un unico nodo con TP=1: los 203,64 GB en disco y los 189,56 GiB de pesos en GPU permiten cargar el modelo completo sin tensor parallelism nativo. Es relevante ahora porque demuestra que la asignacion de bits por sensibilidad de Fisher (width-map de FITQ 2.0) puede mantener precision en las proyecciones criticas mientras comprime agresivamente los expertos.

La contrapartida principal es que el formato FITQ 2.0 solo es compatible con el motor CuteAFD: `transformers`, vLLM y otros runtimes estandar no pueden cargar directamente este repositorio. El repo tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con torre de vision y capa MTP; 78 capas numeradas, con 75 capas MoE (capas 3-77) x 256 expertos |
| Parametros totales | 54.427.041.528 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FITQ 2.0 mixed-bit (codigos `fq0p5` a `fq6`, 0,50 a 6,00 bpw); embeddings en `int8row` con escala FP16; activaciones en `A8` dinamico por bloques de 128; tensores exactos en BF16 (normas, routers, metadatos del indexer, gates lineales y `lm_head` parcial) |
| Idiomas soportados | no disponible |
| Licencia | other (GLM-5.4 License del modelo base, enlazada en la model card) |
| Formato de pesos | FITQ 2.0 (`input_major`, 50 shards, safetensors); tamano en disco 203,64 GB (189,65 GiB) |

Datos adicionales de la model card:

| Propiedad | Valor |
|---|---|
| Modelo base | `zai-org/GLM-5.4-BF16@a546af7b525aac32187222e5fcff6a67ed960a08` |
| Anchura media | 1,98 bpw (1,94 bpw en expertos enrutados; objetivo 2,00 bpw) |
| Pesos de texto en GPU | 182,02 GiB (195,46 GB en shards) |
| Pesos totales en GPU | 189,56 GiB (incluye 0,49 GiB de vision + 7,05 GiB de drafter MTP) |
| Compatibilidad TP nativa | TP=1 |
| SHA-256 de pesos | `bd1cdf175608c3de69208b29480eefcb05a3491ef73b2b0aadb15bce9f0cdb1c` |
| SHA-256 del manifiesto | `b17a06078b86aa907e9ec71050d32d2dda8365c401be047df707749241634f55` |

## Arquitectura y entrenamiento

El modelo base GLM-5.4-BF16 es un transformer MoE multimodal. La model card del paquete cuantizado documenta la estructura por capas: 75 capas MoE (capas 3 a 77) con 256 expertos cada una, lo que suma 38.400 matrices fusionadas (`gate_up` + `down`); proyecciones densas (`attn`, `mlp`, `indexer`) y `lm_head`; una capa MTP empaquetada (capa 78, 535 tensores) y una torre de vision (`model.visual.*`). No se publican el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

La innovacion tecnica relevante esta en la cuantizacion: FITQ 2.0 aplica una asignacion de bits por sensibilidad de Fisher (width-map) con redondeo bilateral `H_out`, repartiendo codigos desde `fq0p5` (0,50 bpw) hasta `fq6` (6,00 bpw) segun la importancia de cada matriz. Los expertos enrutados concentran los codigos bajos (`fq2` y `fq2p5` cubren el 56,9% de los tensores), mientras que las proyecciones criticas y el `lm_head` suben a `fq4`-`fq6` o se mantienen en BF16 exacto (461 tensores, incluidos `q_a_proj`, `kv_a_proj_with_mqa`, `kv_b_proj`, `shared_experts` y dos `q_b_proj` protegidos por `recon_guard`). Los embeddings se codifican en filas de 8 bits con escala FP16. La calibracion se realizo sobre el dataset `wrldsuksgo2mars/GLM-5.4-sensitivity-FITQ-2.0.1-auto`.

## Capacidades

- Generacion de texto conversacional y multimodal: la pipeline declarada es `image-text-to-text`, con torre de vision cuantizada en `fq6` (124 tensores) y BF16 exacto (223 tensores).
- Razonamiento multi-paso y modo conversacional: los tags del repositorio incluyen `conversational`, `glm_loop` y `mixture-of-experts`.
- Decodificacion especulativa mediante la capa MTP empaquetada (drafter de 7,05 GiB, capa 78), que el autor incluye en el paquete.
- Capacidades de codigo, matematicas y tool calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Modo thinking con etiquetas think: no disponible en la informacion proporcionada.

## Casos de uso

- Servicio multimodal en un solo nodo: con TP=1 y 189,56 GiB de pesos en GPU, el modelo cabe en un nodo de 8 GPUs sin necesidad de tensor parallelism; se usaria para responder consultas imagen-texto y texto-texto desde un mismo punto de entrada.
- Evaluacion de tecnicas de cuantizacion extrema: el paquete sirve como referencia reproducible (manifiesto con 60.319 registros y SHA-256 por tensor) para comparar la perdida de calidad a 1,98 bpw frente al BF16 y frente al hermano de 3,25 bpw.
- Generacion asistida con decodificacion especulativa: la capa MTP incluida permite acelerar la inferencia en CuteAFD sin descargar un drafter separado.
- Investigacion en asignacion de bits por sensibilidad: los codigos por matriz (`fq0p5` a `fq6`) documentados permiten auditar que capas recibieron mas precision y correlacionarlo con metricas de calidad.
- Prototipado de pipelines de vision-lenguaje en entornos de investigacion con acceso a un nodo GPU: carga con `fitq verify` para validar integridad antes de servir.
- Despliegue de bajo ancho de banda de memoria: a 1,98 bpw el modelo reduce el trafico de pesos por token frente a BF16, adecuado para escenarios donde el ancho de banda de memoria es la restriccion principal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 189,56 GiB de pesos totales en GPU (182,02 GiB de texto + 0,49 GiB de vision + 7,05 GiB de drafter MTP), mas memoria para activaciones (cuantizacion dinamica `A8` por bloques de 128) y KV cache; el total supera los 200 GiB en la practica.
- GPU recomendadas: no disponible de forma explicita; por tamano de memoria, requiere un nodo con mas de 200 GiB de VRAM agregada. La compatibilidad nativa es TP=1, lo que implica un nodo con memoria por GPU suficiente o configuraciones multigpu no documentadas.
- Cabe en GPU consumer (RTX 4090, 24 GB): no; los pesos solos superan en mas de 7 veces la VRAM de una RTX 4090.
- Opciones de despliegue: exclusivamente CuteAFD (motor indicado por el autor). `transformers`, vLLM, llama.cpp, Ollama y TGI no pueden cargar directamente este repositorio FITQ 2.0. Verificacion de integridad con `fitq verify .`.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Runtime | Disponibilidad |
|---|---|---|---|---|---|---|
| GLM-5.4-FITQ2-2bpw (este) | 54.427.041.528 | no disponible | FITQ 2.0, 1,98 bpw, 203,64 GB | other (GLM-5.4 License) | CuteAFD | 0 descargas, 0 likes |
| wrldsuksgo2mars/GLM-5.4-FITQ2-3.25bpw | mismo modelo base | no disponible | FITQ 2.0, 3,25 bpw | other | CuteAFD | repo hermano del mismo autor |
| zai-org/GLM-5.4-BF16 | 54.427.041.528 | no disponible | BF16 exacto | other (GLM-5.4 License) | runtimes estandar | modelo base oficial |

Los tres comparten arquitectura y modelo base; la diferencia esta en la tasa de compresion (1,98 frente a 3,25 bpw) y en el consiguiente compromiso entre huella de memoria y fidelidad numerica. No se dispone de datos de benchmarks para comparar rendimiento entre ellos.

## Limitaciones y advertencias

- Incompatibilidad de runtime: la model card advierte explicitamente de que `transformers`, vLLM y otros runtimes estandar no pueden cargar este repositorio FITQ 2.0; solo CuteAFD lo soporta.
- Cuantizacion agresiva: 1,98 bpw de media (1,94 bpw en expertos enrutados) con codigos tan bajos como 0,50 bpw implican riesgo de degradacion de calidad frente al BF16; no se publican metricas que la cuantifiquen.
- Riesgo de alucinacion: inherente a un modelo de lenguaje generativo; no hay evaluacion publicada de tasas de alucinacion en este paquete.
- Idiomas: no se documentan los idiomas soportados; no se puede asumir cobertura multilingue.
- Contexto: la longitud de contexto no esta disponible en la informacion proporcionada.
- Licencia: la licencia es "other" (GLM-5.4 License); las restricciones de uso comercial deben consultarse en el fichero `LICENSE` copiado del modelo base.
- Un solo nodo: la compatibilidad nativa es TP=1; no se documenta comportamito con tensor parallelism.
- Madurez y validacion: el repositorio tiene 0 descargas y 0 likes, lo que indica ausencia de validacion comunitaria; se recomienda `fitq verify .` antes de cualquier uso en produccion.
- Requisitos de memoria muy altos: mas de 200 GiB de VRAM agregada excluyen GPU consumer y configuraciones de un solo acelerador de 80 GB.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/wrldsuksgo2mars/GLM-5.4-FITQ2-2bpw
- Modelo base: https://huggingface.co/zai-org/GLM-5.4-BF16
- Licencia del modelo base: https://huggingface.co/zai-org/GLM-5.4-BF16/blob/a546af7b525aac32187222e5fcff6a67ed960a08/LICENSE
- Repositorio hermano (3,25 bpw): https://huggingface.co/wrldsuksgo2mars/GLM-5.4-FITQ2-3.25bpw
- Dataset de calibracion y sensibilidad: https://huggingface.co/datasets/wrldsuksgo2mars/GLM-5.4-sensitivity-FITQ-2.0.1-auto
- Toolkit FITQ: https://github.com/Morrowmake/fitq
- Motor de inferencia CuteAFD: https://github.com/tpurtell/cuteafd
