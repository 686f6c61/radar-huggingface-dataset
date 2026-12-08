# sunandbean/qwen4-35b-a3b-p100a

## Resumen

qwen4-35b-a3b-p100a es un port de inferencia del modelo Qwen4-35B-A3B (desarrollado por Alibaba Qwen) ejecutado sobre una única tarjeta Tenstorrent Blackhole p100a. No es un modelo nuevo: es un artefacto de despliegue que incluye los pesos convertidos a tiles block-float de Tenstorrent y el código de servidor necesario para servirlos con una API compatible con OpenAI y Anthropic. Lo publica el usuario sunandbean bajo licencia Apache-2.0.

El modelo base es un transformer de tipo Mixture-of-Experts con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token (de ahí el sufijo A3B), con 40 capas y 256 expertos por capa. Incorpora componentes poco habituales: hyper-connections de cuatro ramas, un embedding n-gram de 20.000 millones de parámetros, Qwen Sparse Attention, capas gated delta net y puertas de salida sigmoideas.

La relevancia de este artefacto es que demuestra la viabilidad de servir un MoE de 35B íntegramente en una sola tarjeta de aceleración no-GPU, con todos los pesos en la tarjeta (20,95 GiB en total), decodificación especulativa MTP y caché de prefijo. Reporta 37-50 tok/s de decodificación para un usuario y una divergencia KL de 0,045 frente al original en BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con hyper-connections de 4 ramas, gated delta net, Qwen Sparse Attention y puertas de salida sigmoideas |
| Parametros totales | 35.000 millones (modelo base Qwen4-35B-A3B) |
| Parametros activos | aproximadamente 3.000 millones por token |
| Longitud de contexto | 32.768 tokens (perfil default); 131.072 tokens (perfil long); 163.840 no cabe |
| Tipos de cuantizacion | Expertos a15k64 (enteros de 4 bits con escala y offset por cada 64 entradas), densos en BFP8, tabla n-gram en int4 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Tiles block-float de Tenstorrent (3.175 ficheros, aproximadamente 34 GB); el original BF16 está disponible en Qwen/Qwen4-35B-A3B |
| Tamano del repo | 36,0 GB |
| Tarjeta de destino | Tenstorrent Blackhole p100a (mesh 1x1) |
| Memoria de pesos en tarjeta | 20,95 GiB |
| API | OpenAI (`/v1/chat/completions`, `/v1/completions`, `/v1/responses`) y Anthropic (`/v1/messages`) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer disperso de tipo MoE con 40 capas y 256 expertos por capa, del que se activan aproximadamente 3.000 millones de parámetros por token. Sobre la arquitectura transformer convencional añade cuatro innovaciones: hyper-connections de cuatro ramas (mezcladores que combinan estados residuales), un embedding n-gram de 20.000 millones de parámetros, Qwen Sparse Attention y puertas de salida sigmoideas. También incluye capas gated delta net, un mecanismo de estado recurrente que complementa la atención.

El port a Tenstorrent convierte todos los pesos del transformer a tiles block-float: los 256 expertos de las 40 capas en formato a15k64 (enteros de 4 bits con escala y offset por cada 64 entradas), las capas densas, el routing, las capas gated delta net y de atención dispersa, los mezcladores de hyper-connection, la LM head y la capa MTP en BFP8. El host se encarga de la tokenización, de la búsqueda de la fila de embedding y de las filas del embedding n-gram (tabla int4 mapeada en memoria, 10,6 GB). El port añade passes multi-fila trazados, decodificación especulativa MTP con número de borradores adaptativo, caché de prefijo y time slicing para varias peticiones. No se dispone de información sobre el dataset de entrenamiento, el número de tokens ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento con modos de esfuerzo configurables: `xhigh`, `high`, `low` y `off`, ajustables por petición mediante `reasoning_effort` o el bloque `thinking` de Anthropic.
- Soporte de tool calling y function calling en los endpoints de OpenAI (`tools`, `tool_choice`) y de Anthropic (tools y bloques de thinking).
- Streaming de respuestas y campo `reasoning_content` en las respuestas de OpenAI.
- Uso como agente multi-turno: probado con Claude Code sobre `/v1/messages`, resolvió un bug de una línea en 3 turnos (124 s), con la segunda y tercera peticiones servidas desde la caché de prefijo.
- Decodificación especulativa MTP con número de borradores adaptativo para acelerar la generación.
- Caché de prefijo (uno o dos slots según perfil) y time slicing para atender hasta 2 usuarios concurrentes en el perfil default.
- Capacidades multilingües: no disponible en la información proporcionada.
- Visión y audio: no disponible.

## Casos de uso

