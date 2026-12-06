# vcruz305/Cyber-Frost-35B-SAGE-REXL3-5.64bpw

## Resumen

Cyber-Frost-35B-SAGE-REXL3-5.64bpw es una cuantizacion EXL3 (metodo propietario SAGE) del modelo Blackfrost-AI/Cyber-Frost-35B, que a su vez deriva de Qwen/Qwen4-35B-A3B. Lo publica el usuario vcruz305 en colaboracion con Blackfrost AI. El modelo base es un transformer MoE hibrido multimodal orientado a ciberseguridad (red-team y purple-team), codigo, razonamiento y uso de herramientas, con una ventana de contexto nativa de 262.144 tokens ampliable a 1M en GPUs de 48 GB o mas.

La arquitectura del modelo base es Qwen4MoeForConditionalGeneration: 40 capas hibridas que combinan Gated DeltaNet (GDN) con atencion dispersa QSA de atencion completa, 256 expertos enrutados con top-8 mas un experto compartido, codificador de vision ViT, cabeza especulativa MTP integrada y una tabla hashed n-gram (PLE) en BF16 sin cuantizar. El checkpoint cuantizado ocupa 25,66 GiB residentes en GPU (5,64 bits por peso) mas un sidecar n-gram de 38,15 GiB en BF16 que se transmite desde NVMe o RAM de host.

La relevancia practica es que permite ejecutar un MoE multimodal de 35B (13.769.452.016 parametros reales en safetensors) con contexto completo de 262K en una unica RTX 5090 de 32 GB, manteniendo una fidelidad de 96,16% de top-1 agreement y KLD medio de 0,0148 frente al checkpoint BF16 de origen. Es una ficha de interes para equipos que quieran desplegar modelos de seguridad ofensiva/defensiva en hardware consumer o workstation sin renunciar al contexto largo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4MoeForConditionalGeneration: 40 capas hibridas Gated DeltaNet (GDN) + QSA sparse full-attention, MoE con 256 expertos enrutados (top-8) + 1 experto compartido, ViT multimodal, cabeza MTP especulativa, tabla n-gram PLE BF16 |
| Parametros totales | 13.769.452.016 (segun safetensors); el nombre comercial "35B" hace referencia al modelo base |
| Parametros activos | top-8 de 256 expertos enrutados + 1 compartido (no se especifica el numero exacto de parametros activos) |
| Longitud de contexto | 262.144 tokens nativos; hasta 1M en GPUs de 48 GB+ o 1x DGX Spark |
| Tipos de cuantizacion | EXL3 / REXL3 con metodo SAGE (mixed-precision, K variable por tensor), 5,64 bits por peso; tabla n-gram sin cuantizar en BF16 |
| Idiomas soportados | Ingles y multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3 trellis), libreria exllamav3; 4 shards de tronco + patch MTP mixer + ngram_embedding.safetensors |
| Tamano en disco | 68.525.306.676 bytes totales (25,66 GiB residentes en GPU + 38,15 GiB sidecar n-gram) |
| Fidelidad vs BF16 | Top-1 agreement 96,16%; KLD medio 0,0148 |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura hibrida poco habitual: 10 capas de atencion completa QSA (sparse full-attention) intercaladas con capas Gated DeltaNet, lo que reduce el coste del KV cache en contexto largo. La capa MoE tiene 256 expertos enrutados con activacion top-8 mas un experto compartido, y se anade un codificador de vision ViT (pipeline image-text-to-text) y una cabeza MTP (multi-token prediction) que habilita decodificacion especulativa. La tabla hashed n-gram (PLE) se mantiene en BF16 sin cuantizar y actua como memoria de n-gramas transmitida desde host.

No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni si se aplico RLHF o DPO en la informacion proporcionada. El autor indica que SAGE es un metodo propio de cuantizacion mixta para EXL3 y que el metodo no esta publicado, por lo que no se pueden verificar los criterios de asignacion de bits por tensor. La cuantizacion solo altera la precision numerica de los tensores lineales residentes en dispositivo; tokenizer, chat template y definiciones de arquitectura provienen intactos del release de Blackfrost AI.

## Capacidades

- Generacion de texto y razonamiento multi-paso con modo de pensamiento (etiquetas think segun la model card del modelo base).
- Codigo: generacion, revision y explotacion en contextos de seguridad (el modelo esta orientado a red-team y purple-team).
- Ciberseguridad: analisis de vulnerabilidades, redaccion de informes, asistencia en tareas ofensivas y defensivas.
- Vision: pipeline image-text-to-text, admite entrada de imagenes junto con texto.
- Tool calling / function calling y uso de agentes con razonamiento multi-paso.
- Capacidades multilingues (ingles como idioma principal, cobertura multilingue adicional).
- Decodificacion especulativa integrada via cabeza MTP y compatibilidad con DFlash2.
- Contexto largo de 262K tokens nativo, ampliable a 1M en hardware adecuado.

## Casos de uso

