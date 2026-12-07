# TensorFold/Qwen4-35B-A3B-TFQ-Ultra-4.50bpw

## Resumen

Qwen4-35B-A3B-TFQ-Ultra-4.50bpw es una cuantizacion del modelo Qwen4-35B-A3B, publicado por TensorFold bajo el formato propietario TFQ (TensorFold Quantization) en su variante TFP6 v6. Se trata de un checkpoint de tipo image-text-to-text con arquitectura MoE (Mixture of Experts) que combina 30 capas Gated DeltaNet con 10 capas de atencion GQA completa dotadas de indexadores dispersos, 256 expertos enrutados con top-8 y un experto compartido con compuerta, ademas de un tower de vision y un drafter MTP nativo. El modelo base procede de Qwen y esta publicado bajo licencia Apache-2.0.

La relevancia de esta ficha radica en que el checkpoint comprime el modelo original en BF16 (113,6 GB) hasta un footprint total de repositorio de 44,4 GB, manteniendo el uso activo de VRAM de texto en 21,68 GB. Esto permite ejecutar un modelo de 24,48 mil millones de parametros reales (segun los safetensors del repositorio) en GPUs de 24 GB o en Mac con 32/64 GB de memoria unificada, un rango historicamente reservado a modelos mucho mas pequenos.

El checkpoint emplea cuantizacion SwiGLU-Jacobian MCKP para los expertos MoE a 4,60 bpw, PLE en FP8 alineado con el oficial de Qwen y pesos densos no-MoE en Q8_g64. La model card reporta mejoras de KL frente a la alternativa publica EXLR8 K4 en WikiText-2 (0,0288 frente a 0,0348 en 64x4K), con un consumo de VRAM ligeramente inferior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida: 30 capas Gated DeltaNet + 10 capas full GQA attention con sparse indexers, 256 expertos enrutados top-8 + 1 experto compartido, 4-stream Hyper-Connections, vision tower de 27 capas, MTP drafter nativo |
| Parametros totales | 24.485.178.003 (segun safetensors del repo); el nombre comercial indica 35B-A3B sobre el modelo base |
| Parametros activos | A3B segun nomenclatura del modelo base (aproximadamente 3B activos); no se detalla desglose exacto en la informacion disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | TFQ TFP6 v6 (zero-LUT, pure-ALU, int8 firmado nativo con FLAG_A8_HADAMARD) a 4,60 bpw para MoE; FP8 E4M3 para PLE; Q8_g64 affine para pesos no-MoE; routers, norms y GDN in_proj_a/b en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato TFQ, 40 shards verificados con XXH64) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B presenta una arquitectura hibrida poco convencional: 40 capas de decodificador en las que 30 son Gated DeltaNet (una variante de atencion lineal con estado recurrente) y 10 son atencion GQA completa con indexadores dispersos. El componente MoE cuenta con 256 expertos enrutados con activacion top-8 mas un experto compartido con compuerta, lo que reduce el coste computacional por token manteniendo una capacidad total elevada. Se anaden 4-stream Hyper-Connections, una tabla PLE (Per-Layer Embedding) de n-gramas en la capa 1, un tower de vision de 27 capas y un drafter MTP (Multi-Token Prediction) nativo que habilita decodificacion especulativa.

