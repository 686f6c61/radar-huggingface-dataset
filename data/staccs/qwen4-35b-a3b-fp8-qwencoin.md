# staccs/Qwen4-35B-A3B-FP8-Qwencoin

## Resumen

Qwen4-35B-A3B-FP8-Qwencoin es una distribución empaquetada por el usuario staccs sobre el checkpoint base Qwen/Qwen4-35B-A3B-FP8, un modelo de mezcla de expertos (MoE) de la familia Qwen4 con capacidad multimodal image-text-to-text. El repositorio no modifica los pesos del modelo base (los 64.361 tensores originales se mantienen bit a bit) y añade dos shards auxiliares: uno de circuitos de consenso Qwencoin (SHA-256 y QWork/1) y otro de firmware Leanify/1 para Lean 4. El pipeline declarado es image-text-to-text y la arquitectura registrada es Qwen4MoeForConditionalGeneration.

El interés de esta ficha es doble. Por un lado, documenta el modelo base Qwen4-35B-A3B en su variante FP8 (E4M3), cuantización que reduce el peso a unos 56 GiB en 33 ficheros safetensors. Por otro, ilustra un patrón poco habitual de empaquetado: un layout de doble índice que permite a vLLM, SGLang y Transformers cargar el modelo base sin errores de claves inesperadas, mientras los tensores adicionales (circuitos y firmware) quedan accesibles mediante índices separados.

