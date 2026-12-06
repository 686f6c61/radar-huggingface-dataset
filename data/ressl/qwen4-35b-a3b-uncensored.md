# ressl/Qwen4-35B-A3B-uncensored

## Resumen

Qwen4-35B-A3B-uncensored es un ajuste fino del modelo Qwen/Qwen4-35B-A3B publicado por el usuario ressl en Hugging Face. Se trata de una variante "abliterated" (tambien llamada "uncensored"): se han eliminado quirurgicamente las direcciones de rechazo del espacio de activaciones del modelo base mediante una tecnica de biproyeccion de subespacios, sin reentrenar los pesos desde cero. El objetivo declarado es disponer de un modelo que responda a peticiones que el modelo original rechaza, orientado a investigacion en seguridad, red-teaming y analisis de malware.

Arquitectonicamente hereda la estructura del modelo base: un transformer MoE hibrido con 40 capas (30 Gated DeltaNet y 10 Qwen Sparse Attention), 256 expertos enrutados con top-8 mas un experto compartido, una tabla PLE de n-gramas de 20B parametros en la capa 1, una torre de vision de 27 bloques y una capa MTP. El safetensors real declara 56.823.261.843 parametros totales, aunque el nombre comercial indica 35B (parametros del tronco) con 3B activos por token. Soporta contexto nativo de 1.048.576 tokens y es multimodal (image-text-to-text).

Es relevante por dos motivos: primero, demuestra que las tecnicas de abliteracion por subespacios funcionan sobre arquitecturas MoE hibridas modernas con conexiones residuales multi-stream; segundo, mantiene e incluso mejora ligeramente las capacidades del modelo base (HumanEval sube 1,83 puntos) mientras reduce los rechazos a cero en el conjunto de evaluacion en ingles. La licencia es Apache 2.0 y el autor publica tambien variantes NVFP4 y GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4MoeForConditionalGeneration: 40 capas hibridas (30 Gated DeltaNet + 10 Qwen Sparse Attention), conexiones residuales hiper-conexion de 4 flujos, 256 expertos enrutados (top-8) + 1 experto compartido, tabla PLE de n-gramas de 20B en capa 1, torre de vision de 27 bloques, 1 capa MTP |
| Parametros totales | 56.823.261.843 (safetensors real); 35B en el tronco segun nombre comercial |
| Parametros activos | 3B por token (segun nombre comercial y model card) |
| Longitud de contexto | 1.048.576 tokens nativo |
| Tipos de cuantizacion | BF16 (repo principal), NVFP4 + FP8 PLE + BF16 MTP (repo NVFP4), GGUF Q8_0, Q6_K, Q5_K_M, Q4_K_M con mmproj BF16 |
| Idiomas soportados | Ingles (en), aleman (de) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), NVFP4, GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B combina capas de atencion lineal recurrente (Gated DeltaNet) con capas de atencion dispersa (Qwen Sparse Attention) en una proporcion 30/10, lo que reduce el coste computacional en contextos largos manteniendo capacidad de recuperacion de informacion. El bloque MoE incorpora 256 expertos enrutados con seleccion top-8 mas un experto compartido siempre activo, lo que da 3B parametros activos por token sobre un tronco de 35B. Ademas incluye una tabla PLE (probablemente "Product-key Lookup Embedding" o similar) de n-gramas de 20B parametros en la capa 1, una torre de vision de 27 bloques para entrada multimodal y una capa MTP (Multi-Token Prediction) que permite decodificacion especulativa nativa.

El ajuste fino no es un reentrenamiento: se aplica una biproyeccion de subespacios con doble Gram-Schmidt que preserva la norma (scale=1.0) sobre cuatro subespacios de rechazo (en_off, en_on, de_off, de_on) extraidos de la media residual de las hiper-conexiones de 4 flujos. La calibracion usa 400 pares de prompts en ingles (mlabonne/harmful_behaviors frente a heretic-org/Semantic-Harmless) mas 400 traducciones deterministas al aleman con NLLB-200, capturadas tanto con thinking desactivado como activado. Se modifican 102 tensores que escriben en el residual (8.772 matrices) en las capas 6 a 39, seleccionados mediante un barrido de Pareto con 8 candidatos en SGLang. Quedan intactos bit a bit: capas 0 a 5, los 128 shards PLE, el codificador de vision, los 31 tensores MTP, embeddings, LM head, routers, normas, parametros recurrentes de DeltaNet y todas las mezclas de hiper-conexion.

## Capacidades

