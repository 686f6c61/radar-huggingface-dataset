# Shiftedx/Qwen4-35B-A3B-MLX-4bit

## Resumen

Shiftedx/Qwen4-35B-A3B-MLX-4bit es una cuantizacion en 4 bits (con algunas capas en 5 y 8 bits) del modelo multimodal Qwen/Qwen4-35B-A3B, preparada especificamente para el framework MLX de Apple Silicon. El modelo base es un transformer MoE (Mixture of Experts) de Qwen con arquitectura `qwen4_moe`, orientado a tareas de image-text-to-text, es decir, entrada combinada de imagen y texto con salida de texto. La cuantizacion emplea una combinacion de GPTQ para los expertos enrutados y LSQ (Least Squares Quantization) para el resto de modulos, con un mapa de bits por modulo documentado en el repositorio.

El modelo resuelve el problema de ejecutar un MoE multimodal de gran tamano en hardware Apple Silicon con memoria unificada limitada, reduciendo el peso de BF16 a 34,9 GB en 34 shards safetensors, con una fidelidad frente a BF16 medida en KL media de 0,172 y un ratio de perplejidad de 0,982. Es relevante porque permite inferencia local de un MoE multimodal en equipos como un MacBook Pro con M4 Max de 64 GB, con velocidades de decodificacion de 219-233 tok/s y soporte de contexto de hasta 64K segun la configuracion de despliegue.

La licencia es Apache 2.0, lo que facilita el uso comercial y la redistribucion. El repositorio incluye recetas de cuantizacion, sumas SHA256 y comparativas de fidelidad frente a otras cuantizaciones (unsloth y una version previa del propio autor).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`qwen4_moe`) con atencion lineal, hyper-connection mixers, QSA indexer y PLE (n-gram shards); vision tower en BF16 |
| Parametros totales | 35B (segun nomenclatura del modelo base; recuento sin verificar) |
| Parametros activos | A3B (aproximadamente 3B activos, segun nomenclatura del modelo base) |
| Longitud de contexto | Hasta 64K (configurado en el ejemplo de despliegue con `--max-context 64K`) |
| Tipos de cuantizacion | 4-bit GPTQ (expertos enrutados gate/up), 5-bit GPTQ (expertos down), 4-bit LSQ (PLE n-gram shards), 8-bit LSQ (shared experts, atencion, mixers, indexer, PLE key/value, embed, lm_head, MTP), BF16 (routers, norms, conv1d, A_log, dt_bias, vision) |
| Idiomas soportados | No disponible (la calibracion incluyo corpus en ar, zh, tr, pt, te, yo ademas de ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors MLX affine (34 shards + `mtp.safetensors` de 0,54 GB fuera del indice) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura MoE que incorpora atencion lineal, hyper-connection mixers, un QSA indexer y modulos PLE (n-gram shards) para representaciones de n-gramas. Incluye un vision tower para procesamiento de imagenes y una cabeza MTP (Multi-Token Prediction) separada en `mtp.safetensors`, lo que sugiere soporte de decodificacion especulativa o prediccion multi-token. La cuantizacion realizada por Shiftedx aplica GPTQ con Hessian por experto y un prior de covarianza agrupada de 512 tokens (damp 0,5·mean(diag H), bloque 128, sin act-order), con escalas y sesgos de grupo obtenidos mediante busqueda de clip ponderada por H y refit por minimos cuadrados. Para el resto de modulos se usa LSQ con inicializacion min/max y 6 alternancias entre codigo mas cercano y minimos cuadrados por grupo.

La calibracion se realizo con 32 secuencias de 1024 tokens procedentes de code, wikitext-2, Hermes function-calling y Aya (ar, zh, tr, pt, te, yo), sin solapamiento con el corpus de evaluacion. La regularizacion se ajusto en un tercer conjunto reservado. Los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, si hubo RLHF o DPO) no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento multimodal (image-text-to-text): el pipeline declarado es `image-text-to-text`, con vision tower en BF16.
- Soporte de tool calling y function calling: la calibracion incluye corpus de Hermes function-calling y la prueba funcional 6/6 incluye tool call y tool result.
- Soporte de agentes y razonamiento multi-paso: la evaluacion de fidelidad incluye un dominio "Agentic" con KL de 0,504.
- Capacidades multilingues: la calibracion cubre arabe, chino, turco, portugues, telugu y yoruba, ademas de ingles; no se especifica la lista completa de idiomas soportados.
- Capacidades de codigo y matematicas: la prueba funcional 6/6 incluye aritmetica, JSON y codigo.
- Decodificacion especulativa mediante cabeza MTP (`mtp.safetensors`) y modelo draft externo (`incoai/Qwen4-35B-A3B-DFlash2`).
- Procesamiento de imagenes: la prueba funcional 6/6 incluye una prueba de imagen.

## Casos de uso

