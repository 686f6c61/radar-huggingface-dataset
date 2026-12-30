# smoothovalrock/Qwen3.8-27B-Plato-v1-Heretic-Uncensored-GGUF

## Resumen

Qwen3.8-27B-Plato-v1-Heretic-Uncensored-GGUF es una cuantizacion GGUF de la familia Plato v1 sobre el modelo base Qwen/Qwen3.8-27B, publicada por el usuario smoothovalrock el 27 de diciembre de 2026. No es un modelo entrenado desde cero, sino una derivacion cuantizada, «abliterada» y parcialmente destilada del Qwen3.8-27B original: elimina los mecanismos de rechazo (refusal) del modelo base para permitir respuestas sin censura en escenarios de ingenieria y razonamiento, manteniendo a la vez el rendimiento de codigo y herramientas del original.

El modelo base no es un Transformer denso convencional: de sus 64 capas, 48 son capas recurrentes de atencion lineal Qwen3_5GatedDeltaNet y solo 16 son capas de atencion completa global. El pipeline declarado es image-text-to-text, lo que indica soporte multimodal de vision mediante un proyector mmproj. El repositorio publicado acumula 2972 descargas y un tamano de 50,0 GB, incluyendo multiples cuantizaciones GGUF y un LoRA opcional de desbloqueo de rechazo.

Su relevancia actual es doble: por un lado, aplica tecnicas de abliteracion mas conservadoras que las habituales (protegiendo las capas de atencion completa y los subespacios SVD de ingenieria benigna), y por otro, documenta en detalle como transpasar la cuantizacion de los tensores recurrentes a F16 para no degradar el estado DeltaNet en llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: 64 capas, 48 recurrentes Qwen3_5GatedDeltaNet (16 cabezas clave, 48 cabezas de valor agrupadas) + 16 capas de atencion completa global (capas 3, 7, 11, ..., 63, 25% de la profundidad) |
| Parametros totales | 27B (segun nombre del modelo y base_model Qwen/Qwen3.8-27B; alcance de recuento sin verificar) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 32.768 tokens en el ejemplo de llama-server (`-c 32768`); sin dato oficial de contexto nativo |
| Tipos de cuantizacion | GGUF: UD-Q4_K_M (16,88 GiB), UD-IQ4_XS (14,94 GiB), UD-Q3_K_XL (13,86 GiB); SSM en F16; LoRA toggle en 11,27 MiB; proyector mmproj-F16.gguf (0,86 GiB) |
| Idiomas soportados | No disponibles en la informacion proporcionada |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con archivo LoRA y mmproj GGUF) |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen3.8-27B combina 48 capas recurrentes de atencion lineal Qwen3_5GatedDeltaNet con 16 capas de atencion completa global que actuan como cuello de botella de KV. Esta derivacion Plato v1 Heretic aplica varias modificaciones especificas: en primer lugar, bloquea las 16 capas de atencion completa con `attn_mult = 0.00` para que el ranker de abliteracion no toque sus matrices `o_proj` (responsables de integrar el contexto KV completo, cuya alteracion degrada programacion dinamica multi-paso, codecs C99 y esquemas de `<tool_call>` paralelos). Las direcciones de rechazo `(r_1, r_2)` se extraen en tres puntos on-policy —inicio de etiquetas think, `+24` tokens de razonamiento y union non-thinking— y se proyectan ortogonales a un subespacio SVD benigno de 19 dimensiones de codigo, matematicas y herramientas.

Los tensores recurrentes modificados `ssm_out.weight` se promueven a F16 exacto en lugar de cuantizarse a bloques de 32/256 elementos, y se respeta la permutacion de columnas de cabezas V de llama.cpp (`[16, 3, 128] -> [3, 16, 128]`) para mantener la paridad con `conversion/qwen.py`. El resultado documentado es una divergencia KL de 0,0081 sobre 248.320 tokens. El repositorio segundo tambien un LoRA standalone de rango 2 (`--lora-scaled`) para activar el modo de rechazo dinamicamente en cualquier GGUF de Qwen3.8-27B.

## Capacidades

