# thangalin/KeenLore-Grammar-GGUF

## Resumen

KeenLore Grammar es un adaptador LoRA publicado por thangalin (autor del proyecto KeenLore) sobre el modelo base Qwen3.6-35B-A3B, un modelo de mezcla de expertos (MoE) de 35.000 millones de parámetros con 3.000 millones activos por token. El adaptador está especializado en la detección de errores gramaticales en prosa de ficción en inglés: recibe párrafos numerados y devuelve un objeto JSON con el texto erróneo, una razón breve y la corrección propuesta. Está pensado para integrarse en el corrector del proyecto KeenLore y se distribuye en formato GGUF para ejecutarse con llama.cpp.

El modelo resuelve un problema concreto: obtener la calidad de un modelo grande en precisión completa (bf16) para corrección gramatical, pero con un consumo de tokens mucho menor y en hardware modesto. Según la model card, funciona en una GPU con 8 GB de memoria, manteniendo los expertos en RAM del sistema mediante `--cpu-moe`. El adaptador tiene rango 32, alpha 32 y se entrena sobre las capas de atención completa, las proyecciones Gated DeltaNet y el experto compartido, sin modificar los expertos enrutados.

Es relevante ahora por dos motivos: por un lado, demuestra una técnica de destilación de un modelo sobre sí mismo (el profesor es el mismo base en bf16) para comprimir la salida de razonamientos largos en frases de una sola línea; por otro, la evaluación comparativa con el base sin adaptador muestra una reducción del 57% en tokens generados manteniendo el mismo número de hallazgos detectados. El repo ocupa 0,2 GB y acumula 86 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (base Qwen3.6-35B-A3B) con adaptador LoRA; incluye proyecciones Gated DeltaNet y cabeza de predicción multi-token (MTP) en el base |
| Parametros totales | 35.000 millones (base); adaptador LoRA de rango 32 sobre capas seleccionadas |
| Parametros activos | 3.000 millones por token (base MoE) |
| Longitud de contexto | 16.384 tokens configurados en el ejemplo de llama-server (`-c 16384`) |
| Tipos de cuantizacion | Base en `UD-Q4_K_XL` (GGUF); adaptador en f32 GGUF |
| Idiomas soportados | Inglés (variantes canadiense, estadounidense y británica) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (adaptador LoRA f32 para llama.cpp) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.6-35B-A3B, un modelo MoE con 35.000 millones de parámetros totales y 3.000 millones activos por token. El LoRA tiene rango 32 y alpha 32, y se entrena sobre las capas de atención completa, las proyecciones Gated DeltaNet y el experto compartido; los expertos enrutados permanecen congelados. El modelo base incorpora una cabeza de predicción multi-token (MTP) que el servidor de llama.cpp aprovecha para decodificación especulativa (`--spec-type draft-mtp`).

El entrenamiento es una destilación del modelo base sobre sí mismo: el profesor es Qwen3.6-35B-A3B en bf16 ejecutado con vLLM en modo greedy y thinking desactivado, que corrige un conjunto de pasajes con el mismo prompt del corrector. Se filtran las respuestas que no parsean, las truncadas y los pasajes donde el profesor no detecta un error plantado. Además, el modelo base reescribió 10.885 razones de más de 15 palabras para dejarlas en una sola frase de 12 palabras o menos. El conjunto final tiene 12.000 pares de entrenamiento y 200 de validación, de los cuales 7.229 pares de entrenamiento contienen hallazgos. La optimización usó learning rate 1e-4, warm-up del 3%, decaimiento lineal, batch 32 y una época (375 pasos), con 35 minutos en una RTX PRO 6000 Blackwell. La pérdida en validación fue de 0,121.

Los datos provienen de cuatro fuentes: Qwen3.6-35B-A3B Fiction (9.064 pares, Apache-2.0), PG-19 (2.312, Apache-2.0), OpenWebText (488, CC0) y C4_200M (136, CC BY 4.0). De los pares de ficción y PG-19, 4.992 tienen un error plantado. La distribución de ortografía es aproximadamente 60% canadiense, 25% estadounidense y 15% británica.

