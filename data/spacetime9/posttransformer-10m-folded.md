# spacetime9/PostTransformer-10M-Folded

## Resumen

PostTransformer-10M-Folded es un modelo de lenguaje base de 11,54 millones de parametros (8,39M en el tronco sin embeddings y 3,15M en embeddings ligados con vocabulario de 16.384 tokens) desarrollado por Shubham Barmase (spacetime9) y publicado bajo licencia Apache 2.0. Su principal singularidad es que elimina por completo la atencion softmax clasica: se presenta como un modelo 100% libre de atencion entrenado desde cero sobre 1.000 millones de tokens de FineWeb-Edu en un contexto nativo de 4.096 tokens.

El modelo sustituye simultaneamente cinco componentes del Transformer estandar: el FFN denso por un bloque QuatTucker (cuaterniones de Hamilton mas nucleo Tucker por capa), el enrutado secuencial en profundidad por un esquema Folded Global Braided ZigZag con k = 6 y dropout estocastico de 0,05, la mezcla de secuencias por ChunkParallelPaletteV3 con coste O(T·K) y estado fijo de 2 KB por cabeza, la compresion de tokens por un esquema Pixel-U-Net con parcheado g = 4 y convolucion causal de kernel 8, y el optimizador AdamW por NorMuon (ortogonalizacion Newton-Schulz-5) en pesos 2D combinado con AdamW.

Su relevancia radica en que demuestra extrapolacion de contexto sin RoPE: entrenado a 4.096 tokens, mejora de forma monotona hasta 65.536 tokens (16x) manteniendo un estado de memoria constante por cabeza. Es un modelo de investigacion, no un asistente listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Post-Transformer sin atencion (QuatTucker, Folded Global Braided ZigZag, ChunkParallelPaletteV3, Pixel-U-Net) |
| Parametros totales | 11.538.816 (8,39M tronco + 3,15M embeddings ligados) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens en entrenamiento; extrapolacion verificada hasta 65.536 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16, ~23 MB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (arquitectura post_transformer_folded, PyTorch) |

## Arquitectura y entrenamiento

El modelo es un transformer modificado en profundidad y en mezcla de secuencias. En lugar de una cadena residual secuencial, usa un esquema Folded Global Braided ZigZag con k = L/2 = 6 y un dropout estocastico top-down de p = 0,05. La mezcla de secuencias se realiza con ChunkParallelPaletteV3, un mecanismo de coste O(T·K) con K = 8, estado fijo de 2 KB por cabeza y sin RoPE, lo que permite extrapolar a contextos mucho mayores que el de entrenamiento. La capa de neuronas es QuatTucker: una proyeccion cuaternionica de Hamilton (QuatLinear) combinada con un nucleo Tucker por capa G[l]. La compresion de tokens emplea un Pixel-U-Net con parcheado token-a-pixel g = 4 y bloques CausalConvBlock de kernel 8.

El entrenamiento se realizo desde cero sobre 1.000 millones de tokens de FineWeb-Edu (muestra sample-10BT), con 15.259 pasos de 65.536 tokens cada uno y un schedule WSD con cooldown a 0,05x. Se uso una unica NVIDIA L4 de 24 GB en bfloat16, con un throughput de 95.000 a 105.600 tokens por segundo gracias a ChunkParallelPaletteV3 y torch.compile. El optimizador combina NorMuon (ortogonalizacion Newton-Schulz-5) para pesos 2D con AdamW para el resto. El checkpoint publicado es un modelo base de una sola pasada, sin SFT ni DPO.

## Capacidades

- Generacion de texto autoregresiva en ingles con vocabulario de 16.384 tokens.
- Modelado de lenguaje y evaluacion de perplejidad y bits por byte (BPB).
- Extrapolacion de contexto zero-shot hasta 16x el contexto de entrenamiento (65.536 tokens) con memoria de estado constante.
- Evaluacion zero-shot en tareas de comprension: BLiMP, PIQA, WinoGrande, ARC-Easy, ARC-Challenge, OpenBookQA, HellaSwag, CommonsenseQA y MMLU.
- No dispone de soporte de tool calling, function calling ni modo de agentes.
- No dispone de capacidades multimodales (vision, audio) ni de modo de razonamiento explicito con etiquetas think.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Investigacion en arquitecturas sin atencion: sirve como referencia reproducible para estudiar el impacto de sustituir atencion softmax por mezcla de secuencias de coste lineal, con codigo de inferencia incluido en el repositorio.
- Experimentos de extrapolacion de contexto: permite validar tecnicas de extension de ventana sin RoPE en un modelo pequeno y entrenable en una sola GPU L4, util para prototipar antes de escalar.
- Pruebas de ablacion de componentes: al reemplazar cinco piezas del Transformer, es adecuado para aislar el efecto de QuatTucker, Folded ZigZag, ChunkParallelPaletteV3, Pixel-U-Net y NorMuon en entornos academicos.
- Benchmarking de eficiencia: su throughput de 95k-105,6k tokens por segundo en L4 lo hace util para comparar coste computacional frente a transformers pequenos equivalentes.
- Educacion y divulgacion: modelo de ~23 MB que cabe en cualquier GPU consumer y permite demostrar conceptos de modelado de lenguaje, tokenizacion y evaluacion BPB en clases o talleres.
- Generacion de texto exploratoria en ingles: puede producir continuaciones de prompts cortos con temperatura y top-p, aunque con calidad limitada por su tamano.