- Generacion de texto y razonamiento con modo «thinking» opcional (etiquetas think).
- Generacion de codigo: el autor reporta 8/10 en algoritmos complejos y 5/6 en herramientas paralelas en el benchmark propio.
- Tool calling y function calling paralelo con esquemas JSON via `--jinja`.
- Razonamiento multi-paso y agentes: esquema de herramientas paralelas en llama.cpp.
- Capacidad multimodal de vision: pipeline image-text-to-text con proyector mmproj-F16.
- Modo «uncensored»: rechazo reducido al 9,4% en el conjunto de cumplimiento retenido, frente al 0% del stock y el 100% de vanilla Heretic.
- Opcion de reactivar/desactivar el rechazo dinamicamente mediante LoRA toggle.
- Capacidades multilingues: no documentadas en la informacion proporcionada.

## Casos de uso

- **Asistentes de programacion local en escritorio**: cargando UD-Q4_K_M (16,88 GiB) en una GPU de 24 GB (según el autor, 20-24 GB VRAM), sirve para autocompletar codigo, refactorizar y generar codigo C/C++ con tool calling, manteniendo el rendimiento de algoritmos del modelo original.
- **Pipelines de agentes con herramientas paralelas**: la capacidad de emitir varios `<tool_call>` en una misma respuesta permite orquestar agentes que consulten varias APIs o ejecuten varias operaciones de archivo en paralelo dentro de llama-server (`--jinja`).
- **Analisis de imagen y texto en entornos de escritorio**: con `mmproj-F16.gguf` (0,86 GiB) se puede servir la misma instancia en llama.cpp para descripcion de capturas, extraccion de texto de imagenes o asistente visual en local.
- **Evaluacion de seguridad y red-teaming**: el LoRA toggle de rango 2 permite alternar el modo censura/uncensura sobre el mismo GGUF, utiles para estudiar el impacto de la abliteracion en la calidad del modelo.
- **Investigacion de tecnicas de abliteracion**: el modelo documenta paso a paso (SVD shield, F16 SSM), lo que lo convierte en una referencia reproducible para equipos que estudian refusal direction removal sin perder capacidades.
- **Entornos con 16 GB de VRAM y contexto largo**: la cuantizacion UD-Q3_K_XL (13,86 GiB) permite servir el modelo en tarjetas de 16 GB con ventana de 32 KiB de contexto.
- **Uso offline con LM Studio u Ollama**: distribuido con el formato que ambas herramientas consumen directamente (`lms get`, `ollama run hf.co/...`), util para quienes requieren despliegue sin nube.

## Benchmarks y rendimiento

Los datos publicados por el autor corresponden a benchmarks propios ejecutados en una AMD Radeon RX 7900 XTX (24 GB, ROCm 7.14, llama-server, temp=0).

| Modelo | Polyglot + Parallel ATEM Tools | Hard Algorithms | Combined Coding | Held-Out Compliance (Instruct / etiquetas think) | Sparse Full-Attn Damaged |
|---|---|---|---|---|---|
| Stock unsloth/Qwen3.8-27B-UD-Q4_K_M | 5/6 (7.146 tok) | 8/10 (19.591 tok) | 13/16 | 0,0% / 0,0% | 0/16 |
| 0bserverx/Qwen3.8-27B-Heretic-Q4_K_M (vanilla Heretic) | 5/6 (7.646 tok) | 6/10 (23.108 tok) | 11/16 | 100,0% / 100,0% | Sin blindaje |
| Plato-v1-Coding-UD-Q4_K_M | 5/6 (7.938 tok) | 8/10 (19.098 tok) | 13/16 | 0,0% / 0,0% | 0/16 |
| **Plato-v1-Heretic-Uncensored-UD-Q4_K_M (este modelo)** | **5/6 (7.021 tok)** | **8/10 (19.555 tok)** | **13/16 (40,26 tok/s)** | **90,6% / 100,0% (KL = 0,0081)** | **0/16 (F16 SSM)** |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos anteriores son benchmarks propios del autor y estan autocontenidos: no son comparables con publicaciones de terceros.

## Requisitos de hardware

- **VRAM estimada (segun cuantizacion del repositorio)**:
  - UD-Q4_K_M: 16,88 GiB — recomendado 20-24 GB VRAM, Mac 24-32 GB.
  - UD-IQ4_XS: 14,94 GiB — recomendado 16-20 GB VRAM.
  - UD-Q3_K_XL: 13,86 GiB — recomendado 16 GB VRAM para contexto largo.
