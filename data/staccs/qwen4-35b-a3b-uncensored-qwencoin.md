# staccs/Qwen4-35B-A3B-Uncensored-Qwencoin

## Resumen

Qwen4-35B-A3B-Uncensored-Qwencoin es una variante empaquetada del modelo base OpenUncensored/Qwen4-35B-A3B-Uncensored, un modelo de lenguaje y vision con arquitectura Mixture of Experts (MoE) derivado de la familia Qwen4. El autor del empaquetado es el usuario de Hugging Face `staccs`, que lo distribuye como parte de su flota "QwenCoin" con el motor TensorFold como infraestructura de carga. El modelo base fue abliterado por OpenUncensored, es decir, se le eliminaron las direcciones de rechazo para reducir las negativas a responder.

La particularidad de este repositorio no esta en los pesos del modelo en si, sino en el empaquetado: anade junto a los pesos base dos shards adicionales de "circuitos" (un shard Qwencoin con tensores SHA-256 y QWork/1, y un shard Leanify/1 con firmware RV32 y kernels Lean 4). Los pesos base permanecen intactos (0 bits modificados segun la model card). El repositorio ocupa 116,7 GB y contiene 56.823.261.843 parametros totales en safetensors bfloat16.

Es relevante ahora porque ejemplifica una tendencia de empaquetado experimental sobre modelos abiertos: anadir artefactos de verificacion y computacion formal junto a los pesos, manteniendo compatibilidad con cargadores estandar como vLLM, SGLang y Transformers mediante un layout de doble indice. No obstante, conviene tratarlo con cautela: el shard Leanify no ha generado ningun token desde ningun checkpoint segun la propia model card, y las capacidades reales del modelo base no estan documentadas en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4MoeForConditionalGeneration (`model_type: qwen4_moe`), MoE con vision-lenguaje |
| Parametros totales | 56.823.261.843 (56,8 B) |
| Parametros activos | no disponible (la etiqueta A3B sugiere ~3 B activos, no confirmado en la informacion) |
| Longitud de contexto | no disponible (la model card menciona calculo de KV a 8.192 tokens, no el maximo) |
| Tipos de cuantizacion | ninguno en este repositorio; solo bfloat16 en safetensors |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bfloat16), 34 archivos, 105,8 GiB; indices duales y merged |
| Hidden size / capas / vocab | no disponible (la model card indica `n/a` en estos campos) |
| Shard de circuitos Qwencoin | 505,08 MiB, 252 tensores (SHA-256, QWork/1, aichat_fyi) |
| Shard Leanify/1 | 2.394,03 MiB, 242 tensores (BF16, firmware `lk_dyn.elf`) |
| Total de tensores unificados | 1.960 |
| Descargas / likes | 70 / 0 |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE multimodal (pipeline `image-text-to-text`) de la familia Qwen4, con `model_type: qwen4_moe` y clase `Qwen4MoeForConditionalGeneration`. La model card no aporta detalles sobre el numero de capas, hidden size, numero de expertos ni composicion del dataset de entrenamiento; esos campos aparecen como `n/a`. El modelo base fue sometido a abliteracion por OpenUncensored, una tecnica de edicion de pesos que elimina las direcciones de activacion asociadas al rechazo, sin reentrenamiento completo.

El empaquetado de `staccs` anade dos artefactos sobre los pesos base sin modificarlos. El primero es un shard de circuitos Qwencoin con 252 tensores: 164 de tipo SHA-256 (F32/I32), 72 de QWork/1 (I16) y 16 de `qwencoin.aichat_fyi` (U64/I32/U8), con verificacion de integridad declarada (53 vectores probados, 0 discrepancias). El segundo es un shard Leanify/1 con 242 tensores que representan un chip RV32 y firmware Lean 4 (17 lineas, 2.679 D, 195 H, 128 KB RAM), pensado como canal de verificacion formal de matematicas y logica. La carga se organiza mediante indices separados (base, circuitos, Leanify y merged) para que vLLM, SGLang y Transformers carguen solo los pesos base sin errores de claves inesperadas.

## Capacidades

- Generacion de texto y razonamiento general, heredadas del modelo base Qwen4 MoE.
- Procesamiento de imagen y texto (`image-text-to-text`), con entrada multimodal.
- Capacidades de codigo y matematicas: no documentadas explicitamente en la informacion disponible.
- Tool calling / function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado en la informacion disponible.
- Multilingue: limitado a ingles segun la etiqueta `language: en`.
- Modo "uncensored": el modelo base fue abliterado para reducir rechazos.
- Circuitos de verificacion SHA-256 y QWork/1 empaquetados como shards separados (no forman parte del forward estandar del modelo).
- Canal de verificacion formal Leanify/1 declarado, aunque sin tokens generados desde ningun checkpoint segun la model card.

## Casos de uso

