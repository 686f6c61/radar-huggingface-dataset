# shima-ai/Tamaki-3B-Preview-NVFP4

## Resumen
Tamaki-3B-Preview-NVFP4 es una compilacion cuantizada en NVFP4 (pesos de 4 bits) del checkpoint de investigacion `shima-ai/Tamaki-3B-Preview`, un modelo de lenguaje de ~2,79 mil millones de parametros derivado de `Nanbeige/Nanbeige4.3-3B` mediante destilacion con ~300 millones de tokens. Su rasgo diferencial es una arquitectura de atencion hibrida con ventana deslizante que reduce el uso de cache KV en torno al 77%, pensada para inferencia de contexto largo en GPU de consumo.

La cuantizacion se ha realizado con TorchAO (`NVFP4WeightOnlyConfig`, escala dinamica por tensor) y ocupa 3,57 GiB en disco, un 54,1% menos que el peso BF16 original (7,78 GiB). Los embeddings y la `lm_head` se mantienen en BF16. Debe considerarse un research preview: el modelo base declara 61,62% en GPQA-Diamond y 40,00% en AIME 2026, por debajo del Nanbeige4.3-3B sin destilar, y esta raiz NVFP4 no ha sido reevaluada en los benchmarks de razonamiento completos.

Publicado el 24 de diciembre de 2026 bajo licencia Apache-2.0, con soporte declarado de ingles y chino y carga mediante `transformers` + `torchao >= 0.18.0`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion hibrida (sliding-window attention y cache KV comprimida); variante derivada de Nanbeige4.3-3B |
| Parametros totales | 2.792.168.448 (~2,79B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (la evaluacion del base cita `131K`; no se especifica la ventana oficial) |
| Tipos de cuantizacion | NVFP4 weight-only (TorchAO `NVFP4WeightOnlyConfig`, FP4 de 4 bits con escala dinamica por tensor); embeddings y `lm_head` en BF16; variantes hermanas INT4 y FP8 |
| Idiomas soportados | Ingles (`en`) y chino (`zh`) |
| Licencia | Apache-2.0 |
| Formato de pesos | `safetensors` (`model.safetensors`); GGUF anunciado como proximo en el fork de llama.cpp |

## Arquitectura y entrenamiento
El modelo hereda de `Nanbeige/Nanbeige4.3-3B` una arquitectura transformer con mecanismos de atencion hibrida: ventana deslizante combinada con una compresion de la cache KV de aproximadamente el 77%, lo que reduce memororia y latencia en generaciones largas. El checkpoint base `Tamaki-3B-Preview` se obtuvo mediante destilacion off-policy con unos 300 millones de tokens, segun la propia model card.

Esta publicacion no reentrena ni hace ajuste fino: es una conversion cuantizada a NVFP4 del checkpoint BF16. La verificacion realizada en una RTX 5060 Ti (`sm_120`, torch 2.11.0+cu128, transformers 5.18.0, torchao 0.18.0) con el prompt "The capital of France is" reporta similitud coseno de logits frente a BF16 de 0,996672, acierto del top-1 token y coincidencia identica en la generacion greedy de 16 tokens.

## Capacidades
- Generacion de texto conversacional en ingles y chino.
- Razonamiento con modo de pensamiento activado mediante la opcion `enable_thinking=True` del chat template (etiquetas segun el template del modelo).
- Resolucion de problemas matematicos y de razonamiento formal (el base reporta AIME 2026 y GPQA-Diamond).
- Carga con `trust_remote_code=True` y tokenizador lento (`use_fast=False`).
- Ejecucion con TorchAO >= 0.18.0 sobre GPU NVIDIA Blackwell (verificado en `sm_120`).
- Inferencia nativa de la cache KV hibrida en llama.cpp a traves del fork `shima-ai-labs/llama.cpp` (rama `feat/tamaki-hybrid-kv`).
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes, vision, audio: no disponible.

## Casos de uso
- Evaluacion de investigacion en destilacion y cuantizacion: permite comparar la fidelidad de NVFP4 frente al BF16 de referencia con un checkpoint de 3,57 GiB y sin salir de una GPU de consumo.
- Prototipado de inferencia de contexto largo en GPU de consumo: la arquitectura hibrida con ventana deslizante y cache KV comprimida (~77% menos) resulta adecuada para pruebas de generacion de miles de tokens en tarjetas de 16-24 GB.
- Pruebas de rendimiento de TorchAO en Blackwell: valido para medir latencia y throughput de `NVFP4WeightOnlyConfig` con `use_dynamic_per_tensor_scale=true` en `sm_120` frente a BF16, INT4 y FP8.
- Integracion en pipelines de evaluacion automatica: el chat template con `enable_thinking` permite lanzar prompts de matematicas en lote (por ejemplo, verificacion de respuestas en `\boxed{}`) desde scripts de `transformers`.
- Despliegue experimental de un asistente conversacional ligero: al soportar solo ingles y chino y estar en version preview, su uso razonable es interno o de demo, no produccion.
- Desarrollo y depuracion del kernel de cache KV hibrida en llama.cpp: el modelo sirve como referencia para validar el fork `feat/tamaki-hybrid-kv` antes de la publicacion de los GGUFs.

## Benchmarks y rendimiento
Datos publicados para el modelo base `Tamaki-3B-Preview` (BF16) frente al original `Nanbeige4.3-3B`:

| Benchmark | Tamaki-3B-Preview (base, BF16) | Nanbeige4.3-3B |
|---|---|---|
| GPQA-Diamond | 61,62% | 89,40% |
| AIME 2026 (pass@1 @ 131K) | 40,00% | 95,08% |

Datos de la conversion NVFP4 medidos frente a BF16 con "The capital of France is" en RTX 5060 Ti:

| Metrica | Valor |
|---|---|
| Similitud coseno de logits | 0,996672 |
| Coincidencia top-1 | Si (`True`) |
| Solape top-5 | 3/5 |
| Diferencia maxima absoluta de logits | 2,2500 |
| Salida greedy (16 tokens) | Identica a BF16 |

No se han publicado resultados de benchmarks del checkpoint NVFP4 en GPQA-Diamond, AIME u otras pruebas de razonamiento.

## Requisitos de hardware
- Peso en disco: 3,57 GiB (NVFP4, `-54,1%` frente a los 7,78 GiB del BF16).
- VRAM estimada: no disponible de forma oficial; por tamano de pesos, un minimo practico en torno a 4-5 GB mas la cache KV y el overhead de ejecucion. La cache KV es significativamente menor que en un transformer equivalente gracias a la compresion del ~77% y a la ventana deslizante.
- GPU verificada: NVIDIA RTX 5060 Ti (`sm_120`, Blackwell) con torch 2.11.0+cu128, transformers 5.18.0 y torchao 0.18.0.
- Otras GPU: no se declaran pruebas en A100, H100, RTX 4090 ni otras.
- Cabe en GPU de consumo: si, al menos en RTX 5060 Ti; en el resto de tarjetas consumer no hay datos publicados.
- Despliegue: `transformers` + `torchao >= 0.18.0` con `device_map="cuda"` y `trust_remote_code=True`; no es compatible con el formato `compressed-tensors` de vLLM (W4A4), segun advierte la model card; inferencia opcional con el fork de llama.cpp (GGUFs pendientes).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tamaki-3B-Preview-NVFP4 | 2,79B | no disponible | Sin reevaluar en benchmarks de razonamiento | Apache-2.0 | Hugging Face (pesos safetensors NVFP4) |
| Tamaki-3B-Preview (BF16) | ~2,79B | no disponible (evaluacion @ 131K) | GPQA-Diamond 61,62%; AIME 2026 40,00% | Apache-2.0 | Hugging Face (7,78 GiB) |
| Tamaki-3B-Preview INT4 / FP8 | ~2,79B | no disponible | no disponible | Apache-2.0 | Hugging Face |
| Nanbeige4.3-3B | ~3B | no disponible | GPQA-Diamond 89,40%; AIME 2026 95,08% | no disponible | Hugging Face |

## Limitaciones y advertencias
- Research preview (`v0.1`): el modelo base solo fue entrenado con ~300 millones de tokens de destilacion y queda muy por debajo de `Nanbeige4.3-3B` en GPQA-Diamond (61,62% frente a 89,40%) y AIME 2026 (40,00% frente a 95,08%).
- La cuantizacion NVFP4 no ha sido reevaluada en los benchmarks completos de razonamiento; la verificacion publicada se limita a un prompt y 16 tokens greedy.
- Sesgos no caracterizados: no se publica analisis de sesgo ni de toxicidad.
- Riesgo de alucinacion: inherente a un modelo de 2,79B con entrenamiento limitado, agravado en tareas de razonamiento profundo.
- Cobertura idiomatica limitada a ingles y chino; no hay soporte declarado de castellano.
- Restricciones de licencia: Apache-2.0, por lo que el uso comercial no queda prohibido por la licencia, si bien el estado de investigacion y la calidad limitada desaconsejan su uso en produccion.
- Compatibilidad: requiere `trust_remote_code=True`, tokenizador lento y `torchao >= 0.18.0`; no funciona con el formato `compressed-tensors` de vLLM. Los GGUFs no estan disponibles todavia.
- Descargas y likes registrados en el Hub: 0; no hay evidencia de adopcion ni validacion comunitaria.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/shima-ai/Tamaki-3B-Preview-NVFP4
- Checkpoint base BF16: https://huggingface.co/shima-ai/Tamaki-3B-Preview
- Variante INT4: https://huggingface.co/shima-ai/Tamaki-3B-Preview-INT4
- Variante FP8: https://huggingface.co/shima-ai/Tamaki-3B-Preview-FP8
- Modelo original: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Fork de llama.cpp con cache KV hibrida: https://github.com/shima-ai-labs/llama.cpp/tree/feat/tamaki-hybrid-kv
- Patrocinador declarado: https://lium.io
