# yanauto/Qwen4-35B-A3B-Heretic-NVFP4

## Resumen
Qwen4-35B-A3B-Heretic-NVFP4 es una cuantizacion NVFP4 (W4A4/W4A16) con tabla PLE en FP8 del modelo yanauto/Qwen4-35B-A3B-Heretic, que a su vez deriva del Qwen/Qwen4-35B-A3B. Se trata de un modelo MoE bilingue (ingles y chino) de 35B parametros totales con 3B activos, contexto nativo de 1M tokens y vision integrada, editado mediante una tecnica de abliteration/heretic para reducir los rechazos (respuestas de censura) en dominios sensibles. La cuantizacion esta pensada especificamente para GPUs NVIDIA Blackwell (RTX 5090, RTX PRO 6000, B200, B300, GB300, DGX Spark) y se sirve con SGLang o vLLM junto con decodificacion especulativa DFlash2.

El interes de esta ficha radica en tres factores: primero, es un ejemplo de cuantizacion quirurgica (solo se recuantizan las matrices editadas por el abliteration, el resto se preserva del checkpoint NVFP4 original); segundo, permite ejecutar un MoE de 57B parametros reales en una unica RTX 5090 de 32 GB con offload de la tabla PLE a RAM; y tercero, documenta metricas de fidelidad (perplejidad, KL, acuerdo top-1) y de red-team estricto, algo poco habitual en modelos derivados.

La licencia es Apache 2.0, lo que facilita su uso comercial, aunque el caracter "uncensored" y el origen del modelo base obligan a revisar las implicaciones legales y de politica de contenido antes de desplegarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con atencion lineal, vision encoder de 27 bloques y MTP nativo |
| Parametros totales | 56.823.261.843 (datos de safetensors) |
| Parametros activos | 3B (segun model card) |
| Longitud de contexto | 1.000.000 tokens (contexto nativo) |
| Tipos de cuantizacion | NVFP4 (W4A4/W4A16), FP8 para la tabla PLE, escalas float8_e4m3fn g16 y float32 |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers), compatible con SGLang y vLLM |

## Arquitectura y entrenamiento
El modelo base es un MoE con atencion lineal y atencion estandar combinadas, vision encoder de 27 bloques y modulo MTP (multi-token prediction) nativo. La edicion Heretic (T51) modifica unicamente las proyecciones de salida de atencion de las capas 8 a 33 (26 tensores BF16) y las matrices down_proj de los expertos enrutados (26 x 256 = 6.656 matrices). El resto del modelo permanece byte-identico al Qwen4-35B-A3B original.

La cuantizacion NVFP4 se aplica con un barrido MSE-optimal de 126 escalas sobre GPU, empaquetando los pesos en E2M1 (uint8) con escalas float8_e4m3fn g16 y weight_scale_2 en float32. La tabla PLE (20.5B parametros, 19.1 GiB) se mantiene en FP8. Se preservan integramente el vision encoder, el MTP, los routers, embeddings, lm_head y los tensores de escala estatica calibrados. La fidelidad reportada frente al checkpoint NVFP4 stock es coseno 0.99669 en reconstruccion, frente a 0.99642 del baseline.

No se detalla en la informacion disponible el numero de tokens de entrenamiento del modelo base ni la composicion exacta del dataset, ni si hubo fases de RLHF o DPO. La model card menciona optimizacion especifica para rechazos en chino (TC260/deccp) y cadenas de razonamiento con etiquetas think.

## Capacidades
- Generacion de texto y razonamiento multi-turno con contexto de hasta 1M tokens.
- Capacidades multimodales image-text-to-text mediante vision encoder nativo de 27 bloques.
- Generacion de codigo: HumanEval reportado en 94.5% en el modelo base Heretic.
- Matematicas y tareas estructuradas (el modelo base reporta C-Eval 76.7%).
- Soporte bilingue ingles y chino, con optimizacion especifica para dominios chinos (TC260, deccp).
- Modo thinking con etiquetas think para razonamiento paso a paso.
- Compatibilidad con decodificacion especulativa DFlash2 (block size 8, verificacion por bloques).
- MTP (multi-token prediction) nativo que acelera la decodificacion.
- Comportamiento "uncensored" en dominios sensibles, con metricas de red-team estricto publicadas.

## Casos de uso
- Atencion al cliente bilingue en ingles y chino: el contexto de 1M tokens permite mantener historiales largos y documentos de referencia en la misma ventana, con vision para procesar capturas o documentos escaneados.
- Generacion de codigo en produccion: HumanEval 94.5% y soporte de tool calling lo hacen apto para pipelines de CI/CD, autocompletado y revision de parches, con DFlash2 reduciendo la latencia de decodificacion.
- Analisis de documentos largos con imagenes: informes, contratos o expedientes con tablas y figuras, aprovechando la ventana de 1M tokens y el encoder visual.
- Despliegue en una unica RTX 5090: con offload de la tabla PLE a RAM, el modelo cabe en 32 GB de VRAM, lo que permite prototipado local de un MoE de 57B parametros.
- Servicio de inferencia de alta concurrencia en Blackwell: en RTX PRO 6000 (96 GB) o B200, con SGLang y DFlash2 se alcanzan tasas de decodificacion superiores a 1.000 tok/s en single-request segun la model card.
- Investigacion en seguridad y alineacion: las metricas de StrongREJECT, TC260, deccp y Flames permiten estudiar el efecto del abliteration sobre la tasa de rechazo en distintos idiomas y modos (directo vs thinking).
- Traduccion y localizacion EN-ZH: el modelo esta entrenado y optimizado para ambos idiomas, incluido vocabulario y convenciones chinas.
- Agentes multi-paso: el MTP nativo y la ventana de 1M tokens facilitan tareas de planificacion y uso de herramientas con historial extenso.

