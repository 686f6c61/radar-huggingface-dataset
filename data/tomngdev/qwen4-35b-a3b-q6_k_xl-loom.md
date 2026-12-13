# tomngdev/Qwen4-35B-A3B-Q6_K_XL-loom

## Resumen

Qwen4-35B-A3B-Q6_K_XL-loom es un paquete de despliegue en formato Loom para el checkpoint GGUF Qwen4-35B-A3B, un modelo de la familia Qwen 4 con arquitectura Mixture of Experts (MoE) de 35.000 millones de parametros totales y 3.000 millones activos por token. Lo publica el usuario tomngdev, no el equipo oficial de Qwen: se trata de una distribucion empaquetada para `loom-serve`, el runtime de AMD Loom (SDK del ecosistema ROCm), orientada a ejecucion en GPUs integradas AMD Strix Halo (gfx1151). El modelo base es multimodal (pipeline image-text-to-text) y esta bajo licencia Apache-2.0.

El paquete no re-aloja los pesos: el `model.json` descarga el GGUF Q6_K_XL, la tabla engram en BF16 y el proyector multimodal `mmproj-BF16.gguf` desde el repositorio base en una revision fijada. Su interes practico es que demuestra inferencia de un MoE de 35B con vision sobre hardware consumer AMD, con decodificacion especulativa MTP, contexto de 524.288 tokens y un rendimiento medido de 69,4 tok/s en decodificacion a 2k de contexto.

La relevancia es doble: por un lado expone una ruta de despliegue alternativa a CUDA para modelos grandes con vision; por otro, documenta de forma inusual las cifras de rendimiento y los requisitos de memoria (un pool de unos 103 GB, con la tabla engram de 41 GB en streaming desde SSD). Es un artefacto de nicho, con cero descargas y cero likes en el momento de la consulta, pensado para usuarios del stack Loom sobre Strix Halo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) con proyector multimodal; empaquetado Loom sobre GGUF |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) por token |
| Longitud de contexto | 524.288 tokens (preset `chat`) |
| Tipos de cuantizacion | Q6_K_XL para el trunk; BF16 para la tabla engram y el proyector multimodal (`mmproj-BF16.gguf`) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (Q6_K_XL), tabla engram BF16, proyector BF16; empaquetado como programas `.loom` y `model.json` |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base mas alla de su naturaleza MoE (35B totales, 3B activos) y su caracter multimodal con entrada de imagen. El paquete Loom incluye un trunk de aproximadamente 34 GB, una tabla engram en BF16 de unos 41 GB que se transmite en streaming desde SSD, y un proyector `mmproj-BF16.gguf` para el procesamiento de imagenes. El runtime emplea decodificacion especulativa MTP (multi-token prediction) con profundidad de borrador 3, que segun el autor es la configuracion optima en este paquete: profundidad 7 resulta entre un 30% y un 40% mas lenta y profundidad 2 alrededor de un 15% mas lenta.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si el modelo base paso por RLHF, DPO u otras etapas de alineamiento. Tampoco hay informacion sobre innovaciones de atencion (linear attention, SSM u otras) en el material proporcionado. El paquete en si anade la capa de ejecucion Loom: 32 filas de ejecucion, hasta 64 peticiones pendientes y un `max_tokens` de 65.536 en el preset `chat`.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno mediante API compatible con OpenAI (`/v1/chat/completions`).
- Entrada de imagen: acepta partes `image_url` en estilo OpenAI, procesadas por el proyector `mmproj-BF16.gguf`; el pipeline declarado es image-text-to-text.
- Decodificacion especulativa MTP con profundidad de borrador configurable (optimo medido en 3).
- Contexto largo de hasta 524.288 tokens, adecuado para documentos extensos o conversaciones prolongadas.
- Concurrencia: 32 filas de ejecucion y hasta 64 peticiones pendientes simultaneas.
- Modo thinking desactivable; las mediciones de rendimiento se hicieron con thinking off.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Cobertura multilingue: no disponible.

## Casos de uso

- Analisis de documentos largos con imagen: gracias a los 524.288 tokens de contexto, el modelo puede ingerir informes extensos con graficos o capturas y responder preguntas sobre ellos en una sola pasada, sin fragmentar el material.
- Asistencia tecnica sobre hardware AMD: el paquete esta pensado para Strix Halo y el stack Loom, por lo que encaja en flujos de soporte y validacion de configuraciones ROCm donde se necesita consultar documentacion larga y capturas de pantalla de errores.
- Procesamiento de capturas de pantalla en pipelines internos: la entrada `image_url` permite extraer informacion de interfaces, dashboards o diagramas en herramientas de automatizacion ofimatica.
- Servicio de chat local para equipos pequenos: con 64 peticiones pendientes y API compatible con OpenAI, puede desplegarse como backend de un asistente interno en una estacion de trabajo con GPU integrada AMD, sin depender de la nube.
- Prototipado de aplicaciones multimodales sobre ROCm: sirve como banco de pruebas para medir latencia y throughput de un MoE de 35B con vision en gfx1151 antes de escalar a hardware mayor.
- Evaluacion de decodificacion especulativa: el paquete documenta el impacto de la profundidad de borrador MTP (3 frente a 2 y 7), lo que lo hace util para experimentos de optimizacion de inferencia en Loom.
- Generacion de codigo: no disponible en la informacion proporcionada; no hay datos que confirmen rendimiento especifico en esta tarea.