El checkpoint TFQ no reentrena el modelo, sino que cuantiza los pesos del base. La model card describe el proceso como cuantizacion SwiGLU-Jacobian MCKP (Multiple-Choice Knapsack Problem) aplicada a los expertos MoE a 4,60 bpw, con asignacion de bits por capa optimizada para minimizar la divergencia KL respecto al BF16 de referencia. Los pesos no-MoE (dense, attention, vocab) se cuantizan en Q8_g64 affine, mientras que routers, norms y las proyecciones GDN in_proj_a/b se mantienen en BF16 para preservar la estabilidad del enrutamiento. La PLE se mantiene en FP8 E4M3 usando la escala oficial de Qwen (0x3BA8). El resultado son 40 shards verificados con hash XXH64.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento y codigo: el modelo base esta etiquetado con los tags `coding` y `conversational`.
- Procesamiento de imagen y texto: pipeline `image-text-to-text` con tower de vision de 27 capas.
- Tool calling y function calling: no confirmado explicitamente en la informacion disponible, aunque el modelo base Qwen4 es probable que lo soporte.
- Razonamiento multi-paso y agentes: no confirmado explicitamente en la informacion disponible.
- Decodificacion especulativa mediante MTP drafter nativo incluido en el repo (1,68 GB adicionales).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking: no confirmado en la informacion disponible.

## Casos de uso

- Despliegue en GPU de 24 GB: el modelo cabe en RTX 3090, RTX 4090 o GPUs de 24 GB con 21,68 GB de VRAM activa de texto, permitiendo ejecutar un MoE de 24,5B parametros reales en hardware de consumo alto.
- Inferencia en Apple Silicon: con 32 o 64 GB de memoria unificada se puede cargar el modelo completo (texto + PLE en host), lo que habilita prototipado local en Mac Studio o MacBook Pro de gama alta.
- Atencion al cliente automatizada: la naturaleza conversacional y el soporte image-text-to-text permiten gestionar conversaciones multi-turno con entrada de imagenes (por ejemplo, capturas de pantalla o fotos de productos).
- Asistencia de codigo en local: el tag `coding` y la ventana de contexto no especificada sugieren uso en autocompletado y generacion de codigo; el drafter MTP acelera la generacion en produccion.
- Procesamiento de documentos con vision: el tower de vision permite extraer informacion de facturas, formularios o capturas, combinando OCR implicito con razonamiento textual.
- Experimentacion en investigacion: la licencia Apache-2.0 y el formato TFQ permiten comparar variantes de cuantizacion (2,00 a 4,60 bpw) sobre el mismo modelo base para estudiar el impacto en calidad.
- Servicio de inferencia con vLLM o llama.cpp: aunque el formato TFQ es propietario, el repo incluye enlaces al proyecto TensorFold y TFQ en GitHub, lo que sugiere soporte en sus propias herramientas; la compatibilidad con vLLM/llama.cpp no esta confirmada.

## Benchmarks y rendimiento

La model card proporciona metricas de divergencia KL respecto al BF16 de referencia, no benchmarks de tareas (MMLU, HumanEval, GSM8K). Se presentan a continuacion los datos disponibles:

