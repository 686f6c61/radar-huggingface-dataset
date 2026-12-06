# spizzerp/qwen4-35b-a3b-r9700-radiance

## Resumen

El repositorio `spizzerp/qwen4-35b-a3b-r9700-radiance` no es un modelo de pesos, sino un espejo en Hugging Face de un repositorio de GitHub que contiene parches, scripts de compilación, herramientas y mediciones para ejecutar el modelo Qwen4-35B-A3B en una única tarjeta AMD Radeon AI PRO R9700 (32 GB, gfx1201) mediante el motor de inferencia radiance 2.5.0. El modelo en sí es Alibaba's Qwen/Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) de 35.000 millones de parámetros totales con 3.000 millones activos, que acepta texto e imagen como entrada y se distribuye bajo licencia Apache-2.0.

El interés del repositorio reside en las optimizaciones de rendimiento que aporta: tres parches de kernels que habilitan las formas rápidas de lectura de hiper-conexiones del motor a la anchura de Qwen4-35B (no a la de Qwen3.8-Flash-Next), y tres parches al mecanismo de drafting especulativo (DFlash2) que permiten que una copia desde la conversación aterrice hasta 15 tokens por paso en lugar de 8. Según las mediciones del autor, esto se traduce en mejoras de aproximadamente el 6% en escritura de código nuevo, el 37% en edición de ficheros y el 75% en reelaboración de código a partir de un contexto largo, siempre comparando contra radiance 2.5.0 sin parchear en la misma tarjeta.

Es relevante ahora porque documenta una vía concreta para servir un MoE de 35B en hardware AMD de consumo profesional (una sola R9700) con cuantización de 4 bits, decodificación especulativa y un contexto de 200.000 tokens por conversación, con hasta cuatro peticiones concurrentes y 800.000 tokens en caché. El estado del proyecto es explícitamente no oficial y experimental, probado en una única máquina y no afiliado a Alibaba/Qwen, al proyecto radiance ni a AMD.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE) |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) |
| Longitud de contexto | 200.000 tokens por conversación; 800.000 tokens en caché |
| Tipos de cuantizacion | IQ4R (fichero de 4 bits de davetha, variante V4 con DFlash2) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.rad` (formato propio del motor radiance); no disponible en safetensors ni GGUF en este repositorio |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 35.000 millones de parámetros totales y 3.000 millones activos por token, lo que permite un coste de cómputo por token comparable al de un modelo denso de 3B pese a la capacidad total de 35B. Acepta entradas de texto e imagen. La model card del repositorio no detalla la composición del dataset de entrenamiento, el número de tokens vistos, ni si hubo fases de RLHF o DPO; esa información correspondería a la model card oficial de Qwen/Qwen4-35B-A3B, que no se incluye en la información proporcionada.

La innovación técnica documentada en este repositorio no está en el modelo, sino en el motor de inferencia radiance 2.5.0 y en los seis parches que se le aplican. Los parches 0001 a 0003 habilitan las formas rápidas de lectura de hiper-conexiones del motor a la anchura de Qwen4-35B para pasos de 1 a 16 filas, ya que originalmente estaban escritas para la anchura de Qwen3.8-Flash-Next. Los parches 0004 a 0006 modifican el drafting especulativo: el drafter DFlash2 mantiene su bloque entrenado bajo una ventana de verificación más ancha, de modo que una copia desde la conversación puede aterrizar hasta 15 tokens por paso; se conserva una forma de kernel que el motor descartaba bajo esa ventana; y una opción de planificación acepta una copia solo donde el drafter coincide en su primer token. Cada token redactado se verifica contra la elección del propio modelo, por lo que los pesos y el comportamiento del modelo no cambian.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento (thinking) activable y desactivable; las mediciones del autor distinguen entre "thinking as served" y "thinking off".
- Generación y edición de código, incluyendo reelaboración de código a partir de un contexto largo (probado con contextos de 29.000 y 105.000 tokens).
- Entrada de imágenes (verificada únicamente con imágenes de color sólido según la model card).
- Soporte de tool calling y turnos de llamada a herramientas (medidos en `tools/turns.py`).
- Capacidades de agente multi-paso: se documenta una sesión de agente de código con opencode que resolvió un juego de ajedrez en cinco etapas, con 159 de 159 tests ocultos superados con thinking activado.
- Soporte multilingüe limitado al inglés según el campo `language` de la model card.
- Decodificación especulativa con drafter DFlash2 y cabecera MTP propia del modelo.

## Casos de uso

- Servicio de agente de código en local: el modelo, servido con radiance parcheado, alcanza 365 tok/s escribiendo código nuevo y 625 tok/s en edición de ficheros, lo que permite integrarlo en un flujo de agente tipo opencode sobre una sola GPU R9700 sin depender de la nube.
- Edición masiva de ficheros en pipelines de CI/CD: la mejora del 37% en edición de ficheros frente a radiance sin parchear lo hace adecuado para tareas que reemiten la mayor parte de un fichero con cambios puntuales, donde la copia especulativa aterriza hasta 15 tokens por paso.
- Refactorización sobre contextos largos: con 200.000 tokens de contexto por conversación y 582 tok/s reelaborando código desde un contexto de 29.000 tokens, encaja en tareas de análisis y reescritura de módulos extensos sin trocear el código.
- Asistente conversacional multi-turno con concurrencia: soporta cuatro peticiones simultáneas con 800.000 tokens en caché, útil para atender varias conversaciones de usuarios en un servidor local con una sola tarjeta.
- Procesamiento de documentos con imagen: al aceptar entrada de imagen, puede emplearse para tareas que combinen texto e instantáneas, aunque el autor solo verificó imágenes de color sólido.
- Evaluación y benchmarking de motores de inferencia en AMD: el repositorio incluye las herramientas `tools/speedset.py`, `tools/longctx.py`, `tools/turns.py` y `tools/concprof.py`, más BetterBench 0.6.1, para reproducir las mediciones y comparar builds.
- Despliegue de un endpoint compatible con OpenAI en hardware AMD: el `run.sh` levanta un servidor en `http://127.0.0.1:18999` con nombre de modelo `qwen4`, lo que facilita sustituir backends en aplicaciones existentes.

