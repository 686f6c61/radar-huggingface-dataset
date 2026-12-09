# Soulfate24/Nanbeige4.2-3B-DSpark-Paretrix-GGUF

## Resumen

Nanbeige4.2-3B-DSpark-Paretrix-GGUF es una distribucion de cuantizaciones GGUF del modelo Nanbeige4.2-3B, un modelo de lenguaje de aproximadamente 4.170 millones de parametros desarrollado originalmente por Nanbeige. Esta publicacion, mantenida por el usuario Soulfate24, aplica la suite de cuantizacion Paretrix sobre el modelo base y sobre su modulo de decodificacion especulativa DSpark, generando una escalera de 13 niveles de cuantizacion que van desde Q8_0 (4.229 MiB) hasta Femto-21pc (1.769 MiB).

La relevancia de esta ficha no esta en el modelo base en si, sino en la metodologia de cuantizacion: Paretrix es una tecnica empirica y consciente de las activaciones que planifica cada nivel mediante un problema de mochila exacto sobre mediciones por clase de tensor, midiendo el impacto en perplejidad (PPL), divergencia KL (KLD) y acuerdo top-p frente a los logits en BF16. El resultado es una familia de cuantizaciones que dominan estrictamente a las cuantizaciones uniformes estandar de llama.cpp en el regimen de evaluacion declarado.

El modelo esta publicado bajo licencia Apache 2.0, soporta ingles y chino, y esta disenado para despliegue en llama.cpp con soporte de decodificacion especulativa mediante el modulo draft DSpark. El repositorio ocupa 70,4 GB y acumula 4.637 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Nanbeige4.2-3B; detalles completos no disponibles) |
| Parametros totales | 4.169.800.704 (aprox. 4,17B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (la evaluacion se hizo con prefijo de 16.000 tokens y `-c 16384`) |
| Tipos de cuantizacion | 13 niveles propietarios Paretrix: Fidelity-48pc, Precision-42pc, Quality-36pc, Compact-33pc, Mini-30pc, Nano-27pc, Pico-24pc, Femto-21pc; mas referencias stock Q8_0, Q6_K-imx, Q5_K_M-imx, IQ4_XS-imx, IQ3_M-imx; draft en Paretrix-Balanced |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), con tags de transformers y gguf-py |

## Arquitectura y entrenamiento

La informacion proporcionada no detalla la arquitectura interna del modelo base Nanbeige4.2-3B (numero de capas, dimensiones, atencion, composicion del dataset de entrenamiento, tokens vistos ni si hubo RLHF/DPO). Lo que si se documenta es la arquitectura de cuantizacion de esta publicacion: Paretrix parte de cuatro bases (Q8_0, Q6_K-imx, IQ4_XS-imx y Q4_K-pure), mueve cada clase de tensor de forma aislada a cada tipo de cuantizacion disponible y mide la respuesta contra los logits en BF16. Con esas celdas de medicion, un problema de mochila exacto planifica cada nivel, y un duelo en el regimen de veredicto (contexto 4.096 x 8) decide si el plan sustituye al campeon vigente. El conocimiento medido en un modelo se hereda al siguiente modelo de la misma familia.

