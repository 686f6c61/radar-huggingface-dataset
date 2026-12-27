# RadixArk/GLM-5.4-MXFP4-FP8

## Resumen
GLM-5.4-MXFP4-FP8 es un checkpoint cuantizado en precisión mixta del modelo GLM-5.4 de Z.AI (zai-org), publicado por RadixArk. Concretamente, cuantiza los expertos enrutados (routed experts) de las capas MoE a MXFP4 y convierte a FP8 por canal las proyecciones lineales densas, de atención, del indexador DSA y de los expertos compartidos, mientras mantiene en BF16/FP32 el codificador visual, los embeddings, las normas, las puertas de los enrutadores y el `lm_head`. El modelo conserva la arquitectura `GlmLoopForConditionalGeneration`, con 78 capas físicas más una capa de borrador NextN/MTP integrada (106 ranuras efectivas de bucle), 256 expertos enrutados por capa MoE y una ventana de contexto nativa de 1.048.576 tokens, además de capacidades multimodales (entrada de imagen y texto).

El objetivo es reducir el coste de almacenamiento y servido del modelo base sin degradar la calidad: el payload pasa de 704,99 GiB (Block-128 FP8) a 384,17 GiB, un 45,5 % menos. Es relevante ahora porque permite desplegar un modelo MoE de contexto de 1M en un nodo de 8 dispositivos con el stack SGLang y EAGLE NextN. El checkpoint fue creado el 17 de diciembre de 2026 y actualizado el 24 de diciembre de 2026, con 493 descargas y 5 likes en el momento de la consulta.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas en bucle (GlmLoopForConditionalGeneration); 78 capas físicas + 1 capa draft NextN/MTP = 106 ranuras efectivas de loop; 256 expertos enrutados por capa MoE; MLA en atención, indexador disperso DSA y codificador visual multimodal |
| Parametros totales | No disponible (el recuento de parámetros de HF no está verificado; el modelo declara 58.368 proyecciones de expertos enrutados y 676 proyecciones lineales no enrutables) |
| Parametros activos | No disponible |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | MXFP4 (W4, E2M1 + escalas UE8M0 de bloque 32) en expertos enrutados; FP8 por canal (float8_e4m3fn con weight_scale FP32 [N,1]) en capas densas, atención MLA, indexador DSA y expertos compartidos; BF16/FP32 preservados en vision tower, embeddings, normas, puertas y lm_head |
| Idiomas soportados | No disponible |
| Licencia | glm-5.4 (licencia "other", con enlace a LICENSE) |
| Formato de pesos | Safetensors (PyTorch); 142 shards; tamaño del repo 412,5 GB, payload de tensores 384,17 GiB |

## Arquitectura y entrenamiento
El modelo base GLM-5.4 emplea un transformer denso/MoE híbrido con 78 capas físicas, de las cuales 76 son capas MoE (75 en el tronco, capas 3..77, más 1 capa draft MTP en la capa 78), cada una con 256 expertos enrutados. La atención usa MLA (Multi-head Latent Attention) con indexadores dispersos DSA (DeepSeek-style Sparse Attention) para optimizar el coste de atención en contextos largos. La característica distintiva es el mecanismo `GlmLoopForConditionalGeneration`, con 106 ranuras efectivas de bucle y puertas de loop preservadas en alta precisión, junto con un codificador visual y merger para tareas multimodal.

En esta variante de cuantización, las 58.368 proyecciones lineales de los expertos enrutados (gate_proj, up_proj y down_proj de 76 capas × 256 expertos, el 97,05 % de los parámetros totales) se almacenan en MXFP4: pesos E2M1 empaquetados en `uint8` [N, K/2] y escalas UE8M0 de bloque 32 [N, K/32], con redondeo de exponente hacia arriba y RTNE. Las 676 proyecciones no enrutables (MLP denso de las capas 0..2, proyecciones MLA q/kv/o, proyecciones del indexador DSA y todos los expertos compartidos) se convierten offline a FP8 por canal con cuantización simétrica dinámica (`scale = clamp(absmax / 448, finfo(fp32).eps)`). Los 892 tensores de alta precisión (vision tower y merger, embed_tokens, lm_head, normas, puertas de router y sesgos de corrección, puertas de loop) se conservan byte a byte. La auditoría estructural confirma 142/142 shards verificados, 0 claves `_scale_inv` residuales, 0 valores no finitos y 0 violaciones de límites de escala. No se detalla en la información disponible el entrenamiento original (tokens, composición del dataset, RLHF/DPO) ni el procedimiento de calibración de la cuantización.

