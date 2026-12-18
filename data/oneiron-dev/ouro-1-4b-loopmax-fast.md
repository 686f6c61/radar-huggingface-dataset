# oneiron-dev/Ouro-1.4B-LoopMax-Fast

## Resumen

Ouro-1.4B-LoopMax-Fast es un paquete de pesos pre-cuantizados y un runtime de inferencia en una sola GPU publicado por oneiron-dev (Oneiron Open Models) sobre el modelo base ByteDance/Ouro-1.4B y el drafter compartido haiquanlu/Ouro-1.4B-LoopMax. El objetivo no es un modelo nuevo, sino reducir el coste de despliegue de la decodificación especulativa con arquitectura de transformer en bucle (looped transformer): incorpora pesos ya cuantizados en dos niveles (W4A16 + cabeza FP8, y FP8 completo) junto con kernels Triton de Split-K fijo y CUDA Graphs estáticas para ejecutar la inferencia en una única RTX 4090.

La relevancia práctica está en las cifras medidas por el autor: 537,90 tok/s (7,016x frente a BF16 autorregresivo) en el tier W4A16 + FP8 Head y 1012,94 tok/s (13,21x) con 2,64 GiB de memoria, frente a 76,66 tok/s del decodificado autorregresivo en BF16 sobre la misma GPU. Todo ello con paridad exacta declarada (1.0000) respecto a la versión de referencia y bajo licencia Apache-2.0.

El repositorio pesa 3,1 GB e incluye los ficheros de tokenizer copiados de ByteDance/Ouro-1.4B, pero no redistribuye los pesos BF16 originales, que deben descargarse de los repositorios upstream si se quiere operar en modo BF16 o cuantizar en tiempo de carga.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer (transformer en bucle) con decodificacion especulativa LoopMax de backbone compartido |
| Parametros totales | 1,4B (segun el nombre del modelo base; no se detalla desglose) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A16 + FP8 Head (INT4 simetrico grupo 128 empaquetado en int32 con escalas BF16, lm_head FP8-E4M3 por canal) y FP8 completo (FP8-E4M3 por canal en proyecciones lineales y lm_head); tambien BF16 y cuantizacion en tiempo de carga |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (prequant/w4a16_fp8head/weights.safetensors, prequant/fp8/weights.safetensors) |

## Arquitectura y entrenamiento

El modelo subyacente es ByteDance/Ouro-1.4B, un transformer en bucle de 24 capas segun se desprende de la descripcion de la cuantizacion (todas las proyecciones lineales de las 24 capas: q_proj/k_proj/v_proj concatenadas en w_qkv, o_proj, gate_proj/up_proj concatenadas en w_gu y down_proj). Sobre ese backbone se acopla el drafter LoopMax de backbone compartido de haiquanlu/Ouro-1.4B-LoopMax, que habilita decodificacion especulativa con k10 y k8 verificados en los benchmarks del autor.

El trabajo de oneiron-dev no modifica el entrenamiento: no hay datos de preentrenamiento, tokens vistos, composicion del dataset ni fases de RLHF/DPO en la informacion disponible. La aportacion tecnica es de sistema: kernels Triton con Split-K fijo, CUDA Graphs estaticas, cuantizacion INT4 simetrica por grupos de 128 con busqueda de recorte por MSE en cinco puntos para las escalas, y cuantizacion FP8-E4M3 por canal de salida con escalas FP32 para lm_head. Las proyecciones de atencion del drafter (d_qkv y o_proj) se cuantizan en ambos tiers, y embed_tokens junto con los pesos RMSNorm permanecen en BF16. Se anaden metodos OuroLoopMaxEngine.from_prequant() y save_prequant(), y el script fast_serve_ouro_loopmax.py carga por defecto los pesos pre-cuantizados del tier seleccionado.

## Capacidades

