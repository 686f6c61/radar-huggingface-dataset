# Xylolabs/gemma-4-26B-A4B-it-NVFP4

## Resumen

Xylolabs/gemma-4-26B-A4B-it-NVFP4 es una versión cuantizada del modelo multimodal google/gemma-4-26B-A4B-it, publicada por Xylolabs. El modelo base es un transformer con mezcla de expertos (MoE) de 25.805.936.206 parámetros totales, de los cuales aproximadamente 4.000 millones estarían activos por token (dato deducido del sufijo A4B, no confirmado en la información disponible). El pipeline declarado es image-text-to-text, lo que indica capacidades multimodales de entrada de imagen y texto.

La relevancia de esta ficha concreta radica en el método de cuantización: emplea Full-Hessian Block-OBS combinado con GPTQ intra-bloque, refinado de escalas E4M3 y descenso por coordenadas, empaquetado en el formato `compressed-tensors` `nvfp4-pack-quantized`. Se cuantizan 11.725 proyecciones lineales en las 30 capas del decodificador, mientras se preservan en BF16 bit-exacto los 356 tensores de visión/multimodal, los routers MoE y los embeddings atados.

El resultado es un checkpoint de 16,423 GB (frente a los ~51 GB que ocuparía el modelo en BF16), con 47.648 tensores en 2 shards, orientado a despliegue en GPUs NVIDIA de arquitectura SM90 (H200) o superior con soporte de FP4. La licencia es Apache-2.0, heredada del checkpoint upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con mezcla de expertos (MoE) y torre de visión multimodal; 30 capas de decodificador |
| Parametros totales | 25.805.936.206 |
| Parametros activos | no disponible (el sufijo A4B sugiere ~4B activos, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (W4A16 y W4A4), `compressed-tensors` `nvfp4-pack-quantized`; pesos empaquetados uint8, escalas FP8 E4M3, escalas globales FP32 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors), 2 shards, 47.648 tensores, 16,423 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only con 30 capas que combina atención, un MLP denso en paralelo y 128 expertos MoE enrutados. Incluye además una torre de visión para el procesamiento de imágenes (pipeline image-text-to-text). La model card no detalla la composición del dataset de entrenamiento, el número de tokens ni si hubo fases de RLHF o DPO; esa información corresponde a la model card upstream de google/gemma-4-26B-A4B-it, que no se incluye en la información proporcionada.

La innovación técnica de esta release es el proceso de cuantización: se aplican 11.725 proyecciones lineales NVFP4 en todas las capas del decodificador (atención, MLP denso paralelo y los 128 expertos MoE enrutados, con `weight_global_scale` e `input_global_scale` unificados para `gate_proj`/`up_proj`). Se preservan en BF16 bit-exacto los 356 tensores de visión/multimodal, los embeddings atados `embed_tokens`/`lm_head` y los routers. Según el autor, el método logra una reducción del 78,52 % en el error cuadrático medio (MSE) de logits frente a RTN del mismo tamaño, con una KL media de 0,595516 en W4A16 y 0,891120 en W4A4 sobre tres conjuntos de texto. Las mediciones se realizaron en una única NVIDIA H200 (SM90) con PyTorch y transformers 5.27.0, con `final_logit_softcapping=30.0`, usando pesos dequantizados en proceso (W4A16) y hooks de emulación software de cuantización de activaciones FP4 (W4A4).

## Capacidades

- Generación de texto conversacional (pipeline declarado: image-text-to-text, etiqueta conversational).
- Procesamiento multimodal de entrada imagen + texto, con torre de visión preservada en BF16.
- Razonamiento y generación de código: la model card reporta evaluaciones sobre conjuntos held-out de código y prosa.
- Capacidades multilingües: la model card menciona un conjunto held-out multilingüe, aunque no detalla los idiomas.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Despliegue multimodal en producción con restricciones de VRAM: el checkpoint de 16,4 GB permite servir un modelo MoE de 25,8B con entrada de imagen en GPUs de 24-48 GB, algo inviable con los pesos BF16 (~51 GB).
- Asistentes conversacionales con contexto de imagen: la torre de visión en BF16 bit-exacto permite mantener la calidad original en tareas de descripción de imágenes, VQA o extracción de información de documentos escaneados.
- Evaluación e investigación de cuantización FP4: útil para reproducir los benchmarks de KL y top-1 del autor y comparar NVFP4 frente a otros esquemas (Q4_K_M, RTN) sobre el mismo modelo base.
- Generación de código asistida: el modelo conserva los routers y embeddings en BF16, lo que reduce la degradación en tareas sensibles al enrutamiento de expertos, como la generación de código estructurado.
- Procesamiento de documentación técnica multilingüe: la model card reporta evaluaciones sobre conjuntos held-out multilingües y de prosa, lo que sugiere utilidad en resumen y extracción sobre textos mixtos.
- Prototipado en infraestructura H200/H100: al estar empaquetado en `compressed-tensors`, se integra con el ecosistema transformers y con motores de servicio compatibles con NVFP4, facilitando pruebas de latencia y throughput antes de un despliegue mayor.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre WikiText-2 (80x512), chat (40x512) y held-out multilingüe/código/prosa (40x512), comparados contra la referencia BF16 completa en PyTorch (control de auto-KL 0,000000 y top-1 100,00 %):

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 | 16,423 GB | 0,655534 | 72,27 % | 0,359575 | 84,17 % | 0,771440 | 75,63 % | 40/40 (0 perdidos) |

