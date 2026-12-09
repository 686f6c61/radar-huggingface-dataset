# RedHatAI/Qwen3.5-122B-A10B-NVFP4

## Resumen

RedHatAI/Qwen3.5-122B-A10B-NVFP4 es una version cuantizada a NVFP4 del modelo Qwen/Qwen3.5-122B-A10B, desarrollada por Red Hat dentro de su programa de modelos validados. Se trata de un modelo de lenguaje de tipo Mixture of Experts (MoE) con arquitectura Qwen3NextForCausalLM, disenado para generacion de texto y, segun la model card, tambien con soporte multimodal (texto e imagen). La cuantizacion a FP4 reduce el peso de cada parametro de 16 a 4 bits, disminuyendo el tamano en disco y los requisitos de memoria de GPU en aproximadamente un 75 %.

El modelo base declara 122B parametros nominales con 10B activos por token (segun el nombre), aunque el checkpoint safetensors reporta 73.741.212.272 parametros reales almacenados, lo que refleja la estructura MoE con expertos compartidos y el efecto de la cuantizacion. El repositorio ocupa 81,6 GB. Esta pensado para despliegue en produccion con vLLM, incluyendo soporte de tool calling, modo de razonamiento (reasoning parser de Qwen3) y decodificacion especulativa mediante Multi-Token Prediction (MTP).

