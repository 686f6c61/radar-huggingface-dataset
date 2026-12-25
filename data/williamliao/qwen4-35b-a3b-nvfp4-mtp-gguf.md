# williamliao/Qwen4-35B-A3B-NVFP4-MTP-GGUF

## Resumen

`williamliao/Qwen4-35B-A3B-NVFP4-MTP-GGUF` es una conversión comunitaria a formato GGUF del checkpoint `nvidia/Qwen4-35B-A3B-NVFP4`, un modelo Qwen4 de arquitectura MoE con 35.000 millones de parámetros totales y unos 3.000 millones activos (nomenclatura A3B). La conversión la firma el usuario williamliao y no es un lanzamiento oficial ni de NVIDIA ni de Unsloth ni del equipo Qwen.

Su rasgo diferencial es que preserva la precisión mixta nativa del checkpoint original: los pesos de expertos enrutados se mantienen en NVFP4 y el embedding n-gram integrado (PLE/Engram) se conserva en F8_E4M3 (unos 19,07 GiB) con escalas F32, en lugar de requantizarlo a Q8_0 como hacen otras conversiones GGUF. El resultado es un único fichero de 42,865 GiB ejecutable con llama.cpp, más un modelo borrador opcional DFlash2 de 431 MB.

Es relevante ahora porque permite ejecutar en local un MoE de este tamaño con decodificación especulativa (MTP integrado o DFlash2 externo) sobre GPUs de consumo con poca VRAM, siempre que la memoria de CPU absorba el Engram, y porque documenta mediciones reales de rendimiento con aceptación de tokens borrador entre el 42,3 % y el 70,1 %.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con embedding n-gram integrado (PLE / Engram) y soporte de MTP (multi-token prediction) |
| Parámetros totales | 35B (según nomenclatura del modelo base; recuento no verificado) |
| Parámetros activos | A3B, en torno a 3B (según nomenclatura; no verificado) |
| Longitud de contexto | 65.536 tokens en la configuración de referencia probada; el máximo soportado no fue validado por la conversión |
| Tipos de cuantización | NVFP4 (expertos MoE enrutados), F8_E4M3 (Engram, ~19,07 GiB), F32 (escalas), BF16/F32 (resto de pesos); DFlash2 en Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (heredada de `nvidia/Qwen4-35B-A3B-NVFP4`) |
| Formato de pesos | GGUF (llama.cpp) |
| Tamaño del repositorio | 46,5 GB; fichero principal `Qwen4-35B-A3B-NVFP4-FP8.gguf` de 42,865 GiB y borrador `Qwen4-35B-A3B-Dflash2-Q8_0.gguf` de 431 MB |
| Modelo base | `nvidia/Qwen4-35B-A3B-NVFP4` |
| Pipeline | text-generation (conversacional, compatible con endpoints) |
| Librería | gguf |
| Creado / actualizado | 2026-12-22 / 2026-12-23 |
| Descargas / likes | 1010 / 0 |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura del checkpoint Qwen4-35B-A3B: un transformer con mezcla de expertos (MoE) enrutados con pesos cuantizados en NVFP4, más un embedding n-gram integrado denominado PLE o Engram almacenado en float8 E4M3 con un tensor de escala F32 separado dentro del propio GGUF. El tensor `per_layer_token_embd.weight` tiene forma `{128, 160003584}` y se convirtió con el mapeo `torch.float8_e4m3fn --> F8_E4M3`, mientras que `per_layer_token_embd.scale` pasó a F32. También incorpora soporte de MTP (predicción multi-token), con una longitud de borrador máxima de 2 en las pruebas, y admite un modelo borrador externo DFlash2 con `--spec-type draft-dflash2`.

No se dispone de datos de entrenamiento del modelo base (tokens, composición del dataset, uso de RLHF o DPO) en la información proporcionada. Esta conversión no añade entrenamiento ni un ajuste fino: es únicamente un cambio de formato del checkpoint cuantizado por NVIDIA con Model Optimizer, con `convert_hf_to_gguf.py` en modo `--outtype auto`. Una advertencia importante del autor: si se desactiva la conversión de FP8 a Q8_0 se conserva el Engram original, pero no se debe añadir un shard `--ple` externo y ajeno a este modelo completo.

## Capacidades

- Generación de texto conversacional multi-turno, con historial gestionado por el servidor de llama.cpp.
- Generación y finalización de código en varios lenguajes; en las pruebas locales se evaluaron tareas de Python, C++ y JSON.
- Revisión de código largo y completado de código.
- Matemáticas paso a paso (tarea «stepwise math»).
- Explicación de conceptos, resumen, preguntas factuales, traducción y escritura creativa.
- Salida estructurada en formato JSON.
- Razonamiento de cadena larga; el autor muestra un parámetro `--reasoning off` en la línea de comandos de referencia.
- Decodificación especulativa con MTP integrado (longitud de borrador máxima 2) y con borrador DFlash2 externo (máximo 4 tokens).
- Compatibilidad de endpoints declarada en las etiquetas del repositorio (`endpoints_compatible`).
- Capacidad de visión y contexto máximo soportado: no validados en esta conversión.

