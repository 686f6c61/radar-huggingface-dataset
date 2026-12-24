# RadixArk/GLM-5.4-MXFP4-FP8

## Resumen
GLM-5.4-MXFP4-FP8 es un checkpoint cuantizado en precision mixta del modelo multimodal GLM-5.4, desarrollado por zai-org y publicado en Hugging Face por el usuario RadixArk. Se trata de un modelo de lenguaje y vision de arquitectura MoE (Mixture of Experts) con 78 capas fisicas y un numero de ranuras efectivas de bucle de 106, disenado para generacion de texto e imagen-texto-a-texto.

La relevancia de esta version radica en la compresion del checkpoint: pasa de 704.99 GiB (formato Block-128 FP8 del modelo original) a 384.17 GiB, un 45.5% menos, manteniendo practicamente el mismo rendimiento en los benchmarks evaluados. La cuantizacion aplica MXFP4 a las proyecciones de expertos enrutados y FP8 por canal a las capas densas, de atencion, indexadores y expertos compartidos, mientras conserva en BF16/FP32 el encoder de vision, embeddings, normas y cabezales.

El modelo soporta un contexto nativo de 1,048,576 tokens y esta optimizado para despliegue con SGLang, incluyendo decodificacion especulativa EAGLE, parsers de razonamiento y de llamadas a herramientas, y soporte multimodal (imagen y video MP4).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con bucle (glm_loop), 78 capas fisicas + 1 capa borrador MTP integrada (106 ranuras efectivas de bucle), 256 expertos enrutados por capa MoE, encoder de vision multimodal |
| Parametros totales | no disponible (recuento sin verificar; no se infiere tamano a partir de pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | 1,048,576 tokens (nativo) |
| Tipos de cuantizacion | MXFP4 (E2M1 + escalas UE8M0 de bloque 32) en expertos enrutados; FP8 por canal (float8_e4m3fn) en capas densas, atencion MLA, indexadores DSA y expertos compartidos; BF16/FP32 preservados en vision, embeddings, normas, gates y lm_head |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (142 shards, formato PyTorch `pt`) |

## Arquitectura y entrenamiento
El modelo base GLM-5.4 emplea una arquitectura MoE con mecanismo de bucle (glm_loop): 78 capas fisicas que producen 106 ranuras efectivas mediante reutilizacion iterativa, mas una capa NextN/MTP (multi-token prediction) integrada que actua como borrador para decodificacion especulativa. Cada capa MoE contiene 256 expertos enrutados. Incluye atencion MLA (Multi-head Latent Attention), indexadores dispersos DSA (DeepSeek Sparse Attention) y un encoder de vision para entrada multimodal.

La cuantizacion es offline: los 58,368 proyectores lineales de expertos enrutados (97.05% de los parametros totales, repartidos en 76 capas MoE: 75 capas del tronco 3..77 y 1 capa MTP 78) se convierten a MXFP4 con escalas de bloque de 32 y redondeo RTNE. Los 676 proyectores lineales no enrutados (MLP denso en capas 0..2, proyecciones MLA q/kv/o, indexadores DSA y expertos compartidos) se convierten a FP8 por canal simetrico. Los 892 tensores de alta precision (encoder de vision, embed_tokens, lm_head, normas, gates de router y gates de bucle) se preservan identicos en bytes. Se documento una auditoria estructural que verifica los 142 shards, 0 claves `_scale_inv` residuales, 0 valores no finitos y 0 violaciones de rango de escala. No se proporcionan datos sobre el dataset de entrenamiento, el numero de tokens ni el uso de RLHF/DPO.

## Capacidades
- Generacion de texto y razonamiento con modo pensamiento (thinking) activable o desactivable.
- Generacion de codigo (evaluado con HumanEval).
- Matematicas y resolucion de problemas (evaluado con GSM8K y AIME 2025).
- Capacidades multimodales: comprension de imagen y video MP4 (pipeline image-text-to-text).
- Soporte de llamadas a herramientas (tool calling) simple, multi-turno y en paralelo.
- Soporte de agentes y razonamiento multi-paso.
- Salidas estructuradas mediante `json_schema` estricto.
- Compatibilidad con protocolos OpenAI Chat Completions (streaming y no streaming), OpenAI Responses (`/v1/responses`) y Anthropic Messages (`/v1/messages`).
- `logprobs` top-5 y recuperacion ante abortos de cliente.
- Decodificacion especulativa NextN/EAGLE con longitud de aceptacion de ~2.83 a 3.20.
- Capacidades multilingues: no disponibles (no se detallan idiomas).

## Casos de uso
- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno de larga duracion gracias a su ventana de 1,048,576 tokens, manteniendo el historial completo sin truncado y usando el parser de razonamiento para trazabilidad de respuestas.
- Generacion de codigo en produccion: sirve como backend de asistentes de programacion integrados en pipelines CI/CD mediante tool calling y salidas JSON estrictas, con precision de 98.78% pass@1 en HumanEval.
- Analisis de documentos extensos con imagenes: combina el contexto de 1M tokens con el encoder de vision para procesar informes tecnicos, diagramas o capturas junto a texto largo en una sola pasada.
- Agentes autonomos multi-paso: el soporte de llamadas a herramientas en paralelo y el razonamiento encadenado lo hacen adecuado para orquestacion de tareas complejas en entornos de desarrollo y operaciones.
- Resolucion de problemas matematicos y cientificos: con 97.42% en GSM8K completo y 100% en AIME 2025 con modo pensamiento, es util para tutoria automatica o validacion de calculos.
- Comprension de video para moderacion o analisis: el pipeline image-text-to-text acepta video MP4, permitiendo extraer descripciones o etiquetas de contenido audiovisual en lote.
- Despliegue de alto rendimiento con SGLang: la cuantizacion mixta y la decodificacion especulativa EAGLE reducen la huella a 384 GiB, haciendo viable el servicio en nodo de 8 GPUs con paralelismo tensorial o expertos.

## Benchmarks y rendimiento
Evaluados con SGLang (EAGLE NextN MTP integrado, parsers automaticos, cache KV en BF16 salvo indicacion).

| Benchmark | Configuracion | Block-128 FP8 origen | MXFP4-FP8 | Delta |
|---|---|---:|---:|---:|
| GSM8K (subconjunto) | 200 problemas, thinking=True, T=0.6 | 98.50% (197/200) | 99.00% (198/200) | +0.50% |
| GSM8K (test oficial completo) | 1,319 problemas, thinking=True, T=1.0, top_p=0.95 | — | 97.42% (1,285/1,319) | test completo |
| HumanEval | 164 problemas, pass@1, thinking=True, T=0.6 | 98.78% (162/164) | 98.78% (162/164) | 0.00% |
| MMLU-Pro | 200 problemas, thinking=True, T=0.6 | 91.00% (182/200) | 92.00% (184/200) | +1.00% |
| AIME 2025 | 30 problemas, max_tokens=120K, T=0.6 | 96.67% (29/30) | 100.00% (30/30) | +3.33% |
| MMMU-val (multimodal) | 60 problemas STEM VLM (subconjunto con stop) | 92.0% (46/50 stop; 46/60 total) | 93.2%–95.0% (41/44–38/40 stop) | +1.2%..+3.0% |
| Long-Context NIAH | prefijos independientes 16K/64K/128K/256K/512K, KV BF16 | 5/5 PASS | 5/5 PASS | paridad |
| 1M Context NIAH | prefijo independiente 1M (964K–984K tokens), KV fp8_e4m3 | PASS | PASS (+ gsm8k_50 98.0%) | paridad |

## Requisitos de hardware
- Huella del checkpoint: 384.17 GiB de payload tensorial en 142 shards; el despliegue requiere almacenamiento y memoria agregada acorde a ese tamano.
- VRAM estimada para inferencia: no disponible de forma explicita; el ejemplo de despliegue oficial usa `--tp-size 8`, lo que implica al menos 8 aceleradores para repartir los 384 GiB de pesos entre ellos.
- Para el contexto nativo de 1M tokens en un nodo de 8 dispositivos se recomienda `--kv-cache-dtype fp8_e4m3`.
- GPU recomendadas: no se especifican modelos concretos; por la huella se deduce que se necesita multiples GPUs de datos o centro de datos (por ejemplo A100/H100 80GB en nodos de 8 unidades), si bien esto no esta indicado por el autor.
- Cabe en GPU de consumo: no disponible; el tamano de pesos (384 GiB) hace inviable un unico acelerador consumer.
- Opciones de despliegue: SGLang (soportado y documentado, con EAGLE, parsers de razonamiento y herramienta, y backend `megamoe` para expert parallelism). Otros motores como vLLM, llama.cpp, Ollama o TGI: no disponibles en la informacion.
- Latencia y throughput: no disponibles de forma numerica; se menciona aceptacion de decodificacion especulativa (~2.83–3.20) y soporte de paralelismo de datos + expertos (`--tp-size 8 --ep-size 8 --attn-dp-size 8 --enable-dp-lm-head`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento de referencia | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| GLM-5.4-MXFP4-FP8 | no disponible (recuento sin verificar) | 1,048,576 tokens | GSM8K 97.42%, HumanEval 98.78%, MMLU-Pro 92% | no disponible | Hugging Face (RadixArk) |
| zai-org/GLM-5.4 (Block-128 FP8) | no disponible | 1,048,576 tokens | GSM8K subconjunto 98.50%, HumanEval 98.78%, MMLU-Pro 91% | no disponible | Hugging Face (zai-org) |
| Alternativas GLM-5.x | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de licencia, parametros activos ni de modelos comparables adicionales en la informacion proporcionada; se recomienda la version cuantizada cuando el objetivo sea reducir huella (45.5% menos que la fuente Block-128 FP8) manteniendo paridad de rendimiento.

## Limitaciones y advertencias
- Sesgos: no disponibles en la informacion proporcionada; al ser un modelo derivado de GLM-5.4 hereda potencialmente los sesgos del original, no documentados aqui.
- Riesgo de alucinacion: no se reporta; el autor menciona "0 reasonign/tool marker leaks" en pruebas de servicio, pero no aporta tasas de alucinacion empiricas.
- Limitaciones de contexto: el contexto nativo es de 1M tokens, pero el uso de KV en fp8_e4m3, aunque habilitado, no incluye datos de degradacion de calidad frente a BF16 en todos los escenarios.
- Restricciones de licencia: la licencia no esta disponible en la informacion, por lo que debe verificarse en la ficha del modelo base zai-org/GLM-5.4 antes de uso comercial.
- Idiomas: no se detallan los idiomas soportados; el rendimiento multilingue no esta evaluado en los benchmarks publicados.
- Requisitos de despliegue: la cuantizacion MXFP4 requiere soporte en el motor de inferencia (SGLang lo soporta); otros motores no estan documentados y podrian no cargar la combinacion MXFP4 + FP8 por canal correctamente.
- La evaluacion de benchmarks se realizo sobre subconjuntos en varios casos (GSM8K 200 problemas, MMLU-Pro 200, MMMU 60), por lo que las cifras no equivalen al conjunto completo salvo donde se indica.
- El recuento de parametros no esta verificado y no debe usarse para estimar VRAM a partir de el.

## Enlaces
- Hugging Face: https://huggingface.co/RadixArk/GLM-5.4-MXFP4-FP8
- Modelo base: https://huggingface.co/zai-org/GLM-5.4
