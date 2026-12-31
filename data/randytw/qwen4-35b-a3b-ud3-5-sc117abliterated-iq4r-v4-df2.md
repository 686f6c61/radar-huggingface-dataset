# RandyTW/Qwen4-35B-A3B-UD3.5-SC117Abliterated-IQ4R-V4-DF2

## Resumen

Qwen4-35B-A3B-UD3.5-SC117Abliterated-IQ4R-V4-DF2 es un contenedor cuantizado en formato Radiance (`.rad`) del modelo Qwen4-35B-A3B, un modelo MoE multimodal (image-text-to-text) desarrollado por Qwen. La build ha sido creada por el usuario RandyTW y combina cuatro componentes en un único archivo de 43,20 GiB: el trunk con abliteración P3 de SC117, los expertos enrutados cuantizados con códigos trellis IQ4R-V4, la torre de visión original en bf16 y el drafter DFlash2 de RadixArk para decodificación especulativa.

El modelo resuelve el problema de ejecutar un MoE multimodal de 35.000 millones de parámetros totales en hardware de consumo, con una asignación de bits por capa inspirada en la receta UD-Q4_K_XL de Unsloth (4, 5 y 6 bits en expertos según capa y proyección) y con la "abliteración" aplicada para reducir los rechazos del modelo. Es relevante ahora porque combina cuantización agresiva, decodificación especulativa y una torre de visión funcional en un único contenedor para el runtime Radiance, orientado a GPUs RDNA3.

La información pública sobre el modelo es muy escasa (0 descargas y 0 likes en el momento de la consulta) y la model card no documenta contexto, benchmarks ni datos de entrenamiento del modelo base. Se indica "no disponible" en todo lo que no consta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con atención lineal (mencionada como "linear-attn"), atención QSA, hiper-conexiones y torre de visión (no se detalla más) |
| Parametros totales | 35B (según nombre del base_model Qwen4-35B-A3B) |
| Parametros activos | A3B (3B activos, según nombre del base_model) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQR trellis u4/u5/u6 (GPTQ, tcq_code=mad, FWHT-128, act-order) en expertos enrutados; int8 rotado con escala bf16 cada 128 en atención, head y shared expert; FP8 E4M3 en mixers y tabla PLE; bf16 en embeddings, router, normas y torre de visión; int8 rotado + cabeza draft de 2 bits en el drafter |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | Contenedor Radiance `.rad` (46.388.150.272 bytes, 43,20 GiB, SHA-256 `5ccfd9e84f7e3a14126818a54b6fad87818aece50c3f413506d4395bec36468c`) |

## Arquitectura y entrenamiento

La arquitectura base es el MoE Qwen4-35B-A3B: 35.000 millones de parámetros totales con 3.000 millones activos por token, módulos de atención lineal y de atención con indexador QSA, hiper-conexiones y una torre de visión para entrada imagen-texto. No se disponen de datos sobre la arquitectura interna detallada, el número de expertos por capa ni los tokens de entrenamiento del modelo original.

Sobre el modelo base se aplicó la abliteración P3 de SC117 (LoRA de rango 2, alpha 2, escala 1) que edita 78 pesos escritores del residual stream en las capas 8 a 33. El adapter se fusionó una única vez en los pesos BF16 oficiales (revisión `c93e56b8...` de Qwen/Qwen4-35B-A3B). La cuantización se realizó con el cuantizador trellis GPTQ de Radiance 2.13.0, calibrado con 16.384 tokens de HuggingFaceH4/no_robots (64 conversaciones × 256 tokens). Cada uno de los 40 capas tiene sus expertos enrutados convertidos con asignación variable: gate/up en u4 (capas 0–23) y u5 (24–39); down en u5 (capas 0–15) y u6 (16–39). La tabla PLE n-gram (160M × 128) se almacena en FP8 E4M3 con escala fija `8,72802734375e-3`. Ningún peso cayó a round-to-nearest. El contenedor incluye 21.685 pesos, 43,11 GiB de datos de pesos, la torre de visión completa en bf16 (333 tensores) y el drafter DFlash2 para decodificación especulativa.

## Capacidades

- Generación de texto en inglés y chino (únicos idiomas soportados).
- Capacidad multimodal image-text-to-text mediante la torre de visión original en bf16.
- Razonamiento y generación de contenido sin las restricciones habituales del modelo base (abliterated/uncensored).
- Decodificación especulativa integrada vía el drafter DFlash2 de RadixArk para reducir latencia.
- Inferencia optimizada para GPUs RDNA3 mediante el runtime Radiance.
- Formato de contenedor único que agrupa trunk, expertos, tabla PLE, torre de visión y drafter.
- No se documenta soporte de tool calling, function calling, modo thinking, agentes o audio en la información disponible.

## Casos de uso

