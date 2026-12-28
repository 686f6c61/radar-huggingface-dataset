# V3sr/Qwen4-35B-A3B-chonk-GGUF

## Resumen

Qwen4-35B-A3B-chonk-GGUF es una cuantización en formato GGUF del modelo Qwen/Qwen4-35B-A3B, un modelo de arquitectura MoE (mixture of experts) con capacidades de visión, publicado por el usuario V3sr el 21 de diciembre de 2026. El paquete está diseñado específicamente para ejecutar el modelo en GPU de gama de consumo con 16 o 24 GB de VRAM, usando el runtime chonk.cpp (fork de llama.cpp con soporte para decodificación especulativa DFlash2, MTP, tablas Engram y cuantización por imatrix).

El modelo resuelve el problema práctico de servir un MoE multimodal de gran tamaño en hardware limitado: separa la tabla de embeddings por capas (PLE) en RAM del sistema, mantiene el resto en VRAM con offload completo y combina cuantizaciones Q5_K_M o Q6_K con un archivo complementario de tabla Engram Q8_0 y un modelo borrador DFlash2 de 229 MiB para acelerar la decodificación.

El repositorio ocupa 81,3 GB e incluye pesos cuantizados, archivo de proyección multimodal (mmproj, 585,74 MiB), modelo borrador y un adaptador LoRA de rango 1 FP16. La licencia es Apache 2.0 y el pipeline es image-text-to-text. No se han publicado datos sobre idiomas soportados ni número de parámetros activos en la información disponible.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) de tipo transformer, con tabla PLE (per-layer embedding) y soporte de decodificación especulativa |
| Parametros totales | 35B segun el nombre del modelo y el modelo base; recuento sin verificar |
| Parametros activos | No disponible |
| Longitud de contexto | Hasta 16 384 tokens en las configuraciones recomendadas (8192 en la configuración de un slot con DFlash2) |
| Tipos de cuantizacion | GGUF: Q5_K_M-F16p (25,65 GiB), Q6_K-F16p (29,04 GiB), tabla Engram Q8_0 (20,27 GiB), borrador DFlash2 Q4_K_M (229,22 MiB), mmproj Q8_0 (585,74 MiB) |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp / chonk.cpp); incluye archivo `-00001-of-00002.gguf` y archivo `.gguf_file` para la tabla Engram |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 35 000 millones de parámetros nominales y capacidad de entrada image-text-to-text. La cuantización de V3sr mantiene las capas en precisión Q5_K_M o Q6_K con residuos en F16 (denotado `-F16p`), separa la tabla de embeddings por capas (PLE) a RAM del sistema mediante la opción `CHONK_QWEN4_HOST_PLE=1` y usa un archivo complementario Engram Q8_0 (`Qwen4-35B-A3B-engram-Q8_0.gguf_file`) que conserva la tabla de embeddings de 20,27 GiB fuera de la VRAM. El modelo base ha sido modificado con adaptadores LoRA de rango 1 FP16 (`qwen4_astra_wsp_v4.gguf`, 489,3 KiB) que mejoran la conformidad en tareas de instrucciones estrictas.

La innovación técnica principal es el uso de decodificación especulativa DFlash2 (modelo borrador de 229 MiB, KLD 0,0000, 100 % de paridad greedy frente a Q8_0) y MTP (multi-token prediction) para acelerar la generación, así como un modo de cuantización por imatrix que reduce la pérdida de calidad. Los datos de entrenamiento del modelo base no se detallan en la información disponible. El runtime chonk.cpp v2.0/v2.4.0 proporciona offload completo a GPU (`-ngl all`), mmap, FA (flash attention) y cache de prompt.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento en tareas de código, matemáticas y lógica (el autor documenta pruebas en Rust, latencia de colas y demostraciones de MST).
- Capacidad de visión: el paquete incluye proyección multimodal (`mmproj-Qwen4-35B-A3B-Q8_0.gguf`) para entradas image-text-to-text.
- Decodificación especulativa y MTP para acelerar la generación de tokens.
- Soporte de adaptadores LoRA durante la inferencia.
- Compatibilidad con endpoints HTTP mediante `llama-server` de chonk.cpp.
- Cuantizaciones optimizadas para GPU de 16 GB y 24 GB (etiquetas `16gb-gpu`, `24gb-gpu`).
- Almacenamiento de la tabla PLE en RAM del sistema (`CHONK_QWEN4_HOST_PLE=1`), recomendado con 64 GB de RAM.
- No se documenta soporte de tool calling, agentes multi-paso ni thinking mode en la información disponible.

