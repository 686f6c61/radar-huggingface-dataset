# Trecto/Qwen4-35B-A3B-BCQ

## Resumen

Qwen4-35B-A3B-BCQ es un empaquetado cuantizado del modelo base Qwen4-35B-A3B, publicado por el usuario Trecto en Hugging Face. No se trata de un modelo nuevo: es una conversión de pesos a BCQ (BC-250-native Quantization), un formato orientado a hardware AMD RDNA2 con memoria unificada, en concreto la placa AMD BC-250 (RADV GFX1013, 40 CUs, 15,34 GiB de memoria unificada). El objetivo es ejecutar el modelo completo dentro de esa memoria mediante el runtime PreonStar (`p36`).

El modelo base es un transformer híbrido MoE con 40 capas que alternan GatedDeltaNet y Qwen Sparse Attention, 256 expertos enrutados, hyper-connections de 4 flujos y una tabla PLE de n-gramas de 160 millones de filas. Los metadatos del Hub indican 20.480.458.752 parámetros de pesos completos y un repositorio de 62,0 GB, mientras que el empaquetado BCQ ocupa 11,81 GiB de pesos residentes en GPU más 10,13 GiB de tabla PLE en host-mmap.

La relevancia de esta ficha es acotada: la versión v3.0 del paquete reduce el `lm_head` de 492,6 MiB a 322,0 MiB mediante un esquema de filas calientes en `q8r` y filas frías en `nf4b`, manteniendo el KL frente al profesor BF16 en 0,0655 y elevando el rendimiento de decodificación de 90,1 a 94,2 t/s (MTP desactivado, 2K). Es un artefacto muy específico de una placa y un runtime concretos, no un modelo de propósito general para despliegue estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE: 40 capas con GatedDeltaNet + Qwen Sparse Attention, 256 expertos enrutados, hyper-connections de 4 flujos, tabla PLE de n-gramas de 160M filas |
| Parametros totales | 20.480.458.752 (metadatos del Hub); el nombre del modelo indica 35B-A3B |
| Parametros activos | No disponible (el nombre sugiere ~3B activos, sin confirmación en la model card) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BCQ v3.0: expertos en mezcla de niveles `pv2`, `pv25`, `pv3`, `nf4b` con presupuesto de 2,670 bpw; escalas de grupo u8 + super-escala f16 por fila; `lm_head` con filas calientes `q8r` (72.700 filas) y frías `nf4b` (175.620 filas); tronco y cabeza con escalas fp16; tabla PLE opcional en Q8_0 |
| Idiomas soportados | en, zh, pt, es, ja, ko, ru, ar (etiquetas de la model card); el campo `language` del Hub solo lista en y zh |
| Licencia | apache-2.0 |
| Formato de pesos | BCQ v3.0 (formato nativo de GPU para AMD RDNA2/Vulkan), no safetensors ni GGUF estándar; requiere runtime PreonStar `p36` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura híbrida de 40 capas que combina GatedDeltaNet con Qwen Sparse Attention, 256 expertos enrutados y hyper-connections de 4 flujos, además de una tabla PLE de n-gramas con 160 millones de filas. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La innovación técnica de este paquete es el formato BCQ v3.0, que reorganiza el `lm_head` de 248.320 filas según la frecuencia con la que el modelo predice cada token. Las 72.700 filas calientes (29,3 %) se mantienen en `q8r` de forma bit-idéntica a v2.0: 28.456 filas que concentran el 99,5 % de la masa de probabilidad del profesor en eval6 (inglés y código) más 44.244 filas que cubren el 99,5 % de la masa en un conjunto de calibración de Wikipedia en 20 idiomas. Las 175.620 filas frías pasan a `nf4b` con niveles NF4, una escala f16 por cada 128 pesos y búsqueda de recorte por grupo. El mapa `lm_head_perm` (U32, 0,95 MiB) reconstruye el orden del vocabulario en tiempo de ejecución. Los expertos mantienen un presupuesto de 2,670 bpw con escalas de grupo u8 y super-escala f16 por fila, lo que en v2.0 permitió recuperar 180,0 MiB de metadatos y reinvertirlos en pesos.

