# staccs/DeepSeek-V3.1-Qwencoin

## Resumen

DeepSeek-V3.1-Qwencoin es un derivado del modelo DeepSeek-V3.1 de DeepSeek, publicado por el usuario staccs bajo licencia MIT. No se trata de un reentrenamiento ni de un afinado: el autor conserva los pesos del modelo base bit a bit (1,37 TB en 163 shards, "0 bits modified" según la model card) y le añade un shard adicional de 505,08 MiB con 252 tensores que implementan lo que denomina "circuitos de consenso Qwencoin" (predicados SHA-256, matrices QWork/1 en INT16 y un conjunto de tensores aichat_fyi).

El interés técnico del artefacto no reside en sus capacidades de generación —que son las del DeepSeek-V3.1 original, un MoE de 684.489.845.504 parámetros totales según el recuento real de safetensors—, sino en su estrategia de empaquetado: un esquema de doble índice que permite cargar el modelo base con vLLM, SGLang o Transformers sin errores de claves inesperadas, mientras el shard de circuitos se resuelve por un índice separado. Es, por tanto, un ejemplo de distribución de pesos aumentados que preserva la compatibilidad con el ecosistema estándar.

La relevancia del modelo es acotada y conviene ser explícito: no es un modelo nuevo, no mejora benchmarks del base y su licencia MIT se aplica al empaquetado, mientras que los pesos subyacentes arrastran las condiciones del modelo original de DeepSeek. Resulta útil para quien quiera estudiar patrones de empaquetado de pesos con integridad criptográfica verificable, no para quien busque un modelo distinto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeepseekV3ForCausalLM (transformer MoE, model_type deepseek_v3) |
| Parametros totales | 684.489.845.504 (recuento real de safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la informacion proporcionada (la model card usa 8.192 tokens para el calculo de KV) |
| Tipos de cuantizacion | FP8 (E4M3) en el base; shard de circuitos sin cuantizar (F32/I32/I16/U64/U8) |
| Idiomas soportados | no disponible |
| Licencia | MIT (repo); pesos base sujetos a la licencia de DeepSeek-V3.1 |
| Formato de pesos | safetensors (163 shards, 641,3 GiB en FP8) + model-qwencoin-circuits.safetensors (505,08 MiB) |
| Hidden size | 7.168 |
| Numero de capas | 61 |
| Vocab size | 129.280 |
| Tensores totales | 92.243 (91.991 base + 252 circuitos) |
| Tamano del repo | 694,1 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de DeepSeek-V3.1: un transformer con mezcla de expertos, 61 capas, dimensión oculta de 7.168 y vocabulario de 129.280 tokens. El autor no aporta detalles adicionales sobre el entrenamiento del base (número de tokens, composición del dataset, fases de RLHF o DPO), y esta ficha no debe suponerlos. Lo que sí documenta la model card es el proceso de aumento: los 91.991 tensores originales se mantienen intactos y se acompaña un shard con 252 tensores organizados en tres familias —164 tensores `sha256.*` en F32/I32, 72 tensores `qwork.v1.*` en INT16 y 16 tensores `qwencoin.aichat_fyi.*` en U64/I32/U8— que el autor presenta como circuitos de consenso resididos en pesos.

El mecanismo de empaquetado es lo más destacable: un layout de doble índice estricto ("dual-index-strict-safe") con tres ficheros de índice. El primero cubre solo los pesos upstream, de modo que los cargadores estándar no fallen; el segundo mapea los circuitos a su shard; el tercero es un índice unificado de inspección sin colisiones de nombres. La model card declara un veredicto de cualificación PASS con 53 vectores SHA-256 probados y 0 discrepancias, y proporciona el SHA-256 del shard de circuitos (`140d1f59087adc50e43c045aadcbe0b4801367c35b53dca33028fe2c03d2a4da`). No hay evidencia de entrenamiento adicional, destilación ni decodificación especulativa propia.

## Capacidades

- Generación de texto conversacional: hereda las capacidades del DeepSeek-V3.1 base, con plantilla de chat horneada (`generic_openai` / `deepseek_plain`).
- Tool calling / function calling: la plantilla incluye 50 herramientas Qwencoin y aichat.fyi, con sintaxis `openai_tools_jinja`; el autor afirma que el bloque `tools` es idéntico al stock.
- Razonamiento multi-paso: soportado por el modelo base; la model card menciona "active mid-thought grounding" en la plantilla.
- Verificación criptográfica: el shard de circuitos incluye predicados SHA-256 que, según el autor, permiten comprobar integridad de pasos de razonamiento contra un ledger de veredictos.
- Capacidades del base (código, matemáticas, multilingüismo): no documentadas en esta model card; deben consultarse en la del DeepSeek-V3.1 original.
- Visión y audio: no disponibles.

## Casos de uso

- Auditoría de integridad de pesos en pipelines MLOps: el esquema de doble índice y los hashes SHA-256 permiten verificar que los pesos cargados coinciden con el artefacto publicado antes de servir el modelo.
- Investigación sobre empaquetado de pesos aumentados: sirve como referencia para diseñar repositorios que añaden tensores auxiliares sin romper cargadores estándar como vLLM o SGLang.
- Despliegue conversacional con tool calling: la plantilla horneada con 50 herramientas permite integrar el modelo en asistentes que invocan APIs externas mediante el formato OpenAI.
- Reproducción de experimentos de consenso: los tensores `qwork.v1.*` en INT16 y los predicados SHA-256 permiten estudiar esquemas de verificación de cadenas de razonamiento sin reentrenar el base.
- Servicio de inferencia en clúster: con 641,3 GiB en FP8, encaja en nodos multi-GPU (8×H100 80 GB o similar) mediante vLLM o SGLang con el índice base.
- Benchmarking de sobrecarga de carga: útil para medir el coste de resolución de índices duales frente a un checkpoint convencional en arranques en frío.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo aporta el veredicto de cualificación de circuitos (PASS, 53 vectores SHA-256 probados, 0 discrepancias) y una tabla de encaje en memoria: 641,3 GiB de pesos FP8, 641,8 GiB totales con KV en FP16 a 8.192 tokens (0,54 GiB), sin encaje en GPU de 24 GB, 36 GB ni en un Strix Halo de 128 GB (107,87 GiB de pool HIP medido).

## Requisitos de hardware

- VRAM estimada: 641,8 GiB para pesos FP8 más KV en FP16 a 8.192 tokens; el estado de atención lineal no se contabiliza.
- GPU recomendadas: nodos multi-GPU de gama alta (8×H100 80 GB, 8×H200, A100 80 GB en número suficiente); no cabe en una sola GPU.
- Consumer GPU: no cabe en RTX 4090 (24 GB), ni en configuraciones de 36 GB, ni en Strix Halo de 128 GB según la tabla del autor.
- Opciones de despliegue: transformers, vLLM y SGLang con safetensors; no hay GGUF cuantizado en el repo, por lo que llama.cpp y Ollama no son viables con este artefacto.
- Soporte ROCm, MLX y MPS: anunciado como "coming" mediante TensorFold, con PRs abiertos (#4, #5, #6) pero sin token generado aún desde ningún checkpoint según la propia model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V3.1-Qwencoin (este) | 684,5 MM | no disponible | safetensors FP8 + shard circuitos | MIT (repo) | Hugging Face, 872 descargas |
| deepseek-ai/DeepSeek-V3.1 (base) | 684,5 MM | no disponible | safetensors FP8 | licencia DeepSeek | Hugging Face, oficial |
| DeepSeek-V3 | no disponible | no disponible | safetensors | licencia DeepSeek | Hugging Face, oficial |

La comparación relevante es contra el propio base: este repositorio no altera pesos ni rendimiento, solo añade 505,08 MiB de tensores auxiliares y un esquema de índices. Frente a otras alternativas de la misma categoría (MoE de ~600-700 MM de parámetros), no hay datos de benchmarks que permitan establecer diferencias de calidad.

## Limitaciones y advertencias

- No es un modelo nuevo: las capacidades de generación son exactamente las del DeepSeek-V3.1, sin mejoras demostradas.
- Los circuitos Qwencoin no tienen validación independiente; el veredicto PASS procede del propio autor y cubre solo 53 vectores SHA-256.
- La licencia MIT del repositorio no sustituye necesariamente las condiciones de los pesos base de DeepSeek; conviene revisar la licencia upstream antes de uso comercial.
- El soporte en ROCm, MLX y MPS está en PRs abiertos y, según la model card, ningún checkpoint ha generado tokens en esas plataformas.
- No hay GGUF ni cuantizaciones de baja precisión: el despliegue exige hardware multi-GPU de gama alta.
- El estado de atención lineal no se contabiliza en los cálculos de memoria, lo que puede infraestimar los requisitos reales.
- La model card incluye terminología propia (Leanify/1, QWork/1, TensorFold) sin especificación formal accesible en el propio repo, lo que dificulta la verificación de sus afirmaciones.
- Riesgo de alucinación y sesgos: no documentados en esta model card; deben asumirse los del base DeepSeek-V3.1.
- Idiomas soportados no declarados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/DeepSeek-V3.1-Qwencoin
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V3.1
- Motor TensorFold: https://github.com/staccDOTsol/TensorFold
- PR TensorFold #4: https://github.com/staccDOTsol/TensorFold/pull/4
- PR TensorFold #5: https://github.com/staccDOTsol/TensorFold/pull/5
- PR TensorFold #6: https://github.com/staccDOTsol/TensorFold/pull/6
- Especificaciones Leanify: https://github.com/staccDOTsol/qwencoin/tree/main/leanify/spec
- Trazas Leanify: https://huggingface.co/datasets/staccs/leanify-1-samples
- Kernel y recibos Leanify: https://huggingface.co/staccs/Leanify-1-Kernel
