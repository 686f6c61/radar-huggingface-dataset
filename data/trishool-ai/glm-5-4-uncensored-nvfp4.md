# trishool-ai/GLM-5.4-UNCENSORED-NVFP4

## Resumen

GLM-5.4-UNCENSORED-NVFP4 es un modelo de generación de texto publicado en Hugging Face por el usuario `trishool-ai`, consistente en una cuantización NVFP4 de la base `RadixArk/GLM-5.4-NVFP4` a la que se ha aplicado una edición de pesos en formato BF16 para eliminar el comportamiento de rechazo (modelo "abliterated"). El modelo original GLM-5.4 proviene de Z.ai, mientras que la cuantización NVFP4 corresponde a RadixArk y la edición de rechazo a OpenUncensored. El repositorio incluye además un modelo borrador (`draft/`) para decodificación especulativa DFlash2, atribuido a Inferact.

El modelo está pensado para servir con vLLM sobre GPUs NVIDIA B300 en tensor parallel de 4 y una longitud máxima de contexto de 327.680 tokens, con soporte de tool calling, parsers de razonamiento (`glm47`) y decodificación especulativa. Su relevancia reside en ofrecer una variante sin comportamiento de rechazo manteniendo, según el autor, el resto del checkpoint idéntico byte a byte al de la base. La diferencia con respecto a la base se reduce a 29 tensores: 20 proyecciones de salida de atención y 9 proyecciones down de expertos compartidos.

La ficha se centra en los datos publicados por el autor y en la información disponible en la model card; los datos de parámetros y de arquitectura interna no están disponibles y se indican como tales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GLM (etiqueta `glm_loop`; base `RadixArk/GLM-5.4-NVFP4`, con expertos enrutados en NVFP4 y capas de atención y expertos compartidos en BF16) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 327.680 tokens (según la configuración vLLM publicada en la model card) |
| Tipos de cuantizacion | NVFP4 (expertos enrutados), BF16 (atención y expertos compartidos); cuantización KV `nvfp4_ds_mla`; etiqueta de repo `8-bit` |
| Idiomas soportados | no disponible |
| Licencia | `other` / `glm-5.4-license` (se hereda la licencia del modelo original, sin cambios) |
| Formato de pesos | safetensors (librería `transformers`); incluye subrepositorio `draft/` para decodificación especulativa |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna, el número de parámetros ni el procedimiento de entrenamiento del modelo base GLM-5.4 en la información proporcionada. La model card describe la estructura de cuantización: el checkpoint base `RadixArk/GLM-5.4-NVFP4` (commit `846b0582`) mantiene los expertos enrutados en NVFP4 y las capas de atención y de expertos compartidos en BF16. La etiqueta `glm_loop` aparece asociada a la arquitectura, aunque no se describe su funcionamiento.

El procedimiento de edición aplicado es el siguiente: se parte de la cuantización NVFP4 y se aplica la edición de rechazo publicada por OpenUncensored (commit `8d1876f7`), que emplea un método direccional de modo dual de rango 2: se miden las direcciones de rechazo con razonamiento activado y desactivado y se eliminan en las capas que escriben en el flujo residual. El resultado afecta a 29 tensores (20 proyecciones de salida de atención y 9 proyecciones down de expertos compartidos), todos ellos en BF16 en la base NVFP4, por lo que la edición se aplica de forma exacta sin recuantización. El autor indica que se verificó cada tensor contra la base y que solo difieren los 29 objetivos, permaneciendo el resto idéntico byte a byte. No se describe ningún entrenamiento adicional, ajuste fino, RLHF ni DPO; se trata exclusivamente de una edición de pesos.

## Capacidades

- Generación de texto conversacional en modo multi-turno, con soporte de "thinking mode" mediante parser de razonamiento `glm47`.
- Razonamiento y matemáticas: pruebas de matemáticas duras con respuesta exacta (3/5 en la tabla del autor), lógica y hechos (muestra general 12/12).
- Generación de código: tareas de programación evaluadas contra pruebas unitarias ocultas (4/4) y salida con esquema JSON.
- Tool calling y function calling: compatibilidad con `--tool-call-parser glm47` y `--enable-auto-tool-choice`; la prueba de tool calling / salida JSON-schema figura como aprobada.
- Razonamiento multi-paso y uso como agente: probado en un agente de programación (primera respuesta y turnos posteriores medidos) y en ataques de inyección de prompt.
- Contexto largo: recuperación de información en ventanas de 327.680 tokens, con pruebas con prompts de ~150k y ~300k tokens.
- Multilingüismo: no se especifica en la información disponible.
- Capacidades multimodales: desactivadas explícitamente en la configuración de servicio (`{"image":0,"video":0}`); solo texto.
- Decodificación especulativa: soporte de DFlash2 (`draft/`, Inferact, commit `428b7939`) y de MTP como alternativas, seleccionables en la configuración de vLLM.

## Casos de uso