## Casos de uso

- Servicio local de chat multimodal en una estación de trabajo con una RTX 3090 o GPU de 24 GB: el modelo puede gestionar conversaciones con contexto de hasta 8192 tokens usando el slot DFlash2 o hasta 16 384 tokens con cuatro slots y MTP, manteniendo la tabla Engram en RAM.
- Generación de código asistida en editor local: los benchmarks del autor muestran 220,20 tok/s en una función Python corta y 169,53 tok/s en código Rust nuevo, lo que lo hace viable para autocompletado y edición interactiva sobre una GPU consumer.
- Razonamiento matemático y demostraciones formales: el autor documenta una prueba de árbol de expansión mínima a 178,17 tok/s, con paridad bit-exacta frente a la referencia, útil para asistentes de reasoning local.
- Edición de código en pipelines: con 247,26 tok/s en edición de caché de Python, puede integrarse en flujos de refactorización o corrección asistida con baja latencia.
- Evaluación de modelos PDN (A/B) en investigación: dibuje un esquema de cuantización validado con KLD medido (Q5_K_M: 0,037270 ± 0,001893; Q6_K: 0,028761 ± 0,001770), útil para validar degradación de calidad al cuantizar.
- Experimentación con decodificación especulativa DFlash2/MTP en un entorno de laboratorio: el paquete incluye los artefactos para probar combinaciones de draft model, `--spec-type draft-dflash2` y `--spec-type draft-mtp`.
- Inferencia de entrada image-text-to-text en servidor local: con el archivo mmproj Q8_0 cargado, el modelo admite preguntas sobre imágenes; el autor registra HTTP 200 en 1,484 s en RTX 3090.

## Benchmarks y rendimiento

Evaluación de calidad de cuantización sobre WikiText 2 (8 × 512 tokens, corte KLD medio ≤ 0,050, referencia `Q8_0 + engram-Q8_0`):

| Archivo | Tamano | KLD medio vs Q8_0 | PPL | Acuerdo top-1 |
|---|---:|---:|---:|---:|
| `Qwen4-35B-A3B-Q5_K_M-F16p-00001-of-00002.gguf` | 25,65 GiB | 0,037270 ± 0,001893 | 6,9495 (base 7,0236) | 92,89 % |
| `Qwen4-35B-A3B-Q6_K-F16p-00001-of-00002.gguf` | 29,04 GiB | 0,028761 ± 0,001770 | 7,0386 (base 7,0236) | 93,68 % |

Archivos complementarios:

| Componente | Tamano | KLD | Comprobación |
|---|---:|---:|---|
| `dflash2-Qwen4-35B-A3B-Q4_K_M.gguf` | 229,22 MiB | 0,0000 | 100 % paridad greedy vs Q8_0 (411,15 MiB, −182 MiB VRAM) |
| `Qwen4-35B-A3B-engram-Q8_0.gguf_file` | 20,27 GiB | 0,0000 | 100,0 % top-1 |
| `mmproj-Qwen4-35B-A3B-Q8_0.gguf` | 585,74 MiB | — | ggml-org vision, offload GPU RTX 3090, `2f2ac13`, HTTP 200 en 1,484 s, 0 errores CUDA |
| `adapters/qwen4_astra_wsp_v4.gguf` | 489,3 KiB | 0,000205 | LoRA rango 1 FP16, 100,0 % top-1; conformidad estricta held-out 15/56 → 26/56, Terminal Bench estricto 1/20 → 15/20 |

Velocidad en RTX 3090 (24 GB VRAM, 64 GB DDR5, chonk.cpp v2.0, contexto 8192, 512 tokens generados, sin prompt caching; medido sobre Unsloth UD-IQ4_XS, no sobre los archivos Q5_K_M/Q6_K del repositorio):

| Prompt | Tokens de entrada | Decode (tok/s) | Borrador aceptado | Tiempo total | VRAM muestreada | Paridad |
|:---|---:|---:|---:|---:|---:|---|
| Rust interval tree | 17 | 169,53 | 300/844 | 3,183 s | 22 382 MiB | Match |
| Queue latency reasoning | 29 | 214,72 | 341/688 | 2,533 s | 22 416 MiB | Match |
| Minimum spanning tree proof | 25 | 178,17 | 306/820 | 3,914 s | 22 416 MiB | Match |
| Short Python function | 46 | 220,20 | 348/648 | 2,479 s | 22 434 MiB | Match |
| Media bruta (4 prompts) | — | 195,66 | 1295/3000 | 3,027 s media | 22 292 MiB (carga) | 4/4 bit exact |
| Edición Python separada | 616 | 247,26 | 369/568 | 2,500 s | 22 476 MiB | Match |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de tarea en la información disponible.

