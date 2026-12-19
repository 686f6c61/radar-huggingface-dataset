# tlwu/NemoChonk-Nano-95B-A7B-Preview-ONNX

## Resumen

NemoChonk-Nano-95B-A7B-Preview ONNX es un paquete de inferencia cuantizado en formato ONNX Runtime GenAI del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview (Mistral 5 Nano Preview), desarrollado por Mistral AI y empaquetado por el usuario tlwu. Se trata de un modelo de arquitectura Mixture of Experts (MoE) con 95.200 millones de parametros totales y 6.700 millones activos por token, disenado para generacion de texto y razonamiento con una ventana de contexto de 256.000 tokens.

El paquete esta optimizado para GPUs NVIDIA mediante el execution provider CUDA de ONNX Runtime GenAI, con pesos densos en INT8, cache KV en INT8 y un drafter MTP (Multi-Token Prediction) en INT4 que actua como decodificador especulativo proponiendo 3 tokens por ronda. Se ofrecen cuatro variantes que difieren unicamente en la precision de los expertos enrutados (28 capas MoE x 512 expertos, 90.200 millones de los 94.400 millones de pesos del modelo de texto), con tamanos que van de 34,6 GB a 56,4 GB.

Su relevancia radica en que permite desplegar un modelo MoE de 95B en una sola GPU H200 con contexto completo de 256K, manteniendo una fidelidad muy alta respecto al modelo original (KLD de 0,00145 en la variante MXFP4) y velocidades de decodificacion de hasta 267 tokens por segundo con MTP activado. Los paquetes son solo de texto: el codificador de vision no esta exportado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts) con MTP drafter y GDP |
| Parametros totales | 95.200 millones (95,2B) |
| Parametros activos | 6.700 millones (6,7B) |
| Longitud de contexto | 256.000 tokens |
| Tipos de cuantizacion | MXFP4 (expertos), INT8 block-32 (proyecciones densas y KV cache), INT4 (MTP drafter), BF16 (embeddings y gates), FP32 (router y estado recurrente GDP), FP16 (logits) |
| Idiomas soportados | 48 idiomas, entre ellos en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl, th, he, ta, te, kn, ml, mr, gu, ur, or |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | ONNX (ONNX Runtime GenAI, execution provider CUDA) |

Variantes disponibles del paquete:

| Paquete | Expertos enrutados | Tamano | bpw | KLD | Top-1 | MMLU-Pro 200 | LiveCodeBench v6 | Decode tok/s sin MTP / con MTP | VRAM pico, peticion 256K |
|---|---|---|---|---|---|---|---|---|---|
| qmoe_mxfp4_int8_mtp | MXFP4 del checkpoint (QMoE) | 56,4 GB | 4,45 | 0,00145 | 98,62% | 86,5% (173) | 90,9% (159) | 175 / 267 | 66,3 GiB |
| cptc_var_3.6bpw_mtp | CPTC_INT8_VAR, 2,5-5 bits por experto | 46,3 GB | 3,59 | 0,0170 | 95,88% | 88,0% (176) | 90,9% (159) | 149 / 236 | 50,2 GiB |
| cptc_var_3.1bpw_mtp | CPTC_INT8_VAR, 2-5 bits por experto | 40,5 GB | 3,10 | 0,0349 | 94,19% | 88,0% (176) | 91,4% (160) | 151 / 258 | 44,8 GiB |
| cptc_var_2.6bpw_mtp | CPTC_INT8_VAR, 2-5 bits por experto | 34,6 GB | 2,60 | 0,0551 | 92,43% | 85,5% (171) | 90,3% (158) | 155 / 248 | 39,3 GiB |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer Mixture of Experts con 28 capas MoE y 512 expertos por capa, de los cuales el router (en FP32, con sigmoide y bias) selecciona los 10 mejores por token. El modelo incorpora ademas un modulo GDP (posiblemente un mecanismo de atencion lineal o recurrente, con estado recurrente en FP32) y gates GDP en BF16, asi como un indexador DSA. El checkpoint original usa expertos en MXFP4 con escalas E8M0 de bloque 32. El modelo de texto concentra 94.400 millones de parametros, de los cuales 90.200 millones corresponden a los expertos enrutados.