## Benchmarks y rendimiento

Extrapolacion de contexto zero-shot en FineWeb-Edu held-out (262,2k tokens, 4,326 B/token):

| Contexto | Val CE | BPB | tokPPL |
|---|---:|---:|---:|
| T = 4.096 (1x) | 4,281 | 1,4278 | 72,3 |
| T = 16.384 (4x) | 4,276 | 1,4261 | 72,0 |
| T = 32.768 (8x) | 4,255 | 1,4189 | 70,4 |

Extrapolacion zero-shot en WikiText-103 test (out-of-distribution):

| Contexto | WT103 BPB | tokPPL |
|---|---:|---:|
| T = 4.096 (1x) | 1,9196 | 210,7 |
| T = 16.384 (4x) | 1,9163 | 208,8 |
| T = 32.768 (8x) | 1,9162 | 208,7 |
| T = 65.536 (16x) | 1,9151 | 208,1 |

Benchmarks downstream zero-shot (modelo base, normalizado por byte):

| Benchmark | n | PostTransformer-10M-Folded (11,5M) | pixelLM-10M (10,3M, ref) | Delta |
|---|---:|---:|---:|---:|
| BLiMP | 1.340 | 69,03% | 53,06% | +15,97% |
| PIQA (acc / acc_norm) | 200 | 55,00% / 52,50% | 50,0% / 45,0% | +5,0% / +7,5% |
| WinoGrande (acc) | 200 | 51,50% | 45,0% | +6,5% |
| ARC-Easy (acc / acc_norm) | 500 | 34,80% / 36,80% | 30,0% / 25,0% | +4,8% / +11,8% |
| OpenBookQA (acc / acc_norm) | 200 | 14,50% / 33,00% | 5,0% / 30,0% | +9,5% / +3,0% |
| HellaSwag (acc_norm) | 500 | 29,00% | 20,0% | +9,0% |
| ARC-Challenge (acc / acc_norm) | 200 | 20,50% / 22,50% | 20,0% / 20,0% | +0,5% / +2,5% |
| CommonsenseQA (acc_norm) | 200 | 26,50% | 30,0% | -3,5% |
| MMLU (acc_norm) | 400 | 23,25% | 24,65% | ~25% floor |

Como referencia, la model card indica que GPT-2 Small (124,4M) entrenado con 1.000 millones de tokens (llm.c) obtiene ~28-30% en HellaSwag y ~36,0% en ARC-Easy, mientras que el GPT-2 Small completo de OpenAI alcanza 37,40% en HellaSwag y 41,00% en ARC-Easy.

## Requisitos de hardware

- VRAM estimada para inferencia: ~23 MB en bf16 para los pesos; con overhead de activaciones y compilacion, cabe holgadamente en cualquier GPU con 4 GB o menos.
- GPU recomendadas: NVIDIA L4 (24 GB) fue la usada en entrenamiento; para inferencia basta cualquier GPU consumer moderna (RTX 3060, RTX 4090) o incluso CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con soporte CUDA y en CPU.
- Opciones de despliegue: el repositorio incluye codigo PyTorch propio (model.py) con carga via snapshot_download; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 95.000-105.600 tokens por segundo en una L4 con ChunkParallelPaletteV3 y torch.compile durante el entrenamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BLiMP | HellaSwag | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| PostTransformer-10M-Folded | 11,5M | 4.096 (extrapola a 65.536) | 69,03% | 29,00% | Apache 2.0 | Hugging Face |
| pixelLM-10M | 10,3M | no disponible | 53,06% | 20,0% | no disponible | referencia en model card |
| GPT-2 Small (llm.c, 1B tok) | 124,4M | 1.024 | no disponible | ~28-30% | no disponible | referencia en model card |
| GPT-2 Small (OpenAI) | 124,4M | 1.024 | no disponible | 37,40% | MIT (codigo) / pesos abiertos | Hugging Face |

## Limitaciones y advertencias

- Es un modelo base de investigacion de 11,54M de parametros entrenado sobre 1.000 millones de tokens en ingles (~87 tokens por parametro), sin instruccion tuning (SFT/DPO); no responde a instrucciones ni mantiene dialogos.
- La recuperacion de hechos factuales (MMLU ~23,25%) esta acotada por la capacidad de ~23 MB de pesos; no es apto para QA factual ni para aplicaciones criticas de seguridad.
- Las generaciones con decodificacion greedy o por muestreo pueden entrar en bucles con prompts largos.
- Solo soporta ingles; no hay capacidades multilingues declaradas.
- No dispone de tool calling, function calling, agentes ni modo de razonamiento explicito.
- La licencia Apache 2.0 permite uso comercial, pero la calidad del modelo lo hace inadecuado para produccion sin fine-tuning adicional.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto de investigacion reciente sin validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/spacetime9/PostTransformer-10M-Folded
- ORCID del autor: https://orcid.org/0009-0006-3806-0932
- arXiv del autor: https://arxiv.org/a/barmase_s_1.html
- GitHub del autor: https://github.com/shu195
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
