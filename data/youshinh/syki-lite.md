# youshinh/syki-lite

## Resumen

syki-lite es una coleccion de modelos destilados y cuantizados en GGUF (principalmente Q4_K_M) orientados a asistencia de texto rapida y totalmente offline en japones e ingles. Lo desarrolla youshinh como parte del proyecto syki (Apache 2.0), una aplicacion de escritorio local. El modelo se obtiene mediante destilacion de `third-intelligence/edama-petit-0.1-31b-a3b-gguf` (un MoE de 31B con 3B activos) sobre dos bases de Qwen: `Qwen/Qwen3.5-4B` y `Qwen/Qwen3.5-2B`, ambas bajo Apache 2.0.

La ficha del Hub declara 1.881.825.088 parametros en pesos completos y una licencia Apache 2.0. El repositorio publica varias versiones: 4B (v8.2 recomendada, v8, v7, v5 legacy sobre Qwen3) y 2B (v8-mini recomendada y v7-mini). El objetivo es doble: mejorar el seguimiento de instrucciones estrictas en japones y eliminar fugas de chino simplificado y bucles repetitivos, manteniendo un tamano de 1,20-2,55 GiB por fichero que permita inferencia en CPU o GPU modesta con llama.cpp.

Su relevancia actual radica en que demuestra que un ajuste fino con destilacion y LoRA-Muon sobre bases de 2B y 4B puede superar a la base original en tareas de instruccion japonesa (M-IFEval-Ja: 62,73% frente a 39,7% de Qwen3.5-4B base) manteniendo un consumo de recursos muy bajo y un regimen de licencia permisivo para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3.5-4B / Qwen3.5-2B), mas destilacion y ajuste con LoRA-Muon; los ficheros publicados son cuantizaciones GGUF para llama.cpp |
| Parametros totales | 1.881.825.088 segun metadatos del Hub; variantes en el repo correspondientes a bases de 4B y de 2B (el conteo exacto por variante no esta disponible) |
| Parametros activos | no disponible (el modelo destilador `edama-petit-0.1-31b-a3b` es MoE, pero la base final Qwen3.5 no se declara como MoE) |
| Longitud de contexto | no confirmada en la model card; los ejemplos de despliegue usan `-c 4096` para la variante 4B y `-c 2048` para 2B |
| Tipos de cuantizacion | Q4_K_M (valores Q4_K_M en el nombre de fichero); etiqueta `q4_k_m` |
| Idiomas soportados | Japones (principal), ingles; depurado para evitar fugas de chino simplificado ("cn=0") |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`library_name: gguf`, `llama.cpp`) |

## Arquitectura y entrenamiento

Base embebida: transformers decoder-only de Qwen 3.5 (variantes 4B y 2B), con thinking mode opcional activado por plantilla de chat. La model card indica que el entrenamiento incorpora distillation a partir de `third-intelligence/edama-petit-0.1-31b-a3b-gguf` y una fase de ajuste LoRA-Muon ("lora-muon" en los tags y en el README). El autor reporta que en la comparacion con la base se aplica verifier japones `M-IFEval-Ja v2` (161 prompts) y una bateria `eval_60` propia.

No se publica en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO. Tampoco se documentan innovaciones como decodificacion especulativa o atencion lineal. El autor si senala una depuracion especifica: eliminar bucles y fugas de chino simplificado respecto a los modelos base, y recomienda desactivar el thinking mode (`--reasoning off`, `chat_template_kwargs: {"enable_thinking": false}`) para evitar que las etiquetas think se filtren en la salida.

## Capacidades

- Generacion de texto en japones e ingles, con especial enfasis en seguimiento estricto de instrucciones en japones.
- Reescritura, resumen y estructura en Markdown (la variante 2B v8-mini obtiene 13/13 en `markdown_struct` segun el autor).
- Notas tecnicas y documentacion estructurada.
- Conversacion multiturno (pipeline `text-generation`, tag `conversational`).
- API compatible con OpenAI via `llama-server` (tag `endpoints_compatible`).
- Inferencia local/offline en CPU y GPU (Vulkan) mediante llama.cpp.
- Modo "thinking" opcional heredado de Qwen3.5, recomendado desactivar para uso productivo segun la model card.
- Tool calling / function calling y capacidad de agentes: no documentadas en la informacion disponible.
- Capacidades de vision o audio: no documentadas.

## Casos de uso