## Requisitos de hardware

- VRAM: el paquete está diseñado para ejecutarse en GPU de 24 GB (medido 22 382–22 476 MiB de VRAM muestreada con tabla PLE en RAM) y también etiquetado para GPU de 16 GB con cuantizaciones o configuraciones más agresivas, aunque los archivos Q5_K_M/Q6_K no están dimensionados para 16 GB completos.
- RAM del sistema: recomendada 64 GB para alojar la tabla Engram Q8_0 de 20,27 GiB con `CHONK_QWEN4_HOST_PLE=1`.
- GPU probada: RTX 3090 (24 GB). No se documentan pruebas en A100, H100 o RTX 4090, aunque deberían ser viables en principio.
- Despliegue: chonk.cpp (`chonk_launch.py` y `llama-server`), con soporte para `llama.cpp`, `--spec-type draft-dflash2`, `--spec-type draft-mtp`, offload completo, FA, mmap y cache de prompt.
- Latencia y throughput: 169–247 tok/s decode (dependiente de tarea) en RTX 3090 con DFlash2; 195,66 tok/s media en prompts noveles; la generación de 512 tokens toma 2,48–3,91 s por ejecución.
- Carga inicial: 22 292 MiB de VRAM muestreada y HTTP 200 en 1,484 s para la proyección multimodal en RTX 3090.
- No cabe en CPU pura: la arquitectura asume offload GPU completo, con la PLE como única porción en RAM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Qwen4-35B-A3B-chonk-GGUF (este) | 35B MoE | hasta 16 384 | PPL WikiText 6,95 (Q5_K_M) / 7,04 (Q6_K); 169–247 tok/s RTX 3090 | Apache 2.0 | GGUF en HF |
| Unsloth Qwen4-35B-A3B-GGUF | 35B MoE | no disponible | no disponible en la información dada | Apache 2.0 (heredada del base) | GGUF en HF |
| Qwen/Qwen4-35B-A3B (base, sin cuantizar) | 35B MoE | no disponible | referencia PPL 7,0236 en WikiText 2 | Apache 2.0 | HF |

No se dispone de benchmarks comparables con modelos de otros proveedores en la información proporcionada.

## Limitaciones y advertencias

- La información del modelo base (idiomas, número de parámetros activos, contexto oficial, benchmarks MMLU/HumanEval/GSM8K) no está disponible; la ficha se apoya en el nombre y en los archivos publicados.
- El recuento de parámetros de 35B no está verificado por el autor (aviso explícito en la metadata de HF).
- Los benchmarks de velocidad se midieron sobre Unsloth UD-IQ4_XS, no sobre los archivos Q5_K_M ni Q6_K del repositorio; no se puede asumir la misma velocidad para los pesos publicados.
- La separación de la PLE en RAM exige 64 GB de RAM del sistema y configuración específica (`CHONK_QWEN4_HOST_PLE=1`, `-ot 'per_layer_token_embd=CPU,token_embd.weight=CUDA0'`); errores en estos parámetros provocan caídas o resultados incorrectos.
- El runtime chonk.cpp es un fork de terceros: la compatibilidad con `llama.cpp` upstream y con versiones oficiales no está garantizada, y el paquete requiere archivos complementarios (`.gguf_file`, mmproj, draft) para funcionar plenamente.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y sus datos de entrenamiento no se detallan en la información disponible.
- Los datos de velocidad y calidad proceden de un único autor y un único hardware (RTX 3090 con 64 GB DDR5); no hay replicación independiente documentada.
- Riesgo de alucinación estándar de los modelos de lenguaje conversacionales; no se documentan mecanismos de mitigación.
- Los adaptadores LoRA (`qwen4_astra_wsp_v4.gguf`) tienen efecto específico sobre conformidad estricta; su uso no está integrado por defecto.
- El repositorio ocupa 81,3 GB, de los cuales buena parte son archivos complementarios; la descarga completa es costosa.

## Enlaces

- Hugging Face: https://huggingface.co/V3sr/Qwen4-35B-A3B-chonk-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantización alternativa del mismo base: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Repositorio chonk.cpp (releases v2.4.0): https://github.com/V3sr/chonk.cpp/releases
- Discusiones del proyecto: https://github.com/V3sr/chonk.cpp/discussions/18
- Colección completa de packs del autor: https://huggingface.co/collections/V3sr/chonkcpp-verified-single-gpu-moe-packs-6b2c3c4862fe30a887bae8be
