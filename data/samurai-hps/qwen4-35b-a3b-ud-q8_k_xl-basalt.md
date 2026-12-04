# samurai-hps/Qwen4-35B-A3B-UD-Q8_K_XL-Basalt

## Resumen

Qwen4-35B-A3B-UD-Q8_K_XL-Basalt es un empaquetado no oficial, de caracter comunitario, del modelo Qwen4-35B-A3B de Alibaba Qwen, convertido al formato Basalt por el usuario samurai-hps. Parte del GGUF UD-Q8_K_XL generado por Unsloth (una cuantizacion de 8 bits casi sin perdida) y lo reempaqueta para el motor de inferencia Basalt, manteniendo los bytes Q8_0 de los expertos enrutados sin modificar. El objetivo no es mejorar el modelo, sino servir los mismos pesos con un motor mas rapido: la model card reporta entre 2,5 y 2,9 veces mas velocidad de decodificacion que llama.cpp sobre los mismos pesos.

El modelo subyacente es un transformer de tipo mezcla de expertos (MoE) de 35 mil millones de parametros totales con 3 mil millones activos por token, disenado por Qwen. El pack anade la cabeza MTP (multi-token prediction) propia del modelo, extraida del checkpoint BF16 oficial, que actua como borrador para decodificacion especulativa. Segun la model card, el drafter verifica cada token con el modelo completo, de modo que el MTP afecta a la velocidad y no a la salida.

Es relevante ahora porque demuestra que el cuello de botella de estos modelos MoE en produccion no esta solo en los pesos, sino en el motor. Con dos GPU de consumo (RTX 5090 de 32 GB y RTX 5070 Ti de 16 GB) y todos los expertos en VRAM, el pack alcanza unos 270 tok/s de decodificacion y prefill de 10K a 14K tok/s con contexto de 256K. Es una conversion no oficial: en la fecha de publicacion (2026-12-04) el soporte de Qwen4 en Basalt aun no estaba en una release estable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion, proyecciones GDN, expertos compartidos, hyper-connections, tabla n-gram por capa (Engram) y cabeza MTP |
| Parametros totales | 35B (aproximado, segun el nombre del modelo) |
| Parametros activos | 3B (aproximado, segun el nombre del modelo); top-8 de 256 expertos enrutados por capa, 40 capas |
| Longitud de contexto | 256K (segun la configuracion de la prueba de la model card) |
| Tipos de cuantizacion | Q8_0 en expertos enrutados, atencion, GDN y expertos compartidos; BF16 en router, GDN alpha/beta, indexer y hyper-connections; Q8_0 en tabla Engram, embeddings y cabeza de salida; cabeza MTP en Q8_0 y BF16 denso con expertos Q2_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt pack (`.basalt`), derivado de GGUF UD-Q8_K_XL de Unsloth |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 40 capas y 256 expertos enrutados por capa, de los que se activan los 8 principales (top-8) por token. La model card del pack menciona ademas componentes menos habituales: proyecciones GDN, expertos compartidos, hyper-connections, un indexer y una tabla n-gram por capa denominada Engram. La cabeza MTP es una capa propia del modelo que se usa como borrador especulativo; en este pack se toma del checkpoint BF16 oficial de Qwen (revision `849378c8`) y se cuantiza de forma mixta (Q8_0 y BF16 denso, expertos Q2_0).

No hay informacion en la documentacion proporcionada sobre el numero de tokens de entrenamiento, la composicion del dataset ni las etapas de alineacion (RLHF, DPO u otras) del modelo base. La innovacion tecnica destacable del pack es el motor Basalt: mantiene los expertos en VRAM (25,6 GiB en la RTX 5090 y 6,3 GiB en la RTX 5070 Ti), usa cache KV de 8 bits, decodificacion especulativa MTP con `spec=8` por defecto y cachea el prefijo de la conversacion entre turnos, lo que reduce el tiempo hasta el primer token a una mediana de 0,4 s en sesiones de agente largas. La torre de vision no esta incluida en el pack.

## Capacidades

