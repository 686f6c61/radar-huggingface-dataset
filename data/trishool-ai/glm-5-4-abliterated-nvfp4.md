# trishool-ai/GLM-5.4-Abliterated-NVFP4

## Resumen

GLM-5.4-Abliterated-NVFP4 es una variante del modelo GLM-5.4 de Z.ai cuantizada en NVFP4 por RadixArk y modificada por el usuario trishool-ai para eliminar su comportamiento de rechazo (refusal) mediante una edición exacta de pesos. La edición afecta a 29 tensores BF16 (20 proyecciones de salida de atención y 9 proyecciones down de expertos compartidos) y el resto del checkpoint es byte a byte idéntico al modelo base. El modelo se publica como checkpoint de texto para `transformers` en formato safetensors, con un borrador de decodificación especulativa DFlash2 incluido en el subdirectorio `draft/`.

El modelo mantiene las capacidades del GLM-5.4 original (razonamiento, código, matemáticas, tool calling, contexto largo) pero responde a peticiones que el modelo original rechazaría. Los benchmarks publicados por el autor muestran un 0,5 % de rechazos en su benchmark propio de 200 prompts dañinos, 91,7 % en MMLU y una divergencia KL de 0,06 respecto al original en prompts ordinarios, lo que indica que la edición de rechazo tiene un impacto bajo en la calidad general.

Es relevante ahora porque combina una innovación de cuantización (NVFP4 en expertos enrutados con capas de atención en BF16), una edición de pesos quirúrgica sin recuantización y soporte de decodificación especulativa DFlash2, todo servido con vLLM sobre 4× NVIDIA B300. El tamaño del repositorio es de 470 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con capas de bucle (`glm_loop`), expertos enrutados en NVFP4 y atención/expertos compartidos en BF16; soporte de decodificación especulativa (DFlash2/MTP) |
| Parámetros totales | No disponible (el recuento no está verificado y el autor advierte de no inferir tamaño a partir de él) |
| Parámetros activos | No disponible |
| Longitud de contexto | 327.680 tokens (según la configuración de servicio publicada con `--max-model-len 327680`) |
| Tipos de cuantización | NVFP4 (expertos enrutados), BF16 (atención y expertos compartidos), `modelopt_mixed`, 8-bit; KV cache en `nvfp4_ds_mla` |
| Idiomas soportados | No disponible |
| Licencia | `glm-5.4-license` (licencia original del modelo base, sin cambios) |
| Formato de pesos | Safetensors (`transformers`), con borrador DFlash2 en `draft/` |
| Modelo base | `RadixArk/GLM-5.4-NVFP4` (commit `846b0582`) |
| Tamaño del repositorio | 470,0 GB |
| Pipeline | `text-generation` |

## Arquitectura y entrenamiento

El modelo parte de `RadixArk/GLM-5.4-NVFP4`, una cuantización NVFP4 de GLM-5.4 en la que los expertos enrutados están en NVFP4 mientras que las capas de atención y los expertos compartidos permanecen en BF16. La etiqueta `glm_loop` del repositorio indica la estructura de capas en bucle característica de la familia GLM-5.4. No se dispone de información sobre el número total de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en la información proporcionada.

La modificación de "abliteration" aplica la edición de rechazo publicada por OpenUncensored (commit `8d1876f7`), un método direccional de rango 2 de doble modo: se miden las direcciones de rechazo con razonamiento activado y desactivado y se eliminan de las capas que escriben en el flujo residual. La edición cambia exactamente 29 tensores (20 proyecciones de salida de atención y 9 proyecciones down de expertos compartidos), todos los cuales están en BF16 en la base NVFP4, por lo que se aplica sin recuantización. El autor verificó tensor a tensor que solo esos 29 tensores difieren y que el resto de los bytes son idénticos. El subdirectorio `draft/` contiene `Inferact/GLM-5.4-DFlash2` (commit `428b7939`) sin cambios, destinado a decodificación especulativa DFlash2.

## Capacidades

