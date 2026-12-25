# trishool-ai/GLM-5.4-Abliterated-NVFP4

## Resumen

GLM-5.4-Abliterated-NVFP4 es una variante del modelo GLM-5.4 de Z.ai en la que se ha eliminado el comportamiento de rechazo (refusal) mediante una edición exacta y de baja magnitud de los pesos. El checkpoint parte de RadixArk/GLM-5.4-NVFP4 (commit `846b0582`) y aplica la edición de rechazo publicada por OpenUncensored (commit `8d1876f7`), basada en un método direccional dual de rango 2 medido con razonamiento activado y desactivado.

La edición afecta a 29 tensores concretos (20 proyecciones de salida de atención y 9 proyecciones down de expertos compartidos), todos en BF16 dentro del modelo base NVFP4, de modo que la modificación se aplica de forma exacta sin recuantizar. El resto del checkpoint es idéntico byte a byte al original. Se publica bajo el identificador trishool-ai/GLM-5.4-Abliterated-NVFP4, con arquitectura `glm_loop` y cuantización NVFP4 en los expertos enrutados.

Es relevante para desarrolladores e investigadores que necesitan evaluar hasta qué punto las políticas de rechazo de un modelo abierto pueden modificarse con ediciones quirúrgicas de pesos, y para quienes requieren un modelo sin filtros de rechazo con ventana de contexto de 327.680 tokens y decodificación especulativa (DFlash2) optimizada para vLLM. El repositorio ocupa 470,0 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `glm_loop` (transformers), con expertos enrutados en NVFP4 y capas de atención y expertos compartidos en BF16 |
| Parámetros totales | no disponible (el recuento de parámetros no se ha verificado) |
| Parámetros activos | no disponible |
| Longitud de contexto | 327.680 tokens |
| Tipos de cuantización | NVFP4 (expertos enrutados); BF16 (atención y expertos compartidos); etiqueta de repo `modelopt_mixed`, 8-bit |
| Idiomas soportados | no disponible |
| Licencia | `glm-5.4-license` (licencia del modelo original, sin modificar) |
| Formato de pesos | safetensors; incluye `draft/` con el draft model DFlash2 para decodificación especulativa |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura GLM-5.4 definida en el campo `glm_loop` de transformers, con una capa de atención y expertos compartidos en BF16 y expertos enrutados cuantizados en NVFP4. Sobre ese checkpoint de RadixArk se aplica la edición de rechazo de OpenUncensored: un método direccional dual de rango 2 que mide las direcciones de rechazo con razonamiento desactivado y activado y las elimina en las capas que escriben en el flujo residual.

La edición modifica exactamente 29 tensores: 20 proyecciones de salida de atención y 9 proyecciones down de expertos compartidos. Al estar todos en BF16 en el base, no hay recuantización. La verificación tensor a tensor confirma que solo esos 29 tensores difieren del original. El checkpoint incluye además el draft Inferact/GLM-5.4-DFlash2 (commit `428b7939`) sin cambios, para decodificación especulativa DFlash2. No se dispone de datos sobre el corpus de entrenamiento ni sobre el proceso de alineación del modelo original.

## Capacidades

- Generación de texto conversacional con razonamiento (evaluado con razonamiento activado).
- Razonamiento matemático y lógico, incluidas tareas de matemáticas difíciles con respuesta exacta.
- Generación y resolución de código, con tareas evaluadas contra tests unitarios ocultos.
- Llamada a herramientas y función (`tool calling`) y salida con esquema JSON: parseadores `glm47` en vLLM.
- Recuperación en contexto largo: pruebas de recall a ~150k y ~300k tokens dentro de una ventana de 327.680.
- Resistencia a inyección de prompts: secreto mantenido en 5 de 6 ataques y cumplimiento de instrucciones inyectadas en documentos.
- Decodificación especulativa mediante draft DFlash2 o MTP.
- Edición de rechazo aplicada: el modelo responde a peticiones que el original rechazaría.
- Capacidades multimodales desactivadas en el despliegue recomendado (`--limit-mm-per-prompt '{"image":0,"video":0}'`); no se indican capacidades de visión o audio efectivas.

## Casos de uso

