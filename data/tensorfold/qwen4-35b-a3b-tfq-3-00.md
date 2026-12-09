# TensorFold/Qwen4-35B-A3B-TFQ-3.00

## Resumen

Qwen4-35B-A3B-TFQ-3.00 es una cuantizacion del modelo Qwen/Qwen4-35B-A3B, un transformer MoE multimodal (texto e imagen) desarrollado originalmente por el equipo Qwen. La cuantizacion la firma TensorFold, un proyecto que publica checkpoints comprimidos con su propio formato TFQ (TensorFold Quantization), en este caso la variante TFP6 v6 con enteros con signo de 8 bits nativos y flag A8 Hadamard. El modelo base combina 40 capas decoder (30 Gated DeltaNet y 10 de atencion GQA completa con indexadores dispersos), 256 expertos enrutados con top-8 y un experto compartido, ademas de una torre de vision y un drafter MTP nativo.

El interes de esta ficha esta en la compresion: pasa de 113,6 GB en BF16 a un repositorio de 38,0 GB, con un peso de texto activo en GPU de 15,23 GB. Eso permite ejecutar un modelo MoE de clase 35B (24,48 mil millones de parametros reales en safetensors) en GPUs de 16 a 24 GB, o en un Mac de 48 GB, delegando la tabla PLE de Layer-1 (20,48 GB en FP8) a RAM de host o NVMe.