| Metrica | TFQ 4.60 | EXLR8 K4 | TFQ 4.05 | TFQ 3.55 | TFQ 3.00 | TFQ 2.50 |
|---|---:|---:|---:|---:|---:|---:|
| VRAM texto GPU | 21,68 GB | 21,84 GB | 19,46 GB | 17,45 GB | 15,23 GB | 13,22 GB |
| Texto + PLE | 42,16 GB | 42,32 GB | 39,94 GB | 37,93 GB | 35,71 GB | 33,70 GB |
| WT2 64x4K KL (Top-1) | 0,028773 (93,18%) | 0,034835 (92,56%) | 0,035108 (92,53%) | 0,045190 (91,70%) | 0,067833 (89,98%) | 0,109758 (87,36%) |
| WT2 16x2K KL (Top-1) | 0,037067 (92,43%) | 0,0430 (92,15%) | 0,043808 (91,76%) | 0,054813 (90,99%) | 0,082105 (89,15%) | 0,130206 (86,54%) |
| 40x4K 5-domain KL (Top-1) | 0,018488 (95,26%) | no disponible | 0,022252 (94,78%) | 0,028201 (94,29%) | 0,042614 (93,08%) | 0,067948 (91,40%) |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM activa de texto en GPU: 21,68 GB (18,78 GB MoE en TFP6 v6 + 2,89 GB dense/attention/vocab en Q8_g64); routers, norms y GDN in_proj_a/b en BF16.
- Texto + PLE en host: 42,16 GB; la PLE (20,48 GB en FP8) puede residir en RAM de host o NVMe sin ocupar VRAM discreta.
- Repositorio completo (incluye MTP y vision): 44,44 GB (+1,68 GB MTP drafter, +0,60 GB tower de vision).
- GPU objetivo: 24 GB o superior (RTX 3090, RTX 4090, A6000, A100 40/80 GB, H100).
- Apple Silicon: Mac con 32 o 64 GB de memoria unificada.
- GPUs consumer: si, en RTX 3090/4090 (24 GB); en GPUs de 16 GB solo caben las variantes TFQ 3.00 o inferiores.
- Opciones de despliegue: el repo enlaza al proyecto TensorFold (github.com/ashhart/TensorFold) y TFQ (github.com/ashhart/TFQ); la compatibilidad con vLLM, llama.cpp, Ollama o TGI no esta confirmada en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | VRAM texto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TensorFold/Qwen4-35B-A3B-TFQ-4.60 | 24,49B reales (35B-A3B nominal) | no disponible | 21,68 GB | Apache-2.0 | Hugging Face |
| EXLR8 K4 (Qwen4-35B-A3B) | mismo base | no disponible | 21,84 GB | no disponible | Publicado (referencia en model card) |
| TensorFold/Qwen4-35B-A3B-TFQ-4.05 | mismo base | no disponible | 19,46 GB | Apache-2.0 | Hugging Face |
| TensorFold/Qwen4-35B-A3B-TFQ-3.55 | mismo base | no disponible | 17,45 GB | Apache-2.0 | Hugging Face |

Las alternativas comparables son otras cuantizaciones del mismo modelo base (Qwen4-35B-A3B); no se dispone de informacion sobre modelos de otros autores con arquitectura y tamano equivalentes en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce degradacion respecto al BF16: el KL en WikiText-2 64x4K es 0,0288 (93,18% Top-1), lo que implica un 6,82% de discrepancia en la prediccion top-1 frente al modelo de referencia.
- El formato TFQ es propietario de TensorFold; la compatibilidad con herramientas estandar (vLLM, llama.cpp, TGI) no esta confirmada, lo que puede limitar el despliegue en produccion.
- La PLE en FP8 ocupa 20,48 GB adicionales que deben residir en host RAM o NVMe, lo que exige al menos 42 GB de memoria total del sistema y puede introducir latencia si se sirve desde disco.
- El modelo base Qwen4-35B-A3B es de diciembre de 2026; la informacion sobre sesgos, alucinacion y capacidades multilingues no esta disponible en la model card.
- Licencia Apache-2.0 permite uso comercial, pero el formato TFQ y las herramientas asociadas pueden tener sus propias condiciones no detalladas.
- No se han publicado benchmarks de tareas estandar, solo metricas de divergencia KL; la calidad en tareas concretas (codigo, matematicas, vision) no esta cuantificada.
- El tag `inference: false` en la model card indica que el modelo no esta pensado para inferencia directa con las herramientas estandar de Hugging Face, sino a traves del stack TensorFold/TFQ.
- Solo 432 descargas y 6 likes en el momento de la ficha: comunidad pequena, soporte limitado y riesgo de bugs no detectados.

## Enlaces

- Hugging Face: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-Ultra-4.50bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante TFQ 4.05: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-4.05
- Variante TFQ 3.55: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-3.55
- Variante TFQ 3.00: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-3.00
- Variante TFQ 2.50: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-2.50
- Variante TFQ 2.00: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-2.00
- Repositorio TensorFold: https://github.com/ashhart/TensorFold
- Repositorio TFQ: https://github.com/ashhart/TFQ
- Web de Qwen: https://qwenlm.github.io/
- Licencia: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-Ultra-4.50bpw/blob/main/LICENSE