La relevancia actual es limitada pero específica: el modelo base es un MoE multimodal de gran tamaño, y esta variante añade verificabilidad criptográfica y de firmware sobre las respuestas, orientada a entornos donde se exige trazabilidad de los cálculos. No obstante, el repositorio tiene solo 52 descargas, no incluye plantilla de chat y sus cargadores alternativos (ROCm, MLX, MPS) siguen en pull requests abiertos sin haberse generado ningún token desde ellos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen4MoeForConditionalGeneration (MoE, multimodal image-text-to-text) |
| Parámetros totales | 56.823.261.843 (según safetensors) |
| Parámetros activos | no disponible (el nombre indica A3B, pero no se confirma en la información) |
| Longitud de contexto | no disponible (config declara 8.192 tokens para el cálculo de KV en FP16) |
| Tipos de cuantización | FP8 (E4M3) en el checkpoint base; shards auxiliares sin cuantizar (F32, I32, I16, U64, U8, BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (33 shards, 56,03 GiB) + shards de circuitos y Leanify en safetensors |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con pipeline multimodal image-text-to-text, identificado como `qwen4_moe`. El checkpoint distribuido aquí es una cuantización FP8 (E4M3) del modelo original, con 64.361 tensores repartidos en 33 shards y un tamaño de 60,16 GB en disco. La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO; tampoco se confirman los campos de `hidden_size`, número de capas ni `vocab_size`, que aparecen como `n/a` en la model card.

La innovación de este repositorio no está en el entrenamiento sino en el empaquetado. Se añaden dos shards: `model-qwencoin-circuits.safetensors` (505,08 MiB, 252 tensores: 164 de SHA-256 en F32/I32, 72 de QWork/1 en I16 y 16 de `qwencoin.aichat_fyi.*` en U64/I32/U8) y `model-leanify-circuits.safetensors` (2.394,03 MiB, 242 tensores: 240 `leanify.chip.*` en BF16 y 2 `leanify.fw.*`). El layout de doble índice mantiene el índice estándar solo para los pesos base y crea índices separados para circuitos y firmware, más un índice unificado de inspección con 64.855 tensores y cero colisiones de nombres. La model card reporta un veredicto de cualificación `PASS` con 53 vectores SHA-256 intactos y round-trip de QWork/1 correcto.

## Capacidades

- Generación de texto y razonamiento multimodal image-text-to-text, heredadas del modelo base Qwen4-35B-A3B.
- Procesamiento de imágenes junto con texto de entrada, según el pipeline declarado.
- Verificación criptográfica SHA-256 de pasos de predicado mediante circuitos de consenso residentes en pesos.
- Verificación de matrices QWork/1 en INT16 con vectores dorados y round-trip validado.
- Canal de veredicto Leanify/1 para matemáticas, lógica, reglas y filosofía, con tokens de veredicto de kernel (`derived[]` o `derived[S]`) y conjuntos de axiomas adjuntos.
- Búsqueda acotada por fuel en Lean 4 dentro del fragmento fijado por Leanify/1.
- Soporte de tool calling y function calling: no disponible en la información.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información.
- Capacidades multilingües: no disponible en la información.
- Modo thinking, visión o audio específicos: solo se confirma el pipeline image-text-to-text; el resto no disponible.

## Casos de uso

- Auditoría de cálculos reproducibles: el shard Qwencoin permite comprobar pasos SHA-256 y matrices QWork/1 contra vectores dorados, útil en pipelines donde cada respuesta debe llevar una huella verificable.
- Verificación formal asistida: el shard Leanify/1 emite tokens de veredicto de kernel con conjuntos de axiomas adjuntos, lo que permite integrar comprobaciones de Lean 4 en flujos de razonamiento matemático o lógico.
- Investigación sobre empaquetado de modelos: el layout de doble índice sirve como referencia para publicar checkpoints con tensores auxiliares sin romper la carga en vLLM, SGLang o Transformers.
- Análisis multimodal de documentos con trazabilidad: al heredar el pipeline image-text-to-text, puede procesar imágenes y texto, y los circuitos añaden una capa de verificación sobre los pasos críticos.
- Docencia y demostraciones de verificación: la model card describe una demo en la que el modelo retira un paso que habría mantenido, útil para explicar la diferencia entre prosa libre y veredicto de kernel.
- Evaluación comparativa de cuantizaciones FP8: al mantener los pesos base bit a bit y ofrecer un checkpoint FP8 E4M3, permite medir el impacto de la cuantización sin alterar el resto del pipeline.
- Despliegue en hardware de gran memoria: con 56,19 GiB totales a 8.192 tokens de KV en FP16, encaja en una Strix Halo de 128 GB, lo que facilita pruebas en estaciones de trabajo sin GPU de datacenter.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: 56,03 GiB de pesos en FP8 más 0,16 GiB de KV en FP16 a 8.192 tokens, es decir, 56,19 GiB totales (el estado de atención lineal no se contabiliza).
- GPU de 24 GB: no cabe.
- GPU de 36 GB: no cabe.
- Strix Halo de 128 GB: cabe, usando su pool HIP medido de 107,87 GiB.
- GPU recomendadas: no se especifican modelos concretos (A100, H100, RTX 4090) en la información; por tamaño, se requiere un acelerador con al menos 57 GiB disponibles.
- Opciones de despliegue: transformers, vLLM y SGLang con safetensors; no hay GGUF cuantizado en el repositorio, por lo que llama.cpp y Ollama no están soportados de forma directa.
- Cargadores alternativos (ROCm, MLX, MPS) vía TensorFold: en pull requests abiertos, sin tokens generados desde ningún checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-FP8-Qwencoin | 56,82 B | no disponible | FP8 E4M3 | Apache 2.0 | Hugging Face, 52 descargas |
| Qwen/Qwen4-35B-A3B-FP8 (base) | no disponible en la información | no disponible | FP8 E4M3 | Apache 2.0 | Hugging Face |
| Otras variantes de la familia Qwen4 | no disponible | no disponible | no disponible | no disponible | no disponible |

La información proporcionada no incluye datos de rendimiento ni especificaciones de modelos alternativos comparables, por lo que la comparación se limita al modelo base del que deriva esta distribución.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información; al heredar el modelo base, arrastra los sesgos de este, que no se documentan aquí.
- Riesgo de alucinación: no cuantificado; la model card advierte explícitamente que la prosa libre nunca es un veredicto y que la confianza solo empieza en un token de veredicto de kernel.
- Sin plantilla de chat: el checkpoint base no incluye chat template, lo que complica el uso conversacional directo sin definir una manualmente.
- Idiomas: no se declaran idiomas soportados.
- Contexto: la ventana no se confirma; el cálculo de KV usa 8.192 tokens como referencia, pero no equivale necesariamente al máximo del modelo.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar el fichero LICENSE del repositorio (sha256 `bbedc3fda330...`) por si añade condiciones.
- Shard de circuitos sin manifiesto: el modo de circuitos figura como `pending bake` y no hay `qwencoin-circuits.json`, por lo que el fichero de circuitos no está cubierto por ningún manifiesto.
- Cargadores alternativos sin validar: TensorFold para ROCm, MLX y MPS sigue en PRs abiertos y no se ha generado ningún token desde ellos.
- Madurez: 52 descargas, 0 likes y creación en diciembre de 2026; es un artefacto de investigación, no un modelo listo para producción.
- Leanify/1 no encuentra pruebas que el modelo no pudiera ya proponer, salvo dentro del fragmento de búsqueda acotado por fuel, y no verifica texto en inglés.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/staccs/Qwen4-35B-A3B-FP8-Qwencoin
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Motor TensorFold: https://github.com/staccDOTsol/TensorFold
- Pull request #4 de TensorFold: https://github.com/staccDOTsol/TensorFold/pull/4
- Pull request #5 de TensorFold: https://github.com/staccDOTsol/TensorFold/pull/5
- Pull request #6 de TensorFold: https://github.com/staccDOTsol/TensorFold/pull/6
- Fichero LICENSE del repositorio: https://huggingface.co/staccs/Qwen4-35B-A3B-FP8-Qwencoin/blob/main/LICENSE