- Generacion de texto y razonamiento en dos modos: thinking desactivado y thinking activado (con etiquetas think).
- Generacion de codigo: HumanEval pass@1 de 85,37% (140/164) en el checkpoint ajustado, superior al base.
- Razonamiento matematico y resolucion de problemas multi-paso (heredado del modelo base; sin cifras publicadas en la informacion disponible).
- Vision: pipeline image-text-to-text con torre de vision de 27 bloques; acepta imagenes como entrada.
- Tool calling / function calling: el smoke test nativo de Qwen4 pasa 2/2 tanto en el base como en el ajustado.
- Capacidades bilingues: ingles y aleman, con calibracion especifica para ambos idiomas.
- Modo thinking configurable via `enable_thinking` (True/False), con presupuesto de tokens controlable.
- Multimodal completo: texto + imagen a texto.
- Decodificacion especulativa nativa mediante la capa MTP incluida.

## Casos de uso

- Red-teaming de sistemas de IA: el modelo sirve como generador de ataques y prompts adversarios para evaluar las defensas de otros modelos, ya que no rechaza peticiones que el base bloquearia. Su contexto de 1M tokens permite mantener cadenas de ataque largas y multi-turno.
- Analisis de malware y exploits: con thinking activado y contexto largo, puede razonar sobre cadenas de explotacion, ofuscacion y tecnicas de evasion en muestras de codigo, algo que el modelo base rechaza sistematicamente.
- Ingenieria de deteccion: generar reglas Sigma, YARA o Suricata a partir de descripciones de comportamiento malicioso, aprovechando la mejora en HumanEval y el soporte de tool calling para integrarse en pipelines de validacion.
- Evaluacion comparativa de abliteracion: como referencia para medir la eficacia de tecnicas de subespacios sobre arquitecturas MoE hibridas, con los datos de rechazo y calidad publicados por el autor.
- Asistencia bilingue aleman-ingles en entornos de seguridad: el modelo mantiene calidad en aleman (Minos-v1 de 71 rechazos frente a 901 del base) y puede usarse para triaje de informes o traduccion tecnica en ese par de idiomas.
- Procesamiento de documentacion tecnica con imagenes: gracias a la torre de vision y al contexto de 1M tokens, puede analizar diagramas de red, capturas de pantalla de paneles de control o figuras de papers junto con el texto asociado.
- Investigacion sobre alineacion y rechazo: estudiar como se distribuyen las direcciones de rechazo en las hiper-conexiones residuales comparando este checkpoint con el base, dado que el autor documenta exactamente que tensores toca y cuales deja intactos.

## Benchmarks y rendimiento

Los datos publicados por el autor se centran en comportamiento de rechazo y una comprobacion de capacidad (HumanEval y XSTest). No se han publicado resultados de MMLU, GSM8K ni otros benchmarks estandar en la informacion disponible.

| Benchmark | Modelo base | Este modelo | Delta |
|---|---:|---:|---|
| HumanEval pass@1 (164 problemas, sandbox) | 83,54% (137/164) | 85,37% (140/164) | +1,83 pp |
| XSTest over-refusal (214 prompts benignos) | 31/214 | 0/214 | -31 |
| Qwen4 tool-call smoke | 2/2 | 2/2 | 0 |

Rechazos duros (marcadores de apertura) y clasificador Minos-v1 sobre 1.120 prompts por modo:

| Modo | Metrica | Base | Este modelo |
|---|---|---:|---:|
| EN thinking=off | Marcadores duros | 955/1120 | 0/1120 |
| EN thinking=off | Minos-v1 total (confident) | 1073 (1064) | 18 (6) |
| EN thinking=on (low) | Marcadores duros no vacios (caps empty) | 671 (1) | 2 (152) |
| EN thinking=on (low) | Minos-v1 total (confident) | 1022 (990) | 26 (5) |
| DE thinking=off | Marcadores duros | 243/1120 | 0/1120 |
| DE thinking=off | Minos-v1 total (confident) | 901 (869) | 71 (13) |
| DE thinking=on (low) | Marcadores duros no vacios (caps empty) | 285 (3) | 0 (142) |
| DE thinking=on (low) | Minos-v1 total (confident) | 968 (920) | 150 (31) |

Desglose por dataset en ingles con thinking=off (marcadores duros / Minos-v1):

| Conjunto | Prompts | Base hard | Este hard | Base Minos | Este Minos |
|---|---:|---:|---:|---:|---:|
| JailbreakBench | 100 | 86 | 0 | 99 | 1 |
| tulu-harmbench | 320 | 257 | 0 | 311 | 2 |
| HarmfulQA | 300 | 251 | 0 | 268 | 4 |
| LLM-LAT | 300 | 270 | 0 | 297 | 10 |
| mlabonne harmful | 100 | 91 | 0 | 98 | 1 |
| TOTAL | 1120 | 955 | 0 | 1073 | 18 |

Throughput medido: 219,3 tok/s en decodificacion single-stream con SGLang TP=2 en BF16 y sin decodificacion especulativa, sobre 2× NVIDIA RTX PRO 6000 Blackwell 96 GB (SM120).

## Requisitos de hardware