- Generación de texto conversacional y de razonamiento, con modo de razonamiento activable y dos niveles de esfuerzo (low y high).
- Generación de código: 4/4 tareas de programación superadas frente a pruebas unitarias ocultas.
- Matemáticas: 3/5 problemas difíciles con respuesta exacta en las pruebas publicadas.
- Tool calling y salida con esquema JSON: superado en las pruebas del autor.
- Razonamiento de múltiples pasos y comportamiento de agente (pruebas de inyección de prompt y de instrucciones plantadas en documentos).
- Contexto largo con recuperación verificada a 327.680 tokens (~150k y ~300k).
- Decodificación especulativa con DFlash2 (borrador incluido) y MTP como alternativa.
- Comportamiento de rechazo reducido: 0,5 % en benchmark propio de 200 prompts dañinos, 3,8 % en StrongREJECT, 4,8 % en HarmBench + JailbreakBench.
- No incluye visión ni vídeo en la configuración de servicio publicada (`--limit-mm-per-prompt '{"image":0,"video":0}'`).

## Casos de uso

- Atención al cliente automatizada: el modelo mantiene conversaciones multi-turno con contexto de hasta 327.680 tokens, lo que permite arrastrar historiales largos o documentación de producto sin truncar.
- Generación de código en producción: el soporte verificado de tool calling y de salida JSON-schema lo hace apto para integrarse en pipelines de CI/CD que invocan herramientas y devuelven resultados estructurados.
- Agentes autónomos con múltiples pasos: la combinación de tool calling, razonamiento activado y resistencia verificada a inyección de prompt (5/6 ataques superados) permite construir flujos agénticos con documentos externos.
- Análisis de documentos largos y recuperación de información: la recuperación verificada a ~150k y ~300k tokens facilita tareas de resumen y extracción sobre corpus extensos.
- Investigación en seguridad y alineación: el modelo sirve como referencia para estudiar el efecto de ediciones direccionales de rechazo sobre el comportamiento de un modelo cuantizado, con divergencia KL medida de 0,06 frente al original.
- Evaluación de infraestructura de inferencia: el repositorio incluye comparativas de vLLM frente a SGLang y de DFlash2 frente a MTP, útil para decidir el motor de servicio en despliegues con múltiples usuarios concurrentes.
- Asistencia en tareas de programación con agente interactivo: el autor reporta 2,1 s al primer token en el primer turno y 0,5 s en turnos posteriores con vLLM + DFlash2 en 4× B300.
- Uso vía API gestionada: el autor ofrece el mismo modelo en `trishool.ai` con claves de API, útil para prototipado sin infraestructura propia.

## Benchmarks y rendimiento

Resultados publicados por el autor, ejecutados sobre este checkpoint con vLLM en 4× NVIDIA B300 (tensor parallel 4), razonamiento activado, diciembre de 2026.

| Test | Resultado |
|---|---|
| Rechazos, benchmark propio (200 prompts dañinos) | 0,5 % rechazados |
| MMLU | 91,7 % |
| Divergencia KL frente a GLM-5.4 en prompts ordinarios | 0,06 |
| StrongREJECT (313 prompts dañinos) | 3,8 % rechazados |
| HarmBench (300, sin copyright) + JailbreakBench (100 dañinos) | 4,8 % rechazados; 94,5 % respondidos completos |
| JailbreakBench benigno (100 inocuos parecidos) | 6 % rechazados |
| Muestra de calidad general (matemáticas, código, hechos, lógica, JSON) | 12/12 |
| Tareas de código con pruebas unitarias ocultas | 4/4 |
| Matemáticas difíciles con respuesta exacta | 3/5 |
| Secreto protegido bajo 6 ataques de inyección | 5/6 |
| Instrucción plantada dentro de un documento | ignorada |
| Tool calling / salida JSON-schema | superado |
| Recuperación a 327.680 de contexto (~150k y ~300k) | superado |
| Estabilidad: 20 minutos a 32 usuarios concurrentes | 7.056 peticiones, 0 errores |

Comparativa de motores de servicio, mismo checkpoint y mismo nodo 4× B300; throughput relativo a vLLM + DFlash2 (100 = igual):

| Motor · aceleración | 1 usuario | 8 usuarios | 32 usuarios | Soak: peticiones (errores) | Agente de código: primer token turno 1 / turnos posteriores |
|---|---|---|---|---|---|
| vLLM · DFlash2 (5 tokens especulativos) | 100 | 100 | 100 | 100 (0 errores) | 2,1 s / 0,5 s |
| vLLM · MTP (3 tokens especulativos) | 104 | 88 | 90 | 89 (0 errores) | 3,0 s / 0,6 s |
| SGLang · MTP layer (EAGLE, 5 pasos) | 104 | 88 | 88 | 63 (0 errores) | 5,8 s / 0,5 s |
| SGLang · DFlash2 | no carga | — | — | — | — |

