# surogate/Surogate3.9-Uncensored

## Resumen

Surogate3.9-Uncensored es un sidecar de 1,04 GB publicado por el usuario surogate que convierte el checkpoint `mistralai/NemoChonk-Nano-95B-A7B-Preview` en su variante sin rechazos (`OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored`) sin necesidad de volver a descargar los 63 GB del modelo base. El sidecar contiene 99 tensores (72 pesos y 27 escalas de cuantizacion MXFP8) que sustituyen a los del checkpoint original mediante un indice de pesos superpuesto.

El cambio subyacente es una edicion de "abliteracion" por ablacion direccional realizada por OpenUncensored: se elimina la direccion de rechazo de los pesos residuales densos de los bloques 8 a 35 con una base de rango 3 (`pl2pcasub`) y una fuerza de 1,15, aplicada como `W' = W − B diag(s) Bᵀ W`. El modelo base es un MoE de Mistral AI (95B de parametros totales, 7B activos, segun la nomenclatura del checkpoint) con torre de vision y capa MTP.

Es relevante porque propone un mecanismo de distribucion diferencial: en lugar de republicar un modelo modificado completo, se publica solo el delta de pesos, lo que reduce la descarga de 63 GB a 1,04 GB y mantiene byte a byte todos los tensores no editados del checkpoint original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con torre de vision y capa MTP (segun el checkpoint base `NemoChonk-Nano-95B-A7B-Preview`) |
| Parametros totales | 95B (segun la nomenclatura del modelo base; no confirmado en la model card) |
| Parametros activos | 7B (segun la nomenclatura del modelo base; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Pesos MXFP8 con `qscale_weight` en bloques 1x32 (27 tensores de escala en el sidecar); no se detallan otras opciones |
| Idiomas soportados | no disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (licencia `other` heredada del modelo base) |
| Formato de pesos | safetensors (`model-ablit.safetensors`, 1.042.820.312 B) mas indice JSON (`index-ablit.json`) y manifiesto `ABLIT.json` |

## Arquitectura y entrenamiento

El sidecar no es un modelo entrenado de forma independiente, sino un conjunto de 99 tensores derivados del checkpoint Mistral 5 Nano (`NemoChonk-Nano-95B-A7B-Preview`). La edicion afecta a 72 pesos: el `layers.<mix>.attention.wo` de los 28 bloques editados (bloques 8 a 35) y, en los 22 bloques MoE de ese rango, `shared_experts.w2` y `routed_expert_up_proj`. La transformacion aplicada es `W' = W − B diag(s) Bᵀ W`, con `B` una base de rechazo de 3 columnas por bloque y `s = 1.15`, de modo que la componente de rechazo residual queda en `‖Bᵀ W'‖ / ‖Bᵀ W‖ = 0.150` (el objetivo teorico 1 − 1.15).

Los 27 tensores restantes son escalas `qscale_weight` en formato MXFP8 (bloques 1x32, potencias de dos). En 93.073 de los 10.616.832 bloques (0,88 %) la escala se duplica porque el valor editado superaria 448. Los valores publicados se mantienen en la rejilla FP8 de su escala; una recomputacion ingenua con redondeo al mas cercano difiere en aproximadamente el 3 % de los valores, porque el redondeo original propaga el error a lo largo de `B`. El resto de tensores del checkpoint (expertos enrutados, capa MTP, torre de vision, embeddings y cabeza de salida) son los originales de Mistral sin modificar.

## Capacidades

- Generacion de texto y razonamiento heredados del modelo base Mistral 5 Nano (no se documentan capacidades especificas en la model card del sidecar).
- Procesamiento multimodal: el checkpoint base incluye torre de vision, que el sidecar no modifica.
- Capa MTP (multi-token prediction) presente en el checkpoint base y no alterada.
- Comportamiento sin rechazos: el modelo responde a peticiones que la version original declina, segun la propia model card.
- Soporte de tool calling, agentes, modo thinking o capacidades multilingues: no disponible en la informacion proporcionada (dependen del modelo base, cuya ficha no se incluye).

## Casos de uso

- Investigacion sobre alineacion y seguridad: el sidecar permite reproducir y auditar una ablacion direccional concreta (rango 3, fuerza 1,15, bloques 8-35) sobre un checkpoint de 95B sin duplicar 63 GB de pesos, util para estudiar como se distribuye la direccion de rechazo en un MoE.
- Evaluacion comparativa de rechazos: ejecutar el mismo prompt set contra el checkpoint original y contra la version con sidecar en la misma maquina, cambiando solo `paths.weights`, para medir la tasa de rechazo antes y despues de la edicion.
- Despliegue de asistentes sin filtros de negativa en entornos controlados: el modelo puede atender consultas tecnicas o creativas que el original rechaza, siempre que el uso cumpla la legislacion aplicable y la licencia del modelo base.
- Distribucion eficiente de variantes de modelos: el patron sidecar (hard links mas indice superpuesto) sirve como plantilla para publicar ediciones de pesos sobre checkpoints grandes sin republicar el modelo completo.
- Auditoria de integridad de pesos: los ficheros `ABLIT.json`, `SHA256SUMS` e `index-ablit.json` permiten verificar tensor a tensor que solo se han modificado los 99 tensores declarados y que el resto es byte-identico al original.
- Experimentos de cuantizacion MXFP8: el sidecar documenta el efecto de la edicion sobre las escalas de bloque 1x32 y el redondeo en rejilla FP8, util para validar pipelines de carga de pesos cuantizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de la edicion: componente de rechazo residual de 0,150 frente al objetivo 1 − 1,15, y 93.073 bloques con escala duplicada sobre 10.616.832 (0,88 %).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el checkpoint base tiene 95B de parametros totales y 7B activos, y el sidecar ocupa 1,04 GB adicionales sobre los 63 GB del checkpoint.
- GPU recomendadas: no disponible; por el tamano del checkpoint (63 GB en MXFP8) no cabe en GPU de consumo individual.
- Cabe en consumer GPU: no, segun el tamano del checkpoint base.
- Opciones de despliegue: el autor proporciona el motor "Plus engine for Mistral 5 Nano" (`github.com/PlusTen-AI/Mistral-5-Nano-TP1-2`) con el comando `python3 tools/ablit.py <checkpoint folder>`, que crea una carpeta `<checkpoint folder>-Uncensored` con hard links y el sidecar. Tambien es aplicable manualmente con cualquier loader que lea `consolidated.safetensors.index.json`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Edicion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Surogate3.9-Uncensored (sidecar) | 95B totales / 7B activos (base) | no disponible | Ablacion direccional rango 3, fuerza 1,15, bloques 8-35 | Mistral 5 Ecosystem Open-Weight License | Hugging Face, 1,04 GB |
| `OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored` | 95B totales / 7B activos | no disponible | Misma edicion (version 2, rango 3, fuerza 1,15) | Mistral 5 Ecosystem Open-Weight License | Hugging Face, checkpoint completo (63 GB) |
| `mistralai/NemoChonk-Nano-95B-A7B-Preview` | 95B totales / 7B activos | no disponible | Sin edicion (modelo original con rechazos) | Mistral 5 Ecosystem Open-Weight License | Hugging Face, checkpoint completo (63 GB) |

## Limitaciones y advertencias

- El modelo tiene los rechazos eliminados: respondera a peticiones que el original declina. El autor declara explicitamente que el uso y las consecuencias son responsabilidad del usuario y deben cumplir la legislacion aplicable y la licencia del modelo base.
- La licencia Mistral 5 Ecosystem Open-Weight License es de tipo `other`; no se detallan en la informacion disponible las restricciones concretas para uso comercial.
- El sidecar no es autonomo: requiere el checkpoint `mistralai/NemoChonk-Nano-95B-A7B-Preview` en la revision `734979ee` y un loader que lea el indice de safetensors.
- La model card de OpenUncensored describe una version anterior de la edicion (rango 2, fuerza 1), mientras que los ficheros corresponden a la version 2 (rango 3, fuerza 1,15); hay que tenerlo en cuenta al reproducir resultados.
- Las mediciones de OpenUncensored no han sido repetidas por el autor del sidecar.
- No hay datos sobre sesgos, riesgo de alucinacion, idiomas soportados ni longitud de contexto en la informacion proporcionada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/surogate/Surogate3.9-Uncensored
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Version sin censura de OpenUncensored: https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored
- Motor Plus para Mistral 5 Nano: https://github.com/PlusTen-AI/Mistral-5-Nano-TP1-2
- Licencia (en el repositorio): LICENSE.md
