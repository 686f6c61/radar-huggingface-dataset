# omegathuns/Inkling-2-Mini-26B-A1.5B-Warp-Speed-DECKARD-Heretic-Turbo-Brilliance-50X-V2-AGI-gguf

## Resumen

Inkling-2-Mini-26B-A1.5B-Warp-Speed-DECKARD-Heretic-Turbo-Brilliance-50X-V2-AGI-gguf es una cuantizacion GGUF publicada por el usuario omegathuns (proyecto DavidAU) sobre el modelo base thinkingmachines/Inkling-2-Mini. Se trata de un ajuste fino en dos etapas sobre una base "heretic" (sin censura, segun el autor), orientado a reducir el coste computacional del modelo original mediante la ejecucion de una sola pasada del transformador con bucles en lugar de tres, lo que multiplica la velocidad de generacion a costa de parte de la calidad en tareas complejas.

El modelo original es un MoE disperso de 26.070.385.152 parametros totales con 128 expertos y 8 activados por token, con arquitectura de transformador con bucles (16 capas internas procesadas tres veces en la version original). Segun el autor, la version original equivale a 26B-A3B y, por el efecto del bucle, a unos 5,4B activos; esta variante "Warp Speed" declara 26B-A1.5B al ejecutar una sola pasada, lo que dispara el rendimiento hasta 225-235 tokens por segundo en una RTX 5090 con cuantizacion Q4_K_M.

La relevancia de esta ficha es doble: documenta una practica habitual en el ecosistema open source (fine-tunes y cuantizaciones comunitarias sobre modelos base) y advierte de los compromisos asociados. El autor reconoce explicitamente que la version de tres pasadas obtiene mejores resultados en tareas complejas y benchmarks, mientras que esta version prioriza velocidad y razonamiento compactado. El repositorio incluye ademas el sistema propietario "Turbo Brilliance" con 27 modos de razonamiento, 27 modos instruct y 9 modos xhigh, ademas de constructs de personalidad, cuya eficacia no esta validada de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso con bucles (16 capas internas, 1 pasada en esta variante) |
| Parametros totales | 26.070.385.152 |
| Parametros activos | 1.5B (declarado por el autor para esta variante de 1 pasada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (Q4_K_M mencionado; el autor indica tres cuantizaciones subidas) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repositorio de 55,5 GB) |

## Arquitectura y entrenamiento

El modelo base es un MoE disperso con 128 expertos, 8 activados por token, sobre un transformador con bucles: 16 capas internas procesadas tres veces mas capas externas procesadas una vez. El autor indica que el modelo original se comporta como un 26B-A3B y, por el efecto del bucle, como unos 5,4B activos. Esta variante "Warp Speed" reduce el bucle a una sola pasada, lo que segun el autor rebaja los parametros activos a 1,5B y duplica con creces la velocidad (de 80-100 T/s a 225-235 T/s en RTX 5090 con Q4_K_M).

El ajuste fino se realizo en dos etapas: la primera sobre cinco datasets "HEAVY DECKARD" partiendo de una base heretic, y la segunda sobre dos datasets de razonamiento y modificacion de conocimiento. El autor menciona el uso de Unsloth y de una imatrix "NEO", ademas de una compactacion del razonamiento (reduccion a la mitad o menos). No se detalla el numero de tokens de entrenamiento, la composicion exacta de los datasets ni si se aplico RLHF o DPO. El pipeline declarado es image-text-to-text, aunque no se aportan detalles sobre el componente de vision.

## Capacidades

- Generacion de texto conversacional y de razonamiento con modo thinking (etiquetas think) y razonamiento compactado.
- Generacion de codigo, segun los tags del repositorio (coder).
- Escritura creativa, ficcion, narrativa y roleplaying en multiples generos.
- Sistema "Turbo Brilliance" con 27 modos de razonamiento, 27 modos instruct y 9 modos xhigh, activables mediante prompts o API.
- Constructs de personalidad (15 AI Constructs, 5 Super AI Constructs, 21 AGI Constructs) orientados a tareas de brainstorming, negocio, docencia y agentes.
- Capacidad multimodal declarada en el pipeline (image-text-to-text), sin documentacion adicional.
- Soporte multilingue limitado a ingles y chino.
- No se documenta soporte de tool calling ni de razonamiento multi-paso agentico mas alla de los constructs mencionados.

## Casos de uso