## Capacidades

- Detección de errores gramaticales en prosa de ficción en inglés, devolviendo JSON estructurado con párrafo, texto erróneo, razón y sugerencia.
- Corrección de ortografía en variantes canadiense, estadounidense y británica del inglés.
- Procesamiento de pasajes de hasta 2.400 caracteres por invocación, con párrafos numerados.
- Generación de razones compactas de una sola frase (12 palabras o menos) para cada error.
- Salida estrictamente en formato JSON parseable (todas las respuestas del conjunto de validación parsean).
- Ejecución con llama.cpp con decodificación especulativa mediante la cabeza MTP del base.
- Modo thinking desactivado (`--reasoning-budget 0`), orientado a latencia baja y reproducibilidad.
- No soporta tool calling, agentes multi-paso, visión ni audio según la información disponible.

## Casos de uso

- Corrector integrado en el pipeline editorial de KeenLore: el adaptador es el motor del corrector del proyecto, recibe párrafos numerados y devuelve JSON con los errores para que la interfaz los muestre al autor. Es su caso de uso nativo y está calibrado para ese prompt.
- Revisión gramatical de manuscritos de ficción: con pasajes de hasta 2.400 caracteres y soporte de las tres ortografías del inglés, se puede procesar un capítulo completo por lotes numerados y aplicar las correcciones de forma semiautomática.
- Pre-publicación de relatos y novelas autoeditadas: el modelo detecta errores de concordancia, artículos y preposiciones en prosa narrativa, con un F0.5 de 0,645 en GMEG test, superior al base sin adaptador (0,613).
- Herramienta de escritura asistida en editores Markdown o LaTeX: el JSON de salida se puede mapear a anotaciones (por ejemplo, comentarios o subrayados) sobre el texto original, ya que cada hallazgo incluye el texto exacto y la corrección.
- Corrección por lotes en servidor modesto: con los expertos en RAM del sistema (`--cpu-moe`) y solo el resto de capas en una GPU de 8 GB, se puede desplegar como servicio interno sin hardware de gama alta.
- Evaluación comparativa de correctores gramaticales: el modelo sirve como referencia para medir F0.5 con ERRANT sobre GMEG, ErAConD, C4_200M y BEA-2019, con tiempos de ejecución documentados (14-23 minutos por conjunto de 400-420 ítems).
- Filtrado de calidad en corpus de ficción: dado su recall moderado (0,16-0,39 según conjunto) y su alta precisión (0,46-0,77), es más adecuado para marcar candidatos que para eliminar texto automáticamente.

## Benchmarks y rendimiento

Acuerdo con el profesor (93 pasajes de validación, 116 hallazgos del profesor):

| Modelo | Detectados | Idénticos | Extra | Parseables | Tokens |
|---|---:|---:|---:|---:|---:|
| Base (sin adaptador) | 103 | 70 | 17 | 90 | 12.907 |
| KeenLore Grammar | 103 | 67 | 9 | 93 | 5.505 |

Métricas ERRANT (F0.5) sobre conjuntos públicos, con pasajes de hasta 2.400 caracteres y solo reglas:

| Conjunto | Ítems | P | R | F0.5 | F0.5 base | Tiempo | Tiempo base |
|---|---:|---:|---:|---:|---:|---:|---:|
| GMEG test | 400 | 0,773 | 0,389 | 0,645 | 0,613 | 14:14 | 27:42 |
| ErAConD | 401 | 0,604 | 0,318 | 0,512 | 0,493 | 23:11 | 44:38 |
| C4_200M | 400 | 0,490 | 0,161 | 0,348 | 0,343 | 18:29 | 50:50 |
| BEA-2019 dev | 420 | 0,458 | 0,253 | 0,394 | 0,353 | 14:14 | 32:40 |

El adaptador iguala al base en hallazgos detectados, reduce los hallazgos extra de 17 a 9, logra que todas las respuestas parseen y usa un 57% menos de tokens. En los cuatro conjuntos públicos mejora el F0.5 del base y reduce aproximadamente a la mitad el tiempo de ejecución.

