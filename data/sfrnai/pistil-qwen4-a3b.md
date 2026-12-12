# SFRNai/Pistil-Qwen4-A3B

## Resumen

Pistil-Qwen4-A3B es un fork de llama.cpp (release b12973) desarrollado por SFRNai, con kernels de decodificacion escritos especificamente para la GPU del Jetson AGX Orin. No contiene pesos de modelo: es una distribucion de software que acelera la inferencia de Qwen4-35B-A3B sobre hardware Jetson, manteniendo los pesos intactos y las respuestas identicas. El repositorio de Hugging Face actua como punto de entrada a la guia de instalacion, las herramientas auxiliares y el fichero de shortlist.

El modelo base es Qwen4-35B-A3B, un transformer de tipo mixture-of-experts con 35.000 millones de parametros totales y 3.000 millones activos. Pistil anade dos optimizaciones principales: kernels matvec redisenados para las lecturas de matrices de expertos (mejorando el ancho de banda efectivo de 68-90 GB/s a 100-150 GB/s en el Orin) y decodificacion especulativa con la cabeza MTP (multi-token prediction) del modelo base, combinada con un mecanismo de shortlist de tokens que reduce el coste del pase de draft.

La relevancia actual radica en que demuestra que es posible ejecutar un MoE de 35B en un dispositivo de borde (Jetson AGX Orin de 64 GB) a velocidades practicas de 50 tok/s, frente a los 31,6 tok/s de llama.cpp estandar. Esto abre la puerta a despliegues de modelos grandes en hardware embebido con requisitos de privacidad o latencia estrictos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base Qwen4-35B-A3B); Pistil es un fork de llama.cpp con kernels CUDA personalizados |
| Parametros totales | 35.000 millones (modelo base) |
| Parametros activos | 3.000 millones (modelo base) |
| Longitud de contexto | hasta 32.768 tokens en la configuracion de ejemplo (`-c 32768`); limite del modelo base no disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF; probado con quant mixto de 33 GB y con Unsloth UD-Q4_K_M (35,2 GB) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (no se distribuyen pesos en este repositorio; usar cualquier GGUF de Qwen4-35B-A3B) |

## Arquitectura y entrenamiento

Pistil no entrena ni modifica el modelo. Es un fork de llama.cpp que reescribe rutinas de inferencia para la arquitectura sm_87 del Jetson AGX Orin. Los componentes clave son: kernels matvec (`omv.cu`) especializados por tamano de paso (uno a cuatro tokens), con un kernel de dos tokens que lee una vez el experto compartido; una cadena fusionada de operaciones pequenas (`fbt.cu`) que agrupa operaciones elementales y conversiones en un solo lanzamiento; un temporizador por operacion (`optime.cu`) para perfilado; y el mecanismo de shortlist de draft (`GGML_CUDA_OMV_DRAFT_LIST`), que limita el scoring del pase MTP a los N tokens mas frecuentes (65.536 por defecto en las pruebas), reduciendo el coste del pase de 1,8 ms a la mitad sin degradar la tasa de aceptacion.

La decodificacion especulativa usa la cabeza MTP incluida en Qwen4 (fechada el 2026-12-07) junto con un drafter n-gram. Los drafts se aceptan a tasas del 78-79 % en codigo y 48-55 % en prosa con dos drafts. El modelo base Qwen4-35B-A3B es un MoE con 35B totales y 3B activos; los detalles de entrenamiento (tokens, composicion del dataset, RLHF/DPO) no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento: heredadas del modelo base Qwen4-35B-A3B.
- Generacion de codigo: las pruebas de rendimiento incluyen prompts de codigo, con tasas de aceptacion de draft del 78-79 % y velocidades de hasta 58 tok/s en codigo con shortlist.
- Edicion de ficheros: alcanza 183 tok/s con el drafter n-gram cuando la mayor parte del texto ya esta en contexto.
- Decodificacion especulativa con MTP: soporta uno o dos drafts (`--spec-draft-n-max`), con control por peticion via `speculative.n_max`.
- Drafter n-gram combinado con MTP (`--spec-type ngram-simple,draft-mtp`).
- Shortlist de tokens configurable para acelerar el pase de draft.
- Servidor compatible con llama-server, incluyendo soporte `--jinja` para plantillas de chat.
- Capacidades multimodales, tool calling, agentes o thinking mode del modelo base: no disponibles en la informacion proporcionada.