- **Generación de texto en inglés y chino con baja latencia**: el drafter DFlash2 integrado permite decodificación especulativa, útil para servir un MoE de 35B con 3B activos en GPUs RDNA3 donde la latencia por token es crítica.
- **Análisis de imágenes en entornos de escritorio o estación de trabajo**: la torre de visión en bf16 permite consultas imagen-texto (descripción, extracción de información visual) desde un único contenedor en una GPU de consumo AMD.
- **Investigación sobre modelos abliterated**: el modelo conserva la edición P3 de SC117 en las capas 8–33, lo que lo hace adecuado para estudiar el impacto de la abliteración en tareas sensibles y comparar frente al original.
- **Prototipado de asistentes sin filtros restrictivos**: para proyectos de investigación que requieran respuestas sin negativas sistemáticas sobre temas delicados, con la salvedad de la licencia Apache-2.0 y la responsabilidad derivada.
- **Evaluación de cuantizadores IQR trellis**: como referencia para comparar la asignación u4/u5/u6 por capa frente a GGUF K-quants o a la receta UD-Q4_K_XL de Unsloth en un mismo corpus de calibración.
- **Pipelines de image-text-to-text con runtime Radiance**: al ser un contenedor `.rad` autocontenido, simplifica el despliegue en flujos que ya usan `radiance` en lugar de convertir por separado a GGUF, safetensors o vLLM.
- **Benchmarking de hardware RDNA3**: la combinación de cuantización mixta, FP8 y decodificación especulativa lo convierte en una referencia práctica para medir throughput en GPUs AMD de vanguardia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el contenedor ocupa 43,20 GiB en disco (43,11 GiB de datos de pesos); la inferencia completa requiere aproximadamente esa cantidad de VRAM más overhead de contexto, estimándose entorno a 44–48 GiB.
- GPU recomendadas: GPUs con 48 GiB o más de VRAM (por ejemplo, A6000, L40, W6800/Radeon PRO W7900 con 48 GiB). No se detalla el modelo concreto probado por el autor más allá de la orientación a RDNA3.
- No cabe en GPUs consumer de 24 GiB (RTX 4090, RTX 3090) ni en RDNA3 consumer de 16–24 GiB; sería necesario particionar o reducir cuantización.
- Opciones de despliegue: runtime Radiance (`radiance`) exclusivamente, al tratarse de un contenedor `.rad`. No se mencionan exportaciones a GGUF, vLLM, TGI, Ollama ni llama.cpp.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| RandyTW/Qwen4-35B-A3B-UD3.5-SC117Abliterated-IQ4R-V4-DF2 | 35B totales / 3B activos | no disponible | `.rad` | Apache-2.0 | Abliteration P3, expertos u4/u5/u6, drafter DFlash2, torre de visión bf16 |
| Qwen/Qwen4-35B-A3B (base) | 35B / 3B | no disponible | safetensors bf16 | Apache-2.0 | Pesos originales, sin abliterar, sin cuantizar |
| SC117/Qwen4-35B-A3B-abliterated-UD-GGUF | 35B / 3B | no disponible | GGUF | Apache-2.0 | Abliteración P3 en GGUF; referencia de la abliteration empleada |
| unsloth/Qwen4-35B-A3B-GGUF | 35B / 3B | no disponible | GGUF | Apache-2.0 | Dinámico UD-Q4_K_XL; solo se usaron sus cabeceras como referencia de asignación de bits |
| RadixArk/Qwen4-35B-A3B-Dflash2 | — | no disponible | no disponible | Apache-2.0 | Drafter de la decodificación especulativa integrada |

## Limitaciones y advertencias

- El modelo es una build no oficial e independiente: el sufijo "SC117Abliterated" indica la procedencia de la abliteración, no que sea un release de SC117, Unsloth, Qwen, RadixArk ni de los autores de Radiance.
- La abliteración elimina barreras de rechazo en el modelo, por lo que puede generar contenido sensible sin filtros; requiere supervisión en producción.
- Solo soporta inglés y chino; no hay garantías en otros idiomas.
- La calibración se realizó con solo 16.384 tokens de no_robots, lo que puede no representar dominios técnicos, código o dominios especializados.
- La tabla PLE se sirve únicamente en FP8 E4M3 o bf16 en Radiance; no es compatible con formatos GGUF estándar ni con otros runtimes.
- El formato `.rad` restringe el despliegue al runtime Radiance 2.13.0; no hay exportación a vLLM, TGI, Ollama ni llama.cpp documentada.
- Requiere VRAM superior a 43 GiB, lo que excluye GPUs consumer habituales.
- No se han publicado benchmarks ni protocolo de evaluación.
- Existe riesgo de alucinación propio de los modelos MoE cuantizados y de la eliminación de barreras de rechazo.
- Aunque la licencia es Apache-2.0, los componentes derivados (abliteration P3, drafter DFlash2, cuantización IQR) proceden de terceros y deben verificarse sus avisos de licencia al redistribuir.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RandyTW/Qwen4-35B-A3B-UD3.5-SC117Abliterated-IQ4R-V4-DF2
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Abliteración SC117: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
- Referencia de asignación de bits (Unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Runtime Radiance: https://codeberg.org/StillDeadcode/radiance
- Dataset de calibración: https://huggingface.co/datasets/HuggingFaceH4/no_robots