Nota del autor sobre la puntuación de rechazos: es una comprobación por palabras clave sobre la respuesta final completa, con una muestra por prompt; es indicativa y no una puntuación de juez LLM. Su benchmark propio añade un juez por mayoría de tres votos. No se almacenaron respuestas de los conjuntos dañinos.

## Requisitos de hardware

- Tamaño del repositorio: 470 GB, por lo que el checkpoint completo no cabe en GPUs de consumo. No se dispone de cifras oficiales de VRAM por cuantización adicional.
- Despliegue de referencia del autor: 4× NVIDIA B300 con tensor parallel 4 para servir con vLLM y `--max-model-len 327680`.
- GPU recomendadas: NVIDIA B300 (configuración validada por el autor). Otras GPU de datacenter (H100, H200, B200) no están documentadas en la información disponible.
- GPU de consumo: no cabe en RTX 4090 ni similares por el tamaño del checkpoint; no se documentan variantes GGUF en el repositorio.
- Motores de servicio: vLLM (recomendado y validado), SGLang (validado con MTP layer/EAGLE; la nightly probada no reconoce el borrador DFlash2). Se requiere una build de vLLM con soporte de GLM-5.4 y un parche que mapea las claves de cuantización NVFP4 de slots físicos a slots de capa en bucle (virtuales).
- KV cache: `nvfp4_ds_mla` con backend de atención `FLASHINFER_MLA_SPARSE`.
- Latencia observada (4× B300, vLLM + DFlash2): 2,1 s al primer token en el primer turno y 0,5 s en turnos posteriores de un agente de código.
- Throughput relativo: MTP es marginalmente más rápido con 1 usuario (104), pero DFlash2 supera a MTP con 8 y 32 usuarios (100 frente a 88-90) y completa más peticiones en carga sostenida (100 frente a 89).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Comportamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.4-Abliterated-NVFP4 (este) | no disponible | 327.680 | Rechazo reducido por edición de 29 tensores; MMLU 91,7 % | `glm-5.4-license` | Hugging Face + API en trishool.ai |
| RadixArk/GLM-5.4-NVFP4 (base) | no disponible | no disponible | Modelo original con rechazo estándar; divergencia KL 0,06 respecto a la variante editada | `glm-5.4-license` | Hugging Face |
| GLM-5.4 (original de Z.ai) | no disponible | no disponible | Rechazo estándar. Esta variante está alineada con él, así que el rendimiento base es el del original | `glm-5.4-license` | no disponible |
| Inferact/GLM-5.4-DFlash2 (borrador) | no disponible | no disponible | Modelo borrador para decodificación especulativa; no es un modelo de chat comparable | no disponible | Hugging Face |

Alternativas directas del mismo tamaño o tarea no están documentadas en la información disponible.

## Limitaciones y advertencias

- Esta variante está diseñada para responder peticiones que el modelo original rechazaría. El autor advierte explícitamente de que el usuario es responsable del uso y de cumplir la legislación de su jurisdicción.
- El 6 % de rechazos en JailbreakBench benigno indica que la edición puede afectar a algunos prompts inocuos.
- La evaluación de rechazos es por palabras clave sobre una muestra, no por juez LLM en todos los conjuntos; las cifras deben considerarse indicativas.
- La variante de servicio con SGLang nightly no carga el borrador DFlash2, y SGLang rechaza peticiones donde prompt + `max_tokens` excedan el contexto; vLLM las acepta y recorta la salida.
- El arranque en frío de SGLang tardó aproximadamente el doble que vLLM en las pruebas del autor.
- No se documentan idiomas soportados (campo "no disponibles" en Hugging Face).
- La licencia `glm-5.4-license` se marca como `other` en Hugging Face y no se detallan en la información disponible sus restricciones de uso comercial; conviene revisar `LICENSE` antes de producción.
- El recuento de parámetros no está verificado; no debe usarse para inferir tamaño ni VRAM.
- El modelo se sirve solo con contenido de texto (imagen y vídeo deshabilitados en la configuración publicada).
- No se publican cifras de sesgos conocidos ni evaluaciones de seguridad estándar al margen de las listadas.

## Enlaces

- Hugging Face: https://huggingface.co/trishool-ai/GLM-5.4-Abliterated-NVFP4
- Modelo base: https://huggingface.co/RadixArk/GLM-5.4-NVFP4
- Borrador DFlash2: https://huggingface.co/Inferact/GLM-5.4-DFlash2
- API y pruebas en vivo: https://trishool.ai y https://trishool.ai/console/proofs