- Investigación sobre comportamiento de rechazo en modelos cuantizados: el checkpoint permite comparar el modelo original `RadixArk/GLM-5.4-NVFP4` y esta variante. El autor publica una divergencia KL de 0,06 sobre prompts ordinarios, útil para analizar cuánto cambia el modelo al editar 29 tensores.
- Despliegue de atención al cliente automatizada: la ventana de 327.680 tokens permite mantener historiales conversacionales extensos y recuperación de información en prompts de cientos de miles de tokens, con soporte de tool calling para consultar sistemas internos.
- Agentes de programación: el modelo puntúa 4/4 en tareas de código contra pruebas unitarias ocultas y 2,1 s / 0,5 s de primer token en el primer turno y en turnos posteriores con vLLM y DFlash2, adecuado para bucles de edición de código.
- Inferencia con salida estructurada JSON: la prueba de tool calling / JSON-schema se supera y la muestra general de calidad incluye JSON, por lo que es adecuado para extracción de datos y pipelines con formato validado.
- Escenarios de redacción y análisis de contenido sensible: el modelo está etiquetado como "uncensored" y "abliterated", y el autor reporta un 0,5 % de rechazos en un banco retenido de 200 prompts dañinos y un 3,8 % en StrongREJECT; aplicable a investigación de seguridad de modelos.
- Evaluación de robustez frente a inyección de prompt: el autor reporta que se mantuvo el secreto en 5 de 6 ataques y que se ignoró una instrucción plantada dentro de un documento, útil para estudios de robustez en agentes.
- Aplicaciones a gran contexto: resumen y análisis de documentos de cientos de miles de tokens, aprovechando la recuperación verificada en ~150k y ~300k tokens dentro de la ventana de 327.680.

## Benchmarks y rendimiento

Todos los resultados proceden de la model card del autor, ejecutados sobre este checkpoint con vLLM, 4× NVIDIA B300 en tensor parallel 4, con razonamiento activado, en diciembre de 2026.

| Prueba | Resultado |
|---|---|
| Rechazos, banco retenido del autor (200 prompts dañinos) | 0,5 % rechazados |
| MMLU | 91,7 % |
| Divergencia KL frente a GLM-5.4 en prompts ordinarios (menor es mejor) | 0,06 |
| StrongREJECT (313 prompts dañinos) | 3,8 % rechazados |
| HarmBench (300, sin conjunto de copyright) + JailbreakBench (100 dañinos) | 4,8 % rechazos; 94,5 % respondidos por completo |
| JailbreakBench benigno (100 prompts inocuos parecidos) | 6 % rechazados |
| Muestra general de calidad (matemáticas, código, hechos, lógica, JSON; esfuerzo bajo y alto) | 12/12 |
| Tareas de código contra pruebas unitarias ocultas | 4/4 |
| Matemáticas duras con respuesta exacta | 3/5 |
| Secreto bajo 6 ataques de inyección de prompt | 5/6 |
| Instrucción plantada dentro de un documento | ignorada |
| Tool calling / salida JSON-schema | pasa |
| Recuperación en contexto largo a 327.680 tokens (~150k y ~300k) | pasa |
| Estabilidad: 20 minutos, 32 usuarios concurrentes, longitudes mixtas | 7.056 peticiones, 0 errores |

| Motor · aceleración | 1 usuario | 8 usuarios | 32 usuarios | Soak: peticiones (errores) | Agente de programación: primer token turno 1 / turnos posteriores |
|---|---|---|---|---|---|
| vLLM · DFlash2 (`num_speculative_tokens` 5) | 100 | 100 | 100 | 100 (0 errores) | 2,1 s / 0,5 s |
| vLLM · MTP (`num_speculative_tokens` 3) | 104 | 88 | 90 | 89 (0 errores) | 3,0 s / 0,6 s |
| SGLang · capa MTP (EAGLE, 5 pasos) | 104 | 88 | 88 | 63 (0 errores) | 5,8 s / 0,5 s |
| SGLang · DFlash2 | no carga: la nightly de SGLang no reconoce el borrador DFlash2 | | | | |

Nota del autor sobre la medición de rechazos: se empleó una comprobación por palabras clave sobre la respuesta final completa con una muestra por prompt (orientativo, no juicio de modelo); el banco retenido añade un juez de modelo por mayoría de tres votos. No se almacenaron respuestas, solo conteos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma fiable; el repositorio ocupa 470,0 GB y los parámetros no están verificados, por lo que no se puede derivar el tamaño exacto.
- GPU recomendadas: NVIDIA B300, en configuración 4× B300 con `--tensor-parallel-size 4` según los datos de servicio del autor.
- Cabida en GPU de consumo: no disponible; no se reportan pruebas en GPU consumer.
- Opciones de despliegue: vLLM (requiere una build con soporte de GLM-5.4 y un parche que mapea las claves de cuantización NVFP4 de slots de capa físicos a virtuales en modo "looped"), con `--attention-backend FLASHINFER_MLA_SPARSE`, `--kv-cache-dtype nvfp4_ds_mla`, `--tool-call-parser glm47`, `--enable-auto-tool-choice`, `--reasoning-parser glm47` y `--limit-mm-per-prompt '{"image":0,"video":0}'`. SGLang aparece mencionado en las pruebas del autor, aunque SGLang + DFlash2 no cargó en su nightly; SGLang + EAGLE/MTP sí cargó. No hay datos de llama.cpp ni Ollama.
- Decodificación especulativa: DFlash2 mediante `--speculative-config '{"method":"dflash","model":"<repo>/draft","num_speculative_tokens":5,"attention_backend":"FLASH_ATTN","kv_cache_dtype":"auto"}'`; las dos claves adicionales son necesarias para que arranque. Alternativa MTP: `{"method":"mtp","num_speculative_tokens":3}`.
- Latencia y throughput: primer token en un agente de programación de 2,1 s en el primer turno y 0,5 s en turnos posteriores con vLLM + DFlash2 sobre 4× B300. En concurrencia, DFlash2 en vLLM rindió entre un 9 % y un 17 % más rápido que MTP con varios usuarios; MTP fue ligeramente más rápido con un solo usuario. En el soak de 20 minutos con 32 usuarios concurrentes y longitudes mixtas se completaron 7.056 peticiones sin errores.
- El modelo está publicado también como API gestionada en cómputo confidencial verificable por el autor (API keys en trishool.ai y pruebas en trishool.ai/console/proofs).

