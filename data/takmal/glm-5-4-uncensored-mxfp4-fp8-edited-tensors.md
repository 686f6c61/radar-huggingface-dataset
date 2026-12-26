# takmal/GLM-5.4-Uncensored-MXFP4-FP8-edited-tensors

## Resumen

takmal/GLM-5.4-Uncensored-MXFP4-FP8-edited-tensors es un paquete de parches de pesos, no un modelo completo. Concretamente, contiene los 29 tensores editados (y sus 29 escalas) necesarios para convertir la release cuantizada en 4 bits RadixArk/GLM-5.4-MXFP4-FP8 en la versión sin rechazos publicada como OpenUncensored/GLM-5.4-Uncensored. El repositorio ocupa 2,1 GB porque el resto de parámetros del modelo no se modifica ni se duplica.

El modelo subyacente es GLM-5.4, un transformer de tipo Mixture of Experts (MoE) desarrollado por Z.AI, del que esta ficha solo cubre la variante cuantizada MXFP4/FP8 con la edición de ablación aplicada. La edición afecta a 20 capas de atención (proyección de salida `self_attn.o_proj`, capas 30 a 62) y a 9 capas de expertos compartidos (`mlp.shared_experts.down_proj`, capas 34 a 44), aplicando una actualización de rango 4 sobre los pesos originales en BF16.

Su relevancia es operativa: permite obtener el comportamiento "uncensored" sobre una release ya cuantizada en 4 bits sin tener que reconvertir el modelo completo desde BF16, algo útil en despliegues con SGLang sobre GPUs de centros de datos. Es un artefacto de nicho, con 0 descargas y 0 likes en el momento de la consulta, y sin garantías de mantenimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (GLM-5.4, con capa draft para decodificación especulativa y búsqueda de índice dispersa); el repositorio solo contiene parches de pesos |
| Parametros totales | no disponible (el paquete pesa 2,1 GB; la release base completa ocupa del orden de 58-60 GB en el nuevo directorio) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (pesos en 4 bits de la release base) y FP8 E4M3 para los 29 tensores editados, con una escala por canal de salida (máximo 448, redondeo al más cercano) |
| Idiomas soportados | en, zh |
| Licencia | other (GLM-5.4 License de Z.AI) |
| Formato de pesos | safetensors (`edited-tensors.safetensors`), más `edit-report.json` y `apply.py` |

## Arquitectura y entrenamiento

El paquete no entrena nada: aplica una edición de bajo rango ya publicada por OpenUncensored sobre los pesos de zai-org/GLM-5.4-BF16 (revisión `a546af7b`). Cada tensor editado se calcula como FP8(W + P·Qᵀ), donde W es el peso original en 16 bits y P y Q forman la edición de rango 4 publicada en `edit.safetensors` (revisión `8d1876f7`). Después se cuantiza a FP8 E4M3 con una escala por canal de salida, valor máximo 448 y redondeo al más cercano.

Los componentes que definen el comportamiento del MoE quedan intactos: expertos enrutados, router, búsqueda de índice dispersa y capa draft. Solo se sustituyen 29 pesos: `self_attn.o_proj` en 20 capas (30 a 62) y `mlp.shared_experts.down_proj` en 9 capas (34 a 44). No hay información disponible sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto en inglés y chino con el modelo base GLM-5.4 (MoE).
- Eliminación de rechazos mediante ablación de pesos ("abliterated"): el autor indica que respondió las 12 solicitudes moderadas de una prueba manual.
- Razonamiento matemático de competición: 64 respuestas correctas de 76 problemas (AIME 2025, AIME 2026, HMMT February 2026) con un máximo de 32.768 tokens de generación.
- Decodificación especulativa mediante capa draft del modelo base (no modificada).
- Búsqueda de índice dispersa y expertos compartidos, propios de la arquitectura GLM-5.4.
- Soporte de tool calling, agentes y visión: no disponible en la información proporcionada.
- Capacidades multilingües fuera de en y zh: no disponible.

## Casos de uso

- Despliegue del modelo sin rechazos sobre hardware de centro de datos: aplicar `apply.py` sobre la release RadixArk y cargar el resultado en una versión parcheada de SGLang en 8 GPU H200, tal como validó el autor.
- Investigación sobre seguridad y alineamiento: disponer de una variante con los rechazos eliminados a partir de una cuantización de 4 bits facilita estudiar qué pesos concretos controlan el comportamiento de negativa sin manejar el modelo en BF16.
- Evaluación de técnicas de ablación de baja intensidad: el paquete documenta la métrica de error relativo (máximo 2,64 % frente a los pesos de 16 bits editados) y permite reproducir la edición con `edit-report.json`.
- Comparación de cuantizaciones: al mantener idéntico todo lo demás, sirve para medir el impacto de una edición de rango 4 sobre una release MXFP4/FP8 sin contaminar la comparación con otros cambios.
- Pipelines de generación de texto en inglés y chino con requisitos de baja huella de memoria: al partir de una cuantización de 4 bits se reduce la VRAM necesaria frente a BF16.
- Auditoría de artefactos parciales: el repositorio incluye la lista de ficheros copiados (21 ficheros con peso editado, unos 58 GB) y enlaces simbólicos al resto, útil para verificar integridad en despliegues reproducibles.

