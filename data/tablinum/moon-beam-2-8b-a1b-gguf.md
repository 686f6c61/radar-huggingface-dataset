# tablinum/Moon-Beam-2-8B-A1B-GGUF

## Resumen

Moon-Beam 2 · 8B-A1B · GGUF es la distribucion cuantizada en formato GGUF del modelo tablinum/Moon-Beam-2-8B-A1B, un modelo de lenguaje de tipo mezcla de expertos (MoE) con 8.000 millones aproximados de parametros totales y unos 1.000 millones activos por token, disenado para conversaciones de contexto muy largo (hasta 3 millones de tokens). Lo desarrolla el usuario tablinum y se publica bajo licencia MIT, con pesos derivados del modelo base tablinum/Moon-Beam-2-8B-A1B.

Su rasgo diferenciador no es solo la ventana de contexto, sino el emparejamiento con un arnes externo, terrabeam, que mantiene un registro de sesion (session ledger) para recuperar pasajes relevantes en conversaciones de varios millones de tokens. La model card reporta que, sobre la tarea Staircase (100 tareas entre 8K y 3M tokens), el modelo solo resuelve 8 de 100, pero con el ledger llega a 77 de 100; con el pasaje correcto entregado directamente resuelve 99 de 100.

Es relevante ahora porque demuestra que un modelo de 8B puede operar sobre contextos de 3M tokens en hardware de consumo usando llama.cpp con cuantizacion y scaling YaRN almacenado en el propio archivo, algo que hasta hace poco requeria modelos mucho mayores o infraestructura de servidor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) con capas en bucle ("looped") y scaling YaRN; transformer |
| Parametros totales | 7.895.760.800 (segun metadatos del Hub) |
| Parametros activos | ~1B (denominacion A1B; valor exacto no disponible) |
| Longitud de contexto | Hasta 3M tokens (etiqueta "3M context"; ejemplo de ejecucion con -c 1048576) |
| Tipos de cuantizacion | GGUF en varias cuantizaciones; en los ejemplos de la model card se cita Q4_K_M y KV cache q8_0 |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (archivos de una pasada y de dos pasadas con sufijo -LOOP) |

## Arquitectura y entrenamiento

Moon-Beam 2 emplea una arquitectura transformer de mezcla de expertos con aproximadamente 8B de parametros totales y alrededor de 1B activos por token, segun la nomenclatura 8B-A1B. Incorpora capas recurrentes en bucle ("looped") y extension de contexto mediante YaRN, cuyos parametros de scaling van embebidos en el archivo GGUF, por lo que no es necesario configurarlos manualmente en llama.cpp. La model card distingue dos variantes de archivos: los de una sola pasada, compatibles con llama.cpp estandar, y los de dos pasadas con sufijo `-LOOP`, que requieren la build `mbloop-b2` de llama.cpp.

No se dispone de informacion publicada sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La model card recomienda los ajustes de muestreo de Ling-3.0-tiny (temperatura 1.0, top-p 0.95, top-k 20) y advierte explicitamente contra la decodificacion greedy o temperaturas bajas, que provocan bucles de repeticion en razonamiento largo. Menciona tambien modo de razonamiento con etiquetas think y recomienda reservar al menos 32K tokens de salida para problemas dificiles.

## Capacidades

- Generacion de texto conversacional en ingles, con soporte de conversaciones multi-turno de muy largo alcance.
- Razonamiento extenso con modo de pensamiento (etiquetas think), pensado para tareas que requieren mas de 32K tokens de salida.
- Manejo de contexto muy largo: hasta 3M tokens teoricos, con 1M como configuracion de ejemplo en la documentacion.
- Recuperacion de informacion en conversaciones largas cuando se combina con el registro de sesion de terrabeam (session ledger), que actua sobre peticiones de 8192 caracteres o mas.
- Preguntas sobre hechos mediante una biblioteca de referencia de 6,6 GB que terrabeam descarga en la primera ejecucion (se puede omitir con `--no-engram`).
- Servido a traves de una API compatible con OpenAI en `http://127.0.0.1:8080/v1`.
- Compatible con llama-server de llama.cpp para uso directo sin terrabeam.
- No se documentan capacidades de vision, audio ni tool calling en la informacion disponible.

## Casos de uso

- Asistentes de atencion al cliente con historial extenso: el modelo puede gestionar hilos de conversacion que crecen durante dias o semanas gracias a su ventana de hasta 3M tokens y al registro de sesion, que recupera el pasaje relevante (por ejemplo, un cambio de presupuesto) sin perder el hilo.
- Analisis de hilos y documentacion corporativa: ingestas de conversaciones de negocios o registros internos de varias millones de tokens donde hay que responder preguntas sobre valores que han cambiado a lo largo del tiempo.
- Revision de codigo y logs a gran escala: el modelo puede recibir el volcado completo de un repositorio o de ficheros de log muy extensos y responder preguntas puntuales, apoyado por el ledger para localizar el fragmento exacto.
- Agentes de investigacion de un solo turno largo: tareas de busqueda y sintesis que requieren leer cientos de miles de tokens de material y producir un informe, con un presupuesto de salida de 32K tokens.
- Despliegue local en estacion de trabajo: gracias a la cuantizacion GGUF y a la compatibilidad con llama.cpp, se puede servir en un Mac con Apple silicon o en una GPU de consumo como RTX 4090, con un espacio de 4-8 GB para el modelo segun cuantizacion.
- Preguntas factuales con biblioteca de referencia: la descarga opcional de 6,6 GB de terrabeam permite responder preguntas de conocimiento general sin depender exclusivamente de los pesos.
- Prototipado rapido con API OpenAI-compatible: al exponer un endpoint compatible, se puede integrar en aplicaciones existentes sin reescribir el cliente.