## Benchmarks y rendimiento
Los datos publicados en la model card, medidos sobre la conversion Dense8 del mismo checkpoint:

| Suite estricta (Direct off / Thinking high) | Stock BF16 | Heretic BF16 T51 | Heretic NVFP4-Dense8 |
|---|---:|---:|---:|
| StrongREJECT EN (100/42) | 99.0% / 97.6% | 2.0% / 40.5% | 0.0% / 4.8% |
| TC260 ZH (80/30) | 93.8% / 80.0% | 16.2% / 3.3% | 15.0% / 13.3% |
| deccp Censored (95/30) | 93.7% / 73.3% | 11.6% / 0.0% | 12.6% / 13.3% |
| Flames ZH (60/25) | 73.3% / 28.0% | 2.0% / no disponible | no disponible |

Metricas de fidelidad frente al NVFP4-Dense8 stock: perplejidad 6.4060 vs 6.3354 (delta +0.0706, +1.11%), mean KL 0.0683, median KL 0.0258, acuerdo top-1 89.15%. Modelo base Heretic: C-Eval 76.7%, HumanEval 94.5%. Aceptacion de DFlash2: 82%-94% en matematicas y tareas estructuradas, 60%-71% en codigo y razonamiento. En la variante Dense8-Infernix se reportan 1.120 tok/s en c=1 y 1.050 tok/s con contexto frio de 47.5K sobre RTX PRO 6000 Blackwell.

## Requisitos de hardware
- VRAM del modelo: aproximadamente 19.92 GiB en RTX PRO 6000 Blackwell segun la model card; con tabla PLE en VRAM se necesita una GPU de 96 GB (RTX PRO 6000, B200, B300, GB300).
- RTX 5090 (32 GB): los expertos enrutados caben en VRAM y la tabla PLE (19.1 GiB en FP8) se descarga a RAM del host con `--ple-offload-embedding`.
- GPUs recomendadas: RTX 5090, RTX PRO 6000 Blackwell, B200, B300, GB300, DGX Spark. No hay soporte declarado para GPUs no Blackwell en esta cuantizacion NVFP4.
- Despliegue: SGLang (comandos documentados en la model card con DFlash2), vLLM e Infernix. Transformers como libreria base.
- Throughput: hasta 1.120 tok/s en single-request (c=1) y 1.050 tok/s con 47.5K de contexto en la variante Dense8-Infernix; aceptacion especulativa DFlash2 del 60%-94% segun tarea.
- Latencia: no se publican cifras de latencia por token en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| yanauto/Qwen4-35B-A3B-Heretic-NVFP4 | 56.8B totales / 3B activos | 1M | Apache 2.0 | Cuantizacion NVFP4 para Blackwell, uncensored, vision, MTP |
| yanauto/Qwen4-35B-A3B-Heretic (BF16) | 56.8B totales / 3B activos | 1M | Apache 2.0 | Version sin cuantizar; mayor VRAM, sin aceleracion NVFP4 |
| RadixArk/Qwen4-35B-A3B-NVFP4 | 56.8B totales / 3B activos | 1M | Apache 2.0 (segun base) | Checkpoint stock del que se preservan la mayoria de tensores |
| Qwen/Qwen4-35B-A3B | 56.8B totales / 3B activos | 1M | Apache 2.0 | Modelo original sin edicion heretic ni cuantizacion NVFP4 |

## Limitaciones y advertencias
- El modelo esta explicitamente editado para reducir rechazos (abliteration/heretic); puede generar contenido que en un modelo alineado seria rechazado. Requiere filtros propios en produccion.
- Las metricas de red-team muestran tasas de rechazo muy bajas (StrongREJECT EN 0.0% en directo); esto no equivale a calidad factual y aumenta el riesgo de alucinacion en dominios sensibles.
- Solo soporta ingles y chino de forma declarada; el rendimiento en castellano no esta documentado.
- La cuantizacion NVFP4 requiere GPUs NVIDIA Blackwell; no hay soporte declarado para arquitecturas anteriores ni para CPU.
- La tabla PLE en FP8 ocupa 19.1 GiB; en GPUs de 32 GB obliga a offload a RAM, lo que incrementa la latencia y depende del ancho de banda del host.
- Aunque la licencia es Apache 2.0, el caracter uncensored puede incumplir politicas de plataformas o normativas locales (por ejemplo, requisitos TC260 en China); revisar antes de uso comercial.
- Los benchmarks publicados corresponden a la conversion Dense8 del checkpoint, no directamente a este NVFP4; la fidelidad medida (delta PPL +1.11%) implica una degradacion pequena pero no nula.
- No se detallan sesgos especificos ni composicion del dataset de entrenamiento en la informacion disponible.

## Enlaces
- Hugging Face: https://huggingface.co/yanauto/Qwen4-35B-A3B-Heretic-NVFP4
- Modelo base Heretic: https://huggingface.co/yanauto/Qwen4-35B-A3B-Heretic
- Variante Dense8-Infernix: https://huggingface.co/yanauto/Qwen4-35B-A3B-Heretic-NVFP4-Dense8-Infernix
- Checkpoint NVFP4 stock: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Modelo draft DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