- Generacion de texto y razonamiento: la model card incluye comprobaciones puntuales de razonamiento corto (conteo de letras, problema aritmetico, secuencias, dia de la semana) resueltas 4 de 4 a temperatura 0.
- Codigo: se probo con un programa Python de 1.200 tokens y en una sesion de agente de programacion que construyo una pagina web a lo largo de decenas de turnos.
- Contexto largo: recuperacion de un hecho tipo "needle" dentro de un prompt de 78,8K tokens y sesiones de agente con 104K a 182K tokens de contexto.
- Tool calling y function calling: el protocolo de chat `qwen4` incluye el codificador propio de Qwen con soporte de llamadas a herramientas y esfuerzo de razonamiento configurable.
- Agentes multi-turno: la sesion documentada uso llamadas a herramientas durante 49 turnos completados.
- Decodificacion especulativa con MTP: el drafter es la propia cabeza del modelo y cada token propuesto se verifica con el modelo completo.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Vision: no incluida en este pack.
- Modo thinking: la model card menciona que las pruebas se hicieron con thinking desactivado y que el protocolo permite ajustar el esfuerzo de razonamiento; no se detallan mas las etiquetas internas.

## Casos de uso

- Agente de programacion interactivo: el pack mantiene el prefijo de la conversacion en cache y lee solo los tokens nuevos de cada turno (mediana de 223 en la sesion documentada), lo que permite iterar sobre un repositorio con decenas de miles de tokens de contexto sin recompilar el prompt completo en cada paso.
- Asistencia sobre documentacion extensa: con 256K de contexto y prefill de 10K a 14K tok/s, se puede cargar un manual tecnico o un conjunto de contratos y hacer preguntas de seguimiento con latencia de primer token inferior al segundo.
- Generacion de codigo en pipelines de CI/CD: el soporte de tool calling del protocolo `qwen4` permite integrarlo en flujos que invocan linters, ejecutan tests o consultan APIs, con decodificacion de unos 270 tok/s que reduce el tiempo de espera en tareas de autocompletado y refactorizacion.
- Analisis de registros y trazas largas: la velocidad de prefill permite procesar ventanas de decenas de miles de tokens de logs en pocos segundos y extraer resumenes o causas raiz.
- Chat de atencion al cliente multi-turno: el cache de prefijo y el tiempo hasta el primer token de 0,4 s de mediana hacen viable una conversacion fluida con historial largo, siempre que el despliegue disponga de GPU suficiente para mantener los expertos en VRAM.
- Procesamiento por lotes de documentos: con una sola peticion concurrente por motor en las pruebas, el rendimiento medido corresponde a ese regimen; para lotes conviene validar el throughput agregado antes de dimensionar el servicio.
- Evaluacion comparativa de motores de inferencia: el pack sirve como referencia reproducible para medir Basalt frente a llama.cpp sobre los mismos pesos, con comandos y flags documentados en la model card.

## Benchmarks y rendimiento

Los datos disponibles son mediciones de velocidad del autor, no evaluaciones de calidad exhaustivas. Entorno: RTX 5090 (32 GB) + RTX 5070 Ti (16 GB), una peticion a la vez, thinking desactivado, contexto de 256K, cache KV de 8 bits y MTP activo en ambos motores.

| Prueba | llama.cpp b12973 | Basalt (este pack) | Mejora |
|---|---:|---:|---:|
| Decodificacion, 3 prompts (codigo, explicacion, relato; <=1.500 tokens), media ponderada | 94,0 tok/s | 269,7 tok/s | 2,9x |
| Decodificacion, programa Python de 1.200 tokens | 105,5 tok/s | 265,5 tok/s | 2,5x |
| Prompt de 78,8K tokens + respuesta corta, tiempo total | 33,2 s | 6,6 s | 5,0x |
| Prefill, tokens nuevos | aprox. 2.400 tok/s | 10.212 a 13.810 tok/s | 4 a 6x |

Sesion de agente real solo con Basalt:

| Metrica | Valor |
|---|---|
| Primera peticion: 100.576 tokens nuevos leidos | 9,8 s, 10.212 tok/s |
| Peticion posterior: 145.082 tokens nuevos sobre 28.655 en cache (173.737 en total) | 10,5 s, 13.810 tok/s |
| Turnos completados (>=100 tokens de salida) | 49, con 104K a 182K tokens de contexto |
| Decodificacion en esos 49 turnos | mediana 230 tok/s, media ponderada 246 tok/s, rango 147 a 343 |
| Decodificacion en los 23 turnos con >=150K de contexto | mediana 257 tok/s |
| Tiempo hasta el primer token | mediana 0,4 s, maximo 3,1 s |

