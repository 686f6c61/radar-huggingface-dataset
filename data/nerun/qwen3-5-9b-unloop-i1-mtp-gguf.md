# nerun/Qwen3.5-9B-Unloop-i1-MTP-GGUF

## Resumen

Qwen3.5-9B-Unloop-i1-MTP-GGUF es un repositorio de cuantizaciones GGUF del modelo occ-ai/Qwen3.5-9B-Unloop, un modelo de 9.000 millones de parámetros de la familia Qwen 3.5, generado por el usuario nerun con llama.cpp (build b12977). El repositorio distribuye 16 archivos de pesos en distintos niveles de cuantización (desde IQ2_XS de 3,4 GiB hasta BF16 de 16,9 GiB), además de tres proyectores multimodales mmproj para capacidades de visión y los ficheros fuente usados para generar las cuantizaciones.

La particularidad técnica del repositorio es la inclusión de un bloque MTP (Multi-Token Prediction) embebido en cada cuantización, que habilita decodificación especulativa en llama.cpp mediante `--spec-type draft-mtp`, y el reemplazo de la plantilla de chat por la versión v22.5 de froggeric/Qwen-Fixed-Chat-Templates, incrustada en los metadatos del GGUF. El modelo base se presenta como una variante de Qwen 3.5 9B orientada a eliminar los bucles degenerados en la generación: según el autor, Unloop registra un 0,5 % de cortes (1 de 210) frente al 45,2 % del Qwen 3.5 9B original.

El interés actual del repositorio radica en que ofrece una vía práctica de despliegue local de un modelo de 9B con razonamiento, código, uso de herramientas y visión, con cuantizaciones que caben en GPUs de consumo (desde ~3,7 GB en IQ2_XS hasta ~18,2 GB en BF16) y con decodificación especulativa integrada para mejorar el throughput.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el modelo base es de la familia Qwen 3.5; el repositorio es una cuantización GGUF) |
| Parametros totales | 9B (según el nombre del modelo; recuento de parámetros sin verificar según Hugging Face) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el ejemplo de uso de llama-server pasa `-c 0` y `-fitc 32768`, pero no se especifica el contexto nativo del modelo) |
| Tipos de cuantizacion | IQ2_XS, IQ2_S, IQ2_M, Q2_K, IQ3_XXS, IQ3_XS, IQ3_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, BF16 (las cuantizaciones i1 usan importance matrix; Q8_0 y BF16 no) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | GGUF (llama.cpp); incluye mmproj GGUF para visión y ficheros fuente imatrix.gguf y MTP-donor.gguf |

## Arquitectura y entrenamiento

El repositorio no describe la arquitectura interna del modelo base, solo indica que pertenece a la familia Qwen 3.5 y que tiene 9B parámetros. El proceso de generación de las cuantizaciones sí está documentado: conversión a BF16 con `convert_hf_to_gguf.py` (llama.cpp b12977), cálculo de la importance matrix con `llama-imatrix` sobre una copia BF16 usando el dataset de calibración calibration_datav3 de bartowski1182, y cuantización con `llama-quantize --imatrix`. Los archivos Q8_0 y BF16 no emplean importance matrix (Q8_0 la ignora por diseño y BF16 es el modelo fuente sin cuantizar).

La innovación técnica destacable es la integración del bloque MTP (Multi-Token Prediction) embebido en cada cuantización, que permite usar decodificación especulativa en llama.cpp con `--spec-type draft-mtp --spec-draft-n-max 2`. Además, la plantilla de chat se sustituyó por la versión v22.5 de froggeric/Qwen-Fixed-Chat-Templates, incrustada en `tokenizer.chat_template`, sin modificar los tensores. El autor también documenta que ciertos niveles de cuantización fueron descartados por degradación excesiva (IQ1_S, IQ1_M, IQ2_XXS) o por estar igualados o superados por cuantizaciones más pequeñas (Q2_K_S, Q3_K_S, IQ3_S, Q3_K_M, Q4_0, IQ4_NL, Q4_1), con informes de divergencia KL publicados en el repositorio.

## Capacidades