- Generacion de texto autoregresiva y decodificacion especulativa con verificacion LoopMax (k10 y k8).
- Razonamiento y matematicas basicas: los benchmarks del autor usan 32 prompts de GSM8K test, lo que indica capacidad de resolucion de problemas aritmeticos de varios pasos.
- Razonamiento de sentido comun y preguntas de opcion multiple: 16 prompts de ARC-Challenge test en la evaluacion.
- Conversacion multi-turno declarada por el pipeline_tag conversational del modelo base.
- Inferencia de baja latencia en una sola GPU consumer (RTX 4090) con hasta 384 tokens generados por prompt a batch 1.
- No se documenta soporte de tool calling, function calling, modo agente, vision, audio ni etiquetas think en la informacion disponible.
- Capacidades multilingues: no disponible.

## Casos de uso

- Servicio de generacion de texto en una sola GPU consumer: el tier W4A16 + FP8 Head ocupa 1,067 GiB de pesos y alcanza 1012,94 tok/s con 2,64 GiB de memoria en una RTX 4090, lo que permite desplegar un endpoint de chat o completado en hardware de gama alta de escritorio sin GPU de datacenter.
- Prototipado de decodificacion especulativa: el repositorio incluye el drafter LoopMax y los kernels Triton, de modo que un equipo de investigacion puede reproducir y medir el speed-up frente a decodificacion autorregresiva con los mismos prompts sellados (ouro_loopmax_heldout_v1.jsonl) y el mismo script.
- Evaluacion comparativa de cuantizacion: al ofrecer dos tiers pre-cuantizados (W4A16 + FP8 Head y FP8) mas BF16 y cuantizacion en tiempo de carga, sirve para medir el compromiso entre huella de memoria (1,067 GiB frente a 1,808 GiB frente a 3,422 GiB) y velocidad sin recompilar kernels.
- Generacion de codigo y asistencia tecnica en local: un modelo de 1,4B con 24 capas y decodificacion rapida es adecuado para autocompletado y respuestas cortas en entornos de desarrollo con GPU unica, donde la latencia por token es el cuello de botella.
- Resolucion de problemas aritmeticos y de opcion multiple en pipelines de evaluacion: los conjuntos GSM8K y ARC-Challenge usados en los benchmarks son representativos de tareas escolares y de razonamiento que el modelo puede atender en modo batch 1 con greedy decoding.
- Investigacion sobre transformers en bucle: al mantener la arquitectura looped-transformer intacta y solo cambiar el formato de pesos, el repositorio permite estudiar el efecto de la cuantizacion INT4/FP8 en modelos recurrentes en profundidad sin tocar el codigo de entrenamiento.
- Despliegue en entornos con restricciones de memoria: el tier FP8 (1,808 GiB) o el W4A16 (1,067 GiB) permiten cargar el modelo y el drafter en GPUs de 8-12 GB junto con el resto del stack, algo inviable con los 3,422 GiB de BF16 mas el drafter.

## Benchmarks y rendimiento

Mediciones del autor en una RTX 4090, batch size 1, greedy decoding, 48 prompts sellados (32 GSM8K test y 16 ARC-Challenge test), hasta 384 tokens generados por prompt. La comparativa es contra la decodificacion autorregresiva del mismo runtime en la misma ejecucion.

| Metrica | Valor |
|---|---|
| BF16 autorregresivo | 76,66 tok/s |
| W4A16 + FP8 Head con LoopMax | 537,90 tok/s (7,016x frente a BF16 AR) |
| W4A16 + FP8 Head, memoria | 2,64 GiB |
| W4A16 + FP8 Head con LoopMax (variante FP8) | 1012,94 tok/s (13,21x frente a BF16 AR) |
| Paridad con la referencia | 1.0000 exacta declarada |
| Tamano pesos W4A16 + FP8 Head | 1,067 GiB (1092,98 MiB, 3,21x menor que BF16) |
| Tamano pesos FP8 | 1,808 GiB (1851,32 MiB, 1,89x menor que BF16) |
| Tamano pesos BF16 upstream | 3,422 GiB (2,672 GiB target + 0,750 GiB drafter) |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K accuracy) en la informacion disponible; las cifras anteriores son de rendimiento y memoria, no de precision de tarea.