## Capacidades

- Generación de texto y modelado de lenguaje en el modelo base.
- Razonamiento y matemáticas: no hay datos específicos en la información disponible.
- Generación de código: el conjunto de evaluación eval6 incluye inglés y código, con un 92,81 % de top-1 y un 99,75 % de top-5 frente al profesor BF16.
- Soporte multilingüe: la model card cita calibración en 20 idiomas y evalúa pt, es, zh, ja, ru, ar y ko con un KL agregado de 0,0021 frente a v2.0 y una concordancia top-1 del 99,2 %.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Cabeza MTP (multi-token prediction) incluida en el paquete, que eleva la decodificación de 94,2 a 143,6 t/s a 2K.
- Etiquetas think: no mencionadas en la información disponible.
- Visión y audio: no disponibles; el paquete cubre únicamente el modelo de texto.

## Casos de uso

- Inferencia local en placa AMD BC-250: el paquete está diseñado para cargar 11,81 GiB de pesos residentes en GPU más 10,13 GiB de tabla PLE en host-mmap dentro de los 15,34 GiB de memoria unificada de la placa, lo que permite ejecutar un modelo de 20,5B parámetros en hardware de gama baja dedicado.
- Experimentación con cuantización extrema en MoE: el presupuesto de 2,670 bpw con mezcla de niveles `pv2`/`pv25`/`pv3`/`nf4b` sirve como referencia reproducible para investigar el impacto de la cuantización por experto en modelos de mezcla de expertos.
- Evaluación de esquemas de cabeza de salida adaptativos: el reparto caliente/frío del `lm_head` con `lm_head_perm` es un caso de estudio para reducir el coste de la capa de salida sin degradar el KL frente al profesor.
- Despliegue multilingüe en entornos con memoria muy limitada: las filas multilingües añadidas en v3.0 reducen el KL en pt, es, zh, ja, ru, ar y ko de 0,0093 a 0,0021, lo que hace viable el uso en esos idiomas con el mismo presupuesto de memoria.
- Generación de código asistida en local: el 92,81 % de top-1 en eval6 (inglés y código) permite usar el modelo como asistente de código en un equipo con BC-250 sin depender de la nube.
- Reproducción de benchmarks de cuantización: los scripts `tests/eval6/ml/` y `gguf-tools/bcq_pack_head_bucket.py` permiten reconstruir la cabeza con distintos umbrales `--extra-hot` y comparar curvas de KL frente a tamaño.
- Integración en pipelines de inferencia con decodificación especulativa: la cabeza MTP incluida permite pasar de 94,2 a 143,6 t/s a 2K en el mismo binario, útil para servicios de generación interactiva.

## Benchmarks y rendimiento

Calidad frente al profesor BF16 (eval6, tokens de turno de asistente, top-4096, runtime `p36`):

| Metrica | v2.0 | v3.0 |
|---|---:|---:|
| KL de asistente en eval6 | 0,0655 | 0,0655 (IC 95 % pareado de la diferencia [−0,0001, 0,0000]) |
| Top-1 en eval6 | 92,81 % | 92,81 % |
| Top-5 en eval6 | 99,75 % | 99,75 % |
| KL en 7 idiomas frente a v2.0 | — | 0,0021 (concordancia top-1 99,2 %) |

KL multilingüe frente a v2.0 en artículos de Wikipedia no vistos:

| Conjunto caliente | pt | es | zh | ja | ru | ar | ko | total |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Solo inglés | 0,0061 | 0,0063 | 0,0096 | 0,0105 | 0,0066 | 0,0148 | 0,0115 | 0,0093 |
| v3.0 | 0,0014 | 0,0010 | 0,0035 | 0,0017 | 0,0015 | 0,0018 | 0,0038 | 0,0021 |

Rendimiento en AMD BC-250 con 15,34 GiB UMA (`p36-bench`, 2026-12-10, PreonStar `dc0b08f`, 3 repeticiones intercaladas):