- Generación de texto conversacional y razonamiento (etiquetas think, según los tags `reasoning`).
- Generación de código y tareas de programación (tags `code`).
- Flujos agénticos y uso de herramientas (tag `agentic`).
- Capacidades de visión mediante los proyectores mmproj (tag `vision`), cargados con `--mmproj`.
- Decodificación especulativa con MTP embebido para acelerar la inferencia.
- Plantilla de chat corregida (Qwen-Fixed-Chat-Templates v22.5) integrada en los metadatos del GGUF.
- Soporte de tool calling / function calling: no disponible explícitamente en la información proporcionada.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Asistente conversacional local: el modelo puede ejecutarse en una GPU de consumo con cuantizaciones Q4_K_M (~5,9 GB) o IQ4_XS (~5,5 GB) usando llama-server, con plantilla de chat ya incrustada y sin necesidad de pasar `--chat-template-file`.
- Programación asistida en el IDE: con los tags `code` y `agentic`, el modelo puede integrarse en flujos de autocompletado y generación de parches; el autor advierte que en tareas de código existen modelos mejores en la clase 8–9B, por lo que conviene usarlo como asistente general más que como coder especializado.
- Análisis de imágenes y documentos con texto: cargando `mmproj-Q8_0.gguf` (~624 MB) junto a cualquier cuantización se habilita el pipeline de visión para descripción de imágenes, extracción de texto o preguntas sobre capturas.
- Generación de código con decodificación especulativa: activando `--spec-type draft-mtp --spec-draft-n-max 2` se aprovecha el bloque MTP embebido para reducir la latencia por token en respuestas largas.
- Flujos agénticos multi-paso: el modelo está etiquetado como `agentic` y su comportamiento sin bucles (0,5 % de cortes frente al 45,2 % del Qwen 3.5 9B original) lo hace adecuado para cadenas de razonamiento y llamadas a herramientas donde los bucles degenerados son un riesgo operativo.
- Despliegue en entornos con VRAM limitada: las cuantizaciones IQ2_XS (~3,7 GB) e IQ2_S (~3,8 GB) permiten ejecutar el modelo en GPUs de 6–8 GB, aunque el autor descartó niveles aún más bajos por degradación.
- Razonamiento con modo think: el tag `reasoning` indica soporte de razonamiento explícito, útil en tareas de matemáticas o análisis donde se requiere cadena de pensamiento antes de la respuesta final.

## Benchmarks y rendimiento

El autor publica resultados en el benchmark propio 3L2Mark (leaderboard en nerun.github.io/3L2Mark). Según la model card, una diferencia inferior a 4 puntos entre modelos queda dentro del margen de error. Los datos disponibles son:

| Modelo | Cortes / bucles | Observaciones |
|---|---|---|
| Qwen3.5-9B-Unloop | 0,5 % (1 de 210: 1 por longitud, 0 por bucle) | Usa de media un 7 % menos de tokens para responder |
| PentaCoder (2.º mejor Qwen 3.5 9B) | 14,8 % (31 de 210: 3 por longitud, 28 por bucle) | Unloop solo pierde frente a PentaCoder en Python (4,2 puntos) y SQL (1,4 puntos) |
| Qwen 3.5 9B original | 45,2 % | Referencia de la familia |

No se han publicado en la información disponible resultados numéricos de benchmarks estándar (MMLU, HumanEval, GSM8K) para este modelo. El autor menciona que NVIDIA Nemotron 3.5 Bolt es el modelo más fuerte en código dentro de la categoría 8–9B.

## Requisitos de hardware