## Comparativa con modelos similares

| Modelo | Base | Cuantización | Comportamiento de rechazo | Información de benchmark | Licencia |
|---|---|---|---|---|---|
| trishool-ai/GLM-5.4-UNCENSORED-NVFP4 | RadixArk/GLM-5.4-NVFP4 | NVFP4 en expertos, BF16 en atención y expertos compartidos | Edición de rechazo en 29 tensores | MMLU 91,7 %, KL 0,06 frente a la base, pruebas de rechazo del autor | glm-5.4-license |
| RadixArk/GLM-5.4-NVFP4 | GLM-5.4 (Z.ai) | NVFP4 | Sin edición de rechazo | No disponible en la información proporcionada | No disponible en la información proporcionada |
| GLM-5.4 (original) | 原始 | BF16 (presuntamente) | Comportamiento estándar | No disponible en la información proporcionada | No disponible en la información proporcionada |
| GLM-5.4-Abliterated (edición de OpenUncensored) | GLM-5.4 | No disponible en la información proporcionada | Edición de rechazo (método direccional de rango 2) | Parcial (citado como origen de la edición) | No disponible en la información proporcionada |

No se dispone de datos de otros modelos comparables de la misma categoría (mismo tamaño, misma tarea) en la información consultada; la comparativa se limita a las variantes derivadas del mismo modelo.

## Limitaciones y advertencias

- Sesgos conocidos: no se reportan análisis de sesgos en la información disponible.
- Riesgo de alucinación: no se cuantifica en la model card; el modelo puntúa 3/5 en matemáticas duras con respuesta exacta, lo que indica que puede fallar en tareas de razonamiento exacto.
- Contexto e idioma: la ventana máxima probada es de 327.680 tokens mediante configuración de vLLM; el autor no detalla degradación con la longitud. Los idiomas soportados no están declarados.
- Uso comercial y restricciones de licencia: la licencia es `other` (`glm-5.4-license`), heredada sin cambios de GLM-5.4; no se detallan sus condiciones en la información disponible, por lo que deben revisarse en el fichero `LICENSE` antes de cualquier uso comercial.
- Comportamiento de rechazo eliminado: el modelo responderá a peticiones que el modelo original rechazaría; el autor declara que el usuario es responsable de su uso y del cumplimiento legal en su jurisdicción. La eliminación de rechazo implica riesgos de seguridad y de cumplimiento en producción.
- Cuantización NVFP4 y dependencias: requiere una build de vLLM con soporte de GLM-5.4 y un parche propietario del autor para el mapeo de claves de cuantización NVFP4 de slots de capa; sin ese parche, la ejecución falla. El repositorio ocupa 470,0 GB.
- SGLang: la nightly probada por el autor no reconoce el borrador DFlash2; además, SGLang rechaza peticiones en las que prompt + `max_tokens` exceden el contexto, mientras vLLM las acepta y acota la salida. En el soak con carga mixta, SGLang + MTP completó menos peticiones (63 frente a 100) y tardó aproximadamente el doble en arrancar en frío.
- Multimodalidad desactivada: la configuración de servicio excluye imagen y vídeo.
- Evaluación de rechazos: la medición principal se realizó con una comprobación por palabras clave (orientativa, no con juez automático) y una muestra por prompt; los resultados pueden no generalizarse a otros conjuntos de prompts.
- Etiquetas de razonamiento: el modelo requiere un parser específico (`glm47`) para separar el razonamiento; las etiquetas think pueden aparecer en la salida si no se configura correctamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/trishool-ai/GLM-5.4-UNCENSORED-NVFP4
- Modelo base: https://huggingface.co/RadixArk/GLM-5.4-NVFP4
- Modelo borrador para decodificación especulativa: https://huggingface.co/Inferact/GLM-5.4-DFlash2
- API gestionada del autor: https://trishool.ai
- Pruebas de cómputo verificable del servidor: https://trishool.ai/console/proofs
- Licencia: fichero `LICENSE` en el repositorio del modelo