| Metrica | v2.0 | v3.0 |
|---|---:|---:|
| Decodificación, MTP desactivado, 2K | 90,1 t/s | 94,2 t/s (+4,5 %) |
| Decodificación, MTP activado, 2K | 133,4 t/s | 143,6 t/s (+7,7 %) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 11,81 GiB de pesos residentes en GPU (11,80 GiB en carga) más 10,13 GiB de tabla PLE en host-mmap; el total excede la memoria unificada de 15,34 GiB de la BC-250 solo si la tabla PLE no se mantiene en host.
- GPU objetivo: AMD BC-250 (RDNA2, RADV GFX1013, 40 CUs, 15,34 GiB UMA). No hay datos de funcionamiento en A100, H100 ni RTX 4090.
- GPU de consumo: no hay información sobre compatibilidad con GPUs de consumo; el formato BCQ es nativo de RDNA2/Vulkan y el runtime PreonStar está orientado a BC-250.
- Opciones de despliegue: únicamente PreonStar (`p36`) con commit `4882b3d` o posterior (etiqueta `bcq-v3.0`). Los binarios anteriores rechazan la carga con el error `p36: BCQ: shape mismatch for lm_head.weight`. Para runtimes antiguos existen las revisiones `v2.0` (requiere `68b1aca`+) y `v1.0` (carga en cualquier versión). No se menciona soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 94,2 t/s con MTP desactivado y 143,6 t/s con MTP activado, ambos a 2K de contexto en BC-250.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-BCQ (v3.0) | 20.480.458.752 (metadatos Hub) | No disponible | KL 0,0655 en eval6; 94,2 / 143,6 t/s en BC-250 | apache-2.0 | Hugging Face, requiere PreonStar `p36` |
| Qwen4-35B-A3B (base) | No disponible | No disponible | Profesor BF16 de referencia | No disponible en la información | Hugging Face (Qwen/Qwen4-35B-A3B) |
| Qwen4-35B-A3B-BCQ v2.0 | Igual que v3.0 | No disponible | KL 0,0655; 90,1 / 133,4 t/s | apache-2.0 | Revisión `v2.0` del mismo repo |
| Qwen4-35B-A3B-BCQ v1.0 | Igual que v3.0 | No disponible | KL 0,0685 en runtime `p36` | apache-2.0 | Revisión `v1.0` del mismo repo |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Dependencia dura de runtime: el paquete v3.0 solo carga en PreonStar `p36` commit `4882b3d` o posterior; no es utilizable en vLLM, llama.cpp, Ollama ni TGI.
- Dependencia de hardware: el formato BCQ está diseñado para AMD BC-250 (RDNA2, Vulkan, UMA); no hay evidencia de funcionamiento en otras GPUs.
- La tabla PLE de n-gramas ocupa 10,13 GiB en host-mmap, por lo que el consumo total de memoria del sistema supera ampliamente los 11,81 GiB de pesos en GPU.
- La cuantización a 2,670 bpw introduce un KL de 0,0655 frente al profesor BF16 en eval6; no es una réplica exacta del modelo base.
- El conjunto caliente del `lm_head` se calibró con eval6 (inglés y código) y Wikipedia multilingüe; el rendimiento en dominios o idiomas fuera de esa calibración no está medido.
- El corte multilingüe del 99,9 % se descartó: quedarían 82K filas adicionales en 8 bits (−134 MiB en lugar de −171) por una mejora estimada de −0,002 KL en zh/ko, que no se aplicó.
- Los campos de idioma del Hub (en, zh) no coinciden con las etiquetas de la model card (en, zh, pt, es, ja, ko, ru, ar); conviene verificar el soporte real por idioma.
- No hay información sobre sesgos, riesgo de alucinación, tool calling, agentes ni longitud de contexto.
- La licencia apache-2.0 permite uso comercial, pero las restricciones prácticas vienen impuestas por el runtime y el hardware objetivo.
- El modelo tiene 166 descargas y 0 likes en el momento de la consulta; es un artefacto de nicho con poca validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/Trecto/Qwen4-35B-A3B-BCQ
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Runtime PreonStar: https://github.com/Trecto34/PreonStar
- Formato BCQ: https://github.com/Trecto34/bcq-quant
- Documentación de hardware BC-250: https://github.com/Trecto34/PreonStar/blob/main/docs/hardware/bc250.md
