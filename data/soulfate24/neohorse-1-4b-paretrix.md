# Soulfate24/NeoHorse-1-4B-Paretrix

## Resumen

NeoHorse-1-4B-Paretrix es un conjunto de cuantizaciones GGUF del modelo TokenRhythm/NeoHorse-1-4B, un transformer denso de 4.205.751.296 parametros (aproximadamente 4,2 mil millones) orientado a tareas agenticas, uso de herramientas, generacion de codigo y razonamiento. Lo publica el usuario Soulfate24 bajo licencia Apache 2.0 y su valor diferencial no esta en el modelo base, sino en la suite de cuantizacion Paretrix que aplica el autor: un esquema empirico y consciente de las activaciones que planifica cada nivel de compresion midiendo la respuesta del propio modelo a cada cambio de tipo de tensor, en lugar de aplicar una sola familia de bitwidth a toda la red.

El repositorio incluye 13 niveles de cuantizacion ("rungs") que van desde Q8_0 stock (4275 MiB) hasta Femto-21pc (1794 MiB), con metricas de perplejidad (PPL), divergencia KL (KLD), RMS delta p y top-p medidas contra los logits en BF16. Ademas incorpora una version MTP (multi-token prediction) con decodificacion especulativa y un modulo draft independiente llamado mtp-lite32K, que recorta la cabeza de vocabulario a 32.768 tokens mediante una tabla d2t y acelera la generacion hasta 2,03x sobre una RTX 4060 de 8 GB.

Es relevante ahora porque demuestra que la cuantizacion no uniforme y guiada por mediciones puede superar a los esquemas estandar de llama.cpp en el mismo tamano, y porque el modelo base es lo bastante pequeno para caber en GPU de consumo mientras conserva etiquetas de capacidades agenticas y de vision. El repo ocupa 153,1 GB por la acumulacion de todos los niveles y modulos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base TokenRhythm/NeoHorse-1-4B) |
| Parametros totales | 4.205.751.296 (4,2 B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modulo MTP se prueba con prefijos de 16.000 tokens y `-c 16384`) |
| Tipos de cuantizacion | GGUF: Q8_0, Q6_K-imx, Q5_K_M-imx, IQ4_XS-imx, IQ3_M-imx (stock) y niveles Paretrix Fidelity-48pc, Precision-42pc, Quality-36pc, Compact-33pc, Mini-30pc, Nano-27pc, Pico-24pc, Femto-21pc |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp / gguf-py); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 4,2 mil millones de parametros. La informacion disponible no detalla la composicion del dataset de entrenamiento, el numero de tokens ni si hubo RLHF o DPO; la model card se centra en el proceso de cuantizacion y no en el preentrenamiento. Las etiquetas del repositorio indican orientacion a uso agentico, tool-use, coding, reasoning, instruction-following y vision, ademas de soporte de decodificacion especulativa mediante MTP.

