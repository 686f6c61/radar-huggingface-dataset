# Plus-Ten/Mistral-5-Nano-Uncensored-Sidecar

## Resumen

Mistral-5-Nano-Uncensored-Sidecar es un parche de pesos en formato safetensors de 1,04 GB publicado por Plus-Ten que convierte una copia local del modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview` en la variante sin rechazos de OpenUncensored (`OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored`). No es un modelo completo: es un sidecar que contiene únicamente los tensores modificados por la edición de ablación direccional y un índice que redirige esos nombres al nuevo fichero, de modo que el resto del checkpoint original permanece intacto.

La propuesta es práctica: evita volver a descargar 63 GB cuando ya se dispone del checkpoint base. El sidecar incluye 99 tensores (72 pesos y 27 escalas de cuantización MXFP8) y se aplica mediante enlaces duros y una actualización del índice `consolidated.safetensors.index.json`. El modelo resultante conserva la arquitectura MoE del base (95B totales, 7B activos según la nomenclatura del identificador) y la licencia Mistral 5 Ecosystem Open-Weight License.

Su relevancia es acotada pero clara para quien necesite evaluar variantes sin filtros de rechazo de un modelo Mistral de gran tamaño sin asumir el coste de almacenamiento de un checkpoint completo. Es un artefacto de nicho, con 0 descargas y 0 likes en el momento de la consulta, y su uso conlleva responsabilidad legal sobre el contenido generado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (derivada de NemoChonk-Nano-95B-A7B-Preview) |
| Parámetros totales | 95B (según el identificador del modelo base) |
| Parámetros activos | 7B (según el identificador del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | MXFP8 (bloques 1×32 con escalas potencia de dos) en los pesos editados |
| Idiomas soportados | no disponibles |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | safetensors (sidecar de 99 tensores, 1.042.820.312 B) |

## Arquitectura y entrenamiento

El sidecar no entrena nada: aplica sobre el modelo base una ablación direccional de rechazo (refusal ablation) generada por OpenUncensored. La edición usa una base de rechazo `pl2pcasub` de rango 3 y fuerza 1,15 sobre los bloques 8 a 35, con la transformación `W' = W − B diag(s) Bᵀ W`, donde `B` es la base de 3 columnas por bloque y `s = 1,15`. Se editan 72 pesos: el `attention.wo` de cada uno de los 28 bloques del rango, más `shared_experts.w2` y `routed_expert_up_proj` de los 22 bloques MoE comprendidos en ese rango.

De esos 72 pesos, 27 llevan una escala MXFP8 `qscale_weight` (bloques 1×32, potencias de dos). Los pesos se escriben sobre la rejilla FP8 de su escala, y la escala de un bloque se duplica cuando un valor editado superaría 448: ocurre en 93.073 de sus 10.616.832 bloques (0,88 %), lo que obliga a modificar también esas 27 escalas. El sidecar conserva los bytes publicados por OpenUncensored tal cual; una recomputación directa con redondeo al más cercano difiere en aproximadamente el 3 % de los valores porque su redondeo propaga el error a lo largo de `B`.

