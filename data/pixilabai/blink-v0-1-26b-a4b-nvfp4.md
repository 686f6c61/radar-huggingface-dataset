# PixilabAI/Blink-v0.1-26B-A4B-NVFP4

## Resumen

Blink v0.1 26B-A4B NVFP4 es un modelo de decisión calibrada desarrollado por PixilabAI en colaboración con NeminiAI, construido sobre el modelo base google/gemma-4-26B-A4B-it. Su función no es generar prosa, sino leer un estado, una pregunta y una lista de opciones, y devolver una distribución de probabilidad sobre cada opción en un único forward pass y un único token generado. Está pensado para sustituir llamadas del tipo "preguntar a un LLM grande y parsear su respuesta" en tareas de enrutamiento, moderación, etiquetado, gating, deduplicación y comprobaciones sí/no.

La arquitectura es un transformer de mezcla de expertos (MoE) con 14.386.941.232 parámetros totales según safetensors y aproximadamente 4B parámetros activos, cuantizado en NVFP4 mediante ModelOpt. El repositorio ocupa 18,8 GB y el modelo se sirve con 32k de contexto en una única RTX PRO 5000. La licencia es Apache 2.0 y el idioma declarado es únicamente inglés.

Su relevancia actual radica en dos factores: por un lado, obtiene un Decision Index de 54,9 sobre la suite 0.2.1 (38 benchmarks puntuados en cinco áreas), sexto entre las entradas públicas y a 2,6 puntos del mejor modelo de pesos abiertos del tablero; por otro, lidera el área de Arts & Human Taste con 42,0. Además, está calibrado de fábrica: con la temperatura recomendada de 0,95, su error de calibración es de 0,026 sobre 216.942 decisiones puntuadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), base google/gemma-4-26B-A4B-it |
| Parametros totales | 14.386.941.232 |
| Parametros activos | Aproximadamente 4B (denominación A4B) |
| Longitud de contexto | 32.768 tokens (configuración de servicio con `--max-model-len 32768`) |
| Tipos de cuantizacion | NVFP4 (ModelOpt), 8-bit; KV cache en FP8 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (transformers), cuantización NVFP4 |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-26B-A4B-it, un transformer con mezcla de expertos que activa aproximadamente 4B parámetros por token sobre un total de 14,39B. Sobre esa base, PixilabAI aplica una cuantización NVFP4 con ModelOpt, lo que reduce el peso en disco a 18,8 GB y permite servirlo en una GPU profesional de gama media como la RTX PRO 5000. El modelo está especializado como "system-one": no razona paso a paso, sino que emite una decisión directa en un solo token.

El protocolo de uso es el denominado "surogate decisions v1": un prompt contiene una única pregunta, el pensamiento está desactivado y la respuesta se obtiene como la softmax sobre las letras de las opciones en la primera posición generada. La temperatura recomendada (0,95) no altera qué opción gana, solo la confianza declarada, de modo que resulta crítica para umbrales del tipo P ≥ 0,8. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en la información proporcionada.

## Capacidades

- Decisión calibrada con probabilidades por opción: devuelve una distribución de probabilidad sobre hasta 26 opciones (o más mediante códigos de dos letras a partir de AA).
- Clasificación y etiquetado: enrutamiento de mensajes, moderación de contenido, tagging y deduplicación.
- Comprobaciones booleanas: preguntas sí/no con la opción "no" en primera posición y "yes" en segunda.
- Juicio sobre humor, gusto y preferencias humanas: lidera el área Arts & Human Taste del tablero con 42,0.
- Comprensión de estados estructurados: el estado se pasa como cadena JSON y el modelo lo trata como datos, no como instrucciones.
- Capacidades de conocimiento, lenguaje y recuperación: puntuaciones de 40,9 en Knowledge, 60,0 en Language y 62,5 en Retrieval dentro del Decision Index.
- Soporte de tool calling limitado: el área Tools obtiene 66,3, la más débil del modelo.
- Sin modo de razonamiento: el pensamiento debe permanecer desactivado; con él activado, un tercio de las respuestas no cierra el bloque de pensamiento y el resto no mejora.
- Multilingüe: no disponible; solo se declara inglés.

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo recibe el mensaje del usuario como estado JSON y una lista de equipos (billing, technical support, sales, other), y devuelve la probabilidad de cada uno en un solo token, lo que permite aplicar umbrales de confianza y derivar a revisión humana los casos con P baja.
- Moderación de contenido: clasificación de textos o mensajes contra categorías de política con probabilidades calibradas, de modo que el sistema pueda fijar umbrales operativos (por ejemplo, P ≥ 0,8) sin recalibrar el modelo.
- Etiquetado y deduplicación en pipelines de datos: asignación de etiquetas a registros y decisión de si dos elementos son duplicados, aprovechando la latencia mediana de 151 ms por petición en la ejecución de referencia.
- Gating en agentes y sistemas multi-paso: decidir si una consulta requiere invocar una herramienta, escalar a un modelo mayor o responder directamente, con la ventaja de que la decisión es un único forward pass en lugar de una generación completa.
- Comprobaciones sí/no en flujos de producto: verificación de condiciones booleanas (por ejemplo, si un mensaje cumple un criterio) con la convención de opciones "No"/"Yes" y probabilidad asociada.
- Evaluación de gusto y preferencia humana: selección entre variantes de texto creativo, titulares o descripciones, donde el modelo destaca con 42,0 en Arts & Human Taste y 72,3 en New Yorker captions.
- Clasificación de relaciones textuales y detección de alucinaciones: con 48,4 en MuSR y 55,5 en RAGTruth, puede emplearse para verificar si una respuesta está respaldada por el contexto recuperado.