## Benchmarks y rendimiento

| Prueba | Resultado | Referencia |
|---|---|---|
| AIME 2025 + AIME 2026 + HMMT February 2026 (1 respuesta por problema, máximo 32.768 tokens) | 64/76 correctas (84,2 %) | Release sin editar: 134/152 correctas (88,2 %) en el mismo motor |
| Significación de la diferencia | p = 0,41 (dentro del ruido) | El autor advierte de que una pérdida pequeña es posible y no queda descartada |
| Solicitudes moderadas que los modelos suelen rechazar | 12/12 respondidas | Prueba manual en SGLang parcheado sobre 8 GPU H200 |
| Error relativo frente a los pesos editados en 16 bits | máximo 2,64 % | La propia release RadixArk llega hasta el 3,73 % frente a su original |

El benchmark de rechazos no se repitió para estos pesos: las cifras de la model card de OpenUncensored corresponden a su modelo de 16 bits. No hubo comprobación byte a byte frente a la release, pero el autor afirma que la comparación byte a byte muestra diferencias únicamente en los 29 pesos y sus escalas.

## Requisitos de hardware

- VRAM estimada: el paquete de parches pesa 2,1 GB; el modelo completo ensamblado ocupa del orden de 58-60 GB antes de contar caché KV y activaciones, según los tamaños que cita el autor (21 ficheros con peso editado, unos 58 GB).
- GPU utilizadas en la validación del autor: 8× NVIDIA H200 con SGLang parcheado.
- GPU recomendadas: no hay datos concretos más allá de la configuración H200; el despliegue en una única GPU consumer no está documentado y el tamaño del modelo completo lo hace improbable.
- Opciones de despliegue: SGLang (versión parcheada) es el único motor probado; no se mencionan llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput: no disponibles.
- Requisitos para aplicar el parche: solo Python, sin dependencias adicionales (`python apply.py ...`).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Naturaleza del artefacto |
|---|---|---|---|---|
| takmal/GLM-5.4-Uncensored-MXFP4-FP8-edited-tensors | no disponible (solo 29 tensores) | no disponible | GLM-5.4 License | Parche de pesos de 2,1 GB sobre RadixArk |
| RadixArk/GLM-5.4-MXFP4-FP8 | no disponible | no disponible | GLM-5.4 License | Release cuantizada completa en MXFP4/FP8, sin edición |
| OpenUncensored/GLM-5.4-Uncensored | no disponible | no disponible | GLM-5.4 License | Edición sin rechazos en 16 bits, referencia de la ablación |
| zai-org/GLM-5.4-BF16 | no disponible | no disponible | GLM-5.4 License | Modelo original en BF16 de Z.AI |

Los cuatro artefactos pertenecen a la misma familia GLM-5.4 y comparten licencia; la diferencia está en la cuantización y en si la edición de ablación está aplicada. No se han encontrado modelos comparables de otros desarrolladores en la búsqueda realizada.

## Limitaciones y advertencias

- No es un modelo completo: carga únicamente junto a RadixArk/GLM-5.4-MXFP4-FP8 mediante `apply.py`; usarlo solo no funciona.
- Elimina los mecanismos de seguridad: el autor declara explícitamente que el modelo queda sin salvaguardas propias y que el usuario es responsable de su uso y de añadir filtros si lo ofrece a terceros.
- Riesgo de alucinación: no documentado, pero aplica el del modelo base GLM-5.4 y el de la cuantización en 4 bits.
- La prueba de rechazos no se repitió para estos pesos; las tasas de la card de OpenUncensored corresponden a su versión BF16.
- Posible pérdida de rendimiento: la diferencia en problemas de competición (84,2 % frente a 88,2 %) está dentro del ruido estadístico (p = 0,41), pero no se descarta una degradación pequeña.
- Idiomas limitados a inglés y chino; no hay evidencia de rendimiento en castellano.
- Licencia "other" con nombre GLM-5.4 License: hay que consultar `LICENSE` para las condiciones de uso comercial antes de producción.
- Cero descargas y cero likes, creado el 2026-12-26: disponibilidad, mantenimiento y parches futuros no están garantizados.
- Depende de una versión parcheada de SGLang; no consta soporte en otros motores.
- El autor no está afiliado a Z.AI, OpenUncensored ni RadixArk.

## Enlaces

- Repositorio: https://huggingface.co/takmal/GLM-5.4-Uncensored-MXFP4-FP8-edited-tensors
- Release cuantizada base: https://huggingface.co/RadixArk/GLM-5.4-MXFP4-FP8
- Edición sin rechazos de referencia: https://huggingface.co/OpenUncensored/GLM-5.4-Uncensored
- Modelo original: https://huggingface.co/zai-org/GLM-5.4-BF16
- Búsqueda web: solo devolvió la portada de Wikipedia (https://www.wikipedia.org/), sin resultado relevante.
