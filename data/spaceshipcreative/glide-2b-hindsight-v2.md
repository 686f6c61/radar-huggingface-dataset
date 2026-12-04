# SpaceshipCreative/GLiDE-2B-hindsight-v2

## Resumen

GLiDE-2B-hindsight-v2 es un ajuste fino mediante LoRA del modelo `fastino/GLiDE-2B`, desarrollado por SpaceshipCreative para la carga de trabajo System One (`/v1/systemone`) del sistema de memoria para agentes Hindsight. Se trata de un modelo de decisión especializado que no genera texto libre, sino que resuelve tareas de clasificación y ranking dentro del pipeline de memoria de un agente: decidir qué hechos nuevos deben incorporarse a la memoria, qué refrescos de página deben omitirse y cómo ordenar candidatos recuperados.

El modelo parte de una arquitectura etiquetada como `qwen3_5` en los tags del repositorio, con 1.881.825.088 parámetros totales (aproximadamente 1,88 mil millones) y pesos en `bfloat16` fusionados en un único safetensors de unos 3,9 GB. El repositorio incluye tanto el checkpoint fusionado listo para producción como el adaptador LoRA original de aproximadamente 65 MB en la subcarpeta `lora/`.

La relevancia de esta versión radica en que cierra las brechas de calibración y cobertura detectadas en la v1 frente al modelo de referencia `hs-decide-1-flash`, especialmente en la detección de hechos nuevos en refrescos aditivos de página y en la reducción de ruido conversacional en decisiones de tipo `keep_noul`. Los resultados publicados sitúan la media de las 7 columnas de Hindsight en 96,2 frente a 89,4 del modelo de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (etiqueta `qwen3_5` en los tags del repositorio) |
| Parametros totales | 1.881.825.088 (~1,88 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | entrenado con `max_len=8192` |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh, es, fr, de, pt, ja, ko |
| Licencia | fastino-community (categoría `other`, con enlace a LICENSE en el repositorio) |
| Formato de pesos | safetensors (`bfloat16` fusionado en `model-00001-of-00001.safetensors`, más `readout.safetensors` y `decision_config.json`); adaptador PEFT LoRA en `lora/adapter_model.safetensors` |

## Arquitectura y entrenamiento

El modelo es un ajuste fino LoRA sobre `fastino/GLiDE-2B`, un modelo de decisión con una cabeza de lectura (`readout.safetensors`) y un fichero de configuración de decisión (`decision_config.json`) que incluye una temperatura calibrada de 0,95. La inferencia se realiza mediante `Glide.from_pretrained(...)`, y el checkpoint fusionado elimina la sobrecarga del adaptador en tiempo de ejecución (diferencia máxima de probabilidad de 0,000000 frente al adaptador PEFT). La arquitectura subyacente se etiqueta como `qwen3_5`, aunque la model card no detalla la composición interna de capas ni la atención.

El entrenamiento de la v2 se centró en cuatro frentes: (1) 2.400 ejemplos nuevos de refresco aditivo multi-sección de página construidos exclusivamente a partir del split `train` de `rajpurkar/squad_v2` (442 artículos, disjuntos del split `validation`), con páginas de 2 a 6 párrafos y negativos al 50 % de solapamiento léxico duro y 50 % aleatorios entre artículos; (2) una pérdida de compuerta asimétrica orientada a recall (`--impact-gate-weight 0.50`, `--impact-fn-weight 2.0`, penalizando los hechos perdidos el doble que los refrescos falsos) más una pérdida de margen (`--impact-margin-weight 0.25`) alineada con el contrato `choice != "no"` de Hindsight; (3) ampliación del entrenamiento de recall con `keep_noul` de 800 a más de 3.000 ejemplos (incluyendo negativos de relleno conversacional con fecha como "voila" o "Please continue"), 600 ejemplos listwise `COMPARE_INSTRUCTIONS` y 600 ejemplos de `rank` con pools largos de 20 a 36 candidatos; y (4) entrenamiento con `max_len=8192`, `lr=9e-5`, `label_smoothing=0.04` y calibración posterior de temperatura (T = 0,95) ajustada sobre el split de desarrollo reservado.

## Capacidades

- Clasificación de decisión binaria y multiclase sobre pares de texto: determinar si un hecho nuevo debe incorporarse a la memoria (`yes`/`no`) o si un refresco de página debe omitirse.
- Ranking listwise de candidatos recuperados, con soporte para pools largos de 20 a 36 elementos.
- Comparación lado a lado de listas mediante instrucciones `COMPARE_INSTRUCTIONS` procedentes de la interfaz de reranking de Hindsight.
- Detección de hechos nuevos en documentos multi-sección con solapamiento léxico parcial.
- Filtrado de ruido conversacional en decisiones de retención de memoria (`keep_noul`).
- Procesamiento de entradas de imagen y texto (`image-text-to-text` como pipeline declarado).
- Capacidades multilingües declaradas para en, zh, es, fr, de, pt, ja y ko.
- Integración directa con la pila Docker de Hindsight y con el endpoint `/v1/systemone`.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso en el sentido de agentes generativos.

## Casos de uso

- Gestión de memoria de agentes conversacionales: el modelo decide, turno a turno, si un hecho mencionado por el usuario debe persistir en la memoria a largo plazo, usando los ejemplos de `keep_noul` y la calibración de temperatura para evitar tanto la pérdida de información como la acumulación de relleno.
- Refresco de páginas enciclopédicas en un sistema RAG: dado un documento multi-sección y una actualización propuesta, el modelo determina si la actualización aporta hechos nuevos reales o es redundante, gracias a los 2.400 ejemplos aditivos derivados de SQuAD v2.
- Reranking de candidatos recuperados: con pools de 20 a 36 documentos, el modelo ordena los resultados antes de pasarlos al generador, reduciendo el contexto enviado al LLM principal.
- Deduplicación de memoria en producción: el modelo clasifica pares de recuerdos con solapamiento léxico alto para evitar refrescos innecesarios, con una especificidad de omisión del 97,89 % en validación.
- Evaluación de consistencia en pipelines de diálogo: la tarea de NLI conversacional (94,8 en el benchmark Dialogue NLI) permite detectar contradicciones entre turnos y la memoria almacenada.
- Enrutamiento de decisiones dentro de un agente: como clasificador ligero de 1,88 mil millones de parámetros, puede desplegarse delante de un LLM mayor para filtrar qué información merece pasar al contexto largo, reduciendo coste por token.
- Filtrado de ruido en transcripciones: los negativos de relleno conversacional permiten descartar intervenciones sin contenido factual antes de indexarlas.

## Benchmarks y rendimiento

Suite de decisión de Hindsight (`benchmarks.hindsight.ai/models/decision`), 8 columnas, solo splits de validación y test reservados:

| Columna del benchmark | hs-decide-1-flash (0,8B) | GLiDE-2B-hindsight-v1 | GLiDE-2B-hindsight-v2 | v2 vs v1 | v2 vs hs-decide-1-flash |
|---|---|---|---|---|---|
| LoCoMo (200 preguntas, R@10 de ≤300) | 95,0 | 96,0 | 96,5 | +0,5 | +1,5 |
| LongMemEval (40 preguntas, R@10 de ≤300) | 100,0 | 97,5 | 97,5 (39/40) | 0,0 | −2,5 |
| Wikipedia revisions (400 casos reservados) | 96,2 | 85,8 | 99,5 | +13,7 | +3,3 |
| Refreshes skipped (90 casos negativos) | 90,0 | 98,9 | 98,9 | 0,0 | +8,9 |
| New facts caught (220 casos positivos) | 97,3 | 81,8 | 99,5 | +17,7 | +2,2 |
| Dialogue NLI (`verified_test`, 400 pares) | 79,2 | 94,5 | 94,8 | +0,3 | +15,6 |
| Reflect: SQuAD 2.0 y HotpotQA (400 preguntas) | 67,8 | 86,8 | 87,0 | +0,2 | +19,2 |
| Decision Index (sonda de 1K preguntas, 5 tareas) | 42,6 (DI completo 0,3) | 69,9 (base: 69,3) | 68,3 (sonda) | −1,6 | +25,7 (+18,0 vs DI base) |
| Media de las 7 columnas de Hindsight | 89,4 | 91,6 | 96,2 | +4,6 | +6,8 |
| Media global de las 8 columnas | 83,5 | 87,7 (DI base) / 88,9 (sonda) | 91,8 (DI base) / 92,8 (sonda) | +4,1 / +3,9 | +8,3 / +9,3 |

Suite de validación multitarea reservada (2.764 ejemplos, splits y mundos disjuntos):

| Tarea / métrica | Base fastino/GLiDE-2B | GLiDE-2B-hindsight-v2 | Delta |
|---|---|---|---|
| Precisión global | 83,72 % | 94,54 % | +10,82 pts |
| Brier score (menor es mejor) | 0,2980 | 0,1280 | −57,0 % |
| Page Impact Catch Recall / Skip Specificity | 94,98 % / 95,79 % | 98,56 % / 97,89 % | +3,58 / +2,10 pts |
| `impact_wiki_add` (aditivo multi-sección) | 90,67 % | no disponible en el extracto | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia en `bfloat16`: en torno a 4 GB solo para pesos (1,88 mil millones de parámetros a 2 bytes), más el estado de activaciones y el contexto de hasta 8.192 tokens; el repositorio ocupa 3,9 GB.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para el checkpoint fusionado en bf16 con contexto moderado; A100, H100 o L40S para despliegues con contexto completo de 8.192 tokens y concurrencia.
- Cabe en GPU de consumo: sí, en RTX 3060 de 12 GB, RTX 4060 Ti de 16 GB, RTX 4070, RTX 4080 y RTX 4090, así como en GPUs de 8 GB con cuantización (los tipos de cuantización no están documentados en la información disponible).
- Opciones de despliegue: `transformers` con `Glide.from_pretrained(...)`, la pila Docker de Hindsight (recetas en `github.com/SpaceshipCreative/hindsight-models`) y el adaptador PEFT LoRA en `lora/`. No se documenta compatibilidad explícita con vLLM, TGI, llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Media 7 columnas Hindsight | Decision Index (sonda) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| GLiDE-2B-hindsight-v2 | ~1,88 mil millones | 8.192 (entrenamiento) | 96,2 | 68,3 | fastino-community | Hugging Face + Docker Hindsight |
| GLiDE-2B-hindsight-v1 | ~1,88 mil millones | no disponible | 91,6 | 69,9 | fastino-community | Hugging Face |
| hs-decide-1-flash | 0,8 mil millones | no disponible | 89,4 | 42,6 | no disponible | no disponible |
| fastino/GLiDE-2B (base) | ~1,88 mil millones | no disponible | no disponible | 69,3 (DI base) | fastino-community | Hugging Face |

## Limitaciones y advertencias

- Modelo de decisión especializado: no está pensado para generación de texto libre ni para uso como LLM conversacional general; su salida es una clasificación o un ranking.
- La licencia `fastino-community` (categoría `other`) impone condiciones específicas que deben revisarse en el fichero LICENSE antes de cualquier uso comercial; no se detallan en la información disponible.
- La model card no documenta sesgos conocidos ni evaluación de sesgo; los datos de entrenamiento incluyen SQuAD v2 y conjuntos de diálogo, con la distribución que ello implica.
- Riesgo de alucinación no aplicable en el sentido generativo, pero sí riesgo de clasificación errónea en dominios alejados de los datos de entrenamiento (enciclopédico y conversacional).
- El rendimiento en LongMemEval cae 2,5 puntos respecto a `hs-decide-1-flash` (97,5 frente a 100,0), y el Decision Index de la sonda baja 1,6 puntos respecto a la v1.
- La ventana de contexto de entrenamiento es de 8.192 tokens; entradas más largas no están cubiertas por el entrenamiento.
- La compatibilidad con motores de inferencia distintos de `transformers` y la pila Docker de Hindsight no está documentada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación independiente de la comunidad.
- La etiqueta de arquitectura `qwen3_5` no viene acompañada de una descripción detallada de capas, atención ni tokenizador en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SpaceshipCreative/GLiDE-2B-hindsight-v2
- Modelo base: https://huggingface.co/fastino/GLiDE-2B
- Versión anterior: https://huggingface.co/SpaceshipCreative/GLiDE-2B-hindsight-v1
- Modelo de embeddings complementario: https://huggingface.co/SpaceshipCreative/harrier-oss-v1-0.6b-hindsight-v1
- Repositorio de recetas, Dockerfiles, benchmarks y código de entrenamiento: https://github.com/SpaceshipCreative/hindsight-models
- Script de evaluación: https://github.com/SpaceshipCreative/hindsight-models/blob/main/benchmarks/eval_decision_suite.py
- Sistema Hindsight: https://github.com/hindsightai/hindsight
- Benchmarks de decisión: https://benchmarks.hindsight.ai/models/decision
- Licencia: https://huggingface.co/SpaceshipCreative/GLiDE-2B-hindsight-v2/blob/main/LICENSE
- Paper referenciado en los tags: arXiv:2611.26509