Su relevancia actual radica en que permite servir un modelo de gran escala MoE en hardware con menos VRAM gracias al formato NVFP4, manteniendo capacidades de razonamiento, codigo, uso de herramientas y vision. Red Hat lo marca como modelo validado, lo que implica ciertas garantias de soporte empresarial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3NextForCausalLM (transformer MoE, clase Qwen3_5MoeForConditionalGeneration) |
| Parametros totales | 73.741.212.272 (segun safetensors); nombre comercial 122B |
| Parametros activos | 10B (segun nombre del modelo; no confirmado en model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (pesos y activaciones en FP4) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors con compressed-tensors (NVFP4) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del checkpoint Qwen/Qwen3.5-122B-A10B, que emplea una arquitectura MoE de tipo transformer (Qwen3NextForCausalLM). La cuantizacion se realizo con la libreria llm-compressor mediante la receta QuantizationModifier con esquema NVFP4, aplicada unicamente a los operadores lineales de los bloques transformer del modelo de lenguaje. Se excluyeron de la cuantizacion el lm_head, el encoder visual (visual y model.visual), las puertas del MLP (mlp.gate), los embed_tokens, la puerta del experto compartido (shared_expert_gate) y las capas de atencion lineal (linear_attn), que permanecen en mayor precision.

El proceso de calibracion uso 256 muestras del split train_sft de HuggingFaceH4/ultrachat_200k, con longitud maxima de secuencia de 4096 tokens y calibracion de todos los expertos MoE (moe_calibrate_all_experts=True). Las capas de Multi-Token Prediction (MTP) no se cargan a traves de Qwen3_5MoeForConditionalGeneration, por lo que se copiaron sin cuantizar desde el checkpoint original mediante save_mtp_tensors_to_checkpoint. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base ni sobre el uso de RLHF/DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento: soporta modo de razonamiento mediante el reasoning parser de Qwen3 en vLLM.
- Codigo: incluye un parser de tool calling especifico (qwen3_coder), lo que sugiere capacidades orientadas a generacion y uso de codigo.
- Tool calling / function calling: soportado mediante --enable-auto-tool-choice y --tool-call-parser qwen3_coder.
- Capacidades multimodales: la model card menciona soporte de texto e imagen y permite servir con o sin el encoder visual (--language-model-only).
- Decodificacion especulativa: soporte de Multi-Token Prediction (MTP) con el metodo qwen3_next_mtp y 2 tokens especulativos.
- Capacidades de agente y razonamiento multi-paso: implicitas en el soporte de tool calling y modo de razonamiento.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con tool calling para consultar sistemas internos (pedidos, cuentas), integrándose via API compatible con OpenAI en vLLM.
- Generacion de codigo en produccion: el parser qwen3_coder y el soporte de tool calling permiten integrarlo en pipelines de CI/CD para asistencia de codigo, revision automatica o generacion de tests.
- Agentes autonomos multi-paso: la combinacion de modo de razonamiento, tool calling y MTP para decodificacion especulativa lo hace adecuado para orquestacion de tareas con varias llamadas a herramientas.
- Analisis de documentos con imagenes: al soportar entrada multimodal, puede procesar capturas, diagramas o documentos escaneados junto con texto; el modo --language-model-only permite liberar memoria del encoder visual cuando no se necesita.
- Razonamiento y analisis de datos: evaluado en tareas de razonamiento (mmlu_pro, gsm8k_platinum), adecuado para asistencia en analisis cuantitativo y resumen de informes.
- Despliegue en infraestructura con VRAM limitada: la cuantizacion NVFP4 reduce el espacio en aproximadamente un 75 % frente a FP16, permitiendo servir un MoE de gran escala en menos GPUs que el modelo original.
- Servicio de inferencia de alto throughput: el uso de --moe_backend flashinfer_cutlass y la decodificacion especulativa MTP estan orientados a maximizar throughput en produccion.

## Benchmarks y rendimiento

La model card indica que el modelo fue evaluado en ifeval, mmlu_pro y gsm8k_platinum usando lm-evaluation-harness, y en tareas de razonamiento con lighteval, pero el contenido proporcionado se interrumpe antes de mostrar los resultados numericos.

No se han publicado resultados numericos de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 81,6 GB en formato NVFP4; la VRAM necesaria para inferencia sera superior por la cache KV y el estado de activaciones, aunque no se dispone de cifra exacta en la informacion proporcionada.
- GPU recomendadas: no especificadas en la model card; por el tamano del checkpoint (81,6 GB) se requiere al menos una GPU con 80 GB o varias GPUs para servir el modelo completo.
- Cabe en GPU consumer: no disponible; el tamano del checkpoint supera la VRAM de GPUs consumer habituales (24 GB), por lo que no cabria en una sola RTX 4090.
- Despliegue: vLLM es el metodo documentado, con opciones --reasoning-parser qwen3, --language-model-only, --enable-auto-tool-choice, --tool-call-parser qwen3_coder, --speculative-config con qwen3_next_mtp y --moe_backend flashinfer_cutlass.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RedHatAI/Qwen3.5-122B-A10B-NVFP4 | 73,7B almacenados (nombre 122B/A10B) | no disponible | NVFP4 | no disponible | Hugging Face |
| Qwen/Qwen3.5-122B-A10B | 122B (10B activos) | no disponible | FP16/BF16 (original) | no disponible | Hugging Face |
| Alternativas de otros fabricantes | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion directa disponible es con el modelo base sin cuantizar, del que esta version reduce el tamano en aproximadamente un 75 %. No se dispone de datos de benchmarks para comparar rendimiento con otros modelos.

## Limitaciones y advertencias

- La cuantizacion NVFP4 puede introducir perdida de precision frente al modelo base; no se han publicado resultados de benchmarks que cuantifiquen esa degradacion en la informacion disponible.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se dispone de evaluaciones especificas de fiabilidad en la informacion proporcionada.
- La licencia no esta indicada en la informacion disponible, por lo que no se puede confirmar si permite uso comercial; es necesario consultar el repositorio del modelo base Qwen/Qwen3.5-122B-A10B.
- Los idiomas soportados no estan documentados en la informacion proporcionada.
- La longitud de contexto no esta indicada en la informacion disponible.
- El soporte multimodal depende de servir el encoder visual; en modo --language-model-only se pierde la capacidad de procesar imagenes.
- El despliegue requiere vLLM y, presumiblemente, transformers >= v5 y la libreria llm-compressor para reproducir la cuantizacion.
- Las capas de atencion lineal, puertas y embeddings no estan cuantizadas, por lo que el ahorro de memoria es algo menor que el 75 % teorico sobre todos los parametros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RedHatAI/Qwen3.5-122B-A10B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-122B-A10B
- Pagina de modelos validados de Red Hat: https://www.redhat.com/en/products/ai/validated-models
- vLLM: https://github.com/vllm-project/vllm
- llm-compressor: https://github.com/vllm-project/llm-compressor
- lm-evaluation-harness: https://github.com/EleutherAI/lm-evaluation-harness
- lighteval (fork de neuralmagic): https://github.com/neuralmagic/lighteval/tree/reasoning
- Dataset de calibracion: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
