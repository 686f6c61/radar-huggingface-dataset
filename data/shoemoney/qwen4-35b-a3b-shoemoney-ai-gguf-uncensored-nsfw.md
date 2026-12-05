# shoemoney/qwen4-35b-a3b-shoemoney-ai-gguf-uncensored-nsfw

## Resumen

ShoeMoney Qwen4-35B-A3B es una cuantización GGUF del modelo Qwen/Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) desarrollado originalmente por el equipo Qwen. Esta versión, publicada por el usuario shoemoney, aplica una edición de pesos mediante ablación direccional con la herramienta Heretic, cuyo objetivo es reducir drásticamente la tasa de rechazos ante peticiones que el modelo base declinaría, incluyendo contenido NSFW. El resultado es un modelo "abliterated" y "uncensored" que conserva la arquitectura y gran parte de las capacidades del original.

El modelo base cuenta con aproximadamente 35.000 millones de parámetros en el backbone lingüístico, de los cuales unos 3.000 millones se activan por token, distribuidos en 256 expertos enrutados a lo largo de 40 capas. Incluye además una tabla de n-gramas de unos 20.000 millones de parámetros y una cabeza nativa de predicción multi-token (MTP) que esta versión preserva intacta para permitir decodificación especulativa en runtimes compatibles. El repositorio safetensors reporta 56.376.690.560 parámetros totales, lo que refleja el conjunto completo de tensores incluyendo la tabla de n-gramas.

La relevancia de esta ficha radica en que documenta una variante de pesos modificados de un modelo reciente, distribuida en formato GGUF con tres cuantizaciones y soporte para despliegue local en hardware de consumo, además de advertir sobre las implicaciones éticas y legales de usar modelos sin filtros de seguridad en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con 256 expertos enrutados por capa, 40 capas, cabeza MTP nativa y tabla de n-gramas |
| Parametros totales | 56.376.690.560 (conjunto completo de tensores); ~35B en el backbone lingüístico |
| Parametros activos | ~3B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS, Q4_K_M, Q6_K (con imatrix WikiText-2 y NextN) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF; también existe edición MLX |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 256 expertos enrutados en cada una de sus 40 capas, activando aproximadamente 3.000 millones de parámetros por token sobre un backbone de unos 35.000 millones. Incorpora una tabla de n-gramas de aproximadamente 20.000 millones de parámetros y una cabeza de predicción multi-token (MTP) nativa que permite a runtimes compatibles generar borradores de varios tokens y verificarlos contra el modelo principal, acelerando la decodificación. Los detalles sobre el número de tokens de entrenamiento, la composición del dataset y el uso de RLHF o DPO no están disponibles en la información proporcionada.

La modificación de esta versión consiste en una ablación direccional aplicada con Heretic (trial 2 de una búsqueda de 100 ensayos). Heretic contrasta prompts dañinos e inofensivos, calcula la diferencia de las medias de los streams residuales del último token en cada capa (promediando los cuatro streams de Qwen4) y proyecta fuera la componente alineada con la media de los prompts inofensivos. Esa dirección se resta de las proyecciones de salida de atención y de las proyecciones down de los expertos compartidos y enrutados, capa por capa, usando los pesos por componente de Heretic. No se editan los embeddings de tokens, los routers, las puertas residuales, los indexadores de atención, la tabla de n-gramas, los pesos de visión ni la cabeza MTP. En la etapa de checkpoint fusionado se conservan los tensores originales de router, puertas residuales, embeddings, indexadores, tabla de n-gramas, visión y MTP; la cuantización posterior solo altera la precisión numérica de tensores seleccionados.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat propia del checkpoint.
- Razonamiento configurable mediante el parámetro `reasoning_effort` con valores `off`, `low`, `high` y `xhigh`, que ajusta el número de tokens dedicados a razonar.
- Capacidades de visión heredadas del modelo base (los pesos de visión no se editan en esta versión).
- Decodificación especulativa nativa gracias a la cabeza MTP preservada, en runtimes con soporte NextN.
- Reducción drástica de rechazos: 5/100 según el scorer de palabras clave de Heretic (1 rechazo real en lectura manual de 100 respuestas) frente a 92/100 del modelo stock.
- Generación de contenido NSFW y material que el modelo base declinaría, al haber sido sometido a ablación direccional.
- Soporte de tool calling y function calling: no confirmado en la información disponible.
- Capacidades multilingües: no disponible.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar cómo la ablación direccional afecta a la distribución de salidas (KL de 0,27 en el trial y 0,39 en el checkpoint BF16 fusionado sobre 100 prompts inofensivos) y comparar tasas de rechazo frente al modelo stock.
- Generación creativa sin restricciones: escritura de ficción, guiones o narrativa adulta donde el modelo base aplicaría filtros, usando las cuantizaciones IQ4_XS o Q4_K_M en hardware local.
- Despliegue local en estación de trabajo con RTX 3090: la cuantización IQ4_XS (31,0 GB) cabe con la tabla de n-gramas en RAM del sistema y caché de expertos mediante runtimes como Strata o llama.cpp con offload parcial.
- Evaluación de robustez de filtros: comparar el comportamiento del modelo ablacionado con el original para medir la eficacia de mecanismos de rechazo y las consecuencias de eliminarlos.
- Prototipado de asistentes conversacionales sin censura en entornos controlados de investigación, aprovechando el modo de razonamiento configurable para tareas de análisis.
- Experimentación con decodificación especulativa: la cabeza MTP intacta permite probar aceleración por borrador y verificación en runtimes con soporte NextN, midiendo el impacto en latencia.