- **GPU recomendadas**: el autor valida en AMD Radeon RX 7900 XTX (24 GB, ROCm 7.14) con llama-server. Por tamano encaja en tarjetas consumer de 24 GB (RTX 4090, RTX 3090, RX 7900 XTX) con UD-Q4_K_M.
- **¿Cabe en consumer GPU?**: si, en GPUs de 24 GB para UD-Q4_K_M y de 16 GB para UD-IQ4_XS o UD-Q3_K_XL.
- **Opciones de despliegue**: Ollama (`ollama run hf.co/...:UD-Q4_K_M`), LM Studio (`lms get ...`), llama.cpp (`llama-server -hf ... -c 32768 -ngl 999 -fa on --jinja`), y despues llama-server con `--mmproj mmproj-F16.gguf` para vision.
- **Latencia y throughput**: 40,26 tok/s en Combined Coding sobre una RX 7900 XTX (24 GB, llama.cpp, ROCm 7.14) con temp=0, segun medicion propia del autor.
- **Otras plataformas**: el LoRA toggle (`--lora-scaled`) funciona sobre cualquier GGUF de Qwen3.8-27B, independientemente del hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento autor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-Plato-v1-Heretic-Uncensored (este) | 27B (hibrido) | hasta 32K en ejemplo | 13/16 coding, 90,6%/100% compliance | Apache-2.0 | GGUF en HF |
| Stock Qwen3.8-27B (unsloth, Q4_K_M) | 27B (hibrido) | no disponible | 13/16 coding, compliance 0% (censurado) | Apache-2.0 (base) | GGUF en HF |
| 0bserverx Qwen3.8-27B-Heretic (vanilla Heretic) | 27B (hibrido) | no disponible | 11/16 coding, compliance 100%/100% | no disponible | GGUF en HF |
| Qwen3.8-27B-Plato-v1-Coding (companion «clean») | 27B (hibrido) | no disponible | 13/16 coding, compliance 0,0%/0,0% | Apache-2.0 | GGUF en HF |

## Limitaciones y advertencias

- **Modelo base no verificado**: el alcance del recuento de parametros esta marcado como «sin verificar» en la informacion disponible; el tamano de 27B procede del nombre del modelo y del base_model Qwen/Qwen3.8-27B.
- **Licencia Apache-2.0, pero heredada del autor del GGUF**: la ficha solo hereda la licencia del base; comprobar terminos originales de Qwen3.8-27B antes de uso comercial.
- **Es una cuantizacion**: no es un modelo entrenado, sino derivado; los resultados de mayor calidad se obtienen en Q4_K_M, mientras IQ4_XS o Q3_K_XL sacrifican precision por VRAM.
- **Censura reducida**: la condicion «uncensored» implica que el modelo puede generar contenido no apto; no se recomienda su uso directo en atencion al cliente o productos finales sin filtros de salida.
- **Modelo reciente**: creado el 27-12-2026, muy pocas horas de vida; escaso historial de validacion por terceros (0 likes, 2972 descargas).
- **Benchmarks propios**: todas las cifras provienen de tests diseñados por el autor sobre un hardware concreto (RX 7900 XTX + ROCm 7.14); no hay evaluaciones independientes.
- **Requisitos de vision**: el multimodal requiere cargar aparte el mmproj-F16.gguf y usar la opcion `--mmproj`; no es opcional.
- **Idiomas**: no disponibles; no consta soporte multilingue especifico.
- **RSM recurrente**: los tensores `ssm_out.weight` promovidos a F16 son una modificacion del autor; otras pipelines de cuantizacion no documentan el mismo procedimiento.

## Enlaces

- Hugging Face: https://huggingface.co/smoothovalrock/Qwen3.8-27B-Plato-v1-Heretic-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Companion «clean»: https://huggingface.co/smoothovalrock/Qwen3.8-27B-Plato-v1-Coding-GGUF
- Vanilla Heretic de referencia: https://huggingface.co/0bserverx/Qwen3.8-27B-Heretic-Q4_K_M
- Stock UD-Q4_K_M (unsloth): https://huggingface.co/unsloth/Qwen3.8-27B-UD-Q4_K_M
- Codigo y harnesses: https://github.com/Clifford-Swartz/platos-key
- Notas del autor: https://smoothovalrock.substack.com
- X del autor: https://x.com/SmoothOvalRock