## Capacidades
- Generación de texto y razonamiento multi-paso, con modo de pensamiento (thinking) configurable y prompting de cadenas de razonamiento.
- Razonamiento matemático de alta precisión (GSM8K completo al 97,42 % y AIME 2025 al 100 % en su conjunto de 30 problemas).
- Generación de código en línea (HumanEval pass@1 del 98,78 %).
- Comprensión multimodal de imagen y vídeo MP4, con pipeline image-text-to-text, recogida también en la evaluación MMMU-val.
- Soporte de tool calling y function calling mediante parsers automáticos en SGLang, incluido streaming, multi-turno y llamadas en paralelo.
- Salidas estructuradas estrictas con `json_schema`, así como logprobs top-5.
- Protocolos de servido OpenAI Chat Completions (streaming y no streaming), OpenAI Responses (`/v1/responses`) y Anthropic Messages (`/v1/messages`).
- Decodificación especulativa NextN/MTP con EAGLE, con longitud de aceptación aproximada de 2,83 a 3,20.
- Contexto extremo con validación NIAH independiente a 16K, 64K, 128K, 256K, 512K y 1M tokens (en 1M uso de KV cache fp8_e4m3).
- Recuperación de peticiones abortadas por el cliente; sin fugas de marcadores de razonamiento o de herramientas según la model card.

## Casos de uso
- Asistencia de razonamiento matemático y científico: el modelo resuelve problemas competitivos y de grado avanzado con modo thinking; el resultado de AIME 2025 (30/30) y GSM8K oficial (97,42 %) lo hacen adecuado para tutores o validadores de soluciones en producción.
- Generación y revisión de código en pipelines CI/CD: HumanEval pass@1 del 98,78 % y soporte de tool calling permiten que el modelo actúe como revisor de pull requests, sugiera parches y ejecute herramientas de análisis de forma autónoma.
- Documental y búsqueda en contexto extremo: con 1.048.576 tokens nativos y NIAH validado hasta 1M, se puede usar para resumir repositorios enteros, analizar expedientes judiciales o contratos de miles de páginas y responder con citas exactas.
- Comprensión de vídeo y documentos escaneados: el codificador visual y el pipeline multimodal permiten clasificar, transcribir o responder preguntas sobre vídeo MP4 e imágenes en flujos empresariales de moderación o archivo.
- Agentes autónomos multi-paso: tool calling paralelo, razonamiento con etiquetas think y protocolos compatibles con SDK de Anthropic/OpenAI permiten construir agentes que encadenan búsqueda web, llamadas a APIs y ejecución de código.
- Servicio conversacional de alta concurrencia: la cuantización MXFP4 en expertos y la decodificación especulativa NextN reducen el tamaño del checkpoint al 45,5 % del original, permitiendo atender peticiones chat con KV cache FP8 en un solo nodo de 8 GPU con expert parallelism.
- Generación estructurada para back-office: `json_schema` estricto y logprobs top-5 permiten extraer campos de documentos a JSON validado en facturación, seguros o CRM.

## Benchmarks y rendimiento
Evaluado con SGLang (EAGLE NextN MTP integrada, `--reasoning-parser auto --tool-call-parser auto`, KV cache BF16 salvo indicación):