- Asistente de escritorio en local: integrado en `syki` (Windows x64), el modelo gestiona reescritura, resumen y estructura de Markdown con el thinking mode desactivado y liberacion de memoria al quedar inactivo; adecuado por su tamano reducido (1,20-2,55 GiB) y su ajuste en japones.
- Atencion al cliente en japones: la variante 4B v8.2 logra 62,73% en M-IFEval-Ja, util para respuestas guiadas por consignas estrictas en hilos multiturno con plantillas de chat propias.
- Postprocesado de notas tecnicas: conversion de transcripciones o apuntes a Markdown estructurado, gracias a `markdown_struct 13/13` en la variante 2B v8-mini.
- Despliegue en portatiles o equipos sin GPU: la variante 2B v7-mini mide 207,2 tok/s en Vulkan y puede ejecutarse con `-ngl 0` en CPU, adecuada para flujos billinguales japones/ingles sin conexion.
- Normalizacion de texto y resumen en entornos empresariales con banca o datos sensibles: al ser offline y con pesos en local, permite evitar envios a APIs externas; la licencia Apache 2.0 no restringe el uso comercial interno.
- Generacion de respuestas de bajo coste en pipelines de CI: el binario `llama-server` expone un endpoint compatible con OpenAI, por lo que puede encolarse en tareas de redaccion, comprobacion de formatos y generacion de esqueletos de documentacion.
- Evaluacion de modelos locales: por su reducido tamano y su bateria propia (`eval_60`, `M-IFEval-Ja`), es util como referencia minima en benchmarks de destilacion sobre bases Qwen.

## Benchmarks y rendimiento

Evaluacion publicada por el autor con `llama-server b12818` (Vulkan), Q4_K_M, temperatura 0,0 y thinking desactivado.

Clase 4B (~2,3-2,9 GiB):

| Modelo | Tamano | Velocidad | `eval_60` (60) | M-IFEval-Ja | JMMLU (168) | Fugas cn / bucles |
|---|---|:---:|:---:|:---:|:---:|:---:|
| syki-lite-v8.2 (4B) | 2,55 GiB | 98,8 tok/s | 57/60 (95,0%) | 62,73% (v2, 161) | 67,26% | 0 / 0 |
| syki-lite-v8 (4B) | 2,55 GiB | 96,6 tok/s | 56/60 (93,3%) | 60,87% (v2, 161) | 68,45% | 0 / 0 |
| syki-lite-v7 (4B) | 2,55 GiB | 106,2 tok/s | 57/60 (95,0%) | 42,24% (v2, 161) | 70,24% | 0 / 0 |
| syki-lite-v5 (legacy, Qwen3) | 2,33 GiB | 137,3 tok/s | 53/60 (88,3%) | 44,0% (141) | 60,1% | 0 / 1 |
| Qwen3.5-4B (base) | 2,55 GiB | 111,7 tok/s | 53/60 (88,3%) | 39,7% (141) | 69,0% | 0 / 0 |
| Qwen3-4B-Instruct-2507 | 2,33 GiB | 142,9 tok/s | 50/60 (83,3%) | datos truncados | datos truncados | datos truncados |

Clase 2B: segun la model card, `syki-lite-v8-mini` (Qwen3.5-2B) obtiene 90,0% en `eval_60`, 48,21% en JMMLU y 13/13 en `markdown_struct`; `syki-lite-v7-mini` obtiene 85,0% en `eval_60` y 207,2 tok/s. El autor indica ademas que `v8-mini` elimina los bucles observados en `Qwen3.5-2B`. Los datos de comparativa de `gemma-4-E2B-it`, `gemma-3-4b-it` y `LFM3-1.7B` se mencionan en texto pero no aparecen con cifras completas en la informacion disponible.

Otros datos del autor: frente a la base `Qwen3.5-4B`, la v8.2 gana +4 items en `eval_60` y +23 puntos en M-IFEval-Ja; el incremento de M-IFEval-Ja entre v7 y v8.2 es de +20,50 puntos con `p_holm < 0,0001`.

## Requisitos de hardware