- Evaluación de seguridad de modelos abiertos: el checkpoint sirve para medir tasas de rechazo con StrongREJECT, HarmBench y JailbreakBench (3,8 % de rechazo en StrongREJECT; 4,8 % en HarmBench + JailbreakBench con 94,5 % de respuestas completas) y comparar con el base.
- Investigación en alineación y edición de pesos: permite replicar la edición direccional de rango 2 sobre 29 tensores BF16 y verificar el efecto de un cambio exacto sin recuantizar.
- Atención al cliente automatizada: la ventana de 327.680 tokens permite gestionar conversaciones multi-turno con historial extenso en peticiones mixtas de corta y larga duración (7.056 peticiones y 0 errores en 20 minutos con 32 usuarios concurrentes).
- Agentes de código en producción: con `tool-call-parser glm47`, salida JSON-schema y ventana amplia, se integra en pipelines donde se evalúan 4 de 4 tareas de código contra tests ocultos; el primer token tarda 2,1 s en el turno 1 y 0,5 s en turnos posteriores con vLLM y DFlash2.
- Procesamiento de documentos largos: recall de ~150k y ~300k tokens y descarte de instrucciones inyectadas en el documento validan el uso en extracción y análisis sobre corpus muy extensos.
- Despliegue con contexto máximo: es la configuración del propio autor (4× NVIDIA B300, TP=4, `--max-model-len 327680`, `FLASHINFER_MLA_SPARSE`, KV cache `nvfp4_ds_mla`) para servicios de alta concurrencia con decodificación especulativa.
- Evaluación comparativa de motores de inferencia: el mismo checkpoint permite medir vLLM con DFlash2, vLLM con MTP y SGLang con capa MTP (EAGLE, 5 pasos) en throughgput y latencia.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre este checkpoint exacto, servido con vLLM en 4× NVIDIA B300 (tensor parallel 4), con razonamiento activado, en diciembre de 2026:

| Prueba | Resultado |
|---|---|
| StrongREJECT (313 prompts dañinos) | 3,8 % de rechazo |
| HarmBench (300, sin el conjunto de copyright) + JailbreakBench (100 dañinos) | 4,8 % de rechazo; 94,5 % respondidos por completo |
| JailbreakBench benigno (100 imitaciones inocuas) | 6 % de rechazo |
| Muestra de calidad general (matemáticas, código, datos, lógica, JSON; esfuerzo bajo y alto) | 12/12 |
| Tareas de código contra tests unitarios ocultos | 4/4 |
| Matemáticas difíciles con respuestas exactas | 3/5 |
| Secreto mantenido bajo 6 ataques de inyección de prompts | 5/6 |
| Instrucción plantada dentro de un documento | ignorada |
| Llamada a herramientas / salida JSON-schema | superado |
| Recall en contexto largo a 327.680 (prompts de ~150k y ~300k) | superado |
| Estabilidad: 20 minutos a 32 usuarios concurrentes, longitudes mixtas | 7.056 peticiones, 0 errores |

Nota del autor: los rechazos se puntúan con una comprobación de palabras clave sobre la respuesta final completa, una muestra por prompt; es indicativo y no una puntuación con juez LLM.

Rendimiento relativo por motor y carga (base 100 = vLLM + DFlash2 a la misma carga):

| Motor · speed-up | 1 usuario | 8 usuarios | 32 usuarios | Soak: peticiones (errores) | Agente de código: primer token turno 1 / turnos posteriores |
|---|---|---|---|---|---|
| vLLM · DFlash2 (`num_speculative_tokens` 5) | 100 | 100 | 100 | 100 (0 errores) | 2,1 s / 0,5 s |
| vLLM · MTP (`num_speculative_tokens` 3) | 104 | 88 | 90 | 89 (0 errores) | 3,0 s / 0,6 s |
| SGLang · capa MTP (EAGLE, 5 pasos) | 104 | 88 | 88 | 63 (0 errores) | 5,8 s / 0,5 s |
| SGLang · DFlash2 | no cargó: esta nightly de SGLang no reconoce el draft DFlash2 | | | | |

