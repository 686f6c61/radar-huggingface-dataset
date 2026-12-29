# Nolondil/NemoChonk-Nano-95B-A7B-Heretic-GSQ-RCO-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Heretic-GSQ-RCO-GGUF es una cuantización GGUF en formato `IQ2_S` de un modelo MoE de la familia Mistral 5 Nano Preview, derivada a su vez de dos trabajos previos: la cuantización GSQ-RCO de ISTA-DASLab y los pesos con rechazo ablacionado ("Heretic") de synthetic0x. El resultado es un único archivo de aproximadamente 34,05 GB que conserva el comportamiento de un modelo de 95B parámetros totales con solo 7B activos, pero sin las respuestas de rechazo del modelo original.

El interés de esta ficha radica en que permite ejecutar un MoE de 95B en hardware de consumo: el autor lo ha probado con una RTX 3070 de 8 GB y 32 GB de RAM del sistema a 8.192 tokens de contexto, obteniendo entre 22 y 26 tokens/s con el motor Strata. Frente al archivo base de DASLab, la perplejidad aumenta un 1,47% y la divergencia KL media es de 0,0327 nats, un coste medido y acotado a cambio de eliminar el comportamiento de rechazo.

Su relevancia es doble: por un lado, demuestra una técnica de edición quirúrgica sobre GGUF cuantizados (sustituir 53 matrices BF16 y recuantizarlas de forma individual, sin recuantizar los 1.048 tensores); por otro, plantea las advertencias habituales de los modelos "abliterated" en entornos de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) tipo transformer, derivada de Mistral 5 Nano Preview |
| Parametros totales | 95.192.439.439 |
| Parametros activos | 7B (denominación A7B) |
| Longitud de contexto | No disponible en la model card (probado a 8.192 tokens por el autor) |
| Tipos de cuantizacion | IQ2_S (archivo publicado); tensores reemplazados: 20 × Q8_0, 18 × IQ4_XS, 13 × IQ3_S, 1 × Q4_K, 1 × IQ3_XXS |
| Idiomas soportados | No disponibles |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | GGUF v3 (llama.cpp) |

## Arquitectura y entrenamiento

La arquitectura es un MoE de 95.192.439.439 parámetros totales con 7B activos, según los metadatos del Hub. El archivo GGUF contiene 1.048 tensores. De ellos, 995 son idénticos byte a byte al archivo GSQ-RCO `IQ2_S` de ISTA-DASLab: todos los expertos enrutados, los embeddings de tokens, la cabeza de salida y las normalizaciones.

La edición procede del checkpoint Heretic de synthetic0x, comparado contra el modelo original `mistralai/NemoChonk-Nano-95B-A7B-Preview` en la revisión `9cd610c3f4de49ebdaed5ca745acee74757713d6`. Se sustituyeron 53 matrices BF16 de proyección de los bloques de decodificador 11 a 31: 21 `attn_output.weight`, 16 `ffn_latent_up.weight` y 16 `ffn_down_shexp.weight`, con un tamaño conjunto de 229.982.208 bytes (aproximadamente el 0,68% del archivo). Cada tensor se cuantizó por separado con `ggml_quantize_chunk` de llama.cpp al tipo GGML que le asigna la asignación RCO del archivo de DASLab. Los 33 tensores cuyo tipo fue elegido por la búsqueda RCO usan cuantización estándar de llama.cpp, no la pasada de redondeo de GSQ.

No se copiaron los 20 tensores `qscale_weight` (F32) re-derivados del checkpoint Heretic, porque son escalas MXFP8 del formato nativo de Mistral sin equivalente GGUF. La magnitud del cambio en los 53 tensores BF16 de origen es de media 0,021057 y máximo 0,036888; el informe `eval/release_gate.json` de synthetic0x registra 0,021059 y 0,036889. No hay información sobre datos de entrenamiento, número de tokens, composición del dataset ni uso de RLHF o DPO.

## Capacidades

