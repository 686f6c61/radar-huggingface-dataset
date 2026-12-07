# TensorFold/Qwen4-35B-A3B-TFQ-Ultra

## Resumen

Qwen4-35B-A3B-TFQ-Ultra es una cuantizacion del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por TensorFold bajo su formato propietario TFQ (TensorFold Quantization) en su variante 4.60. Se trata de un checkpoint Mixture-of-Experts (MoE) multimodal de tipo image-text-to-text que reduce el peso original en BF16 (113,6 GB) hasta un repositorio de 44,4 GB, manteniendo el texto activo en GPU en 21,68 GB. El modelo base combina 40 capas decodificadoras con una mezcla de atencion Gated DeltaNet y atencion completa GQA con indexadores dispersos, 256 expertos enrutados con top-8 y un experto compartido, ademas de una torre de vision y un drafter MTP nativo.

La propuesta de valor de esta version es el equilibrio entre calidad y huella de memoria: con 4,60 bits por peso en la parte MoE (18,78 GB), un PLE en FP8 oficial (20,48 GB, alojado en RAM de host o NVMe) y pesos no-MoE en Q8_g64 (2,89 GB), el checkpoint cabe en GPUs de 24 GB o superior y en Macs de 32 o 64 GB de memoria unificada. Frente a la cuantizacion publica EXLR8 K4, TensorFold reporta una KL de 0,028773 frente a 0,034835 en WikiText-2 64x4K (un 17,4% menor divergencia) con 0,16 GB menos de VRAM.

