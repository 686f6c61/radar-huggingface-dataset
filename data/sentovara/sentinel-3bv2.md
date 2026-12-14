# Sentovara/Sentinel-3Bv2

## Resumen

Sentinel-3Bv2 es un modelo de lenguaje de 3.075 millones de parámetros especializado en function calling y uso de herramientas, desarrollado por Sentovara bajo la dirección de Jonathan Harriss. Se trata de un fine-tuning de Sentinel-3B (v1), que a su vez parte de SmolLM3-3B de Hugging Face. El modelo no se entrena desde cero: hereda la mayor parte de su capacidad del modelo base y añade una capa de especialización en llamadas a funciones tras un entrenamiento adicional sobre 12.000 ejemplos de conjuntos públicos de function calling, seguido de un merge completo de los pesos.

La relevancia de esta versión radica en la mejora del uso de herramientas en conversaciones multi-turno, que prácticamente se duplica respecto a v1 (de 5,00% a 9,25-9,88% en BFCL v4), así como en la capacidad de abstenerse de llamar a una herramienta cuando ninguna encaja. El modelo se distribuye como un checkpoint completo y fusionado, sin adaptadores LoRA adicionales, y es compatible con el ecosistema transformers y con cualquier herramienta que soporte SmolLM3.

La licencia Apache 2.0 y su reducido tamaño lo hacen atractivo para despliegues en hardware modesto, si bien el propio autor advierte que el rendimiento absoluto en tareas multi-turno largas sigue siendo bajo (por debajo del 10%) y que el modelo no ha sido evaluado en la sección agéntica de BFCL.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (SmolLM3-3B) |
| Parametros totales | 3.075.098.624 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en SmolLM3-3B (revision `a07cc9a0`), un transformer decoder-only de 3.075 millones de parámetros con licencia Apache 2.0. Sentinel-3Bv2 no introduce cambios arquitectónicos: es un fine-tuning completo del modelo base que parte del adaptador LoRA (r16) de Sentinel-3B v1 y continúa el entrenamiento sobre 12.000 ejemplos nuevos, tras lo cual los pesos se fusionan en un checkpoint único. No se especifica en la información disponible el número total de tokens de entrenamiento ni la composición exacta del dataset más allá de los conjuntos de function calling utilizados.

Los datos de entrenamiento provienen exclusivamente de conjuntos públicos de function calling: Salesforce/xlam-function-calling-60k, Team-ACE/ToolACE, prem-research/Funcdex-MT-Function-Calling, NousResearch/hermes-function-calling-v1 y glaiveai/glaive-function-calling-v2. El autor indica que no se emplearon preguntas de BFCL y que cada pregunta de entrenamiento fue verificada contra todas las preguntas de BFCL v4. No se menciona el uso de RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de texto conversacional en inglés.
- Function calling y tool use: selección de herramienta, generación de llamadas con tipado (Python, Java, JavaScript) y llamadas paralelas.
- Abstención de llamada cuando ninguna herramienta encaja (irrelevance checks de BFCL).
- Conversaciones multi-turno con herramientas, aunque con rendimiento absoluto bajo.
- Integración con el ecosistema transformers y con herramientas compatibles con SmolLM3.
- Capacidades multilingües: limitadas al inglés según la model card.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido (thinking mode) en la información disponible.

## Casos de uso

- Enrutamiento de herramientas en asistentes: el modelo puede recibir una lista de funciones disponibles y decidir cuál invocar, con una tasa de acierto del 83,21% en BFCL non-live, adecuado para clasificación de intenciones con catálogos de herramientas acotados.
- Automatización de flujos con APIs tipadas en Java: la mejora de +9 aciertos en llamadas Java-typed (de 58 a 67 sobre 100) lo hace útil en pipelines de backend empresarial donde las firmas de funciones están fuertemente tipadas.
- Generación de llamadas paralelas: con 171/200 aciertos en el test de llamadas paralelas, puede emplearse para orquestar varias invocaciones simultáneas en un solo turno, por ejemplo en consultas que requieren varios endpoints.
- Filtrado de falsos positivos en agentes: la capacidad de "no llamar" (79,17% en non-live, 73,64% en live) permite usarlo como guardián que evita invocaciones innecesarias en sistemas con herramientas mal alineadas al prompt.
- Prototipado en hardware de consumo: con 3.075 millones de parámetros y pesos safetensors, puede ejecutarse en GPUs de gama media para pruebas de integración de function calling antes de migrar a modelos mayores.
- Evaluación comparativa de pipelines de tool use: al estar entrenado sin datos de BFCL y publicar resultados con el kit oficial, sirve como referencia reproducible para validar arneses de evaluación propios.
- Asistentes de documentación técnica: generación de ejemplos de llamadas a funciones a partir de descripciones de API en inglés, dado su entrenamiento sobre conjuntos de function calling.

## Benchmarks y rendimiento

Resultados declarados por el autor, ejecución propia del kit oficial BFCL v4 (bfcl-eval 2026.3.23), no verificados de forma independiente y no publicados en el leaderboard oficial.