## Casos de uso

- Autocompletado de código en IDE: con DFlash2 se midió 147,4 tok/s en «code completion» y 174,4 tok/s en «repeated patterns», frente a 72,1 y 71,4 tok/s sin borrador, lo que hace viable un servidor local de baja latencia.
- Generación de código offline en estación de trabajo: llama-server expuesto en `127.0.0.1:18010` actúa como backend compatible con clientes OpenAI, con la ventana configurada a 65.536 tokens y caché KV en Q8_0.
- Revisión de código de repositorios extensos: la ventana de 64K tokens permite cargar varios ficheros o diffs completos en una sola petición; la tarea «long code review» rendió 97,7 tok/s con MTP y 81,0 tok/s con DFlash2.
- Automatización de salidas estructuradas: generación de JSON validable dentro de pipelines internos, con 102,0 tok/s con MTP en la tarea JSON.
- Investigación sobre cuantización mixta NVFP4 + FP8: el repo sirve para comparar el Engram F8_E4M3 original frente al Q8_0 de otras conversiones; el autor documenta una observación de 19,9 % de aceptación con un Engram externo IQ4_NL frente a 42,3 % sin él, aunque sin aislar el efecto puro de cuantización.
- Resumen de documentos técnicos y traducción en lote: 112,7 tok/s en resumen con MTP; en traducción, DFlash2 bajó a 55,9 tok/s, por lo que conviene usar MTP en ese caso.
- Demostraciones de decodificación especulativa en docencia o benchmarking: los scripts y cifras publicados permiten reproducir la comparativa MTP frente a DFlash2 en tarjetas de 16 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor indica que los resultados de evaluación del checkpoint fuente no deben interpretarse como resultados GGUF reproducidos de forma independiente.

Rendimiento local medido por el autor el 2026-12-22 sobre Ryzen 7 9700X, RTX 5070 Ti 16 GB + RTX 5060 Ti 16 GB, 64 GB DDR5, llama.cpp b13604 con CUDA 13.5, carga de 13 peticiones con `mtp-bench.py`:

| Modo | Tokens de salida | Tokens borrador | Aceptados | Aceptación | Tiempo total | tok/s global | Relativo |
|---|---:|---:|---:|---:|---:|---:|---:|
| Sin borrador | 2398 | 0 | 0 | — | 35,67 s | 67,23 | 1,00x |
| DFlash2 máx. 4 | 1964 | 2889 | 1222 | 42,30 % | 21,18 s | 92,73 | 1,38x |
| MTP máx. 2 | 2382 | 1964 | 1377 | 70,11 % | 27,52 s | 86,56 | 1,29x |

Velocidad por tarea (tok/s):

| Tarea | Sin borrador | DFlash2 máx. 4 | MTP máx. 2 |
|---|---:|---:|---:|
| Python | 70,9 | 130,6 | 95,4 |
| C++ | 72,4 | 135,3 | 90,6 |
| Explicación de conceptos | 71,2 | 82,8 | 88,3 |
| Resumen | 71,6 | 91,7 | 112,7 |
| Preguntas factuales | 72,2 | 88,8 | 95,7 |
| Traducción | 72,4 | 55,9 | 85,6 |
| Escritura creativa | 71,2 | 59,4 | 84,0 |
| Matemáticas paso a paso | 72,1 | 124,2 | 106,4 |
| JSON | 71,8 | 105,9 | 102,0 |
| Razonamiento largo | 71,1 | 101,2 | 94,9 |
| Patrones repetidos | 71,4 | 174,4 | 114,3 |
| Autocompletado de código | 72,1 | 147,4 | 100,6 |
| Revisión de código largo | 70,8 | 81,0 | 97,7 |

Advertencias metodológicas del propio autor: el tok/s global es tokens de salida dividido entre tiempo total, no decodificación pura; las longitudes de salida varían entre ejecuciones (especialmente en traducción y escritura creativa con DFlash2), por lo que son resultados indicativos y no una comparación controlada de velocidad ni de calidad.

## Requisitos de hardware

