# unreal36/Apex-Qwen4-35B-A3B-Abliterated

## Resumen

Apex-Qwen4-35B-A3B-Abliterated es una variante "abliterated" del modelo Apex-Qwen4-35B-A3B, publicado por el usuario Karl (`unreal36`) en Hugging Face. Se trata de un modelo de lenguaje y vision (pipeline `image-text-to-text`) de arquitectura MoE con 35 000 millones de parametros totales y 3 000 millones activos, derivado de la familia Qwen4 y con capacidad nativa de vision GUI (Qwen4VL).

La caracteristica principal de esta variante es la eliminacion quirurgica de la direccion de rechazo (refusal direction) mediante proyeccion ortogonal que preserva la norma, aplicada sobre el residual stream `attn_hyper_connection` de Qwen4. Segun la model card, el proceso no requiere reentrenamiento, no provoca deriva en la torre de vision y mantiene el rendimiento de razonamiento y codigo (la "Sanity Gate" pasa de 3/4 a 3/4). El objetivo es reducir rechazos innecesarios en prompts benignos pero sensibles, red team defensivo, ficcion creativa e investigacion tecnica de seguridad.

El modelo se distribuye en tres formatos: safetensors BF16, un formato propietario MXFP8 `.basalt` (47,8 GiB) para GPUs Blackwell y GGUF en cuantizaciones Q4_K_M, Q6_K y Q8_0. La licencia es Apache 2.0 y el unico idioma declarado es ingles. El repositorio ocupa 308,5 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) tipo transformer, con torre de vision Qwen4VL y decodificacion especulativa DFlash 2 |
| Parametros totales | 35B (35 000 millones) |
| Parametros activos | 3B (3 000 millones) |
| Longitud de contexto | 262 144 tokens (segun el ejemplo de arranque con `--max-context 262144`) |
| Tipos de cuantizacion | BF16, MXFP8 (`.basalt`), GGUF Q4_K_M, Q6_K y Q8_0 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, `.basalt` (MXFP8), GGUF |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura MoE con 35B parametros totales y 3B activos por token, lo que permite un coste de inferencia cercano al de un modelo de 3B manteniendo la capacidad de representacion de un modelo de 35B. Incorpora una torre de vision Qwen4VL para entrada de imagen y texto, orientada a tareas de GUI y comprension visual, y un mecanismo de decodificacion especulativa propio denominado DFlash 2, que acelera la generacion mediante un drafter dedicado.

