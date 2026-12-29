# takmal/GLM-5.4-Uncensored-MXFP4-FP8-edited-tensors

## Resumen

GLM-5.4-Uncensored-MXFP4-FP8-edited-tensors es un repositorio de pesos parciales publicado por takmal, no un modelo completo. Contiene únicamente 29 tensores editados en formato FP8 que convierten la release cuantizada de 4 bits RadixArk/GLM-5.4-MXFP4-FP8 en la versión sin rechazos OpenUncensored/GLM-5.4-Uncensored. El modelo base es GLM-5.4, un transformer de mezcla de expertos (MoE) de Z.AI con arquitectura GLM Loop, desarrollado bajo licencia propia glm-5.4.

El problema que resuelve es operativo: aplicar la edición de abliteración publicada en 16 bits sobre una release de 4 bits sin redistribuir los 58 GB del modelo completo. El repositorio pesa 2,1 GB porque solo incluye `edited-tensors.safetensors` (29 pesos FP8 y sus escalas), un informe de errores y un script `apply.py` que reconstruye la carpeta final a partir de la release de RadixArk.

Es relevante ahora porque muestra un patrón de distribución de ediciones puntuales sobre cuantizaciones MoE de última generación, con verificación de error relativo frente a los pesos originales y evaluación en AIME/HMMT. La model card advierte de que el modelo resultante no incorpora salvaguardas propias tras eliminar los rechazos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo GLM Loop (transformer de mezcla de expertos), con capa de borrador (draft layer) y búsqueda de índice disperso |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (release base), FP8 (E4M3) en los 29 tensores editados, escala por canal de salida con valor maximo 448 |
| Idiomas soportados | en, zh |
| Licencia | glm-5.4 (etiquetada como "other" con nombre glm-5.4) |
| Formato de pesos | safetensors (FP8 E4M3 para los tensores editados; resto de archivos de la release RadixArk enlazados sin copiar) |

Datos adicionales del repositorio:

| Dato | Valor |
|---|---|
| Tamano del repo | 2,1 GB |
| Tensores editados | 29 (`self_attn.o_proj` de capas 30 a 62, 20 tensores; `mlp.shared_experts.down_proj` de capas 34 a 44, 9 tensores) |
| Modelo base | OpenUncensored/GLM-5.4-Uncensored y RadixArk/GLM-5.4-MXFP4-FP8 |
| Relacion con el base | quantized |
| Motor recomendado | SGLang (parcheado) |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El modelo subyacente GLM-5.4 es un MoE con arquitectura denominada GLM Loop, que incorpora una capa de borrador (draft layer) y búsqueda de índice disperso, según las etiquetas y la descripción de la model card. La release editada no altera los expertos enrutados, el router, la búsqueda de índice disperso ni la capa de borrador: solo modifican 29 pesos, concretamente las proyecciones de salida de la atención (`self_attn.o_proj`) en 20 capas y las proyecciones hacia abajo de los expertos compartidos (`mlp.shared_experts.down_proj`) en 9 capas.

El proceso de edición parte del original en 16 bits (`zai-org/GLM-5.4-BF16`, revisión `a546af7b`) y aplica una edición de rango 4 publicada por OpenUncensored (`edit.safetensors`, revisión `8d1876f7`), de modo que cada peso resultante sigue la fórmula `FP8(W + P Q^T)`. La cuantización se hace a FP8 E4M3 con una escala por canal de salida (máximo 448) y redondeo al más cercano. El error relativo máximo frente a los pesos editados en 16 bits es del 2,64 %, frente al 3,74 % que la propia release de RadixArk se aleja de su original en esos mismos pesos. No se dispone de datos sobre dataset de entrenamiento, número de tokens, RLHF/DPO ni mezcla de datos en la información proporcionada.

## Capacidades

- Generación de texto en inglés y chino (idiomas declarados: en, zh).
- Razonamiento matemático y problemas de competición: la model card reporta pruebas en AIME 2025, AIME 2026 y HMMT February 2026.
- Modo sin rechazos (abliterated/uncensored): se eliminan los comportamientos de negativa del modelo; la verificación declarada es de 12 solicitudes leves que el modelo respondió sin declinar.
- Capacidad de pesos parciales: aplicación de la edición sobre una release MXFP4 existente mediante el script `apply.py`.
- Integración con SGLang parcheado sobre 8 GPUs H200.
- No se declara soporte de tool calling, function calling ni de agentes en la información disponible.
- No se declara soporte de visión ni de audio.
- No se dispone de información sobre capacidades multilingües más allá de inglés y chino.

## Casos de uso

- Aplicación quirúrgica de ediciones de seguridad sobre modelos cuantizados: un equipo puede generar la carpeta completa del modelo sin refusals ejecutando `apply.py` sobre la release de RadixArk, sin descargar ni hospedar una copia completa adicional de 58 GB, gracias a que el repositorio solo pesa 2,1 GB y enlaza el resto de archivos.
- Investigación de alineación y abliteración: comparar el comportamiento con y sin rechazos sobre una misma release MXFP4, usando el informe `edit-report.json` con revisiones de origen y errores por peso para reproducir el experimento.
- Evaluación de razonamiento matemático en modelos cuantizados: el modelo permite lanzar pruebas de AIME y HMMT sobre SGLang para medir el impacto de la cuantización FP8 en los 29 tensores frente a la release sin editar.
- Despliegue de inferencia de alta capacidad en clúster: la release está pensada para SGLang sobre 8 GPUs H200, lo que encaja en entornos de investigación con infraestructura de centro de datos.
- Generación de texto bilingüe en y zh en aplicaciones que requieran contenido sin filtros de rechazo bajo responsabilidad del operador.
- Auditoría de cuantización: verificar que la cuantización FP8 E4M3 de una edición de rango 4 mantiene un error relativo acotado (máximo 2,64 %), como caso de estudio para pipelines de cuantización de MoE.