- Asistencia multimodal local en Apple Silicon: el modelo permite procesar imagenes y texto en un Mac con M4 Max de 64 GB, con 219-233 tok/s de decodificacion y TTFT de 1,5 s para prompts de 2,9k tokens, adecuado para aplicaciones de escritorio que requieren privacidad y no dependen de la nube.
- Atencion al cliente automatizada con contexto largo: con hasta 64K tokens de contexto configurados, el modelo puede gestionar conversaciones multi-turno extensas con historial de imagenes y texto, manteniendo coherencia en dominios agenticos (KL de 0,504 en el dominio Agentic).
- Generacion de codigo en pipelines de desarrollo: el soporte de tool calling y la fidelidad en codigo (KL de 0,026) lo hacen adecuado para asistentes de codigo integrados en editores o CI/CD que necesiten invocar funciones y devolver JSON estructurado.
- Agentes autonomos con razonamiento multi-paso: la combinacion de tool calling, tool result y contexto de 64K permite construir agentes que planifican, ejecutan herramientas y procesan imagenes intermedias en un flujo local.
- Analisis de documentos e imagenes en entornos regulados: al ejecutarse localmente con licencia Apache 2.0, puede usarse en sectores con requisitos de soberania de datos para extraer informacion de capturas, diagramas o formularios.
- Prototipado de investigacion en MLX: el repositorio incluye recetas de cuantizacion, `quantization.json` y `SHA256SUMS`, lo que facilita reproducir y comparar tecnicas de cuantizacion (GPTQ + LSQ) en entornos de investigacion con hardware Apple.
- Despliegue de servidor local con MLX-VLM: mediante el parche `qwen4-native-processor.patch` sobre MLX-VLM `bb22412`, se puede levantar un servidor HTTP local para aplicaciones web o moviles que consuman el modelo por API.

## Benchmarks y rendimiento

Fidelidad frente a BF16 (KL con vocabulario completo en fp32, 4 dominios × 2 × 2048 tokens):

| Build | GB | Mean KL | p99 | Top-1 | PPL ratio | Code | Prose | Agentic | Multilingual |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Este repo | 34,9 | 0,172 | 3,26 | 89,2% | 0,982 | 0,026 | 0,055 | 0,504 | 0,102 |
| unsloth/Qwen4-35B-A3B-MLX-4bit | 35,4 | 0,174 | 3,31 | 89,0% | 1,011 | 0,023 | 0,052 | 0,514 | 0,107 |
| Este repo, version previa (d759896) | 32,1 | 0,648 | — | 75,2% | 1,157 | — | — | — | — |

Rendimiento en M4 Max 64 GB con Splash 1.8.2 + DFlash2:

| Prompt | Decode | TTFT |
|---|---:|---:|
| 2,9k | 219 tok/s | 1,5 s |
| 45k | 233 tok/s | 26,7 s |

Prueba funcional 6/6: aritmetica, JSON, codigo, tool call, tool result e imagen.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 34,9 GB de pesos en disco; en Apple Silicon con memoria unificada se recomienda al menos 48-64 GB para margen de contexto y overhead (el autor prueba en M4 Max de 64 GB).
- GPU recomendadas: Apple Silicon con memoria unificada (M4 Max 64 GB probado); no se documenta soporte para GPU NVIDIA o AMD en esta cuantizacion MLX.
- Cabe en GPU consumer: si, en equipos Apple Silicon con 48 GB o mas de memoria unificada; no cabe en GPUs consumer NVIDIA de 24 GB por el tamano de pesos (34,9 GB).
- Opciones de despliegue: Splash 1.8.2 (con modelo draft `incoai/Qwen4-35B-A3B-DFlash2`), MLX 0.32.5 / MLX-VLM (aplicando `qwen4-native-processor.patch` sobre MLX-VLM `bb22412`).
- Latencia y throughput estimados: 219-233 tok/s de decodificacion y TTFT de 1,5 s (prompt 2,9k) a 26,7 s (prompt 45k) en M4 Max 64 GB con decodificacion especulativa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Fidelidad (Mean KL) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Shiftedx/Qwen4-35B-A3B-MLX-4bit | 35B (A3B) | 64K (configurado) | 0,172 | Apache 2.0 | Hugging Face, formato MLX |
| unsloth/Qwen4-35B-A3B-MLX-4bit | 35B (A3B) | No disponible | 0,174 | Apache 2.0 (heredada del base) | Hugging Face, formato MLX |
| Version previa de este repo (d759896) | 35B (A3B) | No disponible | 0,648 | Apache 2.0 | Hugging Face, formato MLX |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al ser una cuantizacion del modelo base, hereda los sesgos de Qwen4-35B-A3B.
- Riesgo de alucinacion: no se documenta una evaluacion especifica de alucinacion; la fidelidad frente a BF16 se mide en KL y perplejidad, no en tasas de alucinacion.
- Limitaciones de contexto o idioma: el contexto maximo configurado en el ejemplo es 64K; la lista completa de idiomas soportados no esta disponible, aunque la calibracion cubre varios idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no se indican restricciones adicionales.
- Caveats para produccion: la cuantizacion MLX esta orientada a Apple Silicon; para GPU NVIDIA/AMD no se documenta soporte. El servidor MLX-VLM requiere aplicar un parche especifico (`qwen4-native-processor.patch`) sobre una revision concreta (`bb22412`), lo que puede complicar actualizaciones. El recuento de parametros no esta verificado y no debe inferirse tamano de pesos o VRAM a partir de el. La version previa del repo (d759896) tenia una fidelidad mucho peor (KL 0,648), por lo que conviene verificar el commit descargado.

## Enlaces

- Hugging Face: https://huggingface.co/Shiftedx/Qwen4-35B-A3B-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Revision concreta del base: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/c93e56b887
- Cuantizacion comparable (unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-MLX-4bit
- Modelo draft para decodificacion especulativa: https://huggingface.co/incoai/Qwen4-35B-A3B-DFlash2
- Version previa del repo: https://huggingface.co/Shiftedx/Qwen4-35B-A3B-MLX-4bit/tree/d75989697b