- Repositorio de 46,5 GB; el fichero principal pesa 42,865 GiB, así que hace falta espacio libre equivalente para el checkpoint fuente y la salida durante la conversión.
- El Engram F8_E4M3 ocupa aproximadamente 19,07 GiB. En la configuración de referencia se asigna a memoria de CPU con `-ot "per_layer_token_embd=CPU"`, de modo que la VRAM necesaria para los expertos NVFP4 y el resto de pesos es mucho menor que los 42,865 GiB del fichero.
- Configuración validada por el autor: dos GPU de 16 GB (RTX 5070 Ti + RTX 5060 Ti) repartidas con `--split-mode layer --tensor-split 1,1`, `-ngl 99`, 64 GB de RAM DDR5 y Ryzen 7 9700X. No es posible determinar cuánto peso queda realmente en el host a partir de los datos publicados.
- No cabe íntegramente en una única GPU de consumo: el tamaño del Engram (19,07 GiB) ya supera los 16 GB de una RTX 4090, 5070 Ti o 5080. Sí es viable en dos tarjetas de 16 GB o en una GPU profesional de 24 GB y más (RTX 4090, RTX 6000 Ada, A6000), o en A100/H100 de 80 GB si se offre todo.
- Carga recomendada: `--load-mode mmap --lazy-mode on`, para no materializar todo el fichero en RAM al arrancar.
- Opciones de despliegue: `llama-server` de llama.cpp (runtime probado, build b13604 con CUDA 13.5); el pipeline no detalla soporte validado en vLLM, TGI, Ollama ni otros backends.
- Parámetros de contexto y rendimiento usados: `-c 65536`, `-ctk q8_0 -ctv q8_0`, `-b 2048`, `-ub 1024`, `-fa on`, temperatura 0,1, top-p 0,95, top-k 20, min-p 0,0, presence-penalty 0,0, repeat-penalty 1,0.
- Throughput observado en las condiciones anteriores: 67,23 tok/s sin borrador, 86,56 tok/s con MTP máx. 2 y 92,73 tok/s con DFlash2 máx. 4 en el conjunto de 13 peticiones.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. Alternativas de la misma categoría (otras conversiones GGUF de Qwen4-35B-A3B, o versiones del checkpoint NVIDIA original) no están cuantificadas en este repositorio, salvo la mención a un Engram externo de Unsloth en cuantización IQ4_NL, para el que el autor no publica ficha ni especificaciones.

| Alternativa | Referencia | Datos disponibles |
|---|---|---|
| `nvidia/Qwen4-35B-A3B-NVFP4` | Checkpoint original de NVIDIA | No disponible en detalle; es el modelo base declarado |
| Engram externo Unsloth IQ4_NL | Cargado con `--ple` en una prueba con DFlash2 | Solo se observa 19,9 % de aceptación y 65,64 tok/s globales, sin aislar efecto de cuantización |
| Otras conversiones GGUF | No identificadas | No disponible |

## Limitaciones y advertencias

- Solo se validó generación de texto; las capacidades de visión y la longitud máxima de contexto soportada no fueron comprobadas en esta conversión.
- No existe una comparación controlada de F8_E4M3 frente a Q8_0 en el Engram en velocidad, KLD ni perplejidad.
- Las puntuaciones de evaluación del checkpoint fuente no son resultados reproducidos de forma independiente sobre el GGUF.
- La compatibilidad del runtime depende de que llama.cpp soporte Qwen4, NVFP4 nativo y tensores F8_E4M3; la versión exacta del commit convertidor no quedó registrada.
- No añadir un shard `--ple` externo: el modelo ya lleva el Engram integrado y el autor observó degradación de aceptación al añadir uno ajeno.
- En la observación con Engram IQ4_NL externo no se aislaron la resolución de tensores duplicados, la compatibilidad de escalas ni las diferencias de muestreo, así que no debe inferirse un efecto causal de la cuantización.
- Las cifras de rendimiento provienen de un único entorno local (Ryzen 7 9700X, dos GPU de 16 GB, 64 GB DDR5) y de longitudes de salida desiguales entre ejecuciones; traducción y escritura creativa rindieron peor con DFlash2 que sin borrador.
- Riesgo de alucinación, sesgos y calidad idiomática: no disponible, no hay evaluaciones publicadas en esta ficha.
- El starter de la línea de comandos usa `--reasoning off`; el modo de razonamiento extendido no se probó de forma explícita.
- Licencia Apache 2.0 conforme al modelo de NVIDIA, con créditos a su licencia; uso comercial permitido por esa licencia, pero el repositorio es una conversión no oficial y no está respaldada por NVIDIA ni por Unsloth.
- Número de descargas (1010) y likes (0) indican una distribución muy reciente (publicado el 22 de diciembre de 2026), por lo que el soporte en herramientas de terceros puede ser escaso.

## Enlaces

- Repositorio GGUF: https://huggingface.co/williamliao/Qwen4-35B-A3B-NVFP4-MTP-GGUF
- Modelo base: https://huggingface.co/nvidia/Qwen4-35B-A3B-NVFP4
- llama.cpp: https://github.com/ggml-org/llama.cpp
- NVIDIA Model Optimizer: https://github.com/NVIDIA/Model-Optimizer
- Paper de DFlash2 (según la model card, el enlace aparece truncado en `[Qwen/Qwen4-35B-A3B](https://hugg`): no disponible
- Repositorio del modelo Qwen4-35B-A3B (enlace truncado en la model card): no disponible
- Demos, blogs o informes adicionales: no disponibles en la información proporcionada