Es relevante ahora porque permite ejecutar un MoE multimodal de ~24,5 mil millones de parametros reales (segun safetensors) en hardware de consumo de gama alta, con licencia Apache-2.0 y pesos en safetensors, algo que hasta hace poco requeria multiples A100 o H100. La ficha se centra en los datos publicados por el autor; no se dispone de informacion sobre el modelo base original mas alla de lo que cita la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida: 30 capas Gated DeltaNet + 10 capas de atencion completa GQA con indexadores dispersos, 256 expertos enrutados top-8 + 1 experto compartido, Hyper-Connections de 4 flujos, torre de vision, drafter MTP nativo |
| Parametros totales | 24.485.178.003 (segun safetensors); el nombre comercial indica 35B-A3B |
| Parametros activos | 3B (segun el sufijo A3B del nombre; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | TFQ TFP6 v6 (zero-LUT, int8 con signo nativo, FLAG_A8_HADAMARD) a 4,60 bpw en MoE; PLE en FP8 E4M3 oficial (escala 0x3BA8); no-MoE en Q8_g64 affine; routers, norms y GDN in_proj_a/b en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (TFQ); 40 shards verificados con XXH64 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE hibrido con 40 capas decodificadoras: 30 capas usan Gated DeltaNet (una variante de atencion lineal con estado recurrente) y 10 capas emplean atencion completa GQA con indexadores dispersos. La capa MoE contiene 256 expertos enrutados con activacion top-8 mas un experto compartido con compuerta, y el bloque incorpora Hyper-Connections de 4 flujos. Ademas, incluye una tabla PLE (n-gram) en la capa 1, una torre de vision de 27 capas y un drafter MTP nativo para decodificacion especulativa. El checkpoint TFQ-Ultra no reentrena el modelo: aplica cuantizacion post-entrenamiento con un esquema SwiGLU-Jacobian MCKP para la parte MoE.

La innovacion tecnica de TensorFold es el formato TFQ TFP6 v6, descrito como zero-LUT con ALU pura y enteros de 8 bits con signo, con un flag A8_HADAMARD que aplica una transformada de Hadamard para reducir el error de cuantizacion. El PLE se mantiene en FP8 E4M3 con la escala oficial de Qwen y se sirve desde RAM de host o NVMe sin ocupar VRAM discreta. No se detallan en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional multirround con pipeline image-text-to-text.
- Procesamiento de imagenes y texto combinados (torre de vision de 27 capas).
- Razonamiento y codigo, segun los tags coding y conversational del repositorio.
- Decodificacion especulativa mediante drafter MTP nativo, que acelera la generacion.
- Soporte de contexto largo por la combinacion de atencion lineal y atencion completa (longitud exacta no disponible).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.

## Casos de uso

- Asistente de codigo en local: el checkpoint cabe en una RTX 4090 o 3090 de 24 GB y permite autocompletado, refactorizacion y explicacion de codigo sin enviar datos a la nube, con licencia Apache-2.0 que facilita su integracion en herramientas internas.
- Analisis de documentacion tecnica con imagenes: al ser image-text-to-text, puede procesar capturas de diagramas, tablas o interfaces junto al texto para generar resumenes o extraer informacion estructurada.
- Chatbot de atencion al cliente autoalojado: el MoE con 3B parametros activos reduce el coste por token frente a un modelo denso equivalente, y el PLE en host libera VRAM para el resto del stack.
- Prototipado de agentes con decodificacion especulativa: el drafter MTP nativo acelera la generacion en bucles multi-paso, util para experimentar con flujos de razonamiento encadenado.
- Despliegue en Apple Silicon: con 32 o 64 GB de memoria unificada, el modelo completo (texto + PLE + vision + MTP) de 44,44 GB se ejecuta en un Mac sin GPU discreta.
- Investigacion en cuantizacion: las seis variantes TFQ (de 2,00 a 4,60 bpw) con metricas KL publicadas permiten estudiar la relacion entre bits por peso y divergencia respecto al BF16 de referencia.
- Generacion de codigo en pipelines de CI/CD: el formato safetensors y la licencia permisiva permiten integrarlo en servidores de inferencia propios para revisiones automatizadas de parches.

## Benchmarks y rendimiento

Los unicos datos publicados son metricas de divergencia KL frente al BF16 de referencia (vocabulario de 248.320 tokens, comparacion FP64 vs BF16 gold), no benchmarks de tareas como MMLU o HumanEval.

| Checkpoint | VRAM texto GPU | Texto + PLE | WT2 64x4K KL (Top-1 / Top-5) | WT2 16x2K KL (Top-1) | 40x4K 5-dominios KL (Top-1) |
|---|---:|---:|---|---|---|
| TFQ 4.60 (este) | 21,68 GB | 42,16 GB | 0,028773 (93,18% / 99,876%) | 0,037067 (92,43%) | 0,018488 (95,26%) |
| EXLR8 K4 (4,00 bpw) | 21,84 GB | 42,32 / 62,80 GB | 0,034835 (92,56% / 99,82%) | 0,0430 (92,15%) | no disponible |
| TFQ 4.05 | 19,46 GB | 39,94 GB | 0,035108 (92,53% / 99,835%) | 0,043808 (91,76%) | 0,022252 (94,78%) |
| TFQ 3.55 | 17,45 GB | 37,93 GB | 0,045190 (91,70% / 99,736%) | 0,054813 (90,99%) | 0,028201 (94,29%) |
| EXLR8 K3 (3,00 bpw) | 17,81 GB | 38,29 / 58,77 GB | no disponible | 0,0887 (88,61%) | no disponible |
| TFQ 3.00 | 15,23 GB | 35,71 GB | 0,067833 (89,98% / 99,517%) | 0,082105 (89,15%) | 0,042614 (93,08%) |
| EXLR8 bit250 (2,50 bpw) | 15,80 GB | 36,28 / 56,76 GB | no disponible | 0,1522 (84,74%) | no disponible |
| TFQ 2.50 | 13,22 GB | 33,70 GB | 0,109758 (87,36%) | 0,130206 (86,54%) | 0,067948 (91,40%) |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM de texto activa en GPU: 21,68 GB (18,78 GB MoE TFP6 v6 + 2,89 GB Q8_g64 de capas densas, atencion y vocabulario).
- VRAM total con PLE en host: 42,16 GB, de los cuales 20,48 GB de PLE se sirven desde RAM o NVMe.
- Repositorio completo (incluye MTP de 1,68 GB y vision de 0,60 GB): 44,44 GB.
- GPU objetivo: 24 GB o mas (RTX 3090, RTX 4090, A100 40/80 GB, H100). Cabe en consumer GPU de 24 GB.
- Apple Silicon: Mac de 32 o 64 GB de memoria unificada.
- Opciones de despliegue: no se especifican en la informacion disponible; el formato TFQ es propietario y requiere el runtime TensorFold/TFQ del repositorio del autor. No hay confirmacion de soporte en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | VRAM texto GPU | Rendimiento (KL WT2 64x4K) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|---|
| TensorFold Qwen4-35B-A3B-TFQ-4.60 | 24,5B (3B activos) | no disponible | 21,68 GB | 0,028773 | Apache-2.0 | Hugging Face |
| EXLR8 K4 (Qwen4-35B-A3B) | mismo base | no disponible | 21,84 GB | 0,034835 | no disponible | publicada |
| TensorFold Qwen4-35B-A3B-TFQ-4.05 | mismo base | no disponible | 19,46 GB | 0,035108 | Apache-2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (BF16) | mismo base | no disponible | 113,6 GB | referencia | Apache-2.0 | Hugging Face |

La comparativa se limita a variantes de cuantizacion del mismo modelo base, ya que no se dispone de informacion sobre modelos alternativos de la misma categoria en los datos proporcionados.

## Limitaciones y advertencias

- Es una cuantizacion post-entrenamiento: introduce divergencia respecto al BF16 (KL de 0,028773 en el mejor caso), lo que puede degradar tareas sensibles a la precision.
- El PLE de 20,48 GB debe residir en RAM de host o NVMe; un sistema con poca RAM o almacenamiento lento puede sufrir cuellos de botella graves.
- El formato TFQ es propietario: no hay confirmacion de soporte en ecosistemas estandar como vLLM, llama.cpp u Ollama, lo que limita la portabilidad.
- El campo inference esta marcado como false en la model card; conviene verificar el procedimiento de carga antes de usarlo en produccion.
- Idiomas soportados no documentados: no se puede garantizar calidad en castellano ni en otros idiomas distintos del ingles sin evaluacion propia.
- Riesgo de alucinacion inherente al modelo base; no se han publicado evaluaciones de sesgo ni de seguridad.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base y el runtime TFQ pueden tener condiciones adicionales que no se detallan.
- El numero de parametros reales (24,5B) difiere del nombre comercial (35B), lo que puede generar confusion al planificar recursos.

## Enlaces

- Hugging Face: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-Ultra
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante TFQ 4.05: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-4.05
- Variante TFQ 3.55: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-3.55
- Variante TFQ 3.00: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-3.00
- Variante TFQ 2.50: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-2.50
- Variante TFQ 2.00: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-2.00
- Repositorio TensorFold: https://github.com/ashhart/TensorFold
- Repositorio TFQ: https://github.com/ashhart/TFQ
- Web de Qwen: https://qwenlm.github.io/
- Licencia: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-Ultra/blob/main/LICENSE