Comprobaciones de calidad: 4 de 4 preguntas cortas de razonamiento a temperatura 0 y un hecho "needle" recuperado en un prompt de 78,8K tokens, identicos en ambos motores. El autor indica explicitamente que son comprobaciones puntuales, no una evaluacion completa. No hay resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de calidad en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el fichero ocupa 60.766.868.660 bytes (56,6 GiB). En la configuracion probada, los expertos ocuparon 25,6 GiB en la RTX 5090 y 6,3 GiB en la RTX 5070 Ti, sin expertos en RAM del sistema.
- GPU recomendadas: RTX 5090 (32 GB) mas RTX 5070 Ti (16 GB) es la combinacion documentada. Para servir el pack completo en una sola GPU hacen falta al menos 57 GB de VRAM util, lo que apunta a A100 80 GB, H100 80 GB o configuraciones multi-GPU equivalentes.
- GPU de consumo: no cabe en una unica GPU de consumo; si cabe repartido entre dos GPU de gama alta con 48 GB combinados, como en la prueba del autor.
- Opciones de despliegue: Basalt (version `v0.6.2` con el build local indicado, modo `gpu-mode peer`, `kv int8`, MTP con `spec=8`) y llama.cpp (build `b12973` Windows CUDA 13.5 con el GGUF UD-Q8_K_XL y el drafter `mtp-Qwen4-35B-A3B-Q8_0.gguf`). No se mencionan vLLM, TGI ni Ollama para este formato.
- Latencia y throughput: unos 270 tok/s de decodificacion, 10K a 14K tok/s de prefill y 0,4 s de mediana hasta el primer token en sesiones de agente, con una peticion concurrente por motor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-UD-Q8_K_XL-Basalt (este pack) | 35B totales, 3B activos | 256K | 269,7 tok/s de decodificacion y 10K a 14K tok/s de prefill en la prueba del autor | Apache 2.0 | Conversion no oficial en Hugging Face, 0 descargas |
| Qwen/Qwen4-35B-A3B (base oficial) | 35B totales, 3B activos | no disponible | no disponible | Apache 2.0 (segun el pack) | Checkpoint oficial BF16 en Hugging Face |
| jesdga/Qwen4-35B-A3B-Basalt (pack NVFP4 oficial) | 35B totales, 3B activos | no disponible | no disponible | Apache 2.0 (segun el pack) | Pack Basalt oficial, menor tamano que este |
| Qwen4-35B-A3B en llama.cpp con GGUF UD-Q8_K_XL | 35B totales, 3B activos | 256K en la prueba | 94,0 tok/s de decodificacion en la misma maquina | Apache 2.0 | GGUF de Unsloth, ampliamente soportado |

La comparativa se limita a variantes del mismo modelo base porque la informacion proporcionada no incluye datos de modelos de otros fabricantes con los que contrastar calidad.

## Limitaciones y advertencias

- Conversion no oficial y de caracter comunitario: no procede de Qwen ni de Unsloth, y en la fecha de publicacion el soporte de Qwen4 en Basalt no estaba en una release estable; se uso un build local con dos pull requests pendientes.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, sin senales de validacion por parte de la comunidad.
- Sin evaluacion de calidad completa: las comprobaciones son puntuales (4 preguntas de razonamiento y un needle) y no cubren sesgos, alucinacion ni rendimiento multilingue.
- Sin torre de vision: el pack no puede procesar imagenes.
- Idiomas soportados no documentados en la informacion disponible.
- Requisitos de memoria elevados: 56,6 GiB de pesos en disco y necesidad de mantener los expertos en VRAM para alcanzar las cifras de velocidad publicadas; con expertos en RAM del sistema el rendimiento caeria de forma notable.
- Las mediciones se hicieron con una sola peticion concurrente por motor; el throughput agregado en produccion con batching no esta documentado.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre la conversion; conviene verificar la integridad del fichero con el SHA-256 publicado antes de desplegarlo.
- El rendimiento de decodificacion varia con la tasa de aceptacion del drafter MTP, que depende del texto; el rango observado fue de 147 a 343 tok/s por turno.

## Enlaces

- Pack en Hugging Face: https://huggingface.co/samurai-hps/Qwen4-35B-A3B-UD-Q8_K_XL-Basalt
- Modelo base oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF de origen (Unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Pack Basalt NVFP4 oficial: https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt
- Repositorio de Basalt: https://github.com/jesdga95/basalt
- Pull request de preparacion de Qwen4 en Basalt: https://github.com/jesdga95/basalt/pull/1263
- Video comparativo Basalt frente a llama.cpp: https://huggingface.co/samurai-hps/Qwen4-35B-A3B-UD-Q8_K_XL-Basalt/resolve/main/demo/qwen4-basalt-vs-llamacpp.mp4
