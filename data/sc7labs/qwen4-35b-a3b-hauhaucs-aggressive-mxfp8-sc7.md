# SC7Labs/Qwen4-35B-A3B-HauhauCS-Aggressive-MXFP8-SC7

## Resumen

Qwen4-35B-A3B-HauhauCS-Aggressive-MXFP8-SC7 es una cuantización MXFP8 de tipo preview publicada por SC7Labs sobre el modelo base HauhauCS/Qwen4-35B-A3B-Uncensored-HauhauCS-Aggressive-BF16, que a su vez deriva de Qwen/Qwen4-35B-A3B. Se trata de un modelo MoE (35B parámetros totales, 3B activos) con capacidades de visión y pipeline image-text-to-text, orientado a inferencia local en GPU NVIDIA Blackwell (SM120) de 16 GB. La cuantización emplea un esquema propio LS2 + HC8 + MXFP8-GPTQ para los expertos enrutados, con decodificación especulativa embebida DBlaze-V4 (dflash2) y MTP nativo.

El modelo conserva el comportamiento "uncensored" del modelo base, por lo que puede generar contenido dañino o seguir instrucciones que modelos con ajuste de seguridad rechazan. Se distribuye en un único contenedor de 61.743.785.806 bytes (57,503 GiB) verificado criptográficamente, y funciona sin parches sobre Basalt v0.12.0 sin modificar. Su relevancia actual reside en que permite ejecutar un MoE de 35B con visión y decodificación especulativa en una workstation de 16 GB VRAM, algo que los pesos BF16 no permiten.

Se trata de una release preview, no GA, probada en una sola workstation Linux con RTX 5070 Ti de 16 GB, Ryzen 9 9950X3D y 64 GiB de RAM. No se ha realizado ninguna evaluación de seguridad, sesgo o daño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer con mezcla de expertos), Basalt v2, con drafter especulativo DBlaze-V4 (dflash2) y MTP nativo |
| Parametros totales | 35B (según nomenclatura Qwen4-35B-A3B) |
| Parametros activos | 3B (según nomenclatura A3B) |
| Longitud de contexto | no disponible (las evaluaciones se hicieron a 4K y 16K, sin especificar el máximo del modelo) |
| Tipos de cuantizacion | MXFP8 propio: LS2 Q8_0 en tensores densos/PLE/MTP (263/263), LS2 hc8 en matrices (250/250), LS2 head_i8 (248.320/248.320 filas), SM120 CUDA MXFP8-GPTQ en expertos enrutados |
| Idiomas soportados | en (inglés únicamente, según metadatos) |
| Licencia | apache-2.0-hauhaucs-sc7labs-addendum (etiqueta "other") |
| Formato de pesos | Contenedor único Basalt v2 (57,503 GiB), tensores mapeados 1.466/1.466 con 0 sin mapear |

## Arquitectura y entrenamiento

El modelo es una cuantización post-entrenamiento estricta sobre el BF16 de HauhauCS, que deriva de Qwen4-35B-A3B. SC7Labs no realizó fine-tuning, merging ni edición de comportamiento: solo cuantizó los 263 tensores densos/PLE/MTP como LS2 Q8_0, 250 matrices como LS2 hc8, 248.320 filas de head_i8 y los expertos enrutados como MXFP8-GPTQ para SM120. Los 10.240 expertos enrutados fueron auditados sin NaN. El contenedor incluye 20 secciones con digests fijados y firma Ed25519 del upstream.

El entrenamiento del modelo base (Qwen4-35B-A3B y su variante uncensored de HauhauCS) no está documentado en la información disponible: no se conocen número de tokens, composición del dataset ni si hubo RLHF o DPO. Sí se documenta la innovación de la derivada: decodificación especulativa DBlaze-V4 embebida con drafter dflash2 (`--spec 32`), MTP nativo y visión dinámica. La fidelidad de la cuantización se midió con KL teacher-forced histórico: 2,50× menor KL que NVFP4 del mismo padre (0,02108 frente a 0,05270), pero frente a RTN MXFP8 convencional (0,02066) la diferencia (+0,000424, IC 95% [-0,000517, +0,001333]) no está resuelta estadísticamente.

