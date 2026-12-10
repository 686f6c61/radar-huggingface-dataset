# staccs/gpt-oss-120b-Qwencoin

## Resumen

gpt-oss-120b-Qwencoin es una redistribución del modelo abierto gpt-oss-120b de OpenAI a la que el autor independiente staccs ha añadido un shard de tensores extra denominado "circuitos Qwencoin". El modelo base es un transformer denso de tipo GptOssForCausalLM con 116.829.156.672 parámetros totales, 36 capas, hidden size 2880 y vocabulario de 201088 tokens, publicado originalmente por OpenAI bajo licencia Apache 2.0. La modificación no altera ningún bit de los pesos originales: los 687 tensores del modelo base se mantienen intactos en precisión mxfp4 y se acompañan de 252 tensores adicionales sin cuantizar (164 de tipo sha256, 72 de tipo qwork.v1 y 16 de tipo qwencoin.aichat_fyi) que suman 505,08 MiB.

La relevancia de esta ficha es acotada y conviene ser explícito: no se trata de una mejora de capacidades del modelo, sino de un empaquetado experimental que mezcla pesos de un LLM con circuitos de consenso y verificación criptográfica propios del proyecto Qwencoin. El repositorio ocupa 201,3 GB e incluye únicamente safetensors en mxfp4 (121,5 GiB repartidos en 22 ficheros), sin versiones GGUF cuantizadas. El autor declara que el modo de circuitos está en estado "pending bake" y que no existe manifiesto `qwencoin-circuits.json` que cubra el shard incluido.

Para un desarrollador o investigador que busque un modelo de propósito general, la recomendación práctica es usar directamente openai/gpt-oss-120b y tratar este repositorio como un artefacto de investigación sobre empaquetado dual-index y verificación de integridad, no como un sustituto del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GptOssForCausalLM (transformer denso, `model_type: gpt_oss`) |
| Parametros totales | 116.829.156.672 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (la model card usa 8.192 tokens como referencia para el calculo de KV en fp16) |
| Tipos de cuantizacion | mxfp4 (pesos base); shard de circuitos sin cuantizar (F32/I32/I16/U64/U8) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (mxfp4), 22 ficheros, 121,5 GiB; indice dual (`model.safetensors.index.json` + `qwencoin-circuits.safetensors.index.json`) |
| Hidden size | 2880 |
| Numero de capas | 36 |
| Vocabulario | 201088 |
| Tensores totales | 939 (687 base + 252 de circuitos) |
| Tamano del repo | 201,3 GB |
| Modelo base | openai/gpt-oss-120b (commit `b5c939de8f754692c1647ca79fbf85e8c1e70f8a`) |
| SHA-256 del shard de circuitos | `140d1f59087adc50e43c045aadcbe0b4801367c35b53dca33028fe2c03d2a4da` |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de OpenAI con 36 capas, hidden size 2880 y un vocabulario de 201088 tokens, empaquetado originalmente en precisión mxfp4. Esta redistribución no entrena ni afina nada: los 687 tensores del modelo base se conservan bit a bit (el autor afirma "0 bits modified") y se distribuyen en 15 shards. Sobre esa base se añade un shard independiente de 505,08 MiB con 252 tensores sin cuantizar que implementan lo que el autor llama circuitos de consenso Qwencoin: 164 tensores `sha256.*` en F32/I32 para un ledger de veredictos SHA-256, 72 tensores `qwork.v1.*` en I16 para matrices de trabajo y 16 tensores `qwencoin.aichat_fyi.*` en U64/I32/U8.

La innovación técnica declarada no está en el modelo sino en el empaquetado: un layout de índice dual que permite que vLLM, SGLang y Transformers carguen el modelo base sin errores de claves inesperadas, mientras un segundo índice mapea los tensores de circuitos a su propio fichero. El autor justifica no cuantizar el shard de circuitos argumentando que hacerlo rompería la exactitud bit a bit de los pasos de predicado SHA-256 y de las matrices QWork/1 INT16. La model card menciona además un "warrant shard" Leanify/1 con cuatro capas de verificación de razonamiento de agentes (construcción de razonamiento, elección de premisas y axiomas, encuadre del problema y criterios de solución), pero no se aportan datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional heredada del modelo base gpt-oss-120b de OpenAI.
- Plantilla de chat horneada con dos variantes: `generic_openai` y `generic_openai_tools`.
- Soporte declarado de tool calling mediante sintaxis `openai_tools_jinja`, con 50 herramientas Qwencoin y aichat.fyi incluidas en la plantilla; el autor afirma que el campo `tools` es 100 % idéntico al stock.
- "Active mid-thought grounding": la plantilla incorpora anclaje de herramientas a mitad de razonamiento, según la model card.
- Verificación criptográfica de integridad: el shard de circuitos incluye tensores SHA-256 para un ledger de veredictos, con 53 vectores intactos probados y 0 discrepancias según el recibo de calificación.
- Razonamiento de agentes con verificación Leanify/1: la documentación describe comprobaciones de construcción de razonamiento, premisas, encuadre de juego y criterios de solución, aunque el modo de circuitos figura como "pending bake".
- Capacidades multilingües: no disponibles en la información proporcionada.
- Vision, audio y modo thinking explícito: no disponibles en la información proporcionada para esta redistribución.

## Casos de uso