## Requisitos de hardware

- VRAM estimada: 2,64 GiB en el tier W4A16 + FP8 Head segun la medicion del autor; 1,067 GiB de pesos para ese tier y 1,808 GiB para FP8, mas activaciones y KV cache.
- GPU recomendada: RTX 4090, la unica GPU sobre la que se han publicado mediciones.
- Cabe en GPU consumer: si, con margen amplio en tarjetas de 8 GB o superiores para los tiers cuantizados; el modo BF16 requiere descargar 3,422 GiB de pesos mas el drafter.
- Opciones de despliegue: runtime propio con kernels Triton y CUDA Graphs estaticas (fast_serve_ouro_loopmax.py, OuroLoopMaxEngine.from_prequant()); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 537,90 tok/s en W4A16 + FP8 Head y 1012,94 tok/s en la variante FP8 con LoopMax, frente a 76,66 tok/s en BF16 autorregresivo, todo en RTX 4090 y batch 1.
- El tier BF16 y la cuantizacion en tiempo de carga descargan los pesos de ByteDance/Ouro-1.4B y haiquanlu/Ouro-1.4B-LoopMax, por lo que requieren acceso a ambos repositorios upstream.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ouro-1.4B-LoopMax-Fast (este) | 1,4B | no disponible | 537,90-1012,94 tok/s en RTX 4090 (batch 1) | Apache-2.0 | Hugging Face, pesos pre-cuantizados |
| ByteDance/Ouro-1.4B | 1,4B | no disponible | no disponible | Apache-2.0 | Hugging Face, pesos BF16 |
| haiquanlu/Ouro-1.4B-LoopMax | drafter (0,750 GiB BF16) | no disponible | no disponible | Apache-2.0 | Hugging Face y GitHub |

No se dispone de datos de otros modelos de 1,4B comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Las cifras de rendimiento provienen de una unica GPU (RTX 4090), batch 1 y greedy decoding sobre 48 prompts; no hay mediciones con batch mayor, otras GPU ni decodificacion muestreada.
- No hay datos de calidad de tarea (accuracy en GSM8K o ARC-Challenge), solo de velocidad y memoria; la paridad 1.0000 se refiere a la coincidencia de salidas con la referencia, no a la correccion de las respuestas.
- Los benchmarks se limitan a dos tareas (aritmetica y opcion multiple); no se evalua codigo, multilingue ni conversacion abierta.
- Los idiomas soportados no estan documentados; no se puede asumir cobertura multilingue.
- La longitud de contexto no esta disponible, lo que impide planificar casos de uso con ventanas largas.
- El runtime es propio (Triton + CUDA Graphs) y no se documenta integracion con servidores estandar como vLLM o TGI; el despliegue en produccion exige adaptar el script incluido.
- El repositorio no incluye los pesos BF16: el modo BF16 y la cuantizacion en tiempo de carga dependen de la disponibilidad y de las revisiones concretas de los repositorios upstream.
- Riesgo de alucinacion y sesgos: no hay informacion especifica sobre sesgos ni evaluaciones de seguridad del modelo base en la documentacion disponible.
- La licencia Apache-2.0 permite uso comercial, pero se debe conservar la atribucion y la declaracion de cambios respecto a ByteDance/Ouro-1.4B y haiquanlu/Ouro-1.4B-LoopMax.

## Enlaces

- Hugging Face: https://huggingface.co/oneiron-dev/Ouro-1.4B-LoopMax-Fast
- Modelo base: https://huggingface.co/ByteDance/Ouro-1.4B
- Drafter LoopMax: https://huggingface.co/haiquanlu/Ouro-1.4B-LoopMax
- Codigo LoopMax: https://github.com/haiquanlu/LoopMax
- Paper LoopMax: https://arxiv.org/abs/2612.11533