## Benchmarks y rendimiento

Decision Index 0.2.1 (skill corregido por azar × 100). La fila de Blink corresponde a una ejecución propia de la suite (150.759 peticiones, todas respondidas); el resto son cifras publicadas del tablero.

| Modelo | Index | Knowledge | Language | Retrieval | Tools | Arts |
|---|---|---|---|---|---|---|
| Jev (hosted) | 57,91 | 51,4 | 62,0 | 55,4 | 75,1 | 37,7 |
| Surogate Rune 26B-A4B v3 | 57,44 | 43,4 | 63,1 | 63,5 | 71,2 | 41,9 |
| Decider chat · Gemma-4-31B | 57,33 | 44,3 | 60,4 | 63,1 | 75,6 | 38,3 |
| AutoJev-27B | 56,40 | 40,9 | 63,5 | 54,9 | 79,4 | 39,4 |
| simple-jev · Qwen3.8-27B | 55,74 | 36,6 | 62,1 | 63,3 | 76,2 | 36,5 |
| Blink v0.1 · 26B-A4B NVFP4 | 54,90 | 40,9 | 60,0 | 62,5 | 66,3 | 42,0 |
| frontier-infra Jebadiah 27B | 54,67 | 38,8 | 60,7 | 53,9 | 78,1 | 38,7 |
| Eikos-27B-FP8 | 53,13 | 39,9 | 54,3 | 55,9 | 74,4 | 39,8 |
| reflex Qwen3.8-27B-FP8 | 52,16 | 35,1 | 54,2 | 57,8 | 74,1 | 39,7 |
| Decider chat · Qwen3.6-27B | 51,35 | 37,0 | 57,1 | 52,2 | 71,4 | 35,1 |
| Decider 35B-A3B NVFP4 | 47,11 | 31,8 | 55,5 | 54,7 | 56,5 | 32,6 |

Comparaciones destacadas frente a Surogate Rune 26B-A4B v3: iSarcasmEval 59,4 vs 49,0; Habermas Machine 26,1 vs 16,2; New Yorker captions 72,3 vs 67,6; BPoMP 85,0 vs 79,9; MuSR 48,4 vs 44,2; RAGTruth 55,5 vs 51,9; BRIGHT 41,9 vs 39,3. Calibración: error de 0,026 sobre 216.942 decisiones puntuadas con temperatura 0,95. Latencia mediana de 151 ms por petición en la ejecución completa del benchmark. El mismo harness reproduce la entrada Decider 35B-A3B NVFP4 en 46,93 frente a su 47,11 publicado.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 18,8 GB de pesos en NVFP4, más la KV cache en FP8 para 32k de contexto; se sirve en una única RTX PRO 5000 de 32 GB.
- GPU recomendadas: RTX PRO 5000 (configuración de referencia del autor), A100 y H100 para mayor concurrencia y throughput.
- GPU de consumo: no se confirma compatibilidad con GPUs de consumo en la información disponible; el peso en disco de 18,8 GB deja poco margen en tarjetas de 24 GB una vez descontada la KV cache, por lo que no se garantiza.
- Opciones de despliegue: vLLM con `--quantization modelopt_fp4 --kv-cache-dtype fp8 --max-model-len 32768 --enable-prefix-caching --chat-template-content-format string`; cualquier servidor que implemente el protocolo surogate decisions v1 lo consume sin glue code.
- Latencia y throughput: latencia mediana de 151 ms por petición en la ejecución de referencia; no se dispone de cifras de throughput agregado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Decision Index | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Blink v0.1 · 26B-A4B NVFP4 | 14,39B totales, ~4B activos | 32k | 54,90 | Apache 2.0 | Pesos abiertos en Hugging Face |
| Surogate Rune 26B-A4B v3 | 26B totales, ~4B activos | no disponible | 57,44 | no disponible | Pesos abiertos |
| Decider chat · Gemma-4-31B | 31B | no disponible | 57,33 | no disponible | Pesos abiertos |
| Decider 35B-A3B NVFP4 | 35B totales, ~3B activos | no disponible | 47,11 | no disponible | Pesos abiertos |

Blink se sitúa 2,54 puntos por debajo de Rune v3 en el índice global, pero lo supera en Arts (42,0 vs 41,9) y en varios benchmarks específicos de juicio humano y detección de alucinaciones. Su punto débil relativo es Tools (66,3 frente a 71-79 de los modelos vecinos).

## Limitaciones y advertencias

- Tools es su área más débil (66,3): la selección de llamadas a funciones (BFCL, When2Call) y el control simulado de dispositivos quedan por detrás de los modelos de su entorno.
- NLI de formato largo (ANLI, ContractNLI) está 14-15 puntos por debajo de Rune v3.
- El Decision Index publicado es una ejecución propia de la suite pública, no un envío oficial al tablero.
- El pensamiento debe permanecer desactivado: con él activado, un tercio de las respuestas no cierra el bloque de pensamiento y el resto no mejora.
- Por debajo de temperatura 0,9 el modelo se vuelve sobreconfiado, lo que afecta a los umbrales de probabilidad.
- Solo soporta inglés; no se declara cobertura multilingüe.
- Es la primera versión pública (v0.1) y el autor advierte que las versiones siguientes cambiarán.
- Riesgo de alucinación y sesgos: no se han publicado análisis específicos en la información disponible.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base gemma-4-26B-A4B-it.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PixilabAI/Blink-v0.1-26B-A4B-NVFP4
- Demo en vivo: https://huggingface.co/spaces/PixilabAI/Blink
- PixilabAI: https://pixilab.ai/?utm_source=hf
- NeminiAI: https://nemini.ai/?utm_source=hf
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
