# staccs/Qwen3-4B-Instruct-2507-Qwencoin

## Resumen

Qwen3-4B-Instruct-2507-Qwencoin es una variante empaquetada del modelo Qwen/Qwen3-4B-Instruct-2507, publicado por el usuario staccs dentro de su flota "QwenCoin". El modelo base es un transformer denso de tipo `Qwen3ForCausalLM` con 4.022.468.096 parametros (4B), 36 capas, hidden size de 2560 y vocabulario de 151.936 tokens, desarrollado originalmente por Alibaba Qwen. Esta variante anade, junto a los pesos originales intactos, un shard de circuitos de consenso (`model-qwencoin-circuits.safetensors`, 505,08 MiB) con 252 tensores no cuantizados orientados a verificacion SHA-256, matrices QWork/1 INT16 y utilidades de la flota.

El interes practico del repositorio es doble. Por un lado, ofrece un modelo conversacional de 4B con licencia Apache 2.0 y pesos en safetensors bfloat16 (7,49 GiB) mas una cuantizacion GGUF Q4_K_M (2,33 GiB) lista para llama.cpp. Por otro, ilustra un patron de empaquetado "dual-index" que mantiene los tensores del modelo base bit a bit identicos y separa los circuitos adicionales en un indice propio, de modo que vLLM, SGLang y Transformers puedan cargar el modelo base sin errores de claves inesperadas.

Conviene subrayar que los circuitos Qwencoin no estan "horneados" en los pesos: la model card indica estado `pending bake` y ausencia del manifiesto `qwencoin-circuits.json`. Es, por tanto, un checkpoint del modelo base Qwen3-4B-Instruct-2507 con un shard auxiliar adjunto, no un modelo con capacidades nuevas demostradas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso `Qwen3ForCausalLM` (`model_type: qwen3`) |
| Parametros totales | 4.022.468.096 (4B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (la model card usa 8.192 tokens como referencia para el calculo de KV cache) |
| Tipos de cuantizacion | Q4_K_M (GGUF); pesos base en bfloat16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bfloat16, 3 shards, 7,49 GiB) + GGUF Q4_K_M (2,33 GiB) + shard de circuitos safetensors (505,08 MiB) |
| Hidden size | 2560 |
| Numero de capas | 36 |
| Vocabulario | 151.936 tokens |
| Precision base | bfloat16 |
| Tensores base | 398 (3 shards, 8,05 GB, sin modificar) |
| Tensores de circuitos | 252 (164 `sha256.*` F32/I32, 72 `qwork.v1.*` I16, 16 `qwencoin.aichat_fyi.*` U64/I32/U8) |
| Tensores unificados | 650 |
| SHA-256 del shard de circuitos | `140d1f59087adc50e43c045aadcbe0b4801367c35b53dca33028fe2c03d2a4da` |
| Plantilla de chat | `qwen_hermes` / `qwen_hermes_json` con 50 herramientas Qwencoin + aichat.fyi |
| Tamano del repo | 16,1 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only denso de la familia Qwen3, con 36 capas, hidden size 2560 y 4B parametros. La model card del repositorio no aporta detalles sobre el dataset de entrenamiento, numero de tokens, composicion de datos ni si hubo RLHF o DPO; esos datos corresponden al modelo original Qwen/Qwen3-4B-Instruct-2507 y no se reproducen aqui. Los pesos base se declaran "untouched — 0 bits modified" respecto al commit `cdbee75f17c01a7cc42f958dc650907174af0554` del modelo original.