## Requisitos de hardware

- VRAM estimada: 8 GB según la model card, manteniendo los expertos en RAM del sistema con `--cpu-moe`.
- GPU recomendadas: RTX PRO 6000 Blackwell para entrenamiento (35 minutos, una época); para inferencia, cualquier GPU con 8 GB o más, ya que los expertos se descargan a RAM.
- Cabe en GPU de consumo: sí, con 8 GB de VRAM y suficiente RAM del sistema para alojar los expertos del modelo base cuantizado (UD-Q4_K_XL).
- Opciones de despliegue: llama.cpp (llama-server) con soporte de LoRA GGUF, `--jinja`, `--cpu-moe`, `-fa on` y decodificación especulativa MTP. Probado con el commit `5bacb7c`.
- Contexto de ejecución: `-c 16384`, batch y micro-batch de 4.096 tokens, `-np 1` (una sola petición paralela).
- Latencia y throughput: no se publican tokens por segundo; los tiempos por conjunto de 400-420 ítems oscilan entre 14 y 23 minutos, frente a 27-51 minutos del base sin adaptador.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | F0.5 GMEG | Licencia | Formato |
|---|---|---|---|---|---|
| KeenLore Grammar (adaptador sobre Qwen3.6-35B-A3B) | 35B totales, 3B activos | 16.384 | 0,645 | Apache-2.0 | GGUF (LoRA f32) |
| Qwen3.6-35B-A3B base (sin adaptador) | 35B totales, 3B activos | 16.384 | 0,613 | Apache-2.0 | GGUF |
| KeenLore Grammar 4 (adaptador para Qwen4-35B-A3B) | no disponible | no disponible | no disponible | no disponible | GGUF |

La model card menciona una versión más reciente, KeenLore Grammar 4, para Qwen4-35B-A3B, pero no aporta especificaciones ni resultados comparables en la información disponible. No se dispone de datos de otros correctores gramaticales de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Especializado exclusivamente en inglés; no soporta otros idiomas según la model card.
- Diseñado para prosa de ficción; su rendimiento en otros géneros (técnico, jurídico, académico) no está documentado.
- El recall es moderado (0,161 en C4_200M, 0,253 en BEA-2019 dev), por lo que deja pasar errores; no debe usarse como único filtro de calidad.
- Requiere el prompt específico de KeenLore (mensaje de sistema con reglas y línea de idioma, mensaje de usuario con párrafos numerados en formato `<p id="N">`); otros prompts pueden degradar la salida.
- Necesita el template de chat y thinking desactivado; la model card recomienda `--reasoning-budget 0`.
- Para resultados reproducibles hay que mantener la caché de prompt activada (`"cache_prompt": true`) con lotes de 4.096 tokens.
- El adaptador no modifica los expertos enrutados; su efecto se limita a las capas de atención, Gated DeltaNet y experto compartido.
- Riesgo de alucinación en las correcciones: el modelo puede proponer cambios que no corrigen un error real (9 hallazgos extra en la validación frente a 17 del base).
- Licencia Apache-2.0, que permite uso comercial, pero conviene verificar las licencias de los datos de entrenamiento derivados (C4_200M es CC BY 4.0 y su texto proviene de C4 bajo ODC-BY 1.0).
- El comando de despliegue está probado con un commit concreto de llama.cpp (`5bacb7c`); versiones distintas pueden requerir ajustes en los flags de decodificación especulativa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thangalin/KeenLore-Grammar-GGUF
- Versión más reciente (KeenLore Grammar 4): https://huggingface.co/thangalin/KeenLore-Grammar-4-GGUF
- Modelo base (GGUF): https://huggingface.co/unsloth/Qwen3.6-35B-A3B-MTP-GGUF
- Paper de C4_200M (Stahlberg y Kumar, BEA 2021): no disponible como enlace en la información proporcionada
- Repositorio de llama.cpp: no disponible como enlace en la información proporcionada
- Proyecto KeenLore: no disponible como enlace en la información proporcionada