El resto del checkpoint (expertos enrutados, capa MTP, torre de visión, embeddings y cabeza de salida) es el original de Mistral. La verificación publicada comprueba que las cabeceras de shard de ambos repositorios coinciden en nombres, dtypes, formas y offsets; que los tensores fuera de la edición son idénticos byte a byte; y que la componente de rechazo residual (`‖Bᵀ W'‖ / ‖Bᵀ W‖`) es 0,150, consistente con el objetivo `1 − 1,15`.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base NemoChonk-Nano-95B-A7B-Preview.
- Capacidad de visión, ya que el checkpoint base incluye torre de visión (no editada por el sidecar).
- Capa MTP (multi-token prediction) presente en el base y no modificada.
- Comportamiento sin rechazos: responde a peticiones que el modelo original declina, según la model card del sidecar.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de razonamiento extendido (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre alineación y rechazos: comparar el comportamiento del modelo base frente a la variante ablacionada en el mismo prompt y con los mismos pesos no editados, para medir el efecto de la ablación direccional sobre la tasa de rechazo y la calidad de respuesta.
- Evaluación de seguridad de modelos abiertos: usar la variante sin rechazos como caso de estudio controlado para construir clasificadores de contenido y medir su eficacia frente a un modelo que no declina peticiones.
- Despliegue en entornos de investigación con restricciones de almacenamiento: aplicar el sidecar sobre un checkpoint ya descargado evita duplicar 63 GB y permite mantener ambas variantes en el mismo disco mediante enlaces duros.
- Red teaming interno: generar respuestas que el modelo base bloquearía para auditar filtros de salida y políticas de contenido en pipelines propios.
- Experimentos de fidelidad de cuantización: el sidecar documenta el efecto del redondeo FP8 sobre la rejilla de escalas (0,88 % de bloques con escala duplicada, ~3 % de valores distintos frente a redondeo directo), lo que lo convierte en un caso práctico para estudiar errores de cuantización en pesos editados.
- Pruebas de integración de loaders: validar que un loader que lee `consolidated.safetensors.index.json` resuelve correctamente tensores superpuestos entre dos ficheros safetensors, útil para desarrollar herramientas de parcheo de checkpoints.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas de verificación de la edición: componente de rechazo residual de 0,150 frente al objetivo `1 − 1,15`, 93.073 bloques con escala duplicada de 10.616.832 (0,88 %) y una diferencia de aproximadamente el 3 % de valores frente a una recomputación con redondeo al más cercano.

## Requisitos de hardware

- El sidecar en sí ocupa 1,04 GB en disco, pero el modelo resultante requiere el checkpoint base completo de 63 GB.
- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del modelo base de 95B totales y 7B activos, y de la cuantización empleada.
- GPU recomendadas: no disponible en la información proporcionada.
- Viabilidad en GPU de consumo: no disponible en la información proporcionada.
- Opciones de despliegue: el autor referencia el motor Plus para Mistral 5 Nano (`PlusTen-AI/Mistral-5-Nano-TP1-2`), con el comando `python3 tools/ablit.py <checkpoint folder>` para aplicar el sidecar. Cualquier loader que lea el índice `consolidated.safetensors.index.json` puede aplicar el parche manualmente.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Mistral-5-Nano-Uncensored-Sidecar | 95B totales / 7B activos (hereda del base) | no disponible | Mistral 5 Ecosystem Open-Weight License | Sidecar de 1,04 GB en Hugging Face |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B totales / 7B activos | no disponible | Mistral 5 Ecosystem Open-Weight License | Checkpoint completo de 63 GB |
| OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored | 95B totales / 7B activos | no disponible | Mistral 5 Ecosystem Open-Weight License | Checkpoint completo en Hugging Face |

El sidecar es funcionalmente equivalente a la variante de OpenUncensored en los tensores editados, pero se distribuye como parche sobre el base en lugar de como checkpoint completo. Frente al base, la diferencia es la eliminación de rechazos mediante ablación direccional en los bloques 8 a 35.

## Limitaciones y advertencias

- El modelo elimina los rechazos: responderá a peticiones que el modelo original declina. El contenido generado y su uso son responsabilidad de quien lo despliega y deben cumplir la legislación aplicable y la licencia del modelo base.
- La licencia Mistral 5 Ecosystem Open-Weight License impone condiciones de uso comercial que deben revisarse en `LICENSE.md` antes de cualquier despliegue en producción.
- Sesgos conocidos: no disponibles en la información proporcionada; al derivar de un modelo base sin editar fuera de los bloques 8 a 35, hereda los del base.
- Riesgo de alucinación: no cuantificado en la información proporcionada.
- Limitaciones de contexto e idioma: no disponibles.
- La edición solo afecta a 72 pesos y 27 escalas; el resto del comportamiento del modelo es el del base, por lo que la eliminación de rechazos puede ser parcial o presentar artefactos en dominios no cubiertos por la base de ablación.
- La model card de OpenUncensored describe una versión anterior de la edición (rango 2, fuerza 1), mientras que los ficheros publicados corresponden a la versión 2 (rango 3, fuerza 1,15); hay que tenerlo en cuenta al reproducir o comparar resultados.
- El parche manual con `cp -al` enlaza también el índice; hay que escribir un fichero nuevo y renombrarlo para no modificar el índice original.
- El repositorio registra 0 descargas y 0 likes, sin pipeline declarado ni idiomas documentados, lo que limita la evidencia externa sobre su comportamiento en producción.

## Enlaces

- Hugging Face (sidecar): https://huggingface.co/Plus-Ten/Mistral-5-Nano-Uncensored-Sidecar
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Variante sin rechazos de OpenUncensored: https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored
- Motor Plus para Mistral 5 Nano: https://github.com/PlusTen-AI/Mistral-5-Nano-TP1-2
