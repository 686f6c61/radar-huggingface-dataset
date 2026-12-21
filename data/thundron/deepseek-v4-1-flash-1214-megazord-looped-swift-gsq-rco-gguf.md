# thundron/DeepSeek-V4.1-Flash-1214-Megazord-Looped-Swift-GSQ-RCO-GGUF

## Resumen

DeepSeek-V4.1-Flash-1214-Megazord-Looped-Swift-GSQ-RCO-GGUF es una cuantizacion GGUF del modelo base DeepSeek-V4.1-Flash-1214 (763B parametros, arquitectura MoE), publicada por el usuario thundron. La ficha corresponde a la variante "Clean" (no abliterada, con la seguridad original intacta) del stack Megazord, que anade capas de adaptacion LoRA para razonamiento conciso (Swift-T1), un mecanismo de bucle recurrente (Boundary-20 Looping) y decodificacion especulativa DSpark.

El modelo resuelve el problema de ejecutar un MoE de 763B en hardware de consumo y estaciones de trabajo con 128 GB de memoria unificada (Apple Silicon) o GPUs de 80 GB, mediante cuantizaciones agresivas (IQ1_M, IQ2_XXS, IQ2_XS, Q2_K) que segun el autor mantienen el rendimiento del modelo a plena precision. Es relevante ahora porque demuestra que una cuantizacion de 2,38 bits por peso puede conservar capacidades de razonamiento, codigo y matematicas sin regresiones estadisticamente significativas frente al original.

El pipeline es `image-text-to-text` (multimodal con vision) y soporta tool calling, modo thinking y despliegue en llama.cpp y LM Studio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mezcla de Expertos) con transformer en bucle (looped transformer, recurrent-depth); 384 expertos enrutados |
| Parametros totales | 763B (etiqueta del autor; recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (se menciona 1M KV en la variante EXL3, no confirmado para esta GGUF) |
| Tipos de cuantizacion | IQ1_M, IQ2_XXS, IQ2_XS, Q2_K (6 niveles/tiers); IQ2_XXS-Engram-Q3_K a 2,38 bpw |
| Idiomas soportados | en, zh, ru, it, fr |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp), con `mmproj` para vision |

## Arquitectura y entrenamiento

El modelo base es un MoE de 763B parametros con 384 expertos enrutados. La variante Megazord incorpora un transformer en bucle con profundidad recurrente (Boundary-20 Looping, con T=1/2/3), un mecanismo de profundidad armonica adaptativa (`adaptive-harmonic-depth`) y un `phase_latch` armonico. Sobre el modelo base se aplican adaptadores LoRA Swift-T1 (razonamiento conciso) integrados en las capas L24-L37, con `ABLITERATION_STRENGTH = 0.0` (sin abliteracion, seguridad original) y las capas L38-L39 congeladas para la decodificacion especulativa DSpark.

La cuantizacion GSQ-RCO utiliza un metodo de imatrix y compresion offline Swift (`offline-swift`, `swift-compression`). Segun el autor, los 384 expertos enrutados se mantienen 100% bit-exactos sin tocar. El repositorio incluye el adaptador `looped_swift_adapter/`, el fichero `phase_latch_config.json`, DSpark y el `mmproj` para vision. No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con modo thinking (etiquetas think).
- Generacion de codigo y resolucion de problemas matematicos (AIME, HumanEval+).
- Capacidades multimodales de vision (pipeline image-text-to-text, con `mmproj`).
- Soporte de tool calling y function calling.
- Uso en agentes y razonamiento multi-paso (etiqueta `agentic`).
- Multilingue en cinco idiomas: ingles, chino, ruso, italiano y frances.
- Decodificacion especulativa DSpark para acelerar la generacion.
- Razonamiento conciso mediante Swift-T1 (menos tokens de finalizacion).

## Casos de uso

- Razonamiento matematico asistido: el modelo resuelve problemas de competicion (90% en AIME 2024 a 2,38 bpw), adecuado para tutoria o generacion de soluciones paso a paso.
- Generacion de codigo en produccion: con tool calling y 90,24% Pass@1 en HumanEval+, puede integrarse en pipelines de CI/CD para autocompletado, revision y correccion de codigo.
- Agentes autonomos multi-paso: el soporte de tool calling y razonamiento agentico permite construir flujos que encadenan llamadas a herramientas.
- Asistente multimodal con vision: gracias al `mmproj`, puede procesar imagenes junto a texto para tareas de descripcion, extraccion de informacion o analisis de capturas.
- Atencion al cliente multilingue: cubre conversaciones en en, zh, ru, it y fr con modo thinking para respuestas razonadas.
- Despliegue local en estacion de trabajo: las cuantizaciones IQ1_M/IQ2_XXS permiten ejecutar un 763B en Apple Silicon de 128 GB o GPUs de 80 GB mediante llama.cpp o LM Studio.
- Analisis cientifico de posgrado: 77,5% en GPQA-Diamond, util como apoyo en preguntas de ciencia avanzada con verificacion humana.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados) evaluados en llama.cpp sobre A100-SXM4-80GB con High-RAM, comparados con el modelo oficial a plena precision:

| Benchmark | Oficial FP 763B | Megazord IQ2_XXS-Engram-Q3_K (2,38 bpw) | McNemar p |
|---|---|---|---|
| AIME 2024 (30) | 93,33% (28/30) | 90,00% (27/30) | 1,000 |
| HumanEval+ (164) | 91,46% (150/164) | 90,24% (148/164) | 0,727 |
| MMLU-Pro (100) | 89,00% (89/100) | 86,00% (86/100) | 0,375 |
| GPQA-Diamond (40) | 87,50% (35/40) | 77,50% (31/40) | 0,219 |

Notas del autor: en HumanEval+ se reducen los tokens de finalizacion un 13,95% (mediana 293,0 frente a 340,5); en GPQA-Diamond, 9 items alcanzaron el limite de 4096 tokens de evaluacion. El autor declara cero regresiones estadisticamente significativas (p >= 0,219 en todas las suites). Los resultados de la suite multilingue (15 items, EN/RU/ZH/IT/FR) estan incompletos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el autor indica que las cuantizaciones IQ2_XXS (2,38 bpw) caben en configuraciones de 128 GB (Apple Silicon) y en GPU de 80 GB (A100-SXM4-80GB con High-RAM). El tamano total del repositorio es de 901,8 GB, por lo que cada tier individual ocupa una fraccion.
- GPU recomendadas: A100-SXM4-80GB (usada por el autor), H100; no hay datos de RTX 4090.
- Consumer GPU: no confirmado; el autor apunta a Apple Silicon de 128 GB y a la variante EXL3 para un DGX Spark (108,5 GiB).
- Opciones de despliegue: llama.cpp, LM Studio; tag `strata`; variante EXL3 para DGX Spark.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (base oficial) | 763B | no disponible | MIT (segun base) | pesos originales | A plena precision; referencia de benchmarks |
| Megazord-Looped-Swift-GSQ-RCO-GGUF (esta ficha) | 763B | no disponible | MIT | GGUF (IQ1_M a Q2_K) | Clean, 6 tiers, 2,38 bpw |
| Megazord-Looped-Swift-Abliterated-GSQ-RCO-GGUF | 763B | no disponible | MIT | GGUF | Variante sin censura (abliteracion 1,20) |
| Megazord-One-DGX-Spark-EXL3 | 763B | 1M KV (segun autor) | MIT | EXL3 | 108,5 GiB, 1,55 bpw, para 1x DGX Spark |

No se dispone de comparativas con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Resultados de benchmarks declarados por el autor y no verificados (`verified: false`); deben tratarse con cautela.
- El recuento de parametros (763B) no esta verificado; no se debe inferir el tamano de pesos ni la VRAM a partir de el.
- La cuantizacion a 2,38 bpw puede degradar tareas fuera de los benchmarks evaluados; el autor reporta 9 items de GPQA-Diamond que alcanzaron el limite de 4096 tokens.
- Licencia MIT, pero el modelo base y los adaptadores anadidos conviene revisarlos por separado antes de uso comercial.
- El modelo es multimodal y de gran tamano; el despliegue requiere hardware especifico (128 GB o GPU de 80 GB).
- Existe una variante "Abliterated" (sin censura) que no es esta; esta ficha corresponde a la variante Clean con seguridad original.
- No hay datos de sesgos conocidos ni de riesgo de alucinacion en la informacion disponible.
- El repositorio pesa 901,8 GB; conviene descargar solo el tier necesario.

## Enlaces

- Hugging Face: https://huggingface.co/thundron/DeepSeek-V4.1-Flash-1214-Megazord-Looped-Swift-GSQ-RCO-GGUF
- Variante Abliterated: https://huggingface.co/thundron/DeepSeek-V4.1-Flash-1214-Megazord-Looped-Swift-Abliterated-GSQ-RCO-GGUF
- Adaptador Megazord: https://huggingface.co/thundron/DeepSeek-V4.1-Flash-1214-Megazord-Looped-Swift-Adapter
- Parche de abliteracion: https://huggingface.co/thundron/DeepSeek-V4.1-Flash-1214-Megazord-Abliterated-Patch
- Variante Clean EXL3 DGX Spark: https://huggingface.co/thundron/DeepSeek-V4.1-Flash-1214-Megazord-One-DGX-Spark-EXL3
- Variante Abliterated EXL3 DGX Spark: https://huggingface.co/thundron/DeepSeek-V4.1-Flash-1214-Megazord-One-DGX-Spark-Abliterated-EXL3
- Modelo base: deepseek-ai/DeepSeek-V4.1-Flash-1214 (referenciado en la model card)
- Papers referenciados en tags: arxiv:2604.18556, arxiv:2605.00649, arxiv:2608.07935, arxiv:2610.02185, arxiv:2611.11901