La innovacion tecnica principal es la suite Paretrix. Cada nivel se planifica partiendo de cuatro bases (Q8_0, Q6_K-imx, IQ4_XS-imx y Q4_K-pure): cada clase de tensor se mueve de forma aislada a cada tipo posible y se mide contra los logits en BF16; despues, un problema de mochila (knapsack) exacto planifica el nivel a partir de esas celdas y un duelo en el regimen de veredicto (contexto 4096 x 8) decide si el plan sustituye al campeon. El resultado son niveles que dominan estrictamente a los esquemas uniformes de llama.cpp en su mismo tamano. La version MTP anade una capa de prediccion multi-token con cache KV q5_1 y cache de draft q8_0, y el modulo mtp-lite32K recorta la cabeza de vocabulario a 32.768 tokens mediante una tabla d2t (PR #29143 de llama.cpp, build b13009).

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento y resolucion de problemas (tag "reasoning").
- Generacion de codigo (tag "coding").
- Uso de herramientas y function calling (tags "tool-use", "agentic").
- Seguimiento de instrucciones (tag "instruction-following").
- Capacidades de vision (tag "vision").
- Decodificacion especulativa mediante MTP con modulo draft independiente.
- Compatibilidad con endpoints (tag "endpoints_compatible").
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistentes de codigo en local: el nivel Quality-36pc (2940 MiB) o Nano-27pc (2253 MiB) permite ejecutar un modelo orientado a coding en una GPU de consumo de 8 GB, integrable en editores o pipelines de CI/CD mediante llama.cpp.
- Agentes con uso de herramientas: las etiquetas agentic y tool-use, junto con la ventana de contexto ampliable gracias a la cache KV q5_1 del modulo MTP, permiten construir bucles de razonamiento multi-paso con llamadas a APIs.
- Despliegue en hardware modesto: el nivel Femto-21pc (1794 MiB) cabe en GPUs de gama baja o incluso en CPU, adecuado para prototipos y entornos de desarrollo sin acelerador dedicado.
- Servicio de inferencia con baja latencia: el modulo mtp-lite32K alcanza 121,6 t/s (2,03x) en una RTX 4060 de 8 GB con contexto cargado, util para atencion al cliente automatizada o chat en tiempo real.
- Procesamiento de documentos con vision: el tag vision sugiere uso en extraccion de informacion de imagenes o capturas, aunque la informacion disponible no detalla el pipeline multimodal.
- Evaluacion comparativa de cuantizaciones: investigadores pueden usar los 13 niveles con metricas PPL/KLD publicadas para estudiar el impacto de la cuantizacion no uniforme en tareas agenticas.
- Experimentacion con decodificacion especulativa: el par target + draft MTP permite medir speedups en llama.cpp build b13009 o superior.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de cuantizacion (no benchmarks de tareas como MMLU o HumanEval):

| Modelo (nivel) | MiB | PPL | Delta PPL | KLD | RMS delta p | top-p |
|---|---:|---:|---:|---:|---:|---:|
| Q8_0 (stock) | 4275 | 9,1250 | -0,0031 | 0,0041 | 1,69% | 98,2% |
| Fidelity-48pc | 3865 | 9,1030 | -0,0251 | 0,0044 | 1,91% | 97,9% |
| Precision-42pc | 3393 | 9,1072 | -0,0209 | 0,0064 | 2,15% | 96,9% |
| Q6_K-imx (stock) | 3304 | 9,2024 | +0,0742 | 0,0095 | 2,88% | 96,8% |
| Q5_K_M-imx (stock) | 2948 | 9,2892 | +0,1611 | 0,0196 | 3,64% | 95,3% |
| Quality-36pc | 2940 | 9,0807 | -0,0474 | 0,0153 | 3,29% | 95,5% |
| Compact-33pc | 2709 | 9,1196 | -0,0085 | 0,0239 | 4,18% | 94,7% |
| Mini-30pc | 2482 | 9,2070 | +0,0789 | 0,0366 | 5,23% | 92,2% |
| IQ4_XS-imx (stock) | 2435 | 9,5070 | +0,3789 | 0,0570 | 6,25% | 90,9% |
| Nano-27pc | 2253 | 9,2727 | +0,1445 | 0,0523 | 6,12% | 90,5% |
| IQ3_M-imx (stock) | 2095 | 9,5645 | +0,4364 | 0,1372 | 10,22% | 85,6% |
| Pico-24pc | 2024 | 9,5943 | +0,4662 | 0,0970 | 8,21% | 86,5% |
| Femto-21pc | 1794 | 9,7033 | +0,5751 | 0,1639 | 11,17% | 83,1% |

Rendimiento del modulo MTP (RTX 4060 8 GB, build 13024, prefijo de 16.000 tokens, `n_max` 2-5):

| Target | Modulo | Tamano | n_max | Velocidad |
|---|---|---:|---:|---:|
| NeoHorse-1-4B Quality-36pc | cabeza fusionada (`mtp/`) | 90 MiB | 5 | 97,6 t/s (x1,60) |
| NeoHorse-1-4B Quality-36pc | mtp-lite32K | 654 MiB | 5 | 121,6 t/s (x2,03) |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: desde 1794 MiB (Femto-21pc) hasta 4275 MiB (Q8_0) para los pesos; el nivel recomendado Nano-27pc ocupa 2253 MiB.
- El modulo mtp-lite32K pesa 654 MiB, pero su embedding (497 MiB) reside en memoria host, por lo que el draft ocupa unos 155 MiB de VRAM.
- GPU de referencia en las pruebas: RTX 4060 de 8 GB; el modelo cabe holgadamente en cualquier GPU de consumo con 6 GB o mas.
- GPU recomendadas: RTX 3060/4060/4070, RTX 4090, A100, H100 (para despliegues de mayor concurrencia).
- Opciones de despliegue: llama.cpp (build b13009 o superior para el head de 32K del modulo MTP; builds anteriores deben usar la version MTP con `mtp/`), llama-server, gguf-py.
- Throughput medido: 97,6 t/s con cabeza fusionada y 121,6 t/s con mtp-lite32K en RTX 4060 con contexto cargado.
- Configuracion recomendada para MTP: cache KV q5_1 y cache de draft q8_0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NeoHorse-1-4B-Paretrix | 4,2 B | no disponible | GGUF Paretrix (13 niveles) + MTP | Apache 2.0 | Hugging Face |
| TokenRhythm/NeoHorse-1-4B | 4,2 B | no disponible | safetensors | no disponible | Hugging Face (base) |
| Q5_K_M-imx stock (misma base) | 4,2 B | no disponible | GGUF uniforme | Apache 2.0 | llama.cpp |
| IQ4_XS-imx stock (misma base) | 4,2 B | no disponible | GGUF uniforme | Apache 2.0 | llama.cpp |

La comparacion directa con modelos de otros autores del mismo tamano no esta disponible en la informacion proporcionada. Frente a los esquemas uniformes de llama.cpp sobre la misma base, los niveles Paretrix dominan en PPL y KLD a igualdad de tamano (por ejemplo, Quality-36pc con 2940 MiB obtiene PPL 9,0807 y KLD 0,0153 frente a Q5_K_M-imx con 2948 MiB, PPL 9,2892 y KLD 0,0196).

## Limitaciones y advertencias

- Las metricas publicadas son de fidelidad de cuantizacion (PPL, KLD), no de rendimiento en tareas; no hay evidencia de MMLU, HumanEval o GSM8K.
- Los niveles agresivos (Pico-24pc, Femto-21pc) degradan notablemente la fidelidad: KLD de 0,0970 y 0,1639 respectivamente, con top-p por debajo del 87%.
- La model card no detalla sesgos conocidos, composicion del dataset ni riesgos de alucinacion del modelo base.
- Los idiomas soportados no estan documentados; no se puede garantizar calidad fuera del ingles sin evaluacion propia.
- El modulo mtp-lite32K requiere llama.cpp build b13009 o superior; builds anteriores rechazan su cabeza de 32K.
- El modulo MTP debe ejecutarse sin un draft DFlash o DSpark simultaneo.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base TokenRhythm/NeoHorse-1-4B deberia verificarse por separado antes de produccion.
- El repositorio ocupa 153,1 GB; descargar el repo completo no es practico, conviene bajar solo el nivel necesario.
- El modelo tiene solo 2 likes y 10.503 descargas, por lo que la validacion de la comunidad es limitada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Soulfate24/NeoHorse-1-4B-Paretrix
- Modelo base: https://huggingface.co/TokenRhythm/NeoHorse-1-4B
- Suite de cuantizacion Paretrix: https://huggingface.co/Soulfate24/Paretrix_Quantization_Suite
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- PR #29143 de llama.cpp (tabla d2t, build b13009): no disponible como enlace directo en la informacion proporcionada