- Asistencia de código en local: el modelo se integra con Claude Code apuntando `ANTHROPIC_BASE_URL` al servidor local en el puerto 20000; sirve para equipos que quieren un agente de código sin depender de APIs externas ni de GPUs.
- Despliegue de agentes autónomos con tool calling: los endpoints compatibles con OpenAI y Anthropic permiten conectar frameworks de agentes existentes sin adaptadores, con soporte de tools y bloques de thinking.
- Atención al cliente multi-turno: el perfil default ofrece 32.768 tokens de contexto con caché de prefijo, suficiente para conversaciones largas con historial y documentación de referencia.
- Procesamiento de documentos largos: el perfil long amplía el contexto a 131.072 tokens para una única petición, útil para resumir o analizar contratos, informes o código extenso.
- Prototipado e investigación en hardware alternativo: sirve como banco de pruebas para estudiar el rendimiento de MoE de 35B sobre aceleradores Tenstorrent, con métricas de tok/s y divergencia KL frente al original BF16.
- Evaluación de razonamiento matemático: con 49/50 en GSM8K-50, es adecuado para tareas de aritmética y razonamiento de varios pasos en entornos con requisitos de privacidad.
- Servicio de inferencia interno con API estándar: al exponer `/v1/chat/completions` y `/v1/messages`, se puede colocar detrás de herramientas que ya hablan el protocolo de OpenAI o Anthropic sin cambiar el código cliente.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Decodificacion (1 usuario) | 37-50 tok/s |
| Divergencia KL frente al original BF16 | 0,045 |
| GSM8K-50 | 49/50 |
| Tiempo hasta listo (arranque en frio, caches vacias) | 122 s con pesos en su sitio |
| Tiempo hasta listo (cache de kernels caliente) | 48 s |
| Arranque en caliente posterior | aproximadamente 40 s |
| Conversion local de pesos BF16 (CPU) | aproximadamente 16 min |
| Descarga del original BF16 | aproximadamente 114 GB (89 min a ~20 MB/s) |

No se han publicado resultados de MMLU, HumanEval u otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- Tarjeta: una Tenstorrent Blackhole p100a (mesh 1x1). No es una GPU convencional; requiere el stack tt-metal/ttnn en el commit `58648d4`.
- Memoria en tarjeta: 20,95 GiB de pesos del transformer, más aproximadamente 0,9 GB por cada slot de prefijo o petición concurrente adicional a 32k de contexto.
- Memoria de host: la tabla de embedding n-gram int4 mapeada en memoria ocupa 10,6 GB, además de los buffers de tokenización.
- Almacenamiento: aproximadamente 34 GB de pesos convertidos (3.175 ficheros) o 114 GB si se convierte desde el original BF16.
- Configuraciones válidas: `--ctx 32768 --prefix-slots 1 --max-concurrent 2` (default); `--ctx 131072 --prefix-slots 1 --max-concurrent 1` (long); `--prefix-slots 2 --max-concurrent 1` también cabe; 2 slots de prefijo con 2 peticiones concurrentes no cabe.
- Despliegue: contenedor mediante `tt-model pull` y `tt-model serve`, o servidor Python `python -m tt_qwen4.server` sobre un entorno tt-metal. No hay soporte de vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Throughput: 37-50 tok/s de decodificación para un usuario; no se proporcionan cifras de prefill ni de throughput agregado con dos usuarios.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Plataforma |
|---|---|---|---|---|
| qwen4-35b-a3b-p100a | 35B / ~3B | 32.768 (hasta 131.072) | Apache-2.0 | Tenstorrent Blackhole p100a |
| Qwen4-35B-A3B (original) | 35B / ~3B | no disponible | Apache-2.0 | GPU convencional (BF16) |
| Qwen3.6-35B-A3B (port previo del mismo autor) | 35B / ~3B | no disponible | Apache-2.0 | Tenstorrent p100a |
| Qwen3.8-Flash-Next (port previo del mismo autor) | no disponible | no disponible | Apache-2.0 | Tenstorrent p100a |

El original Qwen4-35B-A3B es la referencia de calidad (el port reporta KL 0,045 frente a él). Los ports previos del mismo autor (Qwen3.6-35B-A3B y Qwen3.8-Flash-Next) comparten kernels y servidor, pero no se dispone de sus cifras de rendimiento para comparar. No se dispone de datos de benchmarks de modelos de la competencia en la información proporcionada.

## Limitaciones y advertencias

- El artefacto está atado a hardware Tenstorrent Blackhole p100a y al stack tt-metal en el commit `58648d4`; no es portable a GPU ni a CPU sin reconvertir los pesos.
- La cuantización a 4 bits en los expertos y BFP8 en las capas densas introduce una divergencia medible (KL 0,045) frente al original BF16; no es adecuado si se requiere paridad numérica exacta.
- El contexto máximo práctico es de 131.072 tokens con un solo slot de prefijo; 163.840 no cabe en la tarjeta.
- La concurrencia está limitada a 2 usuarios en el perfil default y a 1 en el perfil long; cada slot adicional consume aproximadamente 0,9 GB de memoria de tarjeta a 32k.
- El modelo base puede alucinar y presentar sesgos; no se documentan evaluaciones de sesgo ni de seguridad en la información disponible.
- El soporte de idiomas no está documentado; no se puede asumir un rendimiento uniforme fuera del inglés y el chino.
- El autor del port no es el desarrollador del modelo base; los problemas de calidad del modelo deben contrastarse con Qwen/Qwen4-35B-A3B.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación de la comunidad.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar la licencia del modelo base enlazada en la model card.

## Enlaces

- Repositorio del port: https://huggingface.co/sunandbean/qwen4-35b-a3b-p100a
- Pesos convertidos: https://huggingface.co/sunandbean/qwen4-35b-a3b-p100a-weights
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Codigo del port: https://github.com/SunandBean/tt-qwen4-35b-a3b-p100a
- Recetas de operadores ttnn de referencia: https://github.com/sjettTT/tt-qwen-3.8-flash-next
- tt-metal: https://github.com/tenstorrent/tt-metal
