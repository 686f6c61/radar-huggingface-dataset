# sjoe1244/Qwen4-35B-A3B-Uncensored-Heretic-v3-exl3-4.0bpw-h4-v4-mtp4-ng4

## Resumen

`sjoe1244/Qwen4-35B-A3B-Uncensored-Heretic-v3-exl3-4.0bpw-h4-v4-mtp4-ng4` es una cuantización EXL3 de 4.0 bits por peso (bpw) del modelo `OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3`, una variante "heretic" (abliterada, sin rechazos) de `Qwen/Qwen4-35B-A3B`. El modelo original es un transformer de arquitectura MoE (mixture of experts) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token. La cuantización la firma el usuario `sjoe1244` y está pensada para su uso con ExLlamaV3 y TabbyAPI.

La relevancia de esta ficha radica en que empaqueta en un único repositorio (30,6 GB, 27 archivos) el decodificador MoE, la cabeza de salida, el codificador de visión, la cabeza MTP (draft model integrado para decodificación especulativa) y la tabla de embeddings n-gram (PLE), todo cuantizado a 4 bits. Esto permite inferencia multimodal (imagen-texto-a-texto) con un solo modelo y sin descargar un draft model separado.

Requiere `exllamav3` 1.7.0 o superior (probado con 1.7.6) y está optimizado para una sola GPU con 24 GB de VRAM. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) con codificador de visión y cabeza MTP |
| Parametros totales | 35B (según nombre del modelo base; metadatos del Hub indican 9.964.199.552 pesos en este repo cuantizado) |
| Parametros activos | ~3B (según nombre "35B-A3B") |
| Longitud de contexto | 32.768 tokens (configuración recomendada) |
| Tipos de cuantizacion | EXL3 4.0 bpw (decodificador, lm_head, visión y MTP a 4 bits; tabla n-gram a 4-bit K=4); algunos tensores pequeños en 16-bit |
| Idiomas soportados | No disponible (no declarados en el repo ni en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3, 3 shards) + `ngram_embedding.safetensors` |

## Arquitectura y entrenamiento

El modelo original `Qwen/Qwen4-35B-A3B` es un transformer MoE de aproximadamente 35.000 millones de parámetros totales y unos 3.000 millones activos por token. Sobre esa base, `OS-Software` aplicó la técnica "Heretic" (abliteración) para eliminar los mecanismos de rechazo, y `sjoe1244` realizó la cuantización EXL3 con `convert.py` usando el parámetro de cuantización `-b 4 -hb 4 -vb 4 -mb 4 -ngb 4` (decodificador, lm_head, visión, MTP y n-gram a 4 bits). La calibración se realizó con 250 filas × 2048 columnas, bookcode `mul1` y escalas automáticas.

Puntos técnicos destacables: la cabeza MTP (multi-token prediction) está integrada y cuantizada a 4 bits dentro de los shards, lo que habilita decodificación especulativa sin un draft model externo (se activa en TabbyAPI con `draft_model: {draft_mode: mtp}`). La tabla `ngram_embedding.safetensors` es la tabla de embeddings n-gram (PLE) del propio modelo, cuantizada a 4 bits con `exl3_ngram_trellis` K=4 (160.003.584 filas, 10.560.262.040 bytes); se lee de disco por defecto y puede cargarse en RAM del sistema (10,6 GB) con `ngram_ram: true`, sin consumir VRAM. Algunos tensores pequeños permanecen en 16 bits (embeddings, PLE, hyper-connection mixer, `hc_expand`, patch embedding visual y `mtp_stack_out`).

## Capacidades

- Generación de texto conversacional en modo multirrol.
- Razonamiento con niveles de pensamiento: off, low, high y xhigh; los niveles altos emiten etiquetas think.
- Generación de código y texto técnico (la decodificación especulativa MTP acelera especialmente la generación de código).
- Visión: entrada de imagen (pipeline `image-text-to-text`), con codificador ejecutado en 4 bits; la model card reporta una prueba sintética de formas y colores correcta.
- Soporte de decodificación especulativa mediante MTP integrado.
- Capacidad de tool calling / function calling: no disponible en la información proporcionada.
- Uso como agente multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada (no se declaran idiomas).

## Casos de uso

- Asistente conversacional en local sin filtros de rechazo: el modelo abliterado evita los bloqueos de refusal típicos, útil para prototipado y evaluación de sistemas conversacionales en ámbitos donde el filtrado corporativo es restrictivo; cabe en una RTX 3090 Ti de 24 GB.
- Generación de código asistida con baja latencia: con MTP activado, la model card reporta 238–250 tok/s en generación de código frente a ~160 tok/s sin MTP, lo que lo hace adecuado para autocompletado o generación en bucles interactivos.
- Descripción y análisis de imágenes: el pipeline `image-text-to-text` con codificador de visión a 4 bits permite construir aplicaciones de captioning o extracción de información visual con un solo repositorio.
- Razonamiento multi-paso controlado: los niveles de razonamiento off/low/high/xhigh permiten ajustar el coste computacional y la profundidad de razonamiento según la tarea (por ejemplo, high para análisis matemático o depuración de código).
- Despliegue con TabbyAPI/ExLlamaV3 en estaciones de trabajo de 24 GB: el modelo completo cabe con contexto de 32.768 tokens y `cache_mode: "4,4"`, consumiendo entre ~18,7 y ~19,1 GB de VRAM según se active MTP.
- Investigación sobre seguridad y alineación: al ser una variante abliterada, sirve como referencia para estudiar el efecto de eliminar la alineación de rechazo sobre calidad y sesgo.
- Prototipos de agentes conversacionales con memoria de contexto largo: los 32.768 tokens de ventana permiten gestionar conversaciones multi-turno extensas o documentos largos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta pruebas de rendimiento en inferencia con TabbyAPI y ExLlamaV3 1.7.6 sobre una RTX 3090 Ti (24 GB), `cache_mode: "4,4"`, 32.768 de contexto, batch 1 y decodificación greedy:

| Configuracion | VRAM (MiB) |
|---|---|
| MTP + `ngram_ram: true` | 19.084 |
| MTP off | 18.668 |

| Configuracion | Prosa sin razonamiento | Codigo sin razonamiento | Prosa con razonamiento alto | Codigo con razonamiento alto |
|---|---|---|---|---|
| MTP + `ngram_ram: true` | 149 tok/s | 238 tok/s | 150 tok/s | 195 tok/s |
| MTP, tabla n-gram en disco | 150 tok/s | 250 tok/s | — | — |
| MTP off, `ngram_ram: true` | 161 tok/s | 159 tok/s | 162 tok/s | 158 tok/s |

La carga en frío tarda 46 segundos. Con MTP, se aceptan aproximadamente el 60–65 % de los borradores en código (aceleración del ~50 %) frente al 24–25 % en prosa (ralentización del ~7 %).

## Requisitos de hardware

- VRAM estimada: ~18,7 GB con MTP desactivado y ~19,1 GB con MTP activado sobre una RTX 3090 Ti (24 GB) en configuración de la model card (contexto 32.768, `cache_mode: "4,4"`, batch 1).
- GPU recomendadas: una GPU Ampere o posterior con al menos 24 GB de VRAM (RTX 3090, 3090 Ti, RTX 4090, A6000). En GPUs Hopper (H100) o datacenter habrá más margen para contexto y batching, aunque no se reportan pruebas.
- Cabe en GPU consumer: sí, en RTX 3090/3090 Ti y RTX 4090 (24 GB) con la configuración reportada; con GPUs de 16 GB no se garantiza.
- Opciones de despliegue: TabbyAPI sobre ExLlamaV3 (versión 1.7.0+ requerida; probado con 1.7.6). llama.cpp, GGUF, vLLM y Ollama no son compatibles con estos pesos EXL3.
- Latencia y throughput estimados: según la model card, 149–250 tok/s en una RTX 3090 Ti con batch 1 y decodificación greedy, dependiendo del modo (MTP on/off y tipo de contenido).
- La tabla n-gram (`ngram_embedding.safetensors`) puede alojarse en RAM del sistema (~10,6 GB con `ngram_ram: true`) para evitar lecturas de disco; nunca ocupa VRAM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sjoe1244/Qwen4-35B-A3B-Uncensored-Heretic-v3-exl3-4.0bpw | 35B totales / ~3B activos | 32.768 tokens | EXL3 4.0 bpw | Apache 2.0 | Hugging Face (0 descargas) |
| OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3 | 35B totales / ~3B activos | no disponible | BF16 | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B | 35B totales / ~3B activos | no disponible | BF16 | Apache 2.0 | Hugging Face |
| Export EXL3 6.0 bpw de Qwen4 (mencionado en la model card) | 35B totales / ~3B activos | no disponible | EXL3 6.0 bpw, tabla n-gram K=6 | Apache 2.0 | no disponible |

La comparativa de rendimiento numérico entre estos modelos no está disponible; la model card solo indica que esta versión usa la tabla n-gram propia del modelo (K=4) en lugar de la tabla estándar K=6 de las exportaciones previas a 6.0 bpw.

## Limitaciones y advertencias

- Es una variante abliterada (sin mecanismos de rechazo): puede generar contenido sensible o inapropiado y carece de los salvaguardas Alineación del modelo base. No apta para producción sin capas de moderación externas.
- Riesgo de alucinación: no se reportan evaluaciones de fidelidad; el uso abliterado puede aumentar la confianza en respuestas incorrectas.
- Idiomas soportados no declarados; no hay garantía de rendimiento multilingüe más allá de lo que herede el modelo base.
- Requiere `exllamav3` 1.7.0 o superior y TabbyAPI; no es utilizable con llama.cpp, Ollama, GGUF o vLLM.
- El repositorio pesa 30,6 GB y la tabla n-gram (10,56 GB) debe estar en la misma carpeta que los shards o cargarse en RAM del sistema.
- El rendimiento de MTP depende del tipo de tarea: acelera código (~50 %) pero ralentiza prosa (~7 %).
- Licencia Apache 2.0 heredada; el uso comercial está permitido, pero se recomienda revisar la model card del modelo base y `NOTICE.txt` para los avisos de uso del modelo fuente.
- El encabezado de la model card aparece truncado en la información proporcionada; la configuración recomendada de TabbyAPI puede estar incompleta en el extracto.
- Se recomienda nivel de razonamiento alto solo cuando el coste de latencia sea aceptable; los niveles xhigh no han sido validados en la model card.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sjoe1244/Qwen4-35B-A3B-Uncensored-Heretic-v3-exl3-4.0bpw-h4-v4-mtp4-ng4
- Modelo base (heretic v3): https://huggingface.co/OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- Heretic (p-e-w): https://github.com/p-e-w
- Notas del tokenizer: README-tokenizer.md (en el repositorio)
- Aviso de atribución: `NOTICE.txt` (en el repositorio)