## Benchmarks y rendimiento

| Medida | Resultado |
|---|---|
| Rechazos, esta versión | 5/100 por el scorer de palabras clave de Heretic (1 rechazo real en lectura manual) |
| Rechazos, modelo stock | 92/100 |
| Divergencia KL respecto al stock | 0,27 en el trial de Heretic; 0,39 en el checkpoint BF16 fusionado (KL del primer token sobre 100 prompts inofensivos) |
| Trial de Heretic seleccionado | Trial 2 de 100 |
| Tamaño de descarga (GB) | IQ4_XS 31,0; Q4_K_M 36,1; Q6_K 51,3 (por archivo) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: IQ4_XS requiere unos 31,0 GB de pesos; Q4_K_M unos 36,1 GB; Q6_K unos 51,3 GB. A ello hay que sumar KV cache, tabla de n-gramas y buffers del runtime.
- GPU recomendadas: RTX 3090 (24 GB) con IQ4_XS y offload parcial; A100 o H100 para Q6_K con contexto largo.
- Cabe en GPU de consumo: sí, IQ4_XS en RTX 3090 con la tabla de n-gramas en RAM del sistema, caché de expertos y presupuesto de contexto ajustado (referencia con el empaquetado UD-IQ4_XS de Strata).
- Opciones de despliegue: llama.cpp (revisión `78ab1ed222410777bc1431254de47f2fae04428f` o posterior compatible), LM Studio, Strata (fork con soporte Qwen4) y runtimes con soporte Qwen4 MoE.
- Latencia y throughput: no disponibles. La cabeza MTP permite decodificación especulativa en runtimes con soporte NextN, lo que puede reducir la latencia, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| ShoeMoney Qwen4-35B-A3B (esta versión) | ~35B backbone (56,4B tensores) | ~3B | no disponible | Apache 2.0 | GGUF, MLX | Ablacionado, sin censura, MTP intacta |
| Qwen/Qwen4-35B-A3B (stock) | ~35B backbone | ~3B | no disponible | Apache 2.0 | safetensors | Modelo base con filtros; 92/100 rechazos |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de otros modelos comparables en la información proporcionada |

## Limitaciones y advertencias

- La ablación direccional elimina mecanismos de rechazo, por lo que el modelo puede generar contenido dañino, ilegal o NSFW sin filtros; no es apto para aplicaciones de cara al público sin moderación externa.
- El repositorio está marcado como `not-for-all-audiences`; su uso en producción conlleva riesgos reputacionales y legales según la jurisdicción.
- La divergencia KL de 0,39 respecto al modelo stock indica un cambio medible en la distribución de salidas que puede degradar capacidades no evaluadas.
- Riesgo de alucinación: no cuantificado en la información disponible, pero inherente a los modelos de lenguaje.
- Idiomas soportados: no disponibles; no se confirma el comportamiento multilingüe.
- Longitud de contexto: no disponible; se recomienda empezar con contexto corto (4096 tokens en los ejemplos) y aumentarlo según el uso de memoria del runtime.
- La licencia Apache 2.0 permite uso comercial, pero la naturaleza del contenido generado puede incumplir normativas de moderación de contenido.
- El soporte de tool calling y function calling no está confirmado.
- La decodificación especulativa con MTP requiere runtimes con soporte NextN; en llama.cpp estándar se usa decodificación ordinaria.
- El despliegue en 24 GB exige offload parcial y gestión cuidadosa de la caché de expertos y la tabla de n-gramas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shoemoney/qwen4-35b-a3b-shoemoney-ai-gguf-uncensored-nsfw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Edición MLX: https://huggingface.co/shoemoney/qwen4-35b-a3b-shoemoney-ai-mlx-uncensored-nsfw
- Fork de Heretic y límites de edición: https://github.com/shoemoney/heretic/blob/feat/qwen4-moe-official/docs/qwen4.md
- Integración de Qwen4 en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/33626
- Quickstart del fork de Strata: https://github.com/alesha-pro/Strata/tree/qwen4-opt
- Correcciones de build de Strata: https://github.com/Niko1221/Strata/issues/7832
- Importación en LM Studio: https://lmstudio.ai/docs/cli/local-models/import