## Capacidades

- Generación de texto y razonamiento con modo "thinking" (presupuesto de pensamiento declarado de hasta 12.272 tokens en las pruebas de 16K).
- Capacidades matemáticas: GSM8K, MATH-500, AIME 2024.
- Capacidades de visión: pipeline image-text-to-text y "dynamic Vision" mencionada en la model card.
- Razonamiento de conocimiento general y científico: MMLU-Pro (parcial), GPQA Diamond.
- Decodificación especulativa integrada (dflash2, `--spec 32`) y MTP nativo para acelerar la inferencia.
- Comportamiento "uncensored": sigue instrucciones que modelos con ajuste de seguridad rechazan (declarado explícitamente).
- Soporte de tool calling / function calling: no disponible en la información.
- Soporte de agentes multi-paso: parcialmente evidenciado por las pruebas de "long-context agent-session" mencionadas en BENCHMARKS.md, pero sin datos concretos.
- Multilingüe: solo inglés según metadatos.

## Casos de uso

- Investigación y evaluación de cuantizaciones: el modelo sirve para reproducir las mediciones de KL frente a NVFP4 y RTN MXFP8 del mismo padre, y para auditar el contenedor con verify_pack.py (verificación criptográfica de 20 secciones).
- Inferencia local con visión en workstation de 16 GB: un MoE de 35B activos 3B con visión y decodificación especulativa cabe en una RTX 5070 Ti Blackwell (SM120) gracias al cuantizado MXFP8.
- Razonamiento matemático en local: los resultados de 97,35% en GSM8K y 98,20% en MATH-500 (híbrido 16K) lo hacen viable para resolución de problemas paso a paso en entornos sin nube.
- Experimentación con decodificación especulativa: útil para medir el impacto de dflash2 con `--spec 32` sobre throughput (172,7 a 279,4 tok/s end-to-end según dataset en las pruebas a 4K).
- Estudio de comportamiento sin censura en investigación de seguridad: como caso control para comparar la tasa de rechazo frente a modelos ajustados, en entornos de investigación controlados y de adultos.
- Prototipado de pipelines image-text-to-text con Basalt v0.12.0 sin modificar: el contenedor arranca sin parches, lo que simplifica pruebas de integración.

## Benchmarks y rendimiento

Evaluación con EvalScope 1.16.0, `temperature=0`, `seed=42`, `batch_size=1`, `repeats=1`, Basalt v0.12.0 (`--kv int8 --drafter dflash2 --spec 32`), RTX 5070 Ti 16 GB + Ryzen 9 9950X3D + 64 GiB RAM:

| Dataset | Cobertura | Puntuacion 4K | tok/s salida (4K) | Puntuacion hibrida 16K |
|---|---|---:|---:|---:|
| GSM8K | Completa (1.319/1.319) | 97,35% (1284/1319) | 172,7 | 97,35% |
| MATH-500 | Completa (500/500) | 97,00% (485/500) | 240,6 | 98,20% (+1,20 pp) |
| AIME 2024 | Completa (30/30) | 70,00% (21/30) | 279,4 | 90,00% (+20,00 pp) |
| GPQA Diamond | Completa (198/198) | 84,85% (168/198) | 220,4 | 85,35% (+0,51 pp) |
| MMLU-Pro | Parcial (2.610/12.032) | 91,03% (2376/2610) | 204,3 | 91,88% (+0,84 pp) |

No hay comparativa con modelos similares en los datos proporcionados. Los tok/s son end-to-end (incluyen prompt y thinking) a temperatura 0 y prompt corto; MMLU-Pro cubre solo ciencias de la computación, matemáticas y parte de química (849/1.132; 9.422 preguntas no intentadas).

## Requisitos de hardware