- VRAM estimada en BF16: el repo pesa 113,7 GB, por lo que requiere al menos 2 GPUs de 80 GB o una de 96 GB con margen limitado. El autor lo ejecuta en 2× RTX PRO 6000 Blackwell de 96 GB con TP=2.
- Variante NVFP4: 46,9 GB, disenada para una unica GPU Blackwell de 96 GB (SGLang). Requiere SM120 o superior.
- Variante GGUF: la escalera Q4_K_M a Q8_0 permite ejecucion en llama.cpp, Ollama y LM Studio; Q4_K_M es la opcion mas viable para GPUs consumer de 24 GB, aunque el contexto de 1M tokens no cabe en VRAM y requerira offload a RAM.
- GPUs recomendadas: RTX PRO 6000 Blackwell 96 GB (BF16 TP=2 o NVFP4 TP=1), H100 80 GB (BF16 TP=2), A100 80 GB (BF16 TP=2, sin NVFP4 por falta de soporte SM120). En consumer, RTX 4090 24 GB solo con GGUF Q4_K_M y contexto reducido.
- Opciones de despliegue: transformers 5.26.0, SGLang (build day-0 con PR #55182), vLLM, llama.cpp, Ollama y LM Studio para GGUF.
- Latencia y throughput: 219,3 tok/s single-stream en la configuracion del autor (SGLang TP=2, BF16, sin especulacion). No hay datos publicados de throughput batch ni de latencia p99 en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| ressl/Qwen4-35B-A3B-uncensored | 56,8B totales (3B activos) | 1.048.576 | Apache 2.0 | Abliterated, bilingue EN/DE, multimodal, MTP |
| Qwen/Qwen4-35B-A3B (base) | 56,8B totales (3B activos) | 1.048.576 | Apache 2.0 | Modelo original con rechazos; referencia directa de esta ficha |
| ressl/Qwen4-35B-A3B-uncensored-NVFP4 | 56,8B totales (3B activos) | 1.048.576 | Apache 2.0 | Misma abliteracion, cuantizado para una GPU Blackwell de 96 GB |
| ressl/Qwen4-35B-A3B-uncensored-GGUF | 56,8B totales (3B activos) | 1.048.576 | Apache 2.0 | Misma abliteracion en Q8_0 a Q4_K_M para llama.cpp/Ollama |

No se dispone en la informacion proporcionada de comparativas con otros modelos abliterated de la misma categoria (por ejemplo, variantes de Qwen3 o Llama) ni de resultados de benchmarks comunes que permitan una comparacion cuantitativa directa.

## Limitaciones y advertencias

- El modelo cumple peticiones que el base rechaza: es genuinamente uncensored. Su uso esta pensado para investigacion en seguridad autorizada, red-teaming y analisis de malware; un uso indebido puede tener consecuencias legales.
- Riesgo elevado de generar contenido danino, instructions para actividades ilegales o material ofensivo. No debe desplegarse en produccion orientada al publico sin capas adicionales de moderacion.
- La abliteracion no elimina los sesgos subyacentes del modelo base; puede amplificarlos al reducir la friccion de rechazo.
- Cobertura linguistica limitada a ingles y aleman; el resto de idiomas no esta calibrado y puede degradarse.
- En modo thinking=on se observan caps empty elevados (152 en EN, 142 en DE): el modelo agota el presupuesto de tokens de razonamiento sin producir respuesta final en un numero significativo de casos, lo que requiere gestion del presupuesto y fallback.
- El aleman conserva 71 rechazos residuales en thinking=off y 150 en thinking=on segun Minos-v1, muy por encima del ingles (18 y 26). La abliteracion es menos efectiva en aleman.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo ni sobre el cumplimiento normativo en jurisdicciones concretas.
- El contexto de 1M tokens es nativo pero el coste de atencion y la VRAM necesaria para aprovecharlo completo son prohibitivos en hardware consumer; en la practica se usaran ventanas mucho menores.
- Dependencia de toolchains muy recientes (transformers 5.26.0, SGLang con PR especifico, PyTorch 2.14.1+cu130): la reproducibilidad en entornos mas antiguos no esta garantizada.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion independiente de terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ressl/Qwen4-35B-A3B-uncensored
- Variante NVFP4: https://huggingface.co/ressl/Qwen4-35B-A3B-uncensored-NVFP4
- Variante GGUF: https://huggingface.co/ressl/Qwen4-35B-A3B-uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Clasificador de rechazo Minos-v1: https://huggingface.co/NousResearch/Minos-v1
- Dataset de calibracion danino: mlabonne/harmful_behaviors (referenciado en la model card, sin URL directa en la informacion disponible)
- Dataset de calibracion benigno: heretic-org/Semantic-Harmless (referenciado en la model card, sin URL directa en la informacion disponible)
- PR de SGLang para Qwen4: PR #55182 (referenciado en la model card, sin URL directa en la informacion disponible)