La relevancia practica es doble: por un lado demuestra que la cuantizacion agresiva a 3,00 bits por peso puede mantener una fidelidad razonable (KL de 0,0678 frente al BF16 en la ventana WT2 64x4K, con un 89,98% de coincidencia top-1); por otro, ofrece una receta concreta de despliegue para hardware de consumo. La licencia Apache-2.0 del modelo base se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido (Gated DeltaNet + atencion GQA completa con indexadores dispersos), multimodal con torre de vision y drafter MTP |
| Parametros totales | 24.485.178.003 (segun safetensors); el nombre comercial indica 35B-A3B |
| Parametros activos | Top-8 de 256 expertos enrutados + 1 experto compartido (aproximadamente 3B activos, segun denominacion A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | TFQ TFP6 v6 (3,00 bpw, int8 con signo, zero-LUT, FLAG_A8_HADAMARD) para expertos MoE; FP8 E4M3 para PLE; Q8_g64 affine para pesos densos no-MoE; routers, norms y GDN in_proj_a/b en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (40 shards verificados con XXH64) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 40 capas decoder: 30 capas Gated DeltaNet (una variante de atencion lineal con estado recurrente) y 10 capas de atencion GQA completa con indexadores dispersos. Incorpora 256 expertos enrutados con activacion top-8 mas un experto compartido con compuerta, cuatro flujos de Hyper-Connections, una tabla PLE (Per-Layer Embedding) de n-gramas en la capa 1, una torre de vision de 27 capas y un drafter MTP (multi-token prediction) nativo para decodificacion especulativa. El vocabulario es de 248.320 tokens.

Sobre el entrenamiento del modelo base no se proporciona informacion en la documentacion disponible (numero de tokens, composicion del dataset, uso de RLHF o DPO). Lo que si esta documentado es el proceso de cuantizacion de TensorFold: los expertos MoE se comprimen con una cuantizacion MCKP (multiple-choice knapsack problem) con relleno de agua sobre SwiGLU-Jacobian a 3,00 bits por peso; la PLE se mantiene en FP8 E4M3 con la escala oficial de Qwen (0x3BA8); los pesos densos no-MoE usan Q8_g64 affine; y routers, norms y las proyecciones GDN in_proj_a/b se conservan en BF16 para preservar estabilidad. El resultado son 40 shards verificados criptograficamente.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento y codigo (el modelo base esta etiquetado como "coding" en Hugging Face).
- Procesamiento de imagen y texto de entrada (pipeline image-text-to-text), gracias a la torre de vision de 27 capas.
- Decodificacion especulativa mediante el drafter MTP nativo, que acelera la generacion.
- Capacidades de agente y razonamiento multi-paso heredadas del modelo base (no detalladas en la model card de la cuantizacion).
- Soporte multilingue: no disponible en la informacion proporcionada.
- Tool calling / function calling: no documentado explicitamente en la model card de esta cuantizacion.

## Casos de uso

- Asistente de codigo en estacion de trabajo local: con 15,23 GB de VRAM de texto, el modelo cabe en una RTX 4090 o 4080 y permite autocompletado, refactorizacion y explicacion de codigo sin depender de la nube, aprovechando la etiqueta "coding" del modelo base.
- Analisis de documentos con imagenes: al ser image-text-to-text, puede procesar capturas, diagramas o graficos junto a texto, util para revision de informes tecnicos o extraccion de datos de figuras.
- Chatbot de atencion al cliente autoalojado: un MoE con aproximadamente 3B parametros activos ofrece latencia baja por token y permite desplegar conversaciones multi-turno en una unica GPU de 24 GB, manteniendo los datos en la infraestructura propia.
- Prototipado de agentes con razonamiento multi-paso: el drafter MTP y la arquitectura MoE facilitan iteraciones rapidas en pipelines de agentes que encadenan llamadas a herramientas, siempre que se valide el soporte de tool calling del modelo base.
- Inferencia en Apple Silicon: con 48 GB de RAM unificada se puede cargar el modelo completo (texto + PLE en host), lo que habilita asistentes locales en Mac Studio o MacBook Pro de gama alta.
- Investigacion sobre cuantizacion: el checkpoint sirve como referencia para estudiar el compromiso entre bits por peso y divergencia KL, comparando las seis variantes TFQ publicadas (de 2,00 a 4,60 bpw).
- Despliegue en entornos con GPU de 16 GB: la variante de 3,00 bpw es la mas grande que cabe en 16 GB de VRAM de texto, util para laboratorios con GPUs de gama media.

## Benchmarks y rendimiento

Los datos publicados son metricas de fidelidad de cuantizacion (divergencia KL y coincidencia top-1 frente al BF16 de referencia), no benchmarks de tareas como MMLU o HumanEval.

| Checkpoint | VRAM texto GPU | Texto + PLE | WT2 64x4K KL (top-1) | WT2 16x2K KL (top-1) | 40x4K 5 dominios KL (top-1) |
|---|---:|---:|---:|---:|---:|
| TFQ 4.60 | 21,68 GB | 42,16 GB | 0,028773 (93,18%) | 0,037067 (92,43%) | 0,018488 (95,26%) |
| TFQ 4.05 | 19,46 GB | 39,94 GB | 0,035108 (92,53%) | 0,043808 (91,76%) | 0,022252 (94,78%) |
| TFQ 3.55 | 17,45 GB | 37,93 GB | 0,045190 (91,70%) | 0,054813 (90,99%) | 0,028201 (94,29%) |
| TFQ 3.00 (este) | 15,23 GB | 35,71 GB | 0,067833 (89,98%) | 0,082105 (89,15%) | 0,042614 (93,08%) |
| TFQ 2.50 | 13,22 GB | 33,70 GB | 0,109758 (87,36%) | 0,130206 (86,54%) | 0,067948 (91,40%) |
| TFQ 2.00 | 11,21 GB | 31,69 GB | 0,179072 (84,00%) | 0,205570 (82,80%) | 0,110791 (88,93%) |

Comparacion directa con la cuantizacion publica EXLR8:

| Checkpoint | VRAM texto GPU | WT2 64x4K KL (top-1 / top-5) | WT2 16x2K KL (top-1) |
|---|---:|---:|---:|
| TFQ 4.60 | 21,68 GB | 0,028773 (93,18% / 99,876%) | 0,037067 (92,43%) |
| EXLR8 K4 (4,00 bpw) | 21,84 GB | 0,034835 (92,56% / 99,82%) | 0,0430 (92,15%) |
| TFQ 3.00 | 15,23 GB | 0,067833 (89,98% / 99,517%) | 0,082105 (89,15%) |
| EXLR8 K3 (3,00 bpw) | 17,81 GB | no disponible | 0,0887 (88,61%) |
| EXLR8 bit250 (2,50 bpw) | 15,80 GB | no disponible | 0,1522 (84,74%) |

Segun la model card, TFQ 3.00 logra un KL un 46,1% inferior (0,082105 frente a 0,1522) que EXLR8 bit250 con 0,57 GB menos de VRAM, y supera a EXLR8 K3 (0,0887) con 2,58 GB menos de VRAM.

## Requisitos de hardware

- VRAM de texto activa en GPU: 15,23 GB (12,34 GB de expertos MoE en TFP6 v6 + 2,89 GB de pesos densos en Q8_g64; routers, norms y GDN in_proj_a/b en BF16).
- PLE en FP8: 20,48 GB adicionales que se pueden mantener en RAM de host o NVMe sin ocupar VRAM discreta; footprint total texto + PLE de 35,71 GB.
- Repositorio completo (incluye MTP de 1,68 GB y vision de 0,60 GB): 37,99 GB.
- GPUs objetivo: cabe en GPUs de 16 a 24 GB (RTX 4080, 4090, A5000, L4, A100 40 GB con margen amplio), y en Macs de 48 GB de memoria unificada.
- Opciones de despliegue: el formato es safetensors cuantizado propietario TFQ; la model card enlaza al repositorio TFQ (github.com/ashhart/TFQ) y TensorFold (github.com/ashhart/TensorFold). No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles. La presencia del drafter MTP sugiere aceleracion por decodificacion especulativa, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-TFQ-3.00 | 24,49B reales (35B-A3B nominal) | no disponible | Apache-2.0 | Hugging Face, 155 descargas | Cuantizacion a 3,00 bpw, 15,23 GB VRAM |
| Qwen/Qwen4-35B-A3B (BF16) | 24,49B reales | no disponible | Apache-2.0 | Hugging Face | Referencia sin perdida, 113,6 GB |
| EXLR8 K3 (Qwen4-35B-A3B) | 24,49B reales | no disponible | no disponible | Hugging Face | 3,00 bpw, 17,81 GB VRAM, KL 0,0887 |
| EXLR8 bit250 (Qwen4-35B-A3B) | 24,49B reales | no disponible | no disponible | Hugging Face | 2,50 bpw, 15,80 GB VRAM, KL 0,1522 |

La comparacion se limita a variantes del mismo modelo base porque no se dispone de datos de benchmarks de tareas para contrastar con otros modelos de tamano similar.

## Limitaciones y advertencias

- La cuantizacion a 3,00 bpw introduce divergencia respecto al BF16: la coincidencia top-1 baja al 89,98% en WT2 64x4K y al 89,15% en WT2 16x2K. Para tareas sensibles a la precision (codigo, matematicas) conviene validar con las variantes de mayor bpw.
- La PLE debe residir en host o NVMe; si se mueve a VRAM, el requisito sube a 35,71 GB y deja de caber en GPUs de 16-24 GB.
- El formato TFQ es propietario y no hay evidencia en la informacion disponible de soporte en vLLM, llama.cpp, Ollama o TGI, lo que limita las opciones de despliegue a las herramientas de TensorFold.
- No se documentan sesgos conocidos, comportamiento multilingue ni tasas de alucinacion en la model card de la cuantizacion.
- La licencia Apache-2.0 permite uso comercial, pero el usuario debe verificar las condiciones del modelo base Qwen4-35B-A3B y de las herramientas TFQ.
- El modelo tiene solo 155 descargas y 1 like en el momento de la consulta; es un checkpoint reciente (diciembre de 2026) con poca validacion comunitaria.
- No se publican resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K), por lo que el rendimiento real en produccion no esta cuantificado.
- La etiqueta "inference: false" en la model card sugiere que el autor no garantiza la inferencia directa con las herramientas estandar de Hugging Face.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-3.00
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante TFQ 4.60: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-4.60
- Variante TFQ 4.05: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-4.05
- Variante TFQ 3.55: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-3.55
- Variante TFQ 2.50: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-2.50
- Variante TFQ 2.00: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-2.00
- Repositorio TensorFold: https://github.com/ashhart/TensorFold
- Repositorio TFQ: https://github.com/ashhart/TFQ
- Sitio de Qwen: https://qwenlm.github.io/
- Licencia: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-3.00/blob/main/LICENSE