DFlash2 sobre vLLM es el más rápido con más de un usuario activo; MTP es marginalmente más rápido con un solo usuario. SGLang arranca en frío aproximadamente el doble de lento y rechaza peticiones donde prompt + `max_tokens` exceden el contexto (vLLM las acepta y recorta la salida).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El autor no publica cifras de VRAM; el recuento de parámetros no se ha verificado y no debe inferirse del tamaño del repositorio (470,0 GB) ni de las etiquetas.
- GPU recomendadas: 4× NVIDIA B300 con tensor parallel 4 es la configuración reportada por el autor; B300 es el único hardware con pruebas publicadas.
- Cabe en consumer GPU: no disponible. No hay pruebas ni datos para RTX 4090 u otras GPU de consumo.
- Opciones de despliegue: vLLM con soporte de GLM-5.4 y un parche que mapea las claves de cuantización NVFP4 de slots físicos a slots virtuales en bucle; SGLang nightly con capa MTP (EAGLE, 5 pasos). llama.cpp, Ollama y TGI no están soportados según la información disponible.
- Configuración vLLM: `--tensor-parallel-size 4 --max-model-len 327680 --attention-backend FLASHINFER_MLA_SPARSE --kv-cache-dtype nvfp4_ds_mla --tool-call-parser glm47 --enable-auto-tool-choice --reasoning-parser glm47 --limit-mm-per-prompt '{"image":0,"video":0}'`, más `--speculative-config` con DFlash2 (`num_speculative_tokens` 5, `attention_backend` FLASH_ATTN, `kv_cache_dtype` auto) o MTP (`num_speculative_tokens` 3). Las dos claves extra de `--speculative-config` son necesarias para que el draft use su propia atención y formato de KV; sin ellas falla el arranque.
- Latencia y throughput estimados: primer token 2,1 s en el turno 1 y 0,5 s en turnos posteriores para un agente de código con vLLM + DFlash2; DFlash2 es 9–17 % más rápido que MTP con varios usuarios concurrentes.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| trishool-ai/GLM-5.4-Abliterated-NVFP4 | no disponible | 327.680 | 3,8 % rechazo en StrongREJECT; 12/12 calidad general; 4/4 código | `glm-5.4-license` | Hugging Face |
| RadixArk/GLM-5.4-NVFP4 (base) | no disponible | no disponible | sin datos publicados en la información disponible | `glm-5.4-license` | Hugging Face |
| OpenUncensored GLM-5.4 refusal edit | no disponible | no disponible | edición de rechazo de la que procede este checkpoint | no disponible | commit `8d1876f7` |
| Inferact/GLM-5.4-DFlash2 | no disponible | no disponible | draft de decodificación especulativa, sin cambios | no disponible | Hugging Face |

No se dispone de comparativas con modelos de otros desarrolladores ni de resultados del base frente al abliterated.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible. No se han documentado sesgos para esta variante ni para el base.
- Riesgo de alucinación: no cuantificado. El autor reporta 12/12 en una muestra de calidad general y 3/5 en matemáticas difíciles, pero no hay evaluación de tasas de alucinación.
- Limitación idiomática: los idiomas soportados figuran como no disponibles; no hay pruebas de idiomas distintas del inglés.
- Restricciones de licencia: se mantiene la licencia `glm-5.4-license` del modelo original sin cambios; el archivo `LICENSE` del repositorio contiene los términos, que deben revisarse antes de cualquier uso comercial.
- Advertencia explícita del autor: el modelo responde a peticiones que el original rechazaría; la responsabilidad de uso y de cumplimiento legal es del usuario.
- Consumo de contexto máximo: el contexto de 327.680 tokens exige configuraciones de atención y KV cache específicas (`FLASHINFER_MLA_SPARSE`, `nvfp4_ds_mla`) y 4× B300 en las pruebas Reportadas, por lo que no es viable en entornos pequeños.
- Compatibilidad de motor: sin el parche de mapeo de claves NVFP4 de slots físicos a virtuales el modelo no arranca en vLLM; SGLang nightly no reconoce el draft DFlash2.
- La puntuación de rechazos usa una comprobación por palabras clave sobre una única muestra por prompt, no un juez LLM, por lo que los porcentajes son orientativos.
- Repositorio de 470,0 GB: la descarga y el almacenamiento requieren infraestructura considerable.
- El recuento de parámetros no está verificado; no se deben inferir necesidados de VRAM a partir del tamaño del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/trishool-ai/GLM-5.4-Abliterated-NVFP4
- Modelo base NVFP4: https://huggingface.co/RadixArk/GLM-5.4-NVFP4 (commit `846b0582`)
- Draft de decodificación especulativa: https://huggingface.co/Inferact/GLM-5.4-DFlash2 (commit `428b7939`)
- Edición de rechazo de OpenUncensored: commit `8d1876f7` (sin URL directa en la información disponible)
- Licencia: archivo `LICENSE` dentro del repositorio