El componente DSpark es un modulo de decodificacion especulativa (draft) del modelo base, cuantizado aqui en variante Paretrix-Balanced. En la configuracion medida, el draft ocupa 560 MiB y se usa con `--spec-type draft-dspark` y `--spec-draft-n-max 5`, logrando aceleraciones de x1,98 con KV q8_0 y x2,63 con KV q5_1 frente al modelo objetivo solo. Las mediciones se realizaron con la build 13024 de llama.cpp (fusionada con el PR #31372), sobre una RTX 4060 de 8 GB, con plantilla de chat activa en cada sonda y media de dos barridos.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation, tag conversational).
- Soporte de decodificacion especulativa mediante el draft DSpark, con aceleracion medida de hasta x2,63.
- Capacidades multilingues limitadas a ingles y chino.
- Compatibilidad con endpoints (tag endpoints_compatible).
- Integracion con llama.cpp y el ecosistema gguf-py.
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling, agentes o modo de razonamiento explicito.

## Casos de uso

- Despliegue en hardware de gama baja: el nivel Femto-21pc (1.769 MiB) permite ejecutar un modelo de 4,17B en GPUs consumer con 2-3 GB de VRAM libre, util para prototipos y demos locales.
- Servicio de chat en produccion con latencia ajustada: combinar Precision-42pc (3.364 MiB) con el draft DSpark y KV q5_1 ofrece x2,63 de aceleracion, adecuado para asistentes conversacionales en tiempo real.
- Aplicaciones en chino e ingles: el soporte bilingue declarado lo hace apto para atencion al cliente o generacion de contenido en esos dos idiomas.
- Investigacion en cuantizacion: la escalera de 13 niveles con metricas PPL, KLD y top-p publicadas sirve como banco de pruebas para estudiar el compromiso tamano-calidad en modelos de ~4B.
- Inferencia en CPU o entornos sin GPU dedicada: los niveles Mini-30pc y Nano-27pc (2.231-2.456 MiB) son viables en llama.cpp sobre CPU con RAM modesta.
- Evaluacion comparativa de tecnicas de cuantizacion: los datos de dominancia Pareto permiten contrastar Paretrix frente a las cuantizaciones uniformes estandar de llama.cpp bajo las mismas condiciones de medicion.

## Benchmarks y rendimiento

Los datos publicados son metricas de cuantizacion (perplejidad, divergencia KL y acuerdo top-p) frente a los logits en BF16, no benchmarks de tareas (MMLU, HumanEval, GSM8K). Se reproducen a continuacion:

| Modelo | MiB | PPL | ΔPPL | KLD | RMS Δp | top-p |
|---|---:|---:|---:|---:|---:|---:|
| Q8_0 (stock) | 4229 | 31,6031 | +1,6930 | 0,0154 | 3,13% | 95,5% |
| Fidelity-48pc | 3822 | 31,6890 | +1,7788 | 0,0206 | 3,36% | 94,6% |
| Precision-42pc | 3364 | 31,7653 | +1,8552 | 0,0360 | 4,57% | 92,3% |
| Q6_K-imx (stock) | 3266 | 31,9481 | +2,0380 | 0,0451 | 4,86% | 92,1% |
| Quality-36pc | 2911 | 31,6094 | +1,6992 | 0,0579 | 5,56% | 89,8% |
| Q5_K_M-imx (stock) | 2849 | 32,1203 | +2,2101 | 0,0719 | 5,98% | 89,3% |
| Compact-33pc | 2685 | 32,0544 | +2,1443 | 0,0796 | 6,44% | 88,3% |
| Mini-30pc | 2456 | 32,1541 | +2,2440 | 0,1209 | 7,81% | 85,7% |
| IQ4_XS-imx (stock) | 2268 | 32,6725 | +2,7624 | 0,1971 | 9,76% | 82,2% |
| Nano-27pc | 2231 | 33,0817 | +3,1716 | 0,1746 | 9,42% | 82,7% |
| Pico-24pc | 2004 | 34,8452 | +4,9350 | 0,2915 | 11,87% | 76,4% |
| IQ3_M-imx (stock) | 1985 | 33,2823 | +3,3722 | 0,4923 | 15,06% | 71,5% |
| Femto-21pc | 1769 | 33,8955 | +3,9854 | 0,5085 | 15,42% | 68,6% |

Rendimiento de decodificacion especulativa:

| Objetivo | Draft | Modulo | KV q8_0 | KV q5_1 |
|---|---|---|---:|---:|
| Precision-42pc | oficial | 560 MiB | 46,0 t/s · x1,98 | 44,0 t/s · x2,63 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: desde ~1,8 GB (Femto-21pc) hasta ~4,2 GB (Q8_0); Precision-42pc requiere ~3,4 GB.
- Draft DSpark: ~560 MiB adicionales.
- GPU recomendadas: la medicion oficial se hizo en RTX 4060 de 8 GB; caben en cualquier GPU consumer con 4-6 GB o mas (GTX 1660, RTX 3060, RTX 4060, etc.). Para mayor throughput, A100 o H100 no son necesarias dado el tamano.
- Cabe en GPU consumer: si, en todas las variantes.
- Opciones de despliegue: llama.cpp (llama-server, llama-cli); compatible con el ecosistema gguf-py y con endpoints compatibles. No se mencionan vLLM, TGI ni Ollama en la informacion proporcionada.
- Latencia y throughput: 46,0 t/s con KV q8_0 (x1,98) y 44,0 t/s con KV q5_1 (x2,63) en RTX 4060 8 GB usando Precision-42pc mas draft DSpark.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---:|---|---|---|
| Nanbeige4.2-3B-DSpark-Paretrix (esta ficha) | ~4,17B | no disponible | GGUF | Apache 2.0 | 13 niveles Paretrix, draft DSpark |
| Nanbeige4.2-3B (base) | ~4,17B | no disponible | safetensors | Apache 2.0 | Modelo original sin cuantizar |
| Nanbeige4.2-3B-DSpark (base) | ~4,17B | no disponible | safetensors | Apache 2.0 | Modelo base con draft oficial |

No se dispone de datos de benchmarks de tareas para comparar con otras familias (Qwen, Llama, Phi) en la informacion proporcionada. La comparativa se limita a las variantes del mismo modelo base.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al ser un modelo entrenado principalmente en ingles y chino, el rendimiento en castellano no esta garantizado.
- Riesgo de alucinacion: no cuantificado en la model card; los niveles de cuantizacion agresiva (Pico-24pc, Femto-21pc) degradan notablemente la fidelidad (KLD 0,29-0,51 y top-p 68-76%), lo que puede aumentar errores.
- Limitaciones de contexto: la evaluacion se realizo con un prefijo de 16.000 tokens; no se declara la longitud maxima de contexto del modelo base.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Nanbeige4.2-3B de forma independiente.
- Caveat para produccion: los niveles por debajo de Precision-42pc muestran caidas de calidad medibles; para uso critico se recomienda Precision-42pc o superior. Las metricas de velocidad se midieron en una unica GPU (RTX 4060 8 GB) y una build concreta de llama.cpp (13024), por lo que no son extrapolables directamente a otro hardware o versiones.
- El repositorio tiene 0 likes y fue creado en 2026; es una publicacion de terceros, no oficial de Nanbeige.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Soulfate24/Nanbeige4.2-3B-DSpark-Paretrix-GGUF
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.2-3B
- Draft DSpark: https://huggingface.co/Nanbeige/Nanbeige4.2-3B-DSpark
- Suite Paretrix: https://huggingface.co/Soulfate24/Paretrix_Quantization_Suite
- llama.cpp: https://github.com/ggml-org/llama.cpp
- PR de llama.cpp #31372: https://github.com/ggml-org/llama.cpp/pull/31372
