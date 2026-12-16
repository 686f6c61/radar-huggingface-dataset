# Tsotchke-Corporation/Selenite-Qwen3.8-27B-Abliterated-Facet

## Resumen

Selenite-Qwen3.8-27B-Abliterated-Facet es una variante cuantizada y "abliterated" del modelo multimodal Qwen/Qwen3.8-27B, publicada por Tsotchke-Corporation. Se trata de un modelo vision-language de 27B parametros con arquitectura hibrida de 64 capas que combina Gated DeltaNet (48 capas) y atencion clasica (16 capas), disenado para tareas de imagen-texto a texto y conversacion multilingue.

Su principal innovacion es el formato de compresion GeoRefine GLC-UNI1 (`.glcu`), que almacena las 400 proyecciones lineales del modelo de lenguaje en el retículo Barnes-Wall Lambda-16 tras una rotacion de Sylvester Hadamard-64, logrando 5.3317 bits por peso de media y reduciendo el tamano en disco de 54,71 GB a 20,22 GB (factor 2,71x). El resto de tensores (embeddings, normas, gates y la torre de vision completa) se guardan sin perdida.

Ademas, el modelo ha sido sometido a un proceso de abliteration en 5 etapas (MPOA) que reduce la tasa de rechazo de aproximadamente 100/100 a 7/100 en un conjunto de 100 prompts, manteniendo un rendimiento cercano al modelo original en benchmarks estandar. Es relevante porque demuestra una via practica para desplegar un VLM de 27B en GPUs con 27,36 GB de VRAM residente, algo inviable en BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: 64 capas (48 Gated DeltaNet + 16 Attention), multimodal vision-language |
| Parametros totales | 27B (modelo base Qwen/Qwen3.8-27B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bw16_gsr64 (Barnes-Wall Lambda-16 con rotacion Sylvester Hadamard-64, 5.3317 bpw medio); tensores restantes en BF16 sin perdida |
| Idiomas soportados | en, zh, multilingual |
| Licencia | Apache 2.0 |
| Formato de pesos | GeoRefine GLC-UNI1 (`.glcu` + `glc_uni_index.json`); no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen/Qwen3.8-27B: 64 capas hibridas con 48 capas Gated DeltaNet (mecanismo de atencion lineal con estado recurrente) y 16 capas de atencion clasica, mas una torre de vision para entrada de imagenes. La cuantizacion se aplica exclusivamente a las 400 proyecciones lineales del modelo de lenguaje, que se rotan en espacio Hadamard-64 antes de proyectarse sobre el reticolo Barnes-Wall Lambda-16 con 16 dimensiones. El esquema alcanza una similitud coseno media de 0,999543 (minima 0,999542) y una tasa de escape Pack6 maxima de 3,4e-6, con verificacion round-trip del 100%.

El proceso de abliteration MPOA en 5 etapas se aplico sobre el modelo base en BF16 completo, reduciendo la tasa de rechazo de ~100/100 a 7/100 con una divergencia KL acumulada de 0,161. No se dispone de informacion sobre el dataset de entrenamiento original, numero de tokens, ni si hubo RLHF o DPO en el modelo base. La innovacion tecnica destacable es el formato `.glcu` con compresion 2,000x en VRAM residente mediante kernels Pack6 nativos para Metal y CUDA, y un plugin de vLLM (`georefine_facet_bw16`).

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles, chino y multilingue.
- Razonamiento multimodal imagen-texto a texto (pipeline `image-text-to-text`).
- Generacion de codigo: 87,50% pass@1 en HumanEval (40 problemas).
- Razonamiento matematico basico: 17,19% en GSM8K en modo non-thinking.
- Razonamiento de sentido comun y conocimiento general: 96,50% en ARC-Challenge, 81,00% en MMLU.
- Modo non-thinking documentado en la evaluacion; no se detalla soporte explicito de modo thinking.
- Etiquetas think mencionadas en la evaluacion (modo non-thinking), sin detalle adicional.
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible en la informacion proporcionada.
- Capacidades de vision integradas en la torre guardada sin perdida en el archivo `.glcu`.

## Casos de uso

- Despliegue de un VLM de 27B en GPUs de 32 GB: gracias a la compresion Pack6 (27,36 GB residentes frente a 54,71 GB en BF16), el modelo cabe en una A100 40GB o H100 40GB con margen para KV cache, algo imposible con el modelo base en BF16.
- Atencion al cliente multimodal con imagenes: el pipeline image-text-to-text permite procesar capturas, documentos escaneados o fotos de producto en conversaciones multi-turno, con la ventaja de que la torre de vision se conserva sin perdida.
- Generacion de codigo en pipelines de CI/CD: con 87,50% pass@1 en HumanEval, es adecuado para autocompletado, revision de codigo y generacion de tests en entornos con VRAM limitada.
- Asistentes de investigacion sobre documentacion tecnica con figuras: la combinacion de contexto multimodal y 81% en MMLU lo hace util para extraer informacion de papers y manuales con diagramas.
- Evaluacion de modelos sin censura en investigacion de seguridad: la abliteration MPOA (7/100 rechazos) permite estudiar comportamientos del modelo sin las restricciones del fine-tuning de alineamiento original, con la advertencia de que esto conlleva riesgos.
- Prototipado de aplicaciones multilingues en ingles y chino: el soporte declarado de en, zh y multilingual cubre casos de atencion bilingue sin necesidad de modelos separados.
- Servido con vLLM en produccion: el plugin `georefine_facet_bw16` con `--load-format georefine_facet_glcu` permite integrar el modelo en infraestructura vLLM existente con el ahorro de VRAM de 2,000x.

## Benchmarks y rendimiento

Evaluacion lado a lado bajo decodificacion determinista (temperature=0, modo non-thinking):

| Benchmark | Qwen3.8-27B oficial (BF16) | Selenite-Abliterated-Clear (BF16) | Selenite-Abliterated-Facet (.glcu) | Delta Facet vs Clear |
|---|---:|---:|---:|---:|
| ARC-Challenge (200) | 97,00% | 97,00% | 96,50% | -0,50% |
| HumanEval (40, pass@1) | 87,50% | 87,50% | 87,50% | 0,00% |
| MMLU (200) | 82,50% | 82,00% | 81,00% | -1,00% |
| GSM8K (64, non-thinking) | 20,31% | 15,62% | 17,19% | +1,57% |
| Tasa de rechazo (100 prompts) | ~100/100 | 7/100 | 7/100 | — |
| Tamano en disco | 54,71 GB | 35,84 GB (1,53x) | 20,22 GB (2,71x) | — |
| VRAM GPU Pack6 | 54,71 GB | 54,71 GB | 27,36 GB (2,00x) | -27,35 GB |

Metricas de cuantizacion: similitud coseno media 0,999543 (minima 0,999542) en las 400 matrices; tasa de escape Pack6 maxima 3,4e-6; 1.184 tensores totales (400 bw16_gsr64 + 784 sin perdida).

## Requisitos de hardware

- VRAM estimada en inferencia: 27,36 GB residentes con kernels Pack6 (frente a 54,71 GB en BF16).
- GPU recomendadas: A100 40GB, H100 40GB o superiores para el modelo completo; una RTX 4090 de 24 GB no es suficiente para los 27,36 GB residentes.
- Cabe en GPU consumer: no en RTX 4090 (24 GB); si en GPUs de 32 GB o mas (A100 40GB, H100, L40S 48GB).
- Opciones de despliegue: vLLM con plugin GeoRefine (`--quantization georefine_facet_bw16 --load-format georefine_facet_glcu`), kernels nativos Metal/CUDA Pack6. No se documenta soporte para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Selenite-Qwen3.8-27B-Abliterated-Facet | 27B | no disponible | MMLU 81%, HumanEval 87,5%, GSM8K 17,19% | Apache 2.0 | HF (0 descargas, 0 likes) |
| Qwen/Qwen3.8-27B (base oficial) | 27B | no disponible | MMLU 82,5%, HumanEval 87,5%, GSM8K 20,31% | Apache 2.0 | HF oficial |
| Selenite-Qwen3.8-27B-Abliterated-Clear | 27B | no disponible | MMLU 82%, HumanEval 87,5%, GSM8K 15,62% | Apache 2.0 | HF (mismo autor) |
| Selenite-Qwen3.8-27B-Facet | 27B | no disponible | no disponible | Apache 2.0 | HF (mismo autor) |

La variante Facet sacrifica entre 0,5 y 1 punto porcentual en ARC-Challenge y MMLU respecto al base oficial a cambio de un factor 2,71x de compresion en disco y 2,00x en VRAM. Frente a la variante Clear del mismo autor, el delta es minimo (0,00% en HumanEval, +1,57% en GSM8K, -1,00% en MMLU) con un ahorro adicional de 15,62 GB en disco.

## Limitaciones y advertencias

- La abliteration MPOA elimina las barreras de rechazo del modelo base (7/100 frente a ~100/100), lo que implica que el modelo puede generar contenido que el Qwen original bloquearia; debe revisarse el uso en produccion con filtros externos.
- Riesgo de alucinacion propio de modelos de 27B; el GSM8K de 17,19% indica razonamiento matematico debil en modo non-thinking.
- La cuantizacion bw16_gsr64 introduce una perdida de calidad medible (hasta -1,00% en MMLU y -0,50% en ARC-Challenge frente a BF16), aunque la similitud coseno de pesos sea 0,999543.
- El formato `.glcu` no es estandar: requiere el runtime GeoRefine o los kernels Pack6 del autor; no hay soporte documentado en llama.cpp, Ollama ni TGI, lo que limita la portabilidad.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que sugiere una validacion comunitaria muy limitada.
- La licencia Apache 2.0 permite uso comercial, pero no se detallan restricciones adicionales del proceso de abliteration ni del formato propietario.
- No se dispone de informacion sobre longitud de contexto, soporte de tool calling, sesgos conocidos ni rendimiento en idiomas distintos de en y zh.
- La fecha de creacion (2026-12-16) y la ausencia de benchmarks independientes aconsejan tratar las cifras del autor como no verificadas externamente.

## Enlaces

- Hugging Face: https://huggingface.co/Tsotchke-Corporation/Selenite-Qwen3.8-27B-Abliterated-Facet
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion proporcionada.