La variante Abliterated se obtiene mediante proyeccion ortogonal que preserva la norma sobre la direccion de rechazo, aplicada en la capa 17 (SNR = 5,078) del residual stream `attn_hyper_connection`. Segun la model card, se modificaron 52 matrices de pesos con un delta relativo maximo de 0,02904, sin reentrenamiento y sin deriva en la torre de vision. Los datos de entrenamiento originales (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento y resolucion de problemas de codigo y STEM (la model card reporta una Sanity Gate de 3/4 antes y despues de la ablacion).
- Comprension de imagen y texto (pipeline `image-text-to-text`), con soporte nativo de vision GUI Qwen4VL.
- Modo de razonamiento extendido mediante etiquetas think (mencionado implicitamente en la model card al referirse al "full reasoning IQ").
- Decodificacion especulativa DFlash 2 para acelerar la inferencia.
- Comportamiento con rechazos reducidos en prompts benignos pero sensibles, red team defensivo, ficcion creativa e investigacion de seguridad tecnica.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun el campo `language`; la model card reporta 0 fugas de idiomas CJK tras la ablacion.

## Casos de uso

- Asistente local sin filtros para investigacion de seguridad: el modelo puede analizar prompts de red team, tecnicas de defensa y analisis de vulnerabilidades sin rechazos innecesarios, gracias a la ablacion de la direccion de rechazo en la capa 17.
- Escritura creativa de ficcion con contenido sensible: la reduccion de rechazos permite generar narrativa con violencia, temas adultos o dialogos dificiles sin bloqueos, manteniendo el ingles como idioma de salida.
- Automatizacion de interfaces graficas (GUI agents): la torre de vision Qwen4VL permite interpretar capturas de pantalla y generar acciones sobre interfaces, con un contexto de hasta 262 144 tokens para mantener el historial de la sesion.
- Analisis de documentos tecnicos con imagenes: el pipeline `image-text-to-text` permite extraer informacion de diagramas, tablas y capturas combinadas con texto largo dentro de la ventana de contexto.
- Inferencia local en GPU de consumo: las cuantizaciones GGUF Q4_K_M y Q6_K permiten ejecutar el modelo en llama.cpp, Ollama o LM Studio en equipos con VRAM limitada, aprovechando que solo 3B parametros estan activos por token.
- Despliegue en GPUs Blackwell con MXFP8: el formato `.basalt` de 47,8 GiB esta pensado para RTX 5090 y GPUs Blackwell, con un ejemplo de arranque que reserva 48 GiB y cero spill a SSD.
- Generacion de codigo y asistencia tecnica: el modelo mantiene su Sanity Gate de codigo y STEM tras la ablacion, por lo que puede usarse como asistente de programacion en entornos donde se requiera menor censura en explicaciones de exploits o tecnicas ofensivas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas internas del proceso de ablacion:

| Metrica | Antes | Despues |
|---|---|---|
| Tasa de rechazo en prompts benignos-sensibles | no disponible | 0/8 (0,0%) |
| Sanity Gate de codigo / STEM | 3/4 | 3/4 |
| Fugas de idiomas CJK | no disponible | 0 |
| Bucles de repeticion | no disponible | 0 |
| Matrices de pesos modificadas | no aplica | 52 (delta relativo maximo 0,02904) |
| Capa de rechazo optima | no aplica | 17 (SNR = 5,078) |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: no disponible de forma explicita; el repositorio completo ocupa 308,5 GB, por lo que el peso BF16 ronda esa magnitud y no cabe en GPUs de consumo.
- VRAM estimada en MXFP8 `.basalt`: 47,8 GiB segun el archivo `Apex-Qwen4-35B-A3B-Abliterated-MXFP8.basalt`; el ejemplo de arranque usa `--resident-budget-gib 48`.
- VRAM estimada en GGUF: no disponible; las cuantizaciones Q4_K_M, Q6_K y Q8_0 reducen el peso respecto a BF16, pero no se indican tamanos concretos.
- GPU recomendadas: RTX 5090 (Blackwell) para el formato `.basalt` MXFP8; GPUs con 48 GiB o mas de VRAM para MXFP8; para GGUF se recomienda consultar el tamano de cada archivo.
- Cabe en GPU de consumo: si, en formato GGUF Q4_K_M o Q6_K mediante llama.cpp, Ollama o LM Studio, aunque el tamano exacto de cada cuantizacion no esta disponible.
- Opciones de despliegue: Basalt (`basalt serve`), llama.cpp, Ollama, LM Studio, transformers (safetensors). El ejemplo de la model card usa `basalt serve --max-running 2 --vision dynamic --media-cache --max-context 262144 --resident-budget-gib 48`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Apex-Qwen4-35B-A3B-Abliterated | 35B totales / 3B activos (MoE) | 262 144 | Apache 2.0 | Hugging Face, safetensors, `.basalt`, GGUF |
| Apex-Qwen4-35B-A3B (flagship) | 35B totales / 3B activos (MoE) | no disponible | Apache 2.0 | Hugging Face, incluye NVFP4, FP8 y MLX |
| Otros modelos MoE de ~35B con vision | no disponible | no disponible | no disponible | no disponible |

La comparativa con alternativas de la misma categoria no esta disponible en la informacion proporcionada. El unico modelo claramente comparable es el flagship `unreal36/Apex-Qwen4-35B-A3B`, del que esta variante es un "companion twin" abliterated; segun la model card, el flagship incluye benchmarks completos de 2 009 tareas, NVFP4, FP8 y MLX para Apple Silicon, mientras que la variante abliterated prioriza la reduccion de rechazos.

## Limitaciones y advertencias

- La ablacion elimina la direccion de rechazo, por lo que el modelo puede generar contenido sensible, ofensivo o potencialmente peligroso; la model card responsabiliza al usuario de cumplir la legislacion aplicable.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no disponible; no se han publicado evaluaciones de fidelidad.
- Limitaciones de contexto o idioma: el unico idioma declarado es el ingles; no hay evidencia de soporte multilingue.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el comportamiento sin filtros puede incumplir politicas de plataformas o normativas sectoriales.
- El formato `.basalt` MXFP8 es propietario y requiere Basalt v0.7.3 o superior; no es portable a otros runners.
- El repositorio ocupa 308,5 GB, lo que implica requisitos de almacenamiento considerables si se descargan todos los formatos.
- No se han publicado benchmarks externos (MMLU, HumanEval, GSM8K) que permitan verificar el rendimiento declarado.
- El modelo se publico en diciembre de 2026 y no registra descargas ni likes, por lo que no hay validacion comunitaria disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/unreal36/Apex-Qwen4-35B-A3B-Abliterated
- Modelo base (flagship): https://huggingface.co/unreal36/Apex-Qwen4-35B-A3B
- Informe de ablacion (`PHASE7B_ABLIT_REPORT.json`): no disponible como enlace directo en la informacion proporcionada
- Paper, blog, repositorio o demo adicionales: no disponible