- Analisis de vulnerabilidades y triaje de CVEs: el modelo puede procesar informes extensos, trazas y parches dentro de una ventana de 262K tokens, manteniendo el contexto de todo el repositorio o del informe completo sin truncar.
- Red-team asistido: generacion de hipotesis de ataque, payloads de prueba y guiones de explotacion controlados, con soporte de tool calling para integrarse en frameworks de pentesting.
- Purple-team y deteccion: redaccion de reglas de deteccion, mapeo a MITRE ATT&CK y correlacion de eventos de multiples fuentes en una sola sesion de contexto largo.
- Revision de codigo en produccion: integracion en pipelines de CI/CD mediante function calling para analizar diffs, sugerir parches y ejecutar comprobaciones automatizadas sobre repositorios completos.
- Asistente de documentacion de seguridad: generacion de runbooks, politicas y respuestas a cuestionarios de cumplimiento a partir de documentos largos cargados en contexto.
- Analisis multimodal de capturas y diagramas: uso del codificador ViT para interpretar diagramas de red, capturas de paneles o imagenes de trazas junto con texto.
- Despliegue en workstation o DGX Spark: inferencia local con contexto completo de 262K en una RTX 5090 de 32 GB o en 1x DGX Spark, sin depender de APIs externas para datos sensibles.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Top-1 agreement (greedy, vs BF16) | 96,16% |
| KLD medio (float64, vocabulario completo) | 0,0148 |
| KV cache por token (Q4) | ~6.195 B |
| KV cache por token (Q8) | ~11.827 B |
| KV cache por token (FP16) | ~22.528 B |
| Estado fijo GDN/conv | ~0,25 GiB |
| Scratch de runtime | ~1,5 GiB |
| VRAM total con 262K contexto (Q4) | ~28,9 GiB |
| VRAM total con 262K contexto (Q8) | ~30,3 GiB |
| VRAM total con 262K contexto (FP16) | ~32,9 GiB |
| VRAM total con 1M contexto (FP16) | ~49,4 GiB |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las cifras anteriores son metricas de fidelidad de cuantizacion y de consumo de memoria, no de calidad en tareas.

## Requisitos de hardware

- VRAM para pesos: 25,66 GiB residentes en GPU (4 shards de tronco + patch MTP).
- Sidecar n-gram: 38,15 GiB en BF16 que se transmiten desde NVMe por defecto o residen en RAM de host (64 GB+); no consumen VRAM discreta.
- GPU consumer: cabe en una RTX 5090 de 32 GB con contexto completo de 262K en KV Q4 o Q8 (~28,9-30,3 GiB totales).
- GPU workstation: RTX 6000 Ada o L40S de 48 GB permiten 262K-1M con KV FP16/Q8/Q4 (~32,9 GiB con 262K FP16).
- 1x DGX Spark (96 GB): contexto completo de 1M con KV FP16 y tabla n-gram en RAM (~49,4 GiB con 1M FP16).
- Despliegue: ExLlamaV3 (fork del recipe) + TabbyAPI; la model card menciona carpetas `dgx-spark/` y `rtx-4090/` en el repositorio de receta. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Decodificacion especulativa: cabeza MTP integrada y compatibilidad con Blackfrost-AI/Cyber-Frost-35B-DFlash2.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cyber-Frost-35B-SAGE-REXL3-5.64bpw (este) | 13,77B reales (MoE 256 expertos top-8) | 262K nativo, 1M en 48 GB+ | EXL3 SAGE 5,64 bpw | Apache 2.0 | Hugging Face, 0 descargas |
| Blackfrost-AI/Cyber-Frost-35B (origen BF16) | mismo modelo base | 262K nativo | BF16 | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (ancestro) | 35B nominales, MoE A3B | no disponible en la informacion | BF16 y otras | no disponible en la informacion | Hugging Face |
| Blackfrost-AI/Cyber-Frost-35B-DFlash2 | mismo modelo base | 262K nativo | BF16 (cabeza especulativa) | Apache 2.0 | Hugging Face |

La comparativa se limita a la familia del propio modelo porque no se proporcionan datos de benchmarks frente a alternativas externas. No se dispone de cifras de rendimiento en tareas para comparar con otros modelos de ciberseguridad o MoE de tamano similar.

## Limitaciones y advertencias

- El metodo de cuantizacion SAGE no esta publicado: no es posible auditar la asignacion de precision por tensor ni reproducir la receta fuera del ecosistema del autor.
- La fidelidad de 96,16% de top-1 agreement implica que aproximadamente 4 de cada 100 tokens greedy difieren del BF16; en tareas de seguridad de alta precision esto puede ser relevante.
- El sidecar n-gram de 38,15 GiB debe transmitirse desde NVMe o residir en RAM; en hosts con menos de 64 GB de RAM y almacenamiento lento puede degradar la latencia.
- Requiere ExLlamaV3 (fork especifico) y TabbyAPI; no hay soporte documentado para vLLM, llama.cpp, Ollama o TGI, lo que limita la portabilidad del despliegue.
- El modelo esta orientado a red-team y purple-team: existe riesgo de uso dual y de generacion de contenido ofensivo; se recomienda supervision humana y politicas de uso aceptable.
- Riesgo de alucinacion inherente a los modelos generativos, agravado en dominios tecnicos especializados como explotacion o cumplimiento normativo.
- Idiomas: cobertura principal en ingles; el rendimiento multilingue no esta cuantificado en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y sus dependencias deben verificarse en la model card de Blackfrost-AI/Cyber-Frost-35B.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion de la comunidad ni reportes independientes de calidad.

## Enlaces

- Hugging Face (este checkpoint): https://huggingface.co/vcruz305/Cyber-Frost-35B-SAGE-REXL3-5.64bpw
- Modelo base: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B
- Modelo ancestro: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cabeza especulativa DFlash2: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B-DFlash2
- Receta de serving (ExLlamaV3 + TabbyAPI): https://github.com/vcruz305/Qwen4-35B-A3B-SAGE-EXL3-recipe