- Generacion de codigo asistida en local: el modelo puede integrarse en editores o pipelines de CI/CD para autocompletado y generacion de parches, con la ventaja de ejecutarse en una unica GPU consumer gracias a su bajo numero de parametros activos.
- Escritura creativa y ficcion por entregas: los modos de escritura creativa y roleplaying permiten mantener personajes y estilos a lo largo de sesiones, aunque el contexto maximo no esta documentado.
- Prototipado rapido de asistentes conversacionales: la velocidad de 225-235 T/s reduce la latencia percibida en demos interactivas y pruebas de concepto.
- Generacion de resumenes y reescritura en ingles y chino: adecuado para flujos de trabajo bilingues en entornos de documentacion tecnica.
- Experimentacion con tecnicas de razonamiento: los 27 modos de razonamiento y 9 modos xhigh permiten comparar estilos de pensamiento en investigacion sobre prompting.
- Despliegue en hardware de gama alta para consumo: con una RTX 5090 y cuantizacion Q4_K_M se obtiene un throughput alto para tareas generales, segun las cifras del autor.
- Educacion y tutoria automatizada: el construct "Universal Teacher" esta disenado para explicaciones paso a paso, aunque su calidad no ha sido evaluada de forma independiente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor unicamente aporta cifras de velocidad: 225-235 tokens por segundo con cuantizacion Q4_K_M en una RTX 5090 para esta variante de una pasada, frente a 80-100 T/s del modelo original de tres pasadas en el mismo hardware. No se ofrecen resultados de MMLU, HumanEval, GSM8K ni de ninguna otra prueba estandar.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; con 26B parametros totales y cuantizacion Q4_K_M, el peso ronda los 15-16 GB, por lo que se necesita una GPU con al menos 16-24 GB de VRAM.
- GPU recomendadas: RTX 5090 (cifras aportadas por el autor), A100 y H100 para despliegues con mayor concurrencia; no hay datos para RTX 4090.
- Cabe en GPU consumer de gama alta (RTX 5090, 32 GB); en tarjetas de 16 GB puede requerir offload parcial a CPU.
- Opciones de despliegue: llama.cpp (se exige version de noviembre de 2026 o posterior, build B12600+), y por extension Ollama y otros frontends basados en llama.cpp. No se confirma soporte en vLLM ni TGI.
- Latencia y throughput: 225-235 T/s en RTX 5090 con Q4_K_M segun el autor; el soporte de MTP (multi-token prediction) no esta disponible todavia.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Este modelo (Warp Speed, 1 pasada) | 26B | 1,5B | no disponible | apache-2.0 | Fine-tune comunitario, 225-235 T/s en RTX 5090 |
| Inkling-2-Mini original (3 pasadas) | 26B | ~5,4B | no disponible | no disponible | Mejor calidad en tareas complejas y benchmarks segun el autor |
| Fine-tune "Deckard" (3 pasadas, pendiente) | 26B | ~5,4B | no disponible | no disponible | Anunciado por el autor, sin publicar |

No se dispone de datos de benchmarks para establecer una comparacion cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- La reduccion a una sola pasada del transformador con bucles implica, segun el propio autor, peor rendimiento en tareas complejas y en algunos benchmarks frente a la version de tres pasadas.
- El modelo esta marcado como "heretic" y "abliterated" (sin censura); puede generar contenido inapropiado y requiere filtros externos en produccion.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no hay evaluaciones independientes que lo cuantifiquen.
- Idiomas limitados a ingles y chino; el castellano no esta oficialmente soportado.
- Longitud de contexto no documentada, lo que dificulta planificar casos de uso con documentos largos.
- El sistema "Turbo Brilliance" y los constructs de personalidad son componentes propietarios del autor sin validacion externa; sus afirmaciones de rendimiento no deben tomarse como garantia.
- Requiere una version muy reciente de llama.cpp (build B12600+); versiones anteriores pueden no cargar los GGUF.
- El pipeline declarado es image-text-to-text, pero no se documenta el componente de vision ni su calidad.
- Uso comercial permitido por la licencia apache-2.0, pero conviene verificar las condiciones del modelo base original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/omegathuns/Inkling-2-Mini-26B-A1.5B-Warp-Speed-DECKARD-Heretic-Turbo-Brilliance-50X-V2-AGI-gguf
- Proyecto del autor (DavidAU): https://huggingface.co/DavidAU/Inkling-2-Mini-26B-The-DECKARD-Heretic-Uncensored-Turbo-Brilliance-50X-V2-AGI
- Perfil del autor: https://huggingface.co/DavidAU
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