- Fichero 4B v8.2/v8/v7: 2,55 GiB en Q4_K_M; reproduce 98,8-106,2 tok/s en entorno de referencia del autor con backend Vulkan. `-c 4096` recomendado en los ejemplos.
- Fichero 2B v8-mini / v7-mini: 1,20 GiB en Q4_K_M; hasta 207,2 tok/s en Vulkan en el entorno del autor.
- Fichero 4B v5 legacy (Qwen3): 2,33 GiB; 137,3 tok/s medidos.
- Ejecuta en CPU (ejemplo oficial con `-ngl 0 -t 4` para 2B) e idealmente en GPU con `-ngl 99`; la model card no enumera GPU concretas (no disponible si se referencian A100/H100/RTX 4090).
- Cabe en GPU de consumo por el tamano de los ficheros (2,55 GiB para 4B, 1,20 GiB para 2B), pero no se documentan modelos concretos.
- Despliegue soportado: `llama.cpp` (`llama-server`), aplicacion `syki` (escritorio, Windows x64). No hay referencias a vLLM, TGI, Ollama ni a cuantizaciones GGUF adicionales distintas de Q4_K_M.
- Latencia y throughput: los valores publicados son los indicados arriba (98,8-207,2 tok/s en Vulkan); no se reportan latencias de primera token.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Contexto | Rendimiento clave (fuente) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| syki-lite-v8.2 (4B) | base Qwen3.5-4B, GGUF Q4_K_M 2,55 GiB | no disponible (ejemplo a 4096) | eval_60 95,0%; M-IFEval-Ja 62,73%; JMMLU 67,26% | Apache 2.0 | Hugging Face (youshinh/syki-lite) |
| Qwen3.5-4B (base) | 4B, 2,55 GiB Q4_K_M | no disponible | eval_60 88,3%; M-IFEval-Ja 39,7% (141); JMMLU 69,0% | Apache 2.0 | Hugging Face (Qwen) |
| Qwen3-4B-Instruct-2507 | 4B, 2,33 GiB Q4_K_M | no disponible | eval_60 83,3% (50/60) | Apache 2.0 | Hugging Face (Qwen) |
| syki-lite-v8-mini (2B) | base Qwen3.5-2B, Q4_K_M 1,20 GiB | no disponible (ejemplo a 2048) | eval_60 90,0%; JMMLU 48,21%; markdown_struct 13/13 | Apache 2.0 | Hugging Face (youshinh/syki-lite) |
| LFM3-1.7B (mencionado) | 1,7B, ~1 GiB | no disponible | solo se cita que no es Apache 2.0 | no disponible en detalle | Hugging Face |
| gemma-4-E2B-it / gemma-3-4b-it (mencionados) | 2B / 4B; ~1,3-2,7 GiB | no disponible | el autor indica +7 a +16 items en eval_60 a favor de syki-lite-v8.2 | licencia Gemma (no Apache 2.0) | Hugging Face |

## Limitaciones y advertencias

- Es un ajuste fino de Qwen3.5 con destilacion; hereda sesgos y errores facticos de las bases y del modelo destilador. El autor no publica analisis de sesgos.
- Riesgo de alucinacion no cuantificado en la informacion disponible; los benchmarks propios son de instruccion y conocimiento general (JMMLU, eval_60), no de fidelidad factual.
- Ambito linguistico: japones e ingles; no hay datos de rendimiento en castellano u otros idiomas. Se ha depurado explicitamente la fuga de chino simplificado ("cn=0"), pero no se garantiza para entradas mixtas.
- El thinking mode de Qwen3.5 debe desactivarse en produccion (los ejemplos usan `--reasoning off` y `enable_thinking: false`); en caso contrario pueden aparecer etiquetas think en la salida.
- Los datos de rendimiento proceden de un unico entorno de prueba (Vulkan, `llama-server b12818`, Q4_K_M) y no estan replicados por terceros.
- Solo se publican cuantizaciones Q4_K_M para uso directo en llama.cpp; no hay FP16/BF16 ni versiones para vLLM o TGI en el repositorio.
- Licencia Apache 2.0 sin restricciones adicionales de uso comercial, pero las bases de Qwen estan bajo Apache 2.0 y el destilador bajo Apache 2.0; el usuario debe verificar el cumplimiento de los textos de licencia de cada componente.
- La model card no documenta tool calling ni uso agentico; no debe asumirse su soporte en integraciones con herramientas.
- El modelo referencia el proyecto `syki` como aplicacion; se asume una integracion con ese ecosistema, no probada en otros clientes sin contrato de plantilla de chat compatible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/youshinh/syki-lite
- README en japones: https://huggingface.co/youshinh/syki-lite/blob/main/README.ja.md
- Repositorio syki (GitHub): https://github.com/youshinh/syki
- Releases de syki: https://github.com/youshinh/syki/releases/latest
- Training & Audit Log (Zenn, JA): https://zenn.dev/youshin/scraps/c299d951d87931
- Video de presentacion (JA): https://youtu.be/Oflt-sd5Lps
- Product Film (EN): https://youtu.be/EKQ3n2gvK8s
- Modelo destilador: https://huggingface.co/third-intelligence/edama-petit-0.1-31b-a3b-gguf
- Modelo base (4B): https://huggingface.co/Qwen/Qwen3.5-4B
- Modelo base (2B): https://huggingface.co/Qwen/Qwen3.5-2B
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