## Casos de uso

- Inferencia de Qwen4-35B-A3B en Jetson AGX Orin: el caso principal; permite ejecutar un MoE de 35B en un dispositivo de 64 GB a 50 tok/s, adecuado para despliegues en el borde con requisitos de privacidad.
- Edicion de codigo asistida en dispositivo: con 183 tok/s en tareas donde el texto ya esta en contexto, resulta viable para autocompletado y edicion de ficheros en un entorno local sin conexion.
- Generacion de codigo en movilidad: 56,9-58 tok/s en prompts de codigo con shortlist, suficiente para asistentes de programacion en hardware embebido.
- Procesamiento de documentacion tecnica: la shortlist por defecto se genero con 10 MB de manuales en ingles y codigo Python, por lo que el rendimiento en prosa tecnica esta optimizado (47,9-48,4 tok/s).
- Servicio de chat multi-turno local: llama-server con contexto de 32.768 tokens y control de drafts por peticion permite gestionar conversaciones con latencia predecible.
- Prototipado e investigacion en decodificacion especulativa: las herramientas de perfilado (`optime.cu`) y la posibilidad de desactivar kernels (`GGML_CUDA_OMV=0`) permiten comparar configuraciones sobre la misma build.
- Despliegue en flotas de dispositivos Jetson: al ser un fork de llama.cpp con licencia MIT, se puede integrar en pipelines de compilacion propios para sm_87.

## Benchmarks y rendimiento

Rendimiento medido en un Jetson AGX Orin 64 GB (L4T R39.2.1, CUDA sm_87), llama-server, 300 tokens por prompt, tres prompts (codigo, explicacion, lista). Primer fichero: quant mixto de 33 GB con cabeza MTP de Qwen del 2026-12-07.

| Build y configuracion | tok/s (media) |
|---|---|
| llama.cpp b12973 estandar, sin drafts | 32,4 |
| Estandar, un draft MTP | 44,5 |
| Pistil, sin drafts | 37,9 |
| Pistil, un draft MTP | ~49 |
| Pistil, dos drafts MTP | 50,0 |
| Pistil, dos drafts MTP, shortlist de 65.536 | 51,8 (codigo 58, prosa 48-49) |

Segundo fichero: Unsloth `Qwen4-35B-A3B-UD-Q4_K_M` (dos partes, 35,2 GB, cabeza MTP incluida), tres muestras por prompt.

| Configuracion | Estandar b12973 | Pistil | Mejora |
|---|---|---|---|
| Sin drafts | 31,6 | 36,6 | +16 % |
| Un draft MTP | 42,3 | 46,8 | +11 % |
| Dos drafts MTP | 44,1 | 48,4 | +10 % |
| Dos drafts MTP, shortlist 65.536 | — | 50,3 (codigo 56,9, prosa 47,9/46,2) | +14 % sobre el mejor de estandar |

Tasas de aceptacion de drafts identicas en ambas builds: dos drafts, codigo 78-79 %, prosa 48-55 %. Dispersion entre ejecuciones de aproximadamente 1 tok/s. Edicion de ficheros: 183 tok/s con drafter n-gram. Los kernels pasan `test-backend-ops` en el Orin: 22.660 de 22.660.

## Requisitos de hardware