El empaquetado ONNX aplica una receta de precision mixta: proyecciones lineales densas (GDP q/k/v/out, atencion q/kv/o, FFN densa, expertos compartidos, proyecciones latentes MoE y LM head) en INT8 con bloque 32 y pesos preempaquetados en el layout CUDA SM80 fpA_intB; embeddings de tokens en BF16 (1,61 GB) compartidos con el drafter MTP; cache KV en INT8 con escalas simetricas por canal calibradas sobre respuestas generadas por el modelo (percentil 99,99, tras el round trip FP8 del checkpoint); y salida del LM head en FP16. El drafter MTP (mtp.onnx, 2,23 GB) usa INT4 y propone 3 tokens por ronda como decodificador especulativo, ejecutandose con CUDA graphs.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. Las variantes CPTC_INT8_VAR utilizan codigos trellis con ancho de bits elegido por experto, calibrados sobre trazas de codigo y razonamiento generadas por el propio modelo.

## Capacidades

- Generacion de texto en 48 idiomas, con especial foco en ingles y cobertura amplia de lenguas europeas, asiaticas y de la India.
- Razonamiento multi-paso y modo de pensamiento (el modelo base es de tipo reasoning, segun las trazas de razonamiento mencionadas en la model card).
- Generacion de codigo, con rendimiento medido en LiveCodeBench v6 (90,3%-91,4%).
- Conocimiento general y profesional medido en MMLU-Pro (85,5%-88,0%).
- Decodificacion especulativa nativa mediante el drafter MTP integrado (3 tokens propuestos por ronda).
- Contexto largo de hasta 256.000 tokens, adecuado para documentos extensos y conversaciones multi-turno largas.
- Capacidades de vision no disponibles en este paquete: el codificador de vision no esta exportado y los paquetes son solo de texto.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita en la informacion proporcionada, aunque el modo de razonamiento del modelo base lo hace plausible.

## Casos de uso

- Generacion de codigo en produccion: la variante cptc_var_3.1bpw_mtp obtiene 91,4% en LiveCodeBench v6 con 40,5 GB, lo que permite integrarla en pipelines de CI/CD o asistentes de codigo en una sola GPU H200, con decodificacion de 258 tok/s con MTP.
- Razonamiento y analisis de documentos largos: la ventana de 256.000 tokens permite procesar contratos, informes o bases de codigo completas en una unica peticion; la variante qmoe_mxfp4_int8_mtp (66,3 GiB de VRAM pico) es la recomendada para chat y documentos largos por su menor KLD.
- Atencion al cliente automatizada multi-turno: el contexto de 256K y el soporte de 48 idiomas permiten gestionar conversaciones largas y multilingues sin truncar el historial; conviene usar la variante MXFP4 para idiomas distintos del ingles, ya que las variantes CPTC no fueron evaluadas fuera del conjunto de calibracion.
- Traduccion y localizacion multilingue: con 48 idiomas soportados, el modelo puede traducir y adaptar contenido entre lenguas europeas, asiaticas y de la India; la variante 3.6bpw ofrece un equilibrio entre tamano (46,3 GB) y fidelidad en prosa (KLD 0,0285).
- Asistente de escritura y redaccion: la variante qmoe_mxfp4_int8_mtp mantiene un KLD de 0,00145 y 209 tok/s en SPEED-Bench (geomean), lo que la hace adecuada para generacion de texto de calidad cercana al modelo original.
- Despliegue en entornos con memoria limitada: la variante cptc_var_2.6bpw_mtp (34,6 GB, 39,3 GiB para 256K) permite ejecutar el modelo en GPUs con menos de 48 GB, manteniendo 90,3% en LiveCodeBench y 85,5% en MMLU-Pro.
- Evaluacion comparativa de tecnicas de cuantizacion: los cuatro paquetes comparten pesos densos INT8 y cache KV INT8, difiriendo solo en los expertos, lo que permite aislar el efecto de la cuantizacion MoE sobre KLD, MMLU-Pro y LiveCodeBench en un mismo entorno.

## Benchmarks y rendimiento

Resultados medidos en NVIDIA H200 (141 GB), un GPU por proceso:

| Paquete | KLD | Top-1 | MMLU-Pro 200 | LiveCodeBench v6 | Decode tok/s sin MTP / con MTP | VRAM pico 256K |
|---|---|---|---|---|---|---|
| qmoe_mxfp4_int8_mtp | 0,00145 | 98,62% | 86,5% (173) | 90,9% (159) | 175 / 267 | 66,3 GiB |
| cptc_var_3.6bpw_mtp | 0,0170 | 95,88% | 88,0% (176) | 90,9% (159) | 149 / 236 | 50,2 GiB |
| cptc_var_3.1bpw_mtp | 0,0349 | 94,19% | 88,0% (176) | 91,4% (160) | 151 / 258 | 44,8 GiB |
| cptc_var_2.6bpw_mtp | 0,0551 | 92,43% | 85,5% (171) | 90,3% (158) | 155 / 248 | 39,3 GiB |

Datos adicionales de KLD por tipo de texto:

| Paquete | KLD en razonamiento | KLD en prosa humana |
|---|---|---|
| qmoe_mxfp4_int8_mtp | 0,0015 | no disponible |
| cptc_var_3.6bpw_mtp | 0,0041 | 0,0285 |
| cptc_var_3.1bpw_mtp | 0,0066 | 0,0628 |
| cptc_var_2.6bpw_mtp | 0,0148 | 0,0953 |

Rendimiento en SPEED-Bench (geomean): 209 tok/s para qmoe_mxfp4_int8_mtp frente a 184-190 tok/s para las variantes CPTC. Los cuatro paquetes estan dentro del ruido de muestreo en MMLU-Pro (85,5%-88,0%) y LiveCodeBench (90,3%-91,4%).

## Requisitos de hardware

- VRAM estimada para una peticion de 256.000 tokens: 66,3 GiB (qmoe_mxfp4_int8_mtp), 50,2 GiB (3.6bpw), 44,8 GiB (3.1bpw) y 39,3 GiB (2.6bpw).
- GPU probada: NVIDIA H200 (141 GB), un GPU por proceso.
- GPU recomendadas: H200 para la variante MXFP4 con contexto completo; A100 80GB o H100 80GB para las variantes CPTC con contexto completo; GPUs de 48 GB (por ejemplo, A6000 o L40S) para la variante 2.6bpw con contexto reducido.
- Encaje en GPU de consumo: no disponible; los requisitos minimos de VRAM (39,3 GiB en la variante mas pequena) superan la memoria de las GPU de consumo actuales.
- Opciones de despliegue: ONNX Runtime GenAI con execution provider CUDA (plugin CUDA), con soporte de CUDA graphs. No se mencionan vLLM, llama.cpp, Ollama ni TGI para estos paquetes.
- Latencia y throughput: 267 tok/s (qmoe_mxfp4_int8_mtp con MTP), 258 tok/s (3.1bpw con MTP), 248 tok/s (2.6bpw con MTP) y 236 tok/s (3.6bpw con MTP) en H200; sin MTP, 149-175 tok/s.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos alternativos en la informacion proporcionada. La comparativa se limita a las cuatro variantes del propio paquete:

| Variante | Parametros | Contexto | MMLU-Pro | LiveCodeBench | Licencia | Tamano |
|---|---|---|---|---|---|---|
| qmoe_mxfp4_int8_mtp | 95,2B totales / 6,7B activos | 256K | 86,5% | 90,9% | mistral-5-ecosystem-open-weight-license | 56,4 GB |
| cptc_var_3.6bpw_mtp | 95,2B / 6,7B | 256K | 88,0% | 90,9% | mistral-5-ecosystem-open-weight-license | 46,3 GB |
| cptc_var_3.1bpw_mtp | 95,2B / 6,7B | 256K | 88,0% | 91,4% | mistral-5-ecosystem-open-weight-license | 40,5 GB |
| cptc_var_2.6bpw_mtp | 95,2B / 6,7B | 256K | 85,5% | 90,3% | mistral-5-ecosystem-open-weight-license | 34,6 GB |

## Limitaciones y advertencias

- Los paquetes son solo de texto: el codificador de vision no esta exportado, por lo que no hay capacidades multimodales.
- Las variantes CPTC_INT8_VAR se calibraron sobre trazas de codigo y razonamiento generadas por el modelo; el chat, la escritura, los documentos largos y los idiomas distintos del ingles quedaron fuera del conjunto de calibracion y no se evaluaron, con riesgo de mayor degradacion en esos usos.
- La variante cptc_var_2.6bpw_mtp presenta un KLD en prosa de 0,0953 (87,7% top-1), lo que implica una desviacion notable respecto al modelo original en texto general.
- Las variantes CPTC son aproximadamente un 10% mas lentas en decodificacion que la variante MXFP4.
- La licencia mistral-5-ecosystem-open-weight-license es de tipo "other" y puede imponer restricciones al uso comercial; es necesario revisar el texto completo de la licencia antes de desplegar en produccion.
- No se dispone de informacion sobre sesgos conocidos, tasas de alucinacion ni evaluaciones de seguridad del modelo base.
- El rendimiento medido corresponde a un unico entorno (H200, un GPU por proceso); el throughput y la VRAM pico pueden variar en otras GPU o configuraciones.
- No se dispone de informacion sobre soporte de tool calling, function calling ni agentes en estos paquetes.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026; se trata de un paquete reciente sin validacion comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/tlwu/NemoChonk-Nano-95B-A7B-Preview-ONNX
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/blob/main/LICENSE.md
- ONNX Runtime GenAI: https://github.com/microsoft/onnxruntime-genai
- Paper (arXiv): https://arxiv.org/abs/2611.26157