## Benchmarks y rendimiento

| Benchmark | Resultado | Referencia | Notas |
|---|---|---|---|
| AIME 2025 + AIME 2026 + HMMT Feb 2026 (76 problemas, 1 respuesta por problema, máx. 32.768 tokens) | 64/76 correctos (84,2 %) | Release sin editar: 134/152 correctos (88,2 %) en el mismo motor | Diferencia dentro del ruido, p = 0,41 |
| Solicitudes leves rechazadas | 12/12 respondidas | no disponible | Prueba manual sobre SGLang parcheado con 8 H200 |
| Benchmark de rechazos | no repetido para estos pesos | Cifras en la card de OpenUncensored (modelo de 16 bits) | no disponible |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El repositorio de edición es de 2,1 GB, pero el modelo completo requiere la release RadixArk/GLM-5.4-MXFP4-FP8 (la carpeta generada copia 21 archivos, 58 GB, y enlaza el resto).
- GPU de referencia empleadas por el autor: 8 GPUs H200 con SGLang parcheado.
- Cabe en GPU de consumo: no disponible; no se ha documentado ejecución en GPUs de consumo en la información proporcionada.
- Opciones de despliegue: SGLang (el autor indica explícitamente que el modelo corre en un SGLang parcheado). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.
- Requisito para aplicar la edición: solo Python, sin dependencias adicionales, mediante `python apply.py /path/to/GLM-5.4-MXFP4-FP8 edited-tensors.safetensors /path/to/GLM-5.4-Uncensored-MXFP4-FP8`.

## Comparativa con modelos similares

| Modelo | Tipo | Cuantizacion | Contexto | Licencia | Observaciones |
|---|---|---|---|---|---|
| takmal/GLM-5.4-Uncensored-MXFP4-FP8-edited-tensors | Pesos parciales (29 tensores) | FP8 E4M3 (editados) sobre MXFP4 | no disponible | glm-5.4 | 2,1 GB; requiere RadixArk/GLM-5.4-MXFP4-FP8 |
| RadixArk/GLM-5.4-MXFP4-FP8 | Modelo completo cuantizado | MXFP4 | no disponible | glm-5.4 | Release base; unedited (con rechazos) |
| OpenUncensored/GLM-5.4-Uncensored | Modelo completo editado | 16 bits | no disponible | glm-5.4 | Fuente de la edición de rango 4 |
| zai-org/GLM-5.4-BF16 | Modelo completo original | BF16 | no disponible | glm-5.4 | Original de Z.AI (revision a546af7b) |

No se han proporcionado modelos comparables de otras familias para esta ficha.

## Limitaciones y advertencias

- No es un modelo completo: requiere obligatoriamente la release RadixArk/GLM-5.4-MXFP4-FP8; sin ella los 29 tensores aislados no son cargables.
- La edición elimina las salvaguardas del modelo; la responsabilidad sobre el uso y sobre el despliegue a terceros recae en el operador, según la propia model card.
- El benchmark de rechazos no se ha repetido para estos pesos; las cifras de OpenUncensored corresponden a su modelo de 16 bits.
- Posible pérdida pequeña de rendimiento respecto a la release sin editar en razonamiento matemático: la diferencia observada (84,2 % frente a 88,2 %) está dentro del ruido estadístico (p = 0,41) y no se ha demostrado que sea significativa.
- Error relativo de cuantización: hasta un 2,64 % en los pesos editados frente a los 16 bits; la release original ya tenía hasta un 3,74 % en esos mismos pesos.
- Contexto máximo e idiomas no caracterizados más allá de en y zh; no se documenta cobertura de español.
- Licencia `glm-5.4` (etiquetada como "other"): es necesario revisar el archivo LICENSE de Z.AI antes de cualquier uso comercial.
- El repositorio no está afiliado a Z.AI, OpenUncensored ni RadixArk.
- No se documentan sesgos conocidos, riesgos de alucinación ni límites de contexto específicos más allá de los indicados.
- La model card fue redactada por Claude (Anthropic) a partir de los registros de construcción, según indica el propio autor.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/takmal/GLM-5.4-Uncensored-MXFP4-FP8-edited-tensors
- Release base cuantizada: https://huggingface.co/RadixArk/GLM-5.4-MXFP4-FP8
- Edición sin rechazos en 16 bits: https://huggingface.co/OpenUncensored/GLM-5.4-Uncensored
- Modelo original en BF16: https://huggingface.co/zai-org/GLM-5.4-BF16
- Licencia (archivo LICENSE en el repositorio): https://huggingface.co/takmal/GLM-5.4-Uncensored-MXFP4-FP8-edited-tensors/blob/main/LICENSE