- VRAM estimada para inferencia (tamaño de los pesos GGUF, sin contar KV cache): desde ~3,7 GB (IQ2_XS) hasta ~18,2 GB (BF16). Las cuantizaciones intermedias más usadas rondan 5,5–6,8 GB (IQ4_XS a Q5_K_M).
- Proyector de visión adicional: 624 MB (mmproj-Q8_0) o ~918–922 MB (mmproj-F16/BF16).
- GPU recomendadas: no disponibles de forma explícita. Por tamaño de pesos, las cuantizaciones IQ2–Q3 caben en GPUs de 6–8 GB; Q4_K_M (~5,9 GB) y Q5_K_M (~6,8 GB) en GPUs de 8–12 GB; Q6_K (~7,6 GB) y Q8_0 (~9,8 GB) en GPUs de 12–16 GB; BF16 (~18,2 GB) requiere 24 GB o más (RTX 4090, A100, H100).
- Cabe en GPU de consumo: sí, en la mayoría de cuantizaciones (desde IQ2_XS hasta Q8_0 según la VRAM disponible).
- Opciones de despliegue: llama.cpp (llama-server o llama-cli), con soporte de `-ngl auto`, `-c 0`, `-fit on`, `-fitc 32768`, `-fa on`, `-np 1`, `-ctk q8_0 -ctv q8_0`, y decodificación especulativa `--spec-type draft-mtp --spec-draft-n-max 2`. Requiere llama.cpp b12343 o superior (v1.0.0 = b12359, v1.1.0 = b12774, v1.1.1 = b12977); versiones anteriores fallan al cargar por un tensor ausente (`blk.0.ssm_beta.weight`).
- Latencia y throughput estimados: no disponibles. El autor indica que Unloop usa un 7 % menos de tokens por respuesta que PentaCoder, lo que reduce el coste total de generación, pero no publica cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (3L2Mark) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B-Unloop (este repo, GGUF) | 9B | No disponible | 0,5 % de cortes; 7 % menos tokens que PentaCoder | No disponible | Hugging Face (nerun/Qwen3.5-9B-Unloop-i1-MTP-GGUF) |
| Qwen 3.5 9B original | 9B | No disponible | 45,2 % de cortes | No disponible | Familia Qwen 3.5 |
| PentaCoder (Qwen 3.5 9B) | 9B | No disponible | 14,8 % de cortes; mejor en Python (+4,2) y SQL (+1,4) | No disponible | No disponible en la información |
| NVIDIA Nemotron 3.5 Bolt (E4B) | No disponible (etiqueta E4B) | No disponible | El autor lo señala como el más fuerte en código de la categoría 8–9B | No disponible | Hugging Face (unsloth/NVIDIA-Nemotron-3.5-Bolt-E4B-GGUF) |

## Limitaciones y advertencias

- El autor reconoce explícitamente que existen mejores modelos para código en la clase 8–9B (señala a NVIDIA Nemotron 3.5 Bolt como el más fuerte en esa categoría).
- La licencia no está disponible en la información proporcionada; antes de uso comercial debe verificarse la licencia del modelo base occ-ai/Qwen3.5-9B-Unloop y de la familia Qwen 3.5.
- Los idiomas soportados no están documentados en la información disponible.
- La longitud de contexto nativa no está documentada; el ejemplo de uso fija `-fitc 32768`, pero no confirma el máximo del modelo.
- Riesgo de alucinación: no evaluado en la información disponible; los benchmarks publicados miden cortes y bucles, no veracidad factual.
- Sesgos conocidos: no disponibles.
- Los niveles de cuantización IQ1_S, IQ1_M e IQ2_XXS se descartaron por degradación excesiva, y Q2_K_S, Q3_K_S, IQ3_S, Q3_K_M, Q4_0, IQ4_NL y Q4_1 por estar igualados o superados por cuantizaciones más pequeñas; usar niveles por debajo de IQ2_XS no es recomendable.
- Los archivos requieren llama.cpp b12343 o superior; versiones antiguas fallan con un error de tensor ausente (`blk.0.ssm_beta.weight`).
- El tamaño del repositorio es de 150,8 GB, por lo que conviene descargar solo el archivo de cuantización y el mmproj necesarios, no el repositorio completo.
- El recuento de parámetros de Hugging Face figura como no verificado; el tamaño de 9B procede del nombre del modelo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nerun/Qwen3.5-9B-Unloop-i1-MTP-GGUF
- Modelo base: https://huggingface.co/occ-ai/Qwen3.5-9B-Unloop
- Plantillas de chat corregidas: https://huggingface.co/froggeric/Qwen-Fixed-Chat-Templates
- Leaderboard 3L2Mark: https://nerun.github.io/3L2Mark/leaderboard.html
- NVIDIA Nemotron 3.5 Bolt (GGUF): https://huggingface.co/unsloth/NVIDIA-Nemotron-3.5-Bolt-E4B-GGUF
- Dataset de calibración de bartowski1182: https://gist.github.com/bartowski1182/eb213dccb3571f863da82e99418f81e8
- Script de cuantización del autor: https://github.com/nerun/imatrix-gguf-quantizer