| Modelo | Non-live | Live | Multi-turn | Knows not to call (non-live) | Knows not to call (live) |
|---|---|---|---|---|---|
| Sentinel-3Bv2 (run 1) | 83,21% | 64,17% | 9,25% | 79,17% (190/240) | 73,64% (651/884) |
| Sentinel-3Bv2 (repeat run) | 83,38% | 64,40% | 9,88% | 79,17% (190/240) | 73,53% (650/884) |
| Sentinel-3B v1 (mismo setup, 13 dic 2026) | 82,85% | 62,84% | 5,00% | 78,75% (189/240) | 69,68% (616/884) |
| Sentinel-3B v1 (publicado, nov 2026) | 82,10% | 62,84% | 4,75% | 78,75% (189/240) | 69,34% (613/884) |
| Llama-3.2-3B-Instruct (run nov, otra maquina) | 82,17% | 58,40% | 4,25% | 62,50% (150/240) | 41,86% (370/884) |
| Phi-4-mini-instruct (run nov, otra maquina) | 73,65% | 55,51% | 0,00% | 78,75% (189/240) | 82,47% (729/884) |
| SmolLM3-3B base (run nov, otra maquina) | 79,96% | 64,77% | 1,88% | 63,75% (153/240) | 63,69% (563/884) |

Desglose de cambios entre v1 y v2 (respuestas correctas):

| Test | v1 | v2 |
|---|---|---|
| Multi-turn, cuatro tests (de 800) | 40 | 74 / 79 |
| Llamadas Java-typed (de 100) | 58 | 67 / 67 |
| Live, elegir una entre varias herramientas (de 1.053) | 647 | 662 / 662 |
| Live, no llamar (de 884) | 616 | 651 / 650 |
| Python single-tool (de 400) | 369 | 370 / 372 |
| Llamadas paralelas (de 200) | 171 | 171 / 171 |
| JavaScript-typed (de 50) | 29 | 25 / 25 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la información proporcionada; para un modelo de 3.075 millones de parámetros en FP16 se estiman aproximadamente 6,2 GB de pesos, a los que hay que sumar la caché KV.
- GPU recomendadas: no especificadas por el autor. Por tamaño, cabe en GPUs de consumo con al menos 8 GB de VRAM en FP16 y en configuraciones menores con cuantización, aunque no se documentan los formatos de cuantización soportados.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060/4060 y superiores, si bien no hay confirmación en la información disponible.
- Opciones de despliegue: transformers (librería declarada); compatibilidad con vLLM, llama.cpp, Ollama o TGI no está documentada en la información proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | BFCL non-live | BFCL live | BFCL multi-turn | Licencia |
|---|---|---|---|---|---|---|
| Sentinel-3Bv2 | 3.075 M | no disponible | 83,21% | 64,17% | 9,25% | Apache 2.0 |
| Sentinel-3B v1 | 3.075 M | no disponible | 82,10% | 62,84% | 4,75% | Apache 2.0 |
| SmolLM3-3B base | 3.075 M | no disponible | 79,96% | 64,77% | 1,88% | Apache 2.0 |
| Llama-3.2-3B-Instruct | ~3.200 M | no disponible | 82,17% | 58,40% | 4,25% | Llama 3.2 Community |
| Phi-4-mini-instruct | ~3.800 M | no disponible | 73,65% | 55,51% | 0,00% | MIT |

Nota: los resultados de Llama-3.2-3B-Instruct, Phi-4-mini-instruct y SmolLM3-3B base provienen de ejecuciones del autor en noviembre de 2026 sobre una máquina distinta a la de v2, por lo que la comparación no es estrictamente equivalente.

## Limitaciones y advertencias

- Rendimiento absoluto bajo en multi-turno: por debajo del 10% en BFCL v4, incluso tras la mejora.
- Regresión en llamadas JavaScript-typed: de 29 a 25 aciertos sobre 50, confirmada en ambas ejecuciones.
- Phi-4-mini-instruct supera al modelo en "knows not to call" en preguntas live (729/884 frente a 651/884).
- No evaluado en la sección agéntica de BFCL (búsqueda web y memoria), por requerir una clave de búsqueda de pago; el "Overall" oficial de BFCL no se cita.
- Resultados autodeclarados y no verificados de forma independiente; el modelo no figura en el leaderboard oficial de BFCL.
- Idioma limitado al inglés según la model card.
- Riesgo de alucinación no cuantificado en la información disponible; al ser un modelo de 3B especializado en tool calling, se recomienda validación de argumentos en producción.
- Sesgos conocidos: no documentados en la información proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero se heredan las condiciones del modelo base SmolLM3-3B (también Apache 2.0).
- El autor advierte que la mayor parte de la capacidad proviene de SmolLM3-3B y que no es un modelo nuevo desde cero.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sentovara/Sentinel-3Bv2
- Versión anterior (v1): https://huggingface.co/Sentovara/Sentinel-3B
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
- Berkeley Function-Calling Leaderboard: https://gorilla.cs.berkeley.edu/leaderboard.html
- Dataset Salesforce/xlam-function-calling-60k: https://huggingface.co/datasets/Salesforce/xlam-function-calling-60k
- Dataset Team-ACE/ToolACE: https://huggingface.co/datasets/Team-ACE/ToolACE
- Dataset prem-research/Funcdex-MT-Function-Calling: https://huggingface.co/datasets/prem-research/Funcdex-MT-Function-Calling
- Dataset NousResearch/hermes-function-calling-v1: https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1
- Dataset glaiveai/glaive-function-calling-v2: https://huggingface.co/datasets/glaiveai/glaive-function-calling-v2