## Benchmarks y rendimiento

Mediciones del autor en una R9700 sin pantalla, con el fichero de 4 bits de davetha y el drafter DFlash2, 200K tokens de contexto y cuatro conversaciones. "Stock" es la imagen `stilldeadcode/radiance:2.5.0` sin modificar.

| Métrica | Este build | Stock 2.5.0 |
|---|---|---|
| Escritura de código nuevo (40 prompts) | 365 tok/s (373 con preset plano) | 344 |
| Edición de ficheros | 625 tok/s | 458 |
| Turnos con llamada a herramienta | 353 tok/s | 325 |
| Escritura de prosa | 253 tok/s | 240 |
| Código nuevo tras contexto de 29K tokens | 411 tok/s | 371 |
| Reelaboración de código desde el contexto | 582 tok/s | 332 |
| Primer token de un turno de agente (contexto 29K, ~700 tokens nuevos) | 0,14 s | 0,35 s |
| Total con 1 / 2 / 4 conversaciones escribiendo código | 391 / 610 / 794 tok/s | 372 / 565 / 817 |
| BetterBench 0.6.1, ponderado, thinking as served | 290 tok/s | 276 (media de tres ejecuciones: 278, 277, 273) |
| BetterBench, thinking off | 337 tok/s | no disponible |

| Métrica adicional | Valor |
|---|---|
| Lectura de prompt nuevo | ~9.200 a 9.700 tok/s; un prompt de 105K tokens en 11,4 s |
| Contexto | 200.000 tokens por conversación, 800.000 en caché |
| Peticiones simultáneas | 4 |
| Arranque | ~9 s |
| En la tarjeta | 18,5 GiB de pesos, 8,7 GiB de caché |
| En RAM del sistema, fijada | ~23 GiB (tabla n-gram de 19 GiB, embedding de tokens, checkpoints de prompt) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible; las cifras anteriores son de rendimiento de inferencia, no de calidad.