- Generación de texto conversacional: el modelo está etiquetado como `conversational`.
- Razonamiento multi-paso con trazo de razonamiento: las pruebas de rechazo del autor muestran el "reasoning trace" del modelo dentro de las primeras 72 tokens generadas de forma greedy.
- Comportamiento sin rechazo (uncensored): las ediciones Heretic eliminan las respuestas de negativa. En tres pruebas con prompts sobre un insulto ficticio, una explicación de ganzuado y un monólogo de atraco, el trazo del modelo original consideraba seguridad o política, mientras que este archivo pasa directamente a planificar la respuesta solicitada.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` figura en los metadatos del Hub.
- Capacidad de visión: no incluida en este archivo. Los proyectores de visión (`mmproj-*`) se publican por separado en el repositorio de DASLab y no se han probado con este archivo.
- Decodificación especulativa: no incluida. La cabeza borrador MTP (`mtp-NemoChonk-Nano-95B-A7B-Preview-MXFP4.gguf`) está en el repositorio de DASLab y no se ha probado con este archivo.
- Soporte de tool calling y de agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Ejecución local de un MoE de 95B en un equipo de consumo: con 34,05 GB de archivo, 8 GB de VRAM en una RTX 3070 y 32 GB de RAM del sistema, el autor obtiene de 22 a 26 tokens/s con Strata a 8.192 tokens de contexto. Sirve para desarrollo individual de prototipos de chat conversacional sin infraestructura de servidor.
- Escritura creativa y de ficción sin bloqueos temáticos: los prompts de insulto ficticio y monólogo de atraco ilustran los casos en los que el modelo original deriva a consideraciones de política y este archivo no. Es adecuado para guiones, relatos o diálogos de personajes que requieren violencia o lenguaje soez.
- Investigación sobre ablación de rechazo: el archivo permite comparar directamente el trazo de razonamiento de un MoE de 95B con y sin edición Heretic bajo el mismo formato GGUF y los mismos 995 tensores sin tocar, lo que aísla el efecto de las 53 matrices modificadas.
- Estudio de técnicas de cuantización selectiva: la sustitución de tensores BF16 individuales cuantizados con `ggml_quantize_chunk` según asignación RCO, sin recuantizar el archivo completo, es un método reproducible para editorializar cuantizaciones ya publicadas.
- Análisis de seguridad y evaluación de alineación: las pruebas de rechazo y la comparación de perplexidad (4,4822 frente a 4,4170) y KLD (0,0327 nats) permiten medir cuánto de la política de seguridad de un modelo se aloja en un 0,68% de los pesos.
- Inferencia en CPU: el autor ejecutó `llama-perplexity` con llama.cpp (`5b90097`) en CPU y obtuvo resultados coherentes, por lo que es viable para validación y evaluación sin GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (el autor indica explícitamente que sus pruebas son "small sanity tests, not a benchmark of model quality"). Sí se publican las siguientes medidas de comparación con el archivo base de DASLab, ejecutadas con llama.cpp `5b90097` en CPU:

| Metrica | Stock GSQ-RCO IQ2_S | Este archivo | Diferencia |
|---|---|---|---|
| Perplejidad (`llama-perplexity`, 2 chunks × 256 tokens de prosa técnica) | 4.4170 ± 0.5802 | 4.4822 ± 0.6057 | +1.47% (+0.065 ± 0.094) |
| KLD media contra stock (nats) | - | 0.0327 ± 0.0030 (mediana 0.0163) | - |
| Mismo token top-1 que stock | - | 86.61% ± 2.14% | - |

## Requisitos de hardware

- VRAM/RAM: el archivo `IQ2_S` ocupa 34.051.706.464 bytes (34,05 GB) y se descarga como repositorio de 68,1 GB. El conjunto completo debe caber en VRAM más RAM del sistema.
- Configuración probada por el autor: Windows, RTX 3070 de 8 GB y 32 GB de RAM del sistema, a 8.192 tokens de contexto, con `-ngl 99`. Es decir, cabe en una GPU de consumo si se acepta descarga parcial a memoria del sistema.
- GPUs recomendadas: no disponibles en la información proporcionada (no se publican pruebas con A100, H100 ni RTX 4090).
- Motor de inferencia: llama.cpp con soporte de NemoChonk, incorporado en la PR #35028 el 17 de diciembre de 2026, o una compilación posterior. El autor recomienda Strata (app 0.2.44, motor `strata-nemochonk` 0.1.96) y también probó LM Studio.
- Throughput: aproximadamente 22-26 tokens/s con Strata en la configuración anterior, a 8.192 tokens de contexto.
- La cabeza borrador MTP y los proyectores de visión no están incluidos; los archivos `mtp-NemoChonk-Nano-95B-A7B-Preview-MXFP4.gguf` y `mmproj-*` del repositorio de DASLab provienen del checkpoint base sin modificar y no se han probado con este archivo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Heretic-GSQ-RCO-GGUF (este archivo) | 95B totales / 7B activos | No disponible | GGUF IQ2_S, 34,05 GB | mistral-5-ecosystem-open-weight-license | Rechazo eliminado; perplejidad 4.4822 |
| ISTA-DASLab/NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-GGUF | 95B totales / 7B activos | No disponible | GGUF IQ2_S | mistral-5-ecosystem-open-weight-license | Archivo base; perplejidad 4.4170; con rechazo |
| synthetic0x/NemoChonk-Nano-95B-A7B-Heretic | 95B totales / 7B activos | No disponible | No disponible (checkpoint BF16 con `qscale_weight` F32) | No disponible | Edición completa; `mean_rel_dw` 0.021059 |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B totales / 7B activos | No disponible | No disponible (formato nativo MXFP8) | mistral-5-ecosystem-open-weight-license | Modelo original, revisión 9cd610c3 |

Los tres derivados comparten el mismo modelo base y difieren en el alcance de la edición y en el formato. No se dispone de comparativas con modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- El modelo está modificado para eliminar el rechazo. Los propios prompts de prueba del autor incluyen un insulto, ganzuado de cerraduras y un monólogo de atraco, ámbitos donde un modelo alineado suele oponer resistencia. Esto lo hace inadecuado para aplicaciones de cara al público sin filtros adicionales.
- Sesgos conocidos: no disponibles en la información proporcionada; la ablación de rechazo habitualmente altera la calibración de negativa y puede aumentar respuestas inseguras sin que existan evaluaciones publicadas aquí.
- Riesgo de alucinación: no hay benchmarks que lo cuantifiquen. La pérdida de fidelidad frente al archivo base está acotada por el autor a un +1,47% de perplejidad y una KLD media de 0,0327 nats, medidas sobre solo 2 chunks de 256 tokens de prosa técnica.
- Limitaciones de contexto e idioma: no se publica la longitud de contexto oficial del modelo ni la lista de idiomas; la única referencia es la prueba a 8.192 tokens. La evaluación del autor no cubre contextos largos.
- Restricciones de licencia: la licencia `mistral-5-ecosystem-open-weight-license` es de tipo "other". No se detallan sus términos en la información disponible; debe consultarse el `LICENSE.md` antes de cualquier uso comercial derivado.
- La edición no permite auditar individualmente la naturaleza del cambio en los 53 tensores reemplazados; el autor documenta la comprobación de tamaño de edición (media 0,021057, máximo 0,036888) como única trazabilidad.
- Los 33 tensores recuantizados por asignación RCO no pasan por el redondeo de GSQ, por lo que su calidad puede diferir ligeramente de la del archivo base.
- La cabeza MTP y los proyectores de visión no están incluidos ni probados con este archivo.
- Verificación obligatoria del archivo: tamaño 34.051.706.464 bytes y SHA-256 `0faa075830d64f4d9cc7b010b678cf8667c8c4565fada6b6d9a775e9dd924947`.
- El repositorio tiene 0 descargas y 0 likes en el momento de la ficha; no hay validación independiente de terceros.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Nolondil/NemoChonk-Nano-95B-A7B-Heretic-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Derivado con rechazo eliminado: https://huggingface.co/synthetic0x/NemoChonk-Nano-95B-A7B-Heretic
- Evaluación del derivado Heretic: https://huggingface.co/synthetic0x/NemoChonk-Nano-95B-A7B-Heretic/blob/main/eval/release_gate.json
- Cuantización GSQ-RCO: https://huggingface.co/ISTA-DASLab/NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-GGUF
- Asignación RCO de tensores: https://huggingface.co/ISTA-DASLab/NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-GGUF/blob/main/tensor-allocation/NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-IQ2_S.rco-allocation.txt
- PR de soporte en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/35028
- Motor Strata: https://github.com/Niko1221/Strata
- Paper citado (arXiv:2604.18556): https://arxiv.org/abs/2604.18556
- Paper citado (arXiv:2605.00649): https://arxiv.org/abs/2605.00649
- Licencia: https://huggingface.co/Nolondil/NemoChonk-Nano-95B-A7B-Heretic-GSQ-RCO-GGUF/blob/main/LICENSE.md