La contribucion tecnica del repositorio es el empaquetado. Se usa un esquema `dual-index-strict-safe` con tres indices: `model.safetensors.index.json` (solo pesos base, para que vLLM, SGLang y Transformers carguen sin claves inesperadas), `qwencoin-circuits.safetensors.index.json` (mapea los 252 tensores de circuitos) y `model.merged.safetensors.index.json` (inspeccion unificada de 650 tensores sin colisiones de nombres). El `config.json` conserva todos los campos originales y anade los propios. El shard de circuitos incluye predicados SHA-256 en F32/I32, matrices QWork/1 en INT16 y utilidades de aichat.fyi; la model card advierte que cuantizar esos tensores a baja precision rompe el consenso bit-exacto, de ahi que se mantengan sin cuantizar y separados del modelo base.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del modelo base Qwen3-4B-Instruct-2507.
- Razonamiento y matematicas a nivel de un modelo de 4B (sin datos de benchmark en la informacion disponible).
- Generacion de codigo, con plantilla de chat que incluye soporte de tool calling en sintaxis `<tool_call>{"name":...,"arguments":...}</tool_call>`.
- Tool calling / function calling: la plantilla `qwen_hermes_json` incorpora 50 herramientas Qwencoin y aichat.fyi; la model card indica que las herramientas explicitas son "100% stock-identical" respecto al modelo base.
- Soporte de agentes y razonamiento multi-paso: la flota Qwencoin documenta un esquema Leanify/1 de cuatro capas (construccion de razonamiento, eleccion de premisas, encuadre de problema y criterios de solucion con compuertas de accion), pero no hay evidencia de que estos circuitos esten activos en este checkpoint (`pending bake`).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades especiales (vision, audio, modo thinking): no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente conversacional de bajo coste: el modelo Q4_K_M ocupa 2,33 GiB y cabe en GPUs de 24 GB con amplio margen, lo que permite desplegar un chatbot multi-turno en una sola RTX 4090 o incluso en hardware integrado con llama.cpp.
- Generacion de codigo en pipelines de CI/CD: la plantilla de chat expone tool calling en formato JSON, de modo que puede integrarse como paso de revision o autocompletado en herramientas que consuman la API de herramientas del modelo.
- Prototipado de agentes con herramientas: la plantilla incluye 50 herramientas predefinidas de la flota Qwencoin y aichat.fyi, util para experimentar con flujos de function calling sin construir el esquema desde cero.
- Despliegue en vLLM, SGLang o TGI: el indice `model.safetensors.index.json` esta estrictamente limitado a los pesos base, por lo que los servidores de inferencia estandar cargan el modelo sin errores de claves inesperadas.
- Inferencia en hardware consumer y movil: la cuantizacion GGUF Q4_K_M funciona en llama.cpp con backends HIP, Vulkan y Metal, lo que cubre GPUs AMD, Intel y Apple Silicon ademas de NVIDIA.
- Verificacion de integridad de pesos: el shard de circuitos incluye predicados SHA-256 y un SHA-256 publicado del propio shard, util para auditar que los pesos base no se han modificado en la distribucion.
- Experimentacion con el patron dual-index: el repositorio sirve como referencia para empaquetar artefactos auxiliares junto a un modelo sin romper la compatibilidad con los loaders estandar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: Q4_K_M ocupa 2,33 GiB de pesos; con KV cache fp16 a 8.192 tokens el total indicado por la model card es de 3,45 GiB (sin contar el estado de atencion lineal).
- Pesos en bfloat16: 7,49 GiB en 3 archivos, mas KV cache; requiere del orden de 10-12 GiB segun contexto.
- GPU recomendadas: cualquier GPU con 24 GB o mas (RTX 4090, A100, H100) para bfloat16; para Q4_K_M basta con 4 GB o mas de VRAM.
- Cabe en GPU consumer: si. La model card confirma que Q4_K_M cabe en los tiers de 24 GB, 36 GB y en el pool HIP medido de 107,87 GiB del Strix Halo de 128 GB.
- Opciones de despliegue: llama.cpp (backends HIP, Vulkan y Metal confirmados; arquitectura `qwen3` estandar), vLLM, SGLang y Transformers con el indice base; TensorFold (ROCm, MLX, MPS) esta en PRs abiertos y, segun la model card, "no token has been generated from any checkpoint yet".
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3-4B-Instruct-2507-Qwencoin | 4B | no disponible | Apache 2.0 | safetensors bf16, GGUF Q4_K_M | Incluye shard de circuitos auxiliar; base intacta |
| Qwen/Qwen3-4B-Instruct-2507 | 4B | no disponible | Apache 2.0 | safetensors | Modelo base original, sin shard de circuitos |
| Otros modelos de ~4B de la familia Qwen3 | ~4B | no disponible | Apache 2.0 | safetensors, GGUF | Alternativas de misma categoria; datos de rendimiento no disponibles |

No se dispone de datos de rendimiento comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- El shard de circuitos esta en estado `pending bake`: no existe `qwencoin-circuits.json` y el repositorio incluye un `model-qwencoin-circuits.safetensors` que ningun manifiesto cubre. No hay evidencia de que los circuitos aporten capacidades funcionales al modelo.
- TensorFold (ROCm, MLX, MPS) no ha generado ningun token desde ningun checkpoint; los loaders estan en PRs abiertos. No debe asumirse soporte operativo en esas plataformas.
- Los tensores de circuitos no deben cuantizarse a baja precision: la model card advierte que hacerlo rompe el consenso bit-exacto de los predicados SHA-256 y las matrices QWork/1 INT16.
- Riesgo de alucinacion: inherente a un modelo de 4B; no hay benchmarks publicados en la informacion disponible que permitan acotarlo.
- Sesgos conocidos: no disponibles en la informacion proporcionada; dependen del modelo base Qwen3-4B-Instruct-2507.
- Idiomas soportados: no disponibles; la model card no los declara.
- Longitud de contexto: no declarada en la informacion proporcionada; el calculo de KV cache usa 8.192 tokens como referencia, pero no confirma el limite real.
- Licencia Apache 2.0: permite uso comercial, pero el shard de circuitos y las herramientas de la flota Qwencoin (aichat.fyi, Leanify/1) pueden tener condiciones propias no detalladas en la informacion disponible.
- El modelo base se declara sin modificar, pero la presencia de un shard auxiliar de 505 MiB aumenta el tamano del repo a 16,1 GB y complica la auditoria si se compara con el original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/Qwen3-4B-Instruct-2507-Qwencoin
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- TensorFold (motor): https://github.com/staccDOTsol/TensorFold
- PR TensorFold #4: https://github.com/staccDOTsol/TensorFold/pull/4
- PR TensorFold #5: https://github.com/staccDOTsol/TensorFold/pull/5
- PR TensorFold #6: https://github.com/staccDOTsol/TensorFold/pull/6
- Especificaciones Leanify (`00`..`06`): https://github.com/staccDOTsol/qwencoin/tree/main/leanify/spec
- Trazas Leanify (dataset): https://huggingface.co/datasets/staccs/leanify-1-samples
- Kernel y recibos Leanify: https://huggingface.co/staccs/Leanify-1-Kernel