- Investigacion sobre abliteracion: comparar el comportamiento del modelo base censurado frente a esta variante abliterada en tareas de rechazo, utilidad y seguridad, usando el mismo checkpoint subyacente.
- Experimentacion con empaquetado de artefactos: estudiar el layout de doble indice y la convivencia de pesos base con shards auxiliares en cargadores estandar como vLLM o Transformers.
- Pruebas de integridad de pesos: aprovechar los shards SHA-256 y las receipts de cualificacion para validar pipelines de verificacion de checkpoints en produccion.
- Prototipado multimodal en ingles: generar descripciones de imagen o respuestas sobre documentos escaneados, aprovechando la pipeline `image-text-to-text` y el contexto de 8.192 tokens documentado para KV.
- Evaluacion de modelos MoE grandes en hardware de gama alta: servir el modelo en bfloat16 en nodos con 128 GB de memoria unificada (por ejemplo, Strix Halo) para medir latencia y throughput reales.
- Base para fine-tuning experimental: partir del checkpoint abliterado para ajustes especificos en dominios donde los rechazos del modelo original resultan limitantes, asumiendo los riesgos eticos y de licencia.
- Docencia e investigacion sobre seguridad de LLM: analizar como la eliminacion de direcciones de rechazo afecta a la calibracion y a la tasa de respuestas daninas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye una receipt de cualificacion interna del empaquetado (53 vectores SHA-256 probados, 0 discrepancias; round-trip de QWork/1 correcto), que no constituye una evaluacion de capacidades del modelo.

## Requisitos de hardware

- VRAM estimada en bfloat16: 105,8 GiB de pesos mas 0,16 GiB de KV a 8.192 tokens, total aproximado de 106,0 GiB.
- No cabe en GPU consumer de 24 GB (RTX 4090, RTX 3090) ni en GPU de 36 GB.
- Cabe en un sistema con 128 GB de memoria unificada; la model card cita un Strix Halo con pool HIP medido de 107,87 GiB.
- Para servidores discretos harian falta configuraciones multi-GPU (por ejemplo, 2x H100 80 GB o 4x A100 40 GB) o GPUs de mayor capacidad; no confirmado en la informacion.
- Despliegue: transformers, vLLM y SGLang con safetensors; no hay GGUF en el repositorio, por lo que llama.cpp u Ollama no son opciones directas sin conversion y cuantizacion previas.
- TensorFold (ROCm, MLX, MPS) esta anunciado como proximo, con PRs abiertos (#4, #5, #6) pero sin tokens generados desde ningun checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| staccs/Qwen4-35B-A3B-Uncensored-Qwencoin | 56,8 B totales | no disponible | apache-2.0 | safetensors bfloat16, 70 descargas | Empaquetado con shards Qwencoin y Leanify |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | no disponible | no disponible | no disponible | Hugging Face | Modelo base abliterado, sin shards adicionales |
| Qwen4-35B-A3B (familia Qwen4) | ~35 B (segun nombre) | no disponible | no disponible | Hugging Face | Modelo original de la familia, presumiblemente censurado |

La comparacion detallada con alternativas de la misma categoria no esta disponible en la informacion proporcionada; los datos de contexto, rendimiento y parametros activos de los modelos comparados no aparecen en la model card.

## Limitaciones y advertencias

- La abliteracion reduce los rechazos de seguridad, lo que aumenta el riesgo de generar contenido danino, sesgado o ilegal; no es apto para despliegues orientados al publico sin filtros adicionales.
- Riesgo de alucinacion no evaluado: no hay benchmarks publicados que midan factualidad.
- Solo soporta ingles segun la etiqueta de idioma; el rendimiento en castellano u otros idiomas no esta documentado.
- El checkpoint base no incluye plantilla de chat (`Chat Template: None`), por lo que hay que aportar una plantilla propia para conversaciones multi-turno.
- El shard Leanify/1 no ha generado ningun token desde ningun checkpoint; las afirmaciones sobre verificacion formal no estan respaldadas por evidencia de ejecucion.
- El shard de circuitos Qwencoin no tiene manifiesto que lo cubra (`pending bake`), lo que limita su trazabilidad.
- El repositorio ocupa 116,7 GB y solo esta en bfloat16, lo que excluye su uso en hardware consumer sin cuantizacion manual.
- La licencia apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo abliterado ni sobre los shards auxiliares.
- Las capacidades de tool calling, agentes y razonamiento multi-paso no estan documentadas; conviene validarlas empiricamente antes de integrarlas en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/Qwen4-35B-A3B-Uncensored-Qwencoin
- Modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Motor TensorFold: https://github.com/staccDOTsol/TensorFold
- PR de TensorFold para ROCm/MLX/MPS: https://github.com/staccDOTsol/TensorFold/pull/4
- PR de TensorFold: https://github.com/staccDOTsol/TensorFold/pull/5
- PR de TensorFold: https://github.com/staccDOTsol/TensorFold/pull/6