## Requisitos de hardware

- GPU: AMD Radeon AI PRO R9700 (gfx1201) exclusivamente; otras tarjetas no están probadas y las formas de kernel parcheadas solo existen en la biblioteca de kernels RDNA4 de radiance.
- VRAM: el servidor ocupa aproximadamente 29,5 de los 32 GB de la tarjeta; la tarjeta no debe estar conectada a la pantalla (el monitor debe ir en la gráfica integrada de la CPU).
- RAM del sistema: unos 24 GiB libres además del resto de procesos; probado con 96 GB instalados.
- Disco: 43 GB para el fichero del modelo; unos 70 GB durante la compilación (incluye la etapa de compilador); 1,2 GB para la imagen final.
- Sistema operativo y drivers: Linux con driver `amdgpu` (probado en kernel 7.2), Docker con buildx (rootless funciona) capaz de pasar `/dev/kfd` y `/dev/dri` al contenedor.
- Opciones de despliegue: motor radiance 2.5.0 con los parches de este repositorio, servido como endpoint compatible con OpenAI. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Tiempo de compilación: unos 30 minutos en una CPU de 24 núcleos.
- Latencia y throughput: primer token en 0,14 s con contexto de 29K; throughput entre 253 y 794 tok/s según la tarea y la concurrencia (ver tabla de benchmarks).

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (este, vía radiance parcheado) | 35B | 3B | 200K | Apache-2.0 | Pesos en Qwen/Qwen4-35B-A3B; parches en este repositorio |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | no disponible | no disponible |
| Qwen4-35B-A3B con radiance 2.5.0 sin parchear | 35B | 3B | 200K | Apache-2.0 | Imagen `stilldeadcode/radiance:2.5.0` |

La información proporcionada solo permite comparar el build parcheado con el build sin parchear del mismo modelo y menciona Qwen3.8-Flash-Next como referencia de anchura de kernels, sin datos de rendimiento. No se dispone de datos suficientes para comparar con alternativas de otros fabricantes.

## Limitaciones y advertencias

- Proyecto no oficial y experimental: probado en una única máquina, no afiliado a Alibaba/Qwen, al proyecto radiance ni a AMD; los parches no se han enviado a radiance.
- Solo funciona en Radeon AI PRO R9700 (gfx1201); otras tarjetas no están probadas y las formas de kernel parcheadas solo existen en la biblioteca RDNA4 de radiance.
- La tarjeta no debe conducir la pantalla, ya que el servidor consume unos 29,5 de 32 GB de VRAM.
- Idiomas: solo inglés según la model card; no se documenta soporte de castellano ni de otros idiomas.
- Capacidad de imagen verificada únicamente con imágenes de color sólido, lo que no garantiza un rendimiento fiable en visión general.
- BetterBench varía entre un 5% y un 25% entre ejecuciones por categoría (temperatura 0,7), por lo que las cifras de esa fila deben tomarse con cautela.
- El formato de pesos es `.rad`, propio de radiance; no hay safetensors ni GGUF en este repositorio, lo que limita la portabilidad a otros motores.
- No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible, por lo que no se puede evaluar la calidad del modelo a partir de esta ficha.
- Riesgo de alucinación y sesgos: no documentados en la información proporcionada; deben consultarse en la model card oficial de Qwen/Qwen4-35B-A3B.
- Licencia Apache-2.0 permite uso comercial, pero el estado experimental del build y la falta de soporte oficial desaconsejan su uso en producción sin validación propia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/spizzerp/qwen4-35b-a3b-r9700-radiance
- Repositorio en GitHub: https://github.com/Spizzerp/qwen4-35b-a3b-r9700-radiance
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor radiance: https://codeberg.org/StillDeadcode/radiance
- Fichero cuantizado y drafter: https://huggingface.co/davetha/Qwen4-35B-A3B-Radiance-IQ4R-V4-DFlash2
- Documentación de resultados: docs/RESULTS.md (dentro del repositorio de GitHub)
