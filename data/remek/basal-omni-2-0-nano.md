# Remek/basal-omni-2.0-nano

## Resumen

basal-omni-2.0-nano es el modelo más pequeño de la familia basal-omni 2.0, desarrollado por Remek sobre el modelo base google/gemma-4-E2B-it. No es un generador de texto al uso: en lugar de redactar respuestas, lee un estado (un mensaje, un documento, pasajes recuperados, una traza de agente o una página web en JSON) y responde a una pregunta tipada sobre él (`choice`, sí/no denotado como `noul`, `score`, y en el motor basal también `multi`, `act` y `tool`). La salida es una probabilidad calibrada por cada respuesta permitida, obtenida en un único forward pass sin generar texto, de modo que la respuesta nunca cae fuera de las opciones proporcionadas.

El modelo cuenta con 5.104.297.539 parámetros según los metadatos del Hub y un repositorio de 10,3 GB en formato safetensors. Está orientado a toma de decisiones, clasificación, enrutamiento y calibración, con soporte para polaco e inglés. Su relevancia actual radica en que ofrece un rendimiento de 0,756 en el benchmark interno Werdykt 2.0, por delante de otros modelos de decisión tipada de unos 2B de parámetros medidos por el autor (el mejor de ellos, decider-2b, obtiene 0,587), con un peso de aproximadamente 10 GB frente a los 16 GB de su hermano basal-omni-2.0-mini y una velocidad de 560 decisiones/s frente a 202 en una H100.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de google/gemma-4-E2B-it (familia Gemma 4); detalles internos no disponibles |
| Parametros totales | 5.104.297.539 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los resultados publicados se obtienen en bf16) |
| Idiomas soportados | polaco (pl) e inglés (en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de google/gemma-4-E2B-it, según los metadatos del Hub (`base_model:finetune:google/gemma-4-E2B-it`). La model card no detalla la arquitectura interna más allá de la familia base Gemma 4, ni el número de tokens de entrenamiento, la composición del dataset o si se emplearon técnicas de RLHF o DPO; estos datos no están disponibles.

La innovación técnica destacable no reside en la arquitectura sino en la interfaz de decisión: el modelo no genera texto libre, sino que puntúa cada opción permitida en un único forward pass y devuelve una probabilidad calibrada. El motor de inferencia asociado, basal (versión 3.0.2 en los resultados publicados), aplica umbrales por tipo de pregunta definidos en un fichero `CALIBRATION.json` para decidir automáticamente o derivar a una persona. El modelo admite lectura en dos direcciones ("two-way reading"), la misma API y las mismas preguntas tipadas que basal-omni-2.0-mini.

## Capacidades

- Toma de decisiones tipada: preguntas `choice` (elección entre opciones), sí/no (`noul`) y `score` (puntuación), con probabilidad calibrada por opción.
- En el motor basal, tipos adicionales `multi`, `act` y `tool`, orientados a selección múltiple, acciones y uso de herramientas.
- Clasificación y enrutamiento sobre estados textuales: mensajes, documentos, pasajes recuperados, trazas de agente y páginas web en JSON.
- Calibración explícita: la probabilidad devuelta indica el grado de confianza, lo que permite fijar umbrales de error y derivar casos dudosos a revisión humana.
- Abstención: categoría `abstain` evaluada en el benchmark interno (0,768).
- Capacidades multilingües limitadas a polaco e inglés.
- No genera texto libre; la model card no menciona modo de razonamiento, visión ni audio, pese a que el pipeline del Hub figura como text-generation y los tags incluyen image-text-to-text.

## Casos de uso

- Enrutamiento de consultas en atención al cliente: el modelo recibe el mensaje del usuario y una lista cerrada de departamentos o intenciones (`choice`) y devuelve la probabilidad de cada uno; con el umbral certificado al 1 % de error se decide automáticamente el 66,8 % de las preguntas `choice` con un 0,55 % de error observado.
- Filtrado de recuperación en pipelines RAG: dado un pasaje recuperado y la pregunta del usuario, el modelo responde sí/no sobre su relevancia; en la categoría `retrieval` de Werdykt 2.0 obtiene 0,936, lo que permite descartar pasajes irrelevantes antes de la generación.
- Moderación y abstención en producción: la categoría `abstain` (0,768) permite detectar casos en los que el modelo no debe decidir y derivarlos a un humano, usando los umbrales de `CALIBRATION.json` para controlar la tasa de error.
- Evaluación automática de respuestas (judge): con 0,820 en la categoría `judge` de Werdykt 2.0 y 0,543 en JudgeBench, puede usarse como juez binario o por puntuación en pipelines de evaluación interna, siempre con revisión humana en los casos de baja confianza.
- Análisis de sentimiento financiero: en el panel externo en inglés obtiene 0,923 en FinancialPhraseBank, adecuado para clasificar frases financieras en entornos con vocabulario controlado.
- Verificación de afirmaciones sobre tablas y documentos: 0,760 en TabFact y 0,797 en ContractNLI en el panel externo en inglés, útil para comprobar si una afirmación se sigue de una tabla o de una cláusula contractual.
- Selección de acciones en agentes: el tipo `act` (categoría `action`, 0,778) permite elegir la siguiente acción de una traza de agente entre un conjunto finito de opciones, con la ventaja de que la salida nunca queda fuera del conjunto permitido.
- Procesamiento de documentos reales en polaco: 0,940 en PL-Real (300 documentos reales polacos), aplicable a clasificación documental administrativa o legal en ese idioma.

## Benchmarks y rendimiento

Resultados publicados por el autor con el motor basal 3.0.2 (`--mode fast`, bf16, una ordenación de opciones, `CALIBRATION.json` incluido) en una NVIDIA H100, salvo Werdykt 2.0, medido en una RTX PRO 6000 Blackwell Max-Q. La columna de basal-omni-2.0-mini corresponde al mismo motor, modo y conjuntos.

| Benchmark | basal-omni-2.0-nano | basal-omni-2.0-mini |
|---|---|---|
| Werdykt 2.0, macro (PL + EN oculto, 10 categorías × 2 idiomas, 5.000 ítems) | 0,756 (IC 95 %: 0,745–0,767) | 0,822 |
| Werdykt 2.0, polaco / inglés | 0,744 / 0,768 | 0,819 / 0,825 |
| Decisiones PL (test held-out, 7.081 ítems) | 0,922 | 0,961 |
| PL general (conocimiento, exámenes, lectura; 3.079 ítems) | 0,674 | 0,753 |
| PL-Real (300 documentos reales polacos) | 0,940 | 0,970 |
| Panel externo EN (10 tareas públicas, 3.842 ítems) | 0,768 | 0,819 |
| Corpus test EN (1.479 ítems) | 0,667 | 0,720 |
| Cobertura a 1 % de error | 36,2 % con 0,55 % de error observado | 41,7 % con 0,36 % |
| Cobertura a 5 % de error | 71,1 % con 3,4 % de error observado | 88,5 % con 3,8 % |

Werdykt 2.0 por categoría (500 ítems por categoría, 250 en polaco y 250 en inglés; una diferencia de 2 puntos en una categoría está dentro del ruido):

| Categoría | basal-omni-2.0-nano | basal-omni-2.0-mini |
|---|---|---|
| routing | 0,964 | 0,986 |
| retrieval | 0,936 | 0,972 |
| real documents | 0,918 | 0,980 |
| judge | 0,820 | 0,880 |
| action | 0,778 | 0,886 |
| abstain | 0,768 | 0,852 |
| score | 0,732 | 0,814 |
| contract | 0,668 | 0,746 |
| long documents | 0,610 | 0,698 |
| rules | 0,366 | 0,404 |

Panel externo en inglés por tarea (misma ejecución):

| Tarea | Ítems | basal-omni-2.0-nano | basal-omni-2.0-mini |
|---|---|---|---|
| FinancialPhraseBank | 300 | 0,923 | 0,953 |
| Belebele (inglés) | 300 | 0,917 | 0,947 |
| WinoGrande | 300 | 0,843 | 0,907 |
| ContractNLI | 300 | 0,797 | 0,777 |
| Circa | 300 | 0,787 | 0,843 |
| BIG-Bench Hard | 540 | 0,783 | 0,852 |
| RAGTruth | 300 | 0,767 | 0,817 |
| TabFact | 300 | 0,760 | 0,843 |
| TruthfulQA (binario) | 902 | 0,563 | 0,647 |
| JudgeBench | 300 | 0,543 | 0,603 |
| Media de las diez tareas | 3.842 | 0,768 | 0,819 |

Frente a otros modelos pequeños de decisión tipada en los mismos 5.000 ítems ocultos de Werdykt 2.0, cada uno servido por el servidor de su fabricante: basal-omni-2.0-nano obtiene 0,756 frente a 0,587 de decider-2b (ventaja de +16,9 puntos, IC 95 % de +15,6 a +18,3, emparejado sobre los mismos ítems), +9,6 puntos sobre basal-omni-pico (0,660) y +13,8 sobre basal-2.0-mini (0,618). La tabla comparativa completa con el resto de modelos no está disponible en la información proporcionada.

## Requisitos de hardware

- Peso de los pesos: aproximadamente 10 GB en bf16 (el repositorio del Hub ocupa 10,3 GB); basal-omni-2.0-mini ocupa unos 16 GB.
- VRAM estimada para inferencia: no disponible de forma explícita; con pesos de ~10 GB en bf16, la inferencia requiere al menos esa cifra más el margen de activaciones y KV cache.
- GPU utilizadas en las mediciones publicadas: NVIDIA H100 (throughput y resultados generales) y NVIDIA RTX PRO 6000 Blackwell Max-Q (Werdykt 2.0).
- Throughput medido: 560 decisiones/s en una H100 con basal 3.0.2, frente a 202 de basal-omni-2.0-mini, para las mismas peticiones de 16 preguntas sobre un estado de unos cientos de caracteres, 8 a la vez.
- Encaje en GPU de consumo: no disponible; no se publican mediciones en RTX 4090 ni similares.
- Opciones de despliegue: el motor propietario basal (versión 3.0.2 en los resultados), con API y preguntas tipadas propias; el Hub indica compatibilidad con transformers y endpoints_compatible. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Werdykt 2.0 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| basal-omni-2.0-nano | 5.104.297.539 | no disponible | 0,756 | apache-2.0 | Hugging Face (Remek) |
| basal-omni-2.0-mini | no disponible (base Gemma 4 E4B) | no disponible | 0,822 | no disponible | Hugging Face (Remek) |
| basal-omni-pico | no disponible | no disponible | 0,660 | no disponible | no disponible |
| basal-2.0-mini | no disponible | no disponible | 0,618 | no disponible | no disponible |
| decider-2b | ~2B (según el texto) | no disponible | 0,587 | no disponible | no disponible |

Nota: basal-omni-2.0-nano es el modelo más pequeño de la familia basal-omni 2.0; sus hermanos mayores son basal-omni-2.0-mini (Gemma 4 E4B) y basal-omni-2.0-max (Gemma 4 12B), y el autor anuncia un modelo "ultra" posterior. Las comparaciones con decider-2b y el resto de modelos pequeños de decisión tipada proceden de la model card; los datos de licencia y disponibilidad de esos modelos no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- El benchmark principal (Werdykt 2.0) es interno y oculto, definido por el propio autor; no es verificable de forma independiente.
- Rendimiento bajo en la categoría `rules` (0,366) y en `long documents` (0,610), ambos muy por debajo del resto de categorías.
- TruthfulQA binario (0,563) y JudgeBench (0,543) son los puntos más débiles del panel externo en inglés, lo que limita su uso como juez o verificador de veracidad sin supervisión.
- Cobertura automática limitada: al 1 % de error solo el 66,8 % de las preguntas `choice` tienen umbral certificado; las preguntas sí/no y `score` se derivan a una persona, y `score` no tiene umbral certificado en ninguno de los dos objetivos (1 % y 5 %).
- El modelo no genera texto: no es adecuado para tareas de generación libre, resumen o conversación abierta, pese a que el pipeline del Hub figure como text-generation.
- Idiomas limitados a polaco e inglés; no hay datos sobre otros idiomas.
- Dependencia del motor basal y de su fichero `CALIBRATION.json` para obtener las probabilidades calibradas y los umbrales publicados; no se documenta el comportamiento con otros motores de inferencia.
- La licencia apache-2.0 permite uso comercial, pero el modelo base (google/gemma-4-E2B-it) tiene su propia licencia, cuyos términos no se detallan en la información proporcionada.
- El modelo tiene un uso muy reducido en el Hub (99 descargas, 1 like en el momento de la consulta), lo que implica poca validación externa.
- Riesgo de alucinación: no evaluado directamente; al no generar texto, el riesgo se traslada a la calibración de las probabilidades, que depende de los umbrales del motor.

## Enlaces

- Hugging Face: https://huggingface.co/Remek/basal-omni-2.0-nano
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Modelo hermano basal-omni-2.0-mini: https://huggingface.co/Remek/basal-omni-2.0-mini
- Modelo hermano basal-omni-2.0-max: https://huggingface.co/Remek/basal-omni-2.0-max
- Motor de inferencia basal (GitHub): https://github.com/rkinas/basal
- Sitio web: https://basal.si5.pl/