El autor reporta además una KL media W4A16 de 0,595516 y W4A4 de 0,891120 sobre los tres conjuntos de texto, y una reducción del 78,52 % de MSE de logits frente a RTN del mismo tamaño. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~16,5 GB solo para pesos; con overhead de activaciones, KV cache y contexto, se recomienda un mínimo de 24 GB.
- GPUs recomendadas: NVIDIA H200 (SM90) es la plataforma de referencia usada por el autor; se requiere soporte de FP4 en hardware para el rendimiento nativo.
- Cabe en GPU consumer: sí, en modelos con 24 GB o más (RTX 4090, RTX 5090) siempre que el runtime soporte NVFP4; en GPUs sin soporte FP4 nativo habrá dequantización a software.
- Opciones de despliegue: transformers (librería declarada) y motores compatibles con `compressed-tensors` y NVFP4; no se confirma compatibilidad con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponible; el autor indica explícitamente que no reclama ninguna ejecución en motor de servicio externo y que todas las métricas provienen de un evaluador PyTorch en proceso.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-26B-A4B-it-NVFP4 | 25,8B totales (MoE) | no disponible | NVFP4 W4A16/W4A4 | Apache-2.0 | Hugging Face |
| google/gemma-4-26B-A4B-it (BF16) | 25,8B totales (MoE) | no disponible | BF16 | Apache-2.0 | Hugging Face |
| Alternativas de cuantizacion del mismo base (Q4_K_M, RTN) | 25,8B totales (MoE) | no disponible | Q4_K_M / RTN | Apache-2.0 (heredada) | Hugging Face |

No se dispone de datos de rendimiento de las alternativas en la información proporcionada más allá de la comparación cualitativa del autor (mejor KL y MSE frente a RTN del mismo tamaño).

## Limitaciones y advertencias

- La cuantización NVFP4 introduce divergencia respecto al BF16: top-1 de 72,27 % en WikiText-2 y KL de 0,655534, lo que implica degradación medible en generación libre.
- El rendimiento óptimo requiere hardware con soporte FP4 (SM90 o superior); en GPUs sin esa capacidad el modelo se dequantiza en software, con impacto en latencia y memoria.
- El autor no reclama ninguna ejecución en motores de servicio externos; el comportamiento en vLLM, TGI u otros puede diferir de las métricas reportadas.
- Riesgo de alucinación inherente al modelo base; la cuantización puede amplificarlo en tareas de razonamiento largo o matemáticas, no evaluadas en la model card.
- Sesgos conocidos del modelo base no documentados en esta release; deben consultarse en la model card upstream de google/gemma-4-26B-A4B-it.
- Idiomas soportados no especificados; la evaluación multilingüe se limita a un conjunto held-out sin detalle de composición.
- Licencia Apache-2.0 permite uso comercial, pero debe verificarse la NOTICE y los términos del checkpoint upstream.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validación comunitaria independiente de las métricas del autor.

## Enlaces

- [Hugging Face: Xylolabs/gemma-4-26B-A4B-it-NVFP4](https://huggingface.co/Xylolabs/gemma-4-26B-A4B-it-NVFP4)
- [Modelo base: google/gemma-4-26B-A4B-it](https://huggingface.co/google/gemma-4-26B-A4B-it)
- [Repositorio del método de cuantización: XylolabsInc/tensix-bfp-gptq](https://github.com/XylolabsInc/tensix-bfp-gptq)
- [BENCHMARKS.md](./BENCHMARKS.md) (referenciado en la model card)
- [accuracy-by-size.csv](./accuracy-by-size.csv) (referenciado en la model card)
- [Gráfico de KL media por tamano](https://huggingface.co/Xylolabs/gemma-4-26B-A4B-it-NVFP4/resolve/main/accuracy-mean-kl-dark.png)
- [Gráfico de top-1 por tamano](https://huggingface.co/Xylolabs/gemma-4-26B-A4B-it-NVFP4/resolve/main/accuracy-top1-dark.png)