| Benchmark | Ajuste | Fuente Block-128 FP8 | MXFP4-FP8 | Delta |
|---|---|---|---|---|
| GSM8K (subconjunto) | 200 problemas, thinking=True, T=0,6 | 98,50 % (197/200) | 99,00 % (198/200) | +0,50 % |
| GSM8K (oficial completo) | 1.319 problemas, thinking=True, T=1,0, top_p=0,95 | — | 97,42 % (1.285/1.319) | conjunto completo |
| HumanEval | 164 problemas, pass@1, thinking=True, T=0,6 | 98,78 % (162/164) | 98,78 % (162/164) | 0,00 % |
| MMLU-Pro | 200 problemas, thinking=True, T=0,6 | 91,00 % (182/200) | 92,00 % (184/200) | +1,00 % |
| AIME 2025 | 30 problemas, max_tokens=120K, T=0,6 | 96,67 % (29/30) | 100,00 % (30/30) | +3,33 % |
| MMMU-val (multimodal) | 60 problemas STEM VLM (subset con stop) | 92,0 % (46/50) | 93,2 %–95,0 % (41/44–38/40) | +1,2 %..+3,0 % |
| NIAH contexto largo | Prefijos independientes 16K/64K/128K/256K/512K (KV BF16) | 5/5 PASS | 5/5 PASS | paridad |
| NIAH 1M | Prefijos independientes 964K–984K tokens (KV fp8_e4m3) | PASS | PASS (+ gsm8k_50 98,0 %) | paridad |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explícita. El checkpoint ocupa 384,17 GiB de payload, de modo que requiere cargar los pesos completos en memoria; con cuantizaciones adicionales o expert parallelism el footprint efectivo por GPU puede reducirse.
- GPU recomendadas: la configuración de referencia es un nodo de 8 dispositivos con `--tp-size 8` (perfiles tipo H100 80 GB o B200/A100 de gran memoria según disponibilidad); no se especifican GPU concretas en la información.
- Contexto de 1M en un solo nodo: requiere añadir `--kv-cache-dtype fp8_e4m3` con 8 dispositivos; no cabe en una GPU de consumo (RTX 4090 24 GB) por el tamaño del checkpoint.
- Opciones de despliegue: SGLang es el motor oficialmente validado (EAGLE MTP, parsers auto, expert parallelism con `--ep-size 8 --attn-dp-size 8 --enable-dp-lm-head --moe-a2a-backend megamoe`); no se documentan otras opciones (vLLM, llama.cpp, TGI) en la información disponible.
- Latencia y throughput: no disponibles; sí se reporta la longitud de aceptación de EAGLE NextN entre 2,83 y 3,20 para decodificación especulativa.

## Comparativa con modelos similares

| Modelo | Formato | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| GLM-5.4 (zai-org) | Block-128 FP8, 704,99 GiB | No disponible | 1.048.576 tokens | Referencia (GSM8K subset 98,50 %, MMLU-Pro 91,00 %) | glm-5.4 | Hugging Face |
| GLM-5.4-MXFP4-FP8 (RadixArk) | MXFP4 + FP8 por canal, 384,17 GiB | No disponible | 1.048.576 tokens | Paridad o mejora ligera (GSM8K subset 99,00 %, MMLU-Pro 92,00 %) | glm-5.4 | Hugging Face |
| Alternativas de terceros | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparativa con datos verificables es frente a la fuente original GLM-5.4; no se dispone de información sobre otros modelos comparables de la misma categoría.

## Limitaciones y advertencias
- La licencia es "other" bajo el identificador glm-5.4; es necesario revisar el archivo LICENSE antes de usar el modelo en contexto comercial.
- El recuento de parámetros de Hugging Face no está verificado; no debe usarse para estimar tamaño de pesos ni VRAM.
- La cuantización MXFP4/FP8 puede introducir errores numéricos en tareas fuera de las evaluaciones publicadas; la auditoría solo verifica integridad de tensores y escalas, no la degradación en dominios no testeados.
- Riesgo de alucinación no evaluado en la información disponible; los benchmarks de razonamiento no excluyen fabulaciones.
- No hay datos sobre sesgos, idiomas soportados ni calidad multilingüe; el modelo se declara en inglés implícitamente pero no se detalla la cobertura idiomática.
- El despliegue con 1M de contexto exige KV cache FP8 y nodos de 8 GPU; fuera de esa configuración el contexto efectivo será menor.
- Elucidación de artefactos de razonamiento: aunque la model card reporta 0 fugas de marcadores, cualquier cambio de parser o de plantilla de chat puede romper ese comportamiento; debe validarse en cada versión del runtime.
- El archivo ocupado en repo (412,5 GB) es mayor que el payload de tensores (384,17 GiB) por los archivos de metadatos y shards, por lo que el espacio en disco requiere margen.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/RadixArk/GLM-5.4-MXFP4-FP8
- Modelo base GLM-5.4: https://huggingface.co/zai-org/GLM-5.4
- Licencia (archivo en el repositorio): https://huggingface.co/RadixArk/GLM-5.4-MXFP4-FP8/blob/main/LICENSE