- Investigación sobre empaquetado de pesos: el layout de índice dual permite estudiar cómo conviven tensores de un LLM con tensores auxiliares sin romper la carga en vLLM, SGLang o Transformers; útil para quienes diseñan formatos de distribución de modelos.
- Auditoría de integridad de checkpoints: el shard SHA-256 y el recibo de calificación (53 vectores, 0 discrepancias) sirven como caso de estudio para pipelines de verificación de pesos en producción.
- Experimentos con tool calling en plantillas horneadas: la plantilla `openai_tools_jinja` con 50 herramientas permite probar integración de function calling sin modificar el tokenizador ni el template en tiempo de ejecución.
- Reproducción de la documentación Leanify/1: los cuatro niveles de verificación de razonamiento descritos (premisas, axiomas, encuadre de juego, criterios de solución) son un material de referencia para quien investigue verificación formal de cadenas de razonamiento de agentes.
- Base para despliegues que requieran el modelo original con metadatos extra: si un equipo necesita gpt-oss-120b y quiere añadir su propio shard de tensores auxiliares, este repositorio documenta un patrón de índice dual reutilizable.
- Estudio de casos de licencias y redistribución: al conservar la licencia Apache 2.0 del modelo base y no modificar los pesos, es un ejemplo de redistribución compatible que puede analizarse en contextos de compliance.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye MMLU, HumanEval, GSM8K ni ninguna otra métrica de calidad; solo aporta datos de empaquetado (tamaños, hashes, número de tensores) y un recibo de calificación de integridad SHA-256 (53 vectores probados, 0 discrepancias).

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en safetensors mxfp4 ocupan 121,5 GiB; con KV en fp16 a 8.192 tokens se añaden 0,28 GiB (sin contar el estado de atención lineal), lo que da un total de 121,8 GiB.
- GPU de 24 GB: no cabe.
- GPU de 36 GB: no cabe.
- Strix Halo de 128 GB (pool HIP medido de 107,87 GiB): no cabe según la propia tabla del autor.
- GPU recomendadas para servir el modelo: no disponibles en la información proporcionada; por tamaño, requiere un nodo multi-GPU de gama alta (varias A100/H100) o memoria unificada superior a 122 GiB.
- Opciones de despliegue: transformers y vLLM con safetensors; el autor menciona SGLang como compatible con el índice estricto. No hay GGUF cuantizado en el repositorio, por lo que llama.cpp y Ollama no son viables con los ficheros publicados.
- TensorFold (ROCm, MLX, MPS): anunciado como "coming", con loaders en PRs abiertas (#4, #5, #6) y sin que se haya generado ningún token desde ningún checkpoint según la propia model card.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| staccs/gpt-oss-120b-Qwencoin | 116,8 B | no disponible | mxfp4 + shard sin cuantizar | Apache 2.0 | safetensors, 201,3 GB de repo |
| openai/gpt-oss-120b (base) | 116,8 B | no disponible | mxfp4 | Apache 2.0 | safetensors, sin shard de circuitos |
| Alternativas de ~100 B con contexto largo | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación relevante es contra el propio modelo base: esta redistribución añade 505,08 MiB de tensores auxiliares, un índice dual y una plantilla de chat con 50 herramientas, pero no modifica ningún peso del modelo original. Cualquier diferencia de calidad respecto a openai/gpt-oss-120b no está documentada con benchmarks.

## Limitaciones y advertencias

- El modo de circuitos figura como "pending bake" y no existe manifiesto `qwencoin-circuits.json` que cubra el shard incluido; el propio autor lo señala como estado incompleto.
- El shard `model-qwencoin-circuits.safetensors` viaja en el repositorio pero ningún manifiesto lo cubre, lo que puede generar confusión en pipelines de carga estrictos.
- TensorFold (ROCm, MLX, MPS) no está operativo: los loaders están en PRs abiertas y, según la model card, no se ha generado ningún token desde ningún checkpoint.
- No hay versiones GGUF cuantizadas, lo que excluye llama.cpp y Ollama y limita el despliegue a entornos con más de 122 GiB de memoria.
- El repositorio ocupa 201,3 GB, muy por encima de los 121,5 GiB de pesos, lo que encarece el almacenamiento y la descarga.
- No se aportan datos de benchmarks, evaluación de sesgos, tasas de alucinación ni comportamiento multilingüe; cualquier afirmación sobre calidad debe remitirse al modelo base original.
- La licencia Apache 2.0 del modelo base se conserva, pero la documentación del shard de circuitos y de las herramientas Qwencoin no detalla términos adicionales; conviene revisar el fichero LICENSE del repositorio antes de un uso comercial.
- La plantilla de chat incorpora 50 herramientas propias del proyecto Qwencoin y aichat.fyi; aunque el autor afirma que el campo `tools` es idéntico al stock, su presencia en la plantilla horneada puede alterar el comportamiento en producción si no se revisa.
- El modelo base es de OpenAI y esta redistribución no está avalada por OpenAI; los problemas de soporte o seguridad deben contrastarse contra la model card original.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/staccs/gpt-oss-120b-Qwencoin
- Modelo base: https://huggingface.co/openai/gpt-oss-120b
- Repositorio TensorFold: https://github.com/staccDOTsol/TensorFold
- PR de loaders TensorFold: https://github.com/staccDOTsol/TensorFold/pull/4, https://github.com/staccDOTsol/TensorFold/pull/5, https://github.com/staccDOTsol/TensorFold/pull/6
- Especificaciones Leanify: https://github.com/staccDOTsol/qwencoin/tree/main/leanify/spec
- Trazas Leanify: https://huggingface.co/datasets/staccs/leanify-1-samples
- Kernel y recibos Leanify: https://huggingface.co/staccs/Leanify-1-Kernel
