# Tanju42/Muse-Glimmer-1.5-30B-Basalt

## Resumen

Muse-Glimmer-1.5-30B-Basalt es un paquete de cuantizaciones en formato `.basalt` del modelo base `meta-models/Muse-Glimmer-1.5-30B` (desarrollado por Meta Superintelligence Labs), publicado por el usuario Tanju42. El modelo subyacente es un transformer de 30 000 millones de parametros con soporte de vision y una ventana de contexto de 262 144 tokens, disenado para inferencia local en GPU de consumo o estaciones de trabajo con VRAM limitada.

El repositorio ofrece tres packs: `UD-Q6_K_XL` (recomendado para una sola GPU de 32 GB), `q6head` (mas contexto disponible) y `Q8_0` (calidad de referencia, requiere dos GPUs). El pack principal reproduce casi exactamente las salidas del modelo BF16 (KLD 0.00236, top-1 98.55 % sobre 410 conversaciones), decodifica a ~125 tok/s con el decodificador especulativo DFlash2 incluido y ajusta dinamicamente el contexto al VRAM libre. Es relevante porque demuestra que una cuantizacion hibrida Q8_0/Q6_K permite ejecutar un modelo de 30B con contexto de cientos de miles de tokens en una unica tarjeta de 32 GB sin perdida medible de calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Muse-Glimmer 1.5 30B) con torre de vision y decodificador especulativo DFlash2 (5 capas, ventanas de 16 tokens) |
| Parametros totales | 30 000 millones (30B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262 144 tokens (maximo); ajuste dinamico segun VRAM: 176 128 tokens con 1 slot y 536 576 con parches de reclamacion |
| Tipos de cuantizacion | Mixta Q8_0 (265 tensores) + Q6_K (153 tensores); Q8_0 completa; Q6_K en cabeza de salida |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.basalt` (packs propietarios del motor Basalt; no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo base es un transformer de 30B con torre de vision integrada, publicado por Meta Superintelligence Labs bajo licencia Apache-2.0. Los pesos de texto de estos packs son cuantizaciones derivadas: las decisiones de cuantizacion provienen del GGUF UD-Q6_K_XL de Unsloth (y del Q8_0 GGUF), mientras que los pesos de partida son la publicacion BF16 de Meta. La torre de vision y el decodificador especulativo DFlash2 se toman de la publicacion NVFP4 de Meta y son identicos byte a byte a los originales.

Los packs incluyen tres componentes separados: pesos de texto cuantizados, torre de vision y decodificador especulativo DFlash2 (5 capas, ventanas de 16 tokens). La cuantizacion mixta del pack recomendado combina Q8_0 para 265 tensores con Q6_K para 153, con cabeza de salida en Q8_0 derivada del BF16. No se han publicado detalles sobre el dataset de entrenamiento, el numero de tokens ni si se aplicaron tecnicas de RLHF o DPO; el imatrix de calibracion utilizado por Unsloth es privado y no reproducible.

## Capacidades

- Generacion de texto autoregresiva con ventana de contexto de hasta 262 144 tokens (reducida dinamicamente segun VRAM disponible).
- Procesamiento de imagenes mediante la torre de vision incluida en los packs.
- Decodificacion especulativa acelerada mediante DFlash2, con ventanas de 16 tokens y 5 capas.
- Inferencia local en una unica GPU de 32 GB con el pack UD-Q6_K_XL.
- Soporte de multiples sesiones concurrentes mediante slots (`--max-running`), con contexto ajustado por slot.
- Compatibilidad con el motor Basalt, que expone endpoints `/health` y `/v1/models` compatibles con la API de OpenAI.
- Capacidades de codigo y tareas de opcion multiple verificadas en la evaluacion emparejada del autor (sin diferencias estadisticamente significativas frente a la publicacion NVFP4 de Meta).
- No se documentan capacidades de tool calling, agentes, audio ni modo de razonamiento explicito.

## Casos de uso

- Asistente de codigo local: el pack UD-Q6_K_XL decodifica a ~125 tok/s en una GPU de 32 GB con calidad casi identica a BF16, adecuado para autocompletado y generacion de codigo en entornos sin acceso a la nube.
- Analisis de documentos extensos: con 176 128 tokens de contexto en una sola sesion (o 536 576 con los parches de reclamacion), el modelo puede procesar libros completos, expedientes o bases de codigo sin trocear.
- Procesamiento multimodal de imagenes: la torre de vision incluida permite describir, clasificar o extraer informacion de imagenes dentro de un pipeline local.
- Evaluacion comparativa de cuantizaciones: los tres packs (Q6_K_XL, q6head, Q8_0) permiten medir el compromiso entre fidelidad (KLD 0.0014 en Q8_0 frente a 0.00236 en Q6_K_XL), consumo de VRAM y contexto disponible en el mismo hardware.
- Despliegue en estaciones de trabajo con dos GPUs: el pack Q8_0 (30.95 GiB, KLD 0.0014, top-1 98.9 %) ofrece la maxima fidelidad cuando se dispone de dos tarjetas.
- Servicio multiusuario con slots: configurando `--max-running 4` u 8, el motor reparte el contexto entre sesiones (77 824 o 76 800 tokens por slot en Q6_K_XL) para atender varias peticiones concurrentes.
- Investigacion sobre decodificacion especulativa: el decodificador DFlash2 incluido permite estudiar aceleracion de inferencia y comparar configuraciones con `--spec 0` (sin drafter) frente a `--spec` activo.

## Benchmarks y rendimiento

| Metrica | UD-Q6_K_XL | Q6_K_XL-q6head | Q8_0 | BF16 (referencia) |
|---|---|---|---|---|
| KLD frente a BF16 | 0.00236 | +3 % sobre Q6_K_XL | 0.0014 | 0 |
| Top-1 frente a BF16 | 98.55 % | no disponible | 98.9 % | 100 % |
| Tamano en disco | 28.15 GiB | 27.85 GiB | 30.95 GiB | no disponible |
| Decodificacion | ~125 tok/s | no disponible | no disponible | no disponible |
| Contexto ajustado (1 slot) | 176 128 | 222 208 | no disponible | no disponible |
| Contexto ajustado (4 slots) | 77 824 | 122 880 | no disponible | no disponible |

La evaluacion emparejada del autor sobre tareas reales de codigo y opcion multiple encontro que Q6_K_XL y la publicacion NVFP4 de Meta son estadisticamente indistinguibles, pese a una diferencia de KLD de ~20x. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM para UD-Q6_K_XL: 28.15 GiB de pesos; cabe en una GPU de 32 GB con contexto ajustado dinamicamente (176 128 tokens a 1 slot, 97 280 a 2 slots, 77 824 a 4 slots, 76 800 a 8 slots).
- VRAM para q6head: 27.85 GiB; 222 208 tokens a 1 slot, 143 360 a 2 slots, 122 880 a 4 y 8 slots.
- VRAM para Q8_0: 30.95 GiB (29.3 GiB de pesos); requiere dos GPUs.
- Cache KV en int8: 6.9 KiB por posicion.
- Con el drafter desactivado (`--spec 0`), el contexto maximo de 262 144 tokens cabe a 4 slots en Q6_K_XL.
- Con los parches de reclamacion (embedding de tokens en RAM del host, -1.36 GiB; prompt-chunk 1024, -0.48 GiB) el contexto ajustado sube a 536 576 tokens (1 sesion) y 438 272 (4 sesiones).
- GPU recomendadas: cualquier tarjeta de 32 GB o mas (el autor no especifica modelos concretos; no se mencionan A100, H100 ni RTX 4090).
- Cabe en GPU de consumo de 32 GB (una sola tarjeta); no cabe en GPUs de 24 GB con el pack Q6_K_XL.
- Opciones de despliegue: motor Basalt (unico soportado para `.basalt`); los packs no son GGUF ni safetensors, por lo que no cargan en llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput: ~125 tok/s de decodificacion con el decodificador especulativo en el pack UD-Q6_K_XL; no se publican latencias de prefill.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Basalt (Q6_K_XL) | 30B | 262 144 (176 128 ajustado a 1 slot) | `.basalt` | Apache-2.0 | KLD 0.00236, ~125 tok/s, 1 GPU de 32 GB |
| Muse-Glimmer-1.5-30B-NVFP4 (Meta) | 30B | no disponible | NVFP4 | Apache-2.0 | QAD, ~2.4x mas rapido que Q6_K_XL, calidad equivalente en tareas reales |
| Muse-Glimmer-1.5-30B-GGUF (Unsloth) | 30B | no disponible | GGUF | Apache-2.0 | Fuente de las decisiones de cuantizacion; imatrix privado |
| Muse-Glimmer-1.5-30B (BF16, Meta) | 30B | 262 144 | safetensors/BF16 | Apache-2.0 | Referencia de fidelidad; requiere mucha mas VRAM |

No se dispone de datos sobre otros modelos comparables de 30B en la informacion proporcionada.

## Limitaciones y advertencias

- Los packs solo cargan en el motor Basalt; no son compatibles con llama.cpp, Ollama, vLLM ni TGI.
- El formato `.basalt` es propietario y depende de un fork concreto del motor (HEAD `368ac2e` para los parches de reclamacion).
- El imatrix de calibracion de Unsloth es privado y no reproducible, lo que limita la reproducibilidad exacta de la cuantizacion.
- La fidelidad KLD frente a BF16 no es comparable con la publicacion NVFP4 de Meta, que es un checkpoint QAD disenado para no coincidir con BF16.
- El pack Q8_0 no cabe en una sola GPU de 32 GB y requiere division entre dos tarjetas.
- El contexto efectivo depende del VRAM libre y del numero de slots; con 8 sesiones concurrentes baja a 76 800 tokens en Q6_K_XL.
- No se documentan sesgos conocidos, idiomas soportados ni riesgos de alucinacion especificos en la informacion disponible.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base y los componentes derivados deben respetar las condiciones de Meta y Unsloth.
- No se han publicado benchmarks estandar (MMLU, HumanEval, GSM8K) que permitan comparar calidad de tarea frente a otros modelos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Tanju42/Muse-Glimmer-1.5-30B-Basalt
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Publicacion NVFP4 de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- GGUF de Unsloth: https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-GGUF
- Motor Basalt: https://github.com/jesdga95/basalt