- VRAM: el quant mixto de 33 GB y el UD-Q4_K_M de 35,2 GB requieren al menos 36-40 GB de memoria disponible; el Orin de 64 GB es el objetivo.
- GPU recomendada: Jetson AGX Orin 64 GB (sm_87). Los kernels estan activados por defecto solo en sm_87.
- GPU de consumo: no aplicable directamente; el modelo de 35B en Q4 no cabe en GPUs consumer de 24 GB.
- Memoria del sistema: las tablas de token-embedding y n-gram de Qwen4 (~12 GB) deben permanecer mapeadas en RAM y bloqueadas con `mlock`; sin ello, una de cada tres ejecuciones se degradaba (31 tok/s mezclado con 12-20 tok/s).
- Despliegue: llama-server del fork (compilado con `-DGGML_CUDA=ON -DCMAKE_CUDA_ARCHITECTURES=87`). No se mencionan vLLM, TGI ni Ollama en la informacion proporcionada.
- Latencia y throughput: 50,3 tok/s de media con la configuracion optima; 56,9 tok/s en codigo; 183 tok/s en edicion de ficheros con drafter n-gram.
- Variables de entorno relevantes: `GGML_CUDA_OMV=0` (desactiva kernels), `GGML_CUDA_OMV_DRAFT_LIST` y `GGML_CUDA_OMV_DRAFT_LIST_N` (shortlist), `GGML_CUDA_OPTIME=N` (perfilado). Experimentales: `GGML_CUDA_PERSISTENT`, `GGML_CUDA_Q8_REUSE`, `GGML_CUDA_MMVQ_INKERNEL`.

## Comparativa con modelos similares

| Aspecto | Pistil-Qwen4-A3B | llama.cpp b12973 (estandar) | Modelo base Qwen4-35B-A3B |
|---|---|---|---|
| Tipo | Fork de llama.cpp con kernels CUDA | Runtime de inferencia generico | Modelo MoE |
| Parametros | 35B totales / 3B activos (heredados) | N/A | 35B totales / 3B activos |
| Contexto | 32.768 tokens en la configuracion probada | Configurable | No disponible |
| Rendimiento (Orin 64 GB) | 50,3 tok/s (mejor config.) | 44,1 tok/s (mejor config.) | Depende del runtime |
| Licencia | MIT | MIT | No disponible |
| Disponibilidad | GitHub (codigo), HF (guia) | GitHub | Hugging Face |

No se dispone de datos de benchmarks de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio de Hugging Face no contiene pesos; es necesario descargar un GGUF de Qwen4-35B-A3B por separado.
- Los kernels estan optimizados exclusivamente para sm_87 (Jetson AGX Orin); en otras GPU no se activan por defecto y el beneficio desaparece.
- El rendimiento depende criticamente de mantener las tablas (~12 GB) bloqueadas en RAM con `mlock`; sin ello la latencia es impredecible.
- La shortlist por defecto se genero con manuales en ingles y codigo Python; para otros dominios o idiomas conviene regenerarla con `draft_list.py`.
- Las tasas de aceptacion de drafts en prosa (48-55 %) son notablemente inferiores a las de codigo (78-79 %), lo que reduce la ganancia en texto libre.
- Las opciones `GGML_CUDA_PERSISTENT`, `GGML_CUDA_Q8_REUSE` y `GGML_CUDA_MMVQ_INKERNEL` son experimentales y `GGML_CUDA_PERSISTENT` resulto mas lenta en las pruebas del autor.
- Sesgos, riesgo de alucinacion y limitaciones idiomaticas del modelo base: no disponibles en la informacion proporcionada.
- La licencia MIT del fork no exime de verificar la licencia del modelo base Qwen4-35B-A3B para uso comercial.
- Dispersion entre ejecuciones de aproximadamente 1 tok/s; los numeros deben interpretarse con ese margen.

## Enlaces

- Hugging Face: https://huggingface.co/SFRNai/Pistil-Qwen4-A3B
- GitHub (fork de llama.cpp, guia, herramientas y shortlist): https://github.com/SFRNai/Pistil-Qwen4-A3B
- llama.cpp upstream: https://github.com/ggml-org/llama.cpp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