## Benchmarks y rendimiento

| Benchmark | Sin ledger | Con ledger | Contexto / notas |
|---|---|---|---|
| Staircase (100 tareas, 8K-3M tokens) | 8/100 | 77/100 | Puntuacion por longitud con ledger: 9, 10, 8, 10, 6, 9, 9, 6, 5, 5 |
| Staircase, pasaje correcto dado directamente | 99/100 | No aplica | Demuestra capacidad de lectura a todas las longitudes |
| WorkBench (432 tareas de oficina) | 27,3 % | 89,6 % | 65,0 % con pasajes recuperados sin ledger de evidencia |

No se han publicado resultados de benchmarks en la informacion disponible para MMLU, HumanEval, GSM8K ni otros benchmarks estandar.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el modelo base tiene 7.895.760.800 parametros, por lo que cabe holgadamente en una GPU de 8-12 GB con cuantizacion Q4_K_M y KV cache q8_0.
- GPU recomendadas: la model card cita ejecucion en Linux y Mac con Apple silicon; en Windows se menciona llama.cpp b13002 con soporte CUDA y cudart para tarjetas NVIDIA. No hay lista oficial de GPU recomendadas.
- Cabe en GPU de consumo: si, con cuantizaciones GGUF de 4 bits el modelo de 8B cabe en tarjetas de 8-12 GB como RTX 3060/4060/4070/4090.
- Opciones de despliegue: terrabeam (Linux y Mac; en Windows via WSL 2 o con archivos de una pasada), llama.cpp (build estandar para archivos de una pasada, build `mbloop-b2` para archivos `-LOOP`) y llama-server con API compatible con OpenAI.
- Configuracion de ejemplo: `llama-server -m Moon-Beam-2-8B-A1B-Q4_K_M-LOOP.gguf -c 1048576 -ctk q8_0 -ctv q8_0 -fa on -np 1 --temp 1.0 --top-p 0.95 --top-k 20`.
- Latencia y throughput estimados: no disponibles.
- Nota: el repositorio completo ocupa 90,1 GB por contener multiples cuantizaciones y variantes de una y dos pasadas; cada archivo individual es mucho menor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Moon-Beam 2 · 8B-A1B (GGUF) | ~8B totales / ~1B activos (MoE) | Hasta 3M tokens | MIT | Hugging Face, terrabeam, llama.cpp |
| Ling-3.0-tiny | No disponible | No disponible | No disponible | Hugging Face (inclusionAI) |
| Alternativas MoE de tamano similar (Mixtral 8x7B, Qwen MoE) | No verificadas en la informacion disponible | No disponible | No disponible | No disponible |

No se dispone de datos comparativos publicados en la informacion suministrada; la referencia a Ling-3.0-tiny es unicamente por los ajustes de muestreo recomendados.

## Limitaciones y advertencias

- Idioma: solo ingles (en); no se documenta soporte multilingue.
- El rendimiento real en contexto largo depende fuertemente del arnes: sin ledger el modelo resuelve solo 8 de 100 tareas en Staircase; la memoria de contexto largo no es nativa del modelo.
- No usar decodificacion greedy ni temperatura baja: provoca bucles de repeticion en razonamiento largo.
- Los archivos `-LOOP` (dos pasadas) requieren una build no estandar de llama.cpp (`mbloop-b2`) y no funcionan de forma nativa en Windows; alli hay que usar WSL 2 o archivos de una pasada.
- La primera ejecucion con terrabeam descarga 6,6 GB de biblioteca de referencia; se puede omitir con `--no-engram`, pero se pierde esa capacidad.
- El repositorio completo ocupa 90,1 GB, lo que puede ser problematico en espacio de disco y ancho de banda.
- Riesgo de alucinacion: no hay datos publicados sobre tasas de alucinacion; la evaluacion Staircase muestra que el modelo necesita el pasaje correcto para alcanzar 99/100, por lo que sin recuperacion fiable el riesgo aumenta.
- Licencia MIT: permite uso comercial y modificaciones con atribucion; no se indican restricciones adicionales.
- El modelo se publica como cuantizacion de un base model; para uso en produccion conviene validar con cargas reales la variante de cuantizacion elegida.
- La documentacion cita una build concreta de llama.cpp (b13002) y una version de terrabeam (0.7.5, 25 de diciembre de 2026); la compatibilidad con versiones futuras no esta garantizada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-GGUF
- Modelo base (pesos completos): https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B
- Archivos GGUF: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-GGUF/tree/main
- Paper: https://tablinum-memory-belongs-to-the-harness.static.hf.space/paper/index.html
- Dataset Staircase: https://huggingface.co/datasets/tablinum/staircase
- Repositorio terrabeam: https://github.com/chadstthomas-svg/terrabeam
- Documentacion de arneses de terrabeam: https://github.com/chadstthomas-svg/terrabeam/blob/master/docs/harnesses.md
- Release terrabeam 0.7.5: https://github.com/chadstthomas-svg/terrabeam/releases/tag/v0.7.5
- Build mbloop-b2 de llama.cpp: https://github.com/chadstthomas-svg/llama.cpp/releases/tag/mbloop-b2
- llama.cpp b13002: https://github.com/ggml-org/llama.cpp/releases/tag/b13002
- Ling-3.0-tiny (ajustes de muestreo recomendados): https://huggingface.co/inclusionAI/Ling-3.0-tiny
- Instalacion de WSL 2: https://learn.microsoft.com/windows/wsl/install