- VRAM: el contenedor ocupa 57,503 GiB en disco; se ejecutó en una RTX 5070 Ti de 16 GB, por lo que el modelo se carga parcialmente o residiendo en RAM del sistema con 64 GiB.
- GPU recomendadas: NVIDIA Blackwell SM120 (probado en RTX 5070 Ti); el kernel MXFP8-GPTQ está orientado a SM120, por lo que otras arquitecturas no están verificadas.
- Otras GPU (A100, H100, RTX 4090): no verificadas con esta cuantización; el kernel MXFP8 específico de SM120 no está confirmado en ellas.
- Despliegue: Basalt v0.12.0 sin modificar (`--kv int8 --drafter dflash2 --spec 32`); no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Throughput medido: 172,7–279,4 tok/s de salida end-to-end en prompt corto, temperatura 0, en la workstation citada con cargas concurrentes en segundo plano.
- Latencia: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-HauhauCS-Aggressive-MXFP8-SC7 | 35B MoE / 3B activos | no disponible | apache-2.0-hauhaucs-sc7labs-addendum | Hugging Face (0 descargas, 0 likes) | Cuantización MXFP8 SM120, preview |
| HauhauCS/Qwen4-35B-A3B-Uncensored-HauhauCS-Aggressive-BF16 | 35B MoE / 3B activos | no disponible | no disponible | Hugging Face (modelo base) | Pesos BF16 sin cuantizar; requiere más VRAM |
| Qwen/Qwen4-35B-A3B | 35B MoE / 3B activos | no disponible | no disponible | Hugging Face (origen) | Modelo original de Qwen |
| nxtlvltech/Qwen4-35B-A3B-B-Line-DBlaze-V4 | 35B MoE / 3B activos | no disponible | no disponible | Hugging Face (modelo base) | Origen del drafter DBlaze-V4 |

Solo se comparan variantes del mismo árbol de modelos; no se dispone de alternativas externas similares en la información.

## Limitaciones y advertencias

- Release preview, no GA: probada en una única workstation Linux SM120 de 16 GB; no hay garantía de estabilidad en otros entornos.
- Comportamiento uncensored: puede producir contenido dañino, ofensivo o incorrecto y seguir instrucciones que otros modelos rechazan. No se realizó evaluación de seguridad, sesgo o daño.
- No apto para uso público sin salvaguardas del despliegador; destinado a investigación y experimentación por adultos responsables.
- Fidelidad a BF16 no demostrada: la KL frente a RTN MXFP8 convencional no está resuelta estadísticamente; no hay afirmación de paridad con BF16.
- Deriva de comportamiento detectada: mayor desplazamiento de KL en "chat" frente a build interna anterior (11/12 conversaciones, Holm p = 0,03174).
- Benchmarks incompletos: MMLU-Pro parcial (2.610/12.032), benchmarks estándar de código sin completar.
- Solo inglés; no hay cobertura documentada de otros idiomas.
- Restricción de licencia: licencia "other" con addendum SC7Labs (apache-2.0-hauhaucs-sc7labs-addendum); revisar términos antes de uso comercial.
- Específica de SM120 (Blackwell): el kernel MXFP8-GPTQ no está verificado en A100, H100 ni Ampere/Ada.
- Sin datos de contexto máximo ni de latencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SC7Labs/Qwen4-35B-A3B-HauhauCS-Aggressive-MXFP8-SC7
- Addendum de licencia: https://huggingface.co/SC7Labs/Qwen4-35B-A3B-HauhauCS-Aggressive-MXFP8-SC7/blob/main/SC7LABS-ADDENDUM.md
- Modelo base BF16: https://huggingface.co/HauhauCS/Qwen4-35B-A3B-Uncensored-HauhauCS-Aggressive-BF16/tree/4731480cd413a6bd17e54d05b8829dcf33a370bf
- Basalt v0.12.0: https://github.com/jesdga95/basalt/tree/d9dec2364a243bd201a44deaf15a6493f5c48374
- BENCHMARKS.md y KNOWN_LIMITATIONS.md: referenciados en la model card, sin URL directa en la información proporcionada.
- VERIFICATION.json y verify_pack.py: referenciados en la model card, sin URL directa en la información proporcionada.