## Benchmarks y rendimiento

Las unicas cifras publicadas son de rendimiento de inferencia, medidas por el cliente contra `loom-serve`, en modo greedy, thinking off, mediana de 3 ejecuciones, sobre un AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) a unos 123 W, con la compilacion `rows: 4` del paquete.

| Metrica | Valor (tok/s) |
|---|---:|
| Decodificacion, contexto 2k (1024 tokens de salida) | 69,4 |
| Decodificacion, contexto 32k (2048 tokens de salida), en caliente | 61,8 - 67,0 |
| Prefill, 32k, en frio | 3178 |

El autor advierte que la cifra de decodificacion a 32k varia con el calentamiento de la cache de paginas (la tabla engram se lee desde SSD) y tiene un ruido de aproximadamente +/-2-3 tok/s entre ejecuciones. La compilacion `rows: 32` no ha sido medida. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: el trunk ocupa unos 34 GB y la tabla engram BF16 unos 41 GB, que se transmiten en streaming desde SSD. El preset documentado usa un pool de memoria de aproximadamente 103 GB (`--memory_bytes`); un pool menor trunca el KV cache.
- GPU: disenado y medido para AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) con memoria unificada; no hay datos de ejecucion en otras GPUs.
- GPU consumer: si, en el sentido de que Strix Halo es un SoC integrado de consumo, pero requiere un pool de memoria muy superior al de una GPU dedicada de 24 GB; no cabe en RTX 4090 ni en GPUs consumer convencionales con esa configuracion.
- Despliegue: `loom-serve` del SDK AMD Loom (`hrx-loom[hf]==0.3.0`), con `loom-fetch` para descargar el paquete. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Almacenamiento: se recomienda SSD por el streaming de la tabla engram; el rendimiento a contexto largo depende del calentamiento de la cache de paginas.
- Latencia y throughput: 69,4 tok/s en decodificacion a 2k, 61,8-67,0 tok/s a 32k y 3178 tok/s de prefill a 32k en frio, segun las mediciones del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato/despliegue |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Q6_K_XL-loom | 35B | 3B | 524.288 | Apache-2.0 | GGUF + Loom (AMD ROCm) |
| Qwen4-35B-A3B-GGUF (base) | 35B | 3B | no disponible | Apache-2.0 | GGUF |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de calidad que permitan comparar el rendimiento del modelo frente a alternativas de la misma categoria. La comparacion mas directa posible es con el checkpoint base del que deriva, del que este paquete solo cambia el formato de despliegue y anade la capa de ejecucion Loom con vision y decodificacion especulativa.

## Limitaciones y advertencias

- Artefacto de nicho: cero descargas y cero likes en el momento de la consulta; no es una publicacion oficial del equipo Qwen, sino un empaquetado de terceros (tomngdev).
- Dependencia estricta del stack AMD Loom y de `hrx-loom==0.3.0`; no hay evidencia de funcionamiento en otros runtimes.
- Requisito de memoria muy alto (pool de unos 103 GB en el preset documentado); pools menores truncan el contexto KV y degradan la funcionalidad.
- El rendimiento depende del SSD y del calentamiento de la cache de paginas por el streaming de la tabla engram de 41 GB; las cifras a contexto largo tienen variabilidad de +/-2-3 tok/s.
- Solo se ha medido la compilacion `rows: 4`; la de `rows: 32` no tiene benchmarks publicados.
- No hay informacion sobre sesgos, riesgo de alucinacion, limitaciones idiomaticas ni comportamiento en tool calling; deben evaluarse empiricamente antes de usar en produccion.
- La licencia Apache-2.0 permite uso comercial, pero el paquete depende de componentes de AMD Loom cuyos terminos deben verificarse por separado.
- El modelo base es un checkpoint GGUF de terceros; la calidad final hereda cualquier limitacion del mismo, no documentada aqui.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/tomngdev/Qwen4-35B-A3B-Q6_K_XL-loom
- Modelo base GGUF: https://huggingface.co/tomngdev/Qwen4-35B-A3B-GGUF
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- SDK AMD Loom: https://github.com/ROCm/hrx-system
