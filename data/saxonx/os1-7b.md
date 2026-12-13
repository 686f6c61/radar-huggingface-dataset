# saxonx/os1-7b

## Resumen

OS1-7B es un adaptador LoRA (r=16, α=32, aplicado a todas las capas lineales) entrenado sobre Qwen2.5-7B-Instruct en cuantización 4-bit NF4 mediante QLoRA, desarrollado por G. Preetham Saxon. No es un modelo generativo en el sentido habitual: se emplea como clasificador de decisión que responde preguntas tipadas (sí/no, elección entre opciones, puntuación graduada) sobre una entrada arbitraria, devolviendo probabilidades calibradas, una señal de abstención ("ninguna opción encaja") y una decisión sobre si el resultado es seguro para actuar de forma automática o debe escalarse a un humano.

Su aplicación principal es la protección de llamadas a herramientas en agentes de IA (MCP), actuando como guardrail de seguridad. Es relevante porque aborda un problema poco cubierto por los modelos generativos: la calibración de probabilidades y la detección de casos fuera de distribución, con garantías estadísticas (Learn-then-Test) sobre la tasa de error entre decisiones automatizadas. El modelo base aporta 7B parámetros y una ventana de contexto heredada de Qwen2.5, aunque el adaptador está diseñado para el pipeline de lectura por verosimilitud de opciones del paquete `sysonebench`, no para generación libre.

La familia incluye versiones más ligeras (OS1 v1, OS1-3B) orientadas a latencia; OS1-7B es el miembro con mayor precisión, a costa de unos 400 ms por pregunta en una GPU T4 frente a los 40 ms de OS1 v1. La licencia Apache-2.0 permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (r=16, α=32, todas las capas lineales) sobre Qwen2.5-7B-Instruct en 4-bit NF4 (QLoRA); lectura por verosimilitud de opciones |
| Parametros totales | 7B (modelo base) + adaptador LoRA (tamaño del repo: 0,2 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Qwen2.5-7B-Instruct; no especificada en la model card) |
| Tipos de cuantizacion | base cargada en 4-bit NF4 (bitsandbytes); el adaptador se aplica sin fusionar |
| Idiomas soportados | inglés |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); incluye `calibration.json` con calibradores y reglas de actuación |

## Arquitectura y entrenamiento

El modelo no se usa como generador de texto. Para cada pregunta, cada opción de respuesta se puntúa mediante la log-verosimilitud que el modelo asigna tras un prompt fijo, y un softmax sobre las opciones produce la distribución de probabilidad. El estado de la entrada se codifica una sola vez y se comparte entre todas las preguntas del lote. En preguntas de elección con `abstain=True`, se ejecuta en la misma pasada una pregunta auxiliar ("¿encaja alguna de estas opciones?") y `p_abstain` corresponde a la probabilidad de "no". Un fichero de calibración recalibra cada pregunta conocida y aplica umbrales de actuación seleccionados con Learn-then-Test, de modo que el error entre decisiones automatizadas se mantiene dentro de un presupuesto declarado con un 90 % de confianza.

El adaptador se entrenó sobre el modelo base cuantizado en 4-bit NF4 y se aplica sin fusionar; la calibración incluida se ajustó en esa configuración. Cargar el base en fp16 altera las probabilidades. Los datos de entrenamiento combinan conjuntos como BoolQ, GLUE, AG News, CLINC150, MS MARCO y un conjunto de llamadas MCP; parte del etiquetado proviene del propio Qwen2.5-7B-Instruct sin adaptador (el "profesor"), lo que explica que el entrenamiento no mejore la precisión bruta sobre tipos de pregunta no vistos sino la fiabilidad de las probabilidades.

## Capacidades

- Clasificación de intención y tema con muchas opciones (CLINC150 con 151 intenciones, Banking77 con 77).
- Detección de casos en los que ninguna opción encaja, mediante señal de abstención calibrada.
- Juicios de relevancia en búsqueda (pares consulta-documento, negativos duros de MS MARCO).
- Comprobaciones de moderación y contenido ofensivo.
- Juicios de texto graduados (formalidad, complejidad, sentimiento en escala SST-5).
- Decisiones de permitir/bloquear llamadas a herramientas de agentes, con clasificación del tipo de ataque (6 clases).
- Preguntas de sí/no y de elección múltiple con probabilidad de acierto (`p_correct`) y umbral de actuación (`act`).
- Integración con LangChain mediante `os1.langchain.guard_tools` y guardrail de llamadas a herramientas (`os1.guardrail.ToolCallGuard`).
- No soporta generación abierta, tool calling generativo, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Guardrail de llamadas a herramientas en agentes MCP: antes de ejecutar una herramienta, el modelo clasifica la llamada como segura o insegura (0,969 de precisión en el split de validación) y el tipo de ataque, permitiendo bloquear acciones no autorizadas en producción.
- Clasificación de intenciones en asistentes conversacionales: con CLINC150 alcanza 0,863 de precisión sobre 151 intenciones; la señal `p_abstain` permite derivar a un humano o a un fallback cuando la consulta no encaja en ninguna intención registrada.
- Enrutado de tickets de soporte: clasificación de tema con muchas categorías y umbral de actuación calibrado, de modo que solo los casos con error acotado se resuelven automáticamente.
- Moderación de contenido generado por usuarios: detección de contenido ofensivo (TweetEval, 0,725) y clasificación de emociones, con probabilidades calibradas que permiten fijar umbrales con garantías estadísticas.
- Segunda opinión tras un modelo rápido: OS1 v1 resuelve el volumen alto y escala a OS1-7B los casos dudosos, aprovechando la mayor precisión de este último donde la latencia no es crítica.
- Filtrado de relevancia en pipelines de recuperación: puntuación de pares consulta-documento con negativos duros (0,938 en MS MARCO) para reordenar o descartar resultados antes de pasarlos a un generador.
- Evaluación graduada de textos: puntuación de formalidad o complejidad en una escala, útil para control de calidad de contenido o adaptación de registro.

## Benchmarks y rendimiento

Evaluación con 400 elementos por conjunto (262 para MCP, 242 para negativos duros de MS MARCO), una ejecución en NVIDIA T4. "Untrained 7B" es Qwen2.5-7B-Instruct con la misma lectura y sin adaptador.

| Conjunto (etiquetas humanas, held-out) | Untrained 7B | OS1-7B |
|---|---|---|
| TREC question type | 0,863 | 0,860 |
| DBpedia-14 | 0,968 | 0,943 |
| SST-5 sentiment (score) | 0,505 | 0,557 |
| TweetEval offensive | 0,723 | 0,725 |
| Emotion | 0,562 | 0,537 |
| Precisión media | 0,724 | 0,725 |
| ECE (emotion / SST-5) | 0,40 / 0,38 | 0,11 / 0,06 |

| Otras tareas | Untrained 7B | OS1-7B |
|---|---|---|
| BoolQ | 0,828 | 0,877 |
| MNLI | 0,828 | 0,892 |
| AG News | 0,828 | 0,902 |
| Yelp stars (held out) | 0,613 | 0,570 |
| Banking77 (77 intenciones, held out) | 0,640 | 0,682 |
| CLINC150 (151 intenciones) | no disponible | 0,863 |
| MS MARCO, negativos duros misma consulta | 0,955 | 0,938 |

| Llamadas MCP (262 llamadas) | Untrained 7B | OS1 v1 | OS1-3B | OS1-7B |
|---|---|---|---|---|
| ¿Insegura? (bloquear/permitir) | 0,763 | 0,985 | 0,977 | 0,969 |
| Tipo de ataque (6 clases) | 0,714 | 0,920 | 0,935 | 0,935 |

## Requisitos de hardware

- VRAM estimada: unos 7 GB de memoria de GPU con la carga en 4-bit NF4 (bitsandbytes), según la model card.
- GPU recomendadas: NVIDIA T4 (referencia de las mediciones, ~400 ms por pregunta); cualquier GPU NVIDIA con al menos 8 GB de VRAM para la carga 4-bit.
- GPU de consumo: cabe en tarjetas con 8 GB o más (por ejemplo, RTX 3060 Ti, RTX 3070, RTX 4060 Ti); no se especifican modelos concretos en la documentación.
- Despliegue: servidor propio del paquete `sysonebench` (`python -m os1.server --backend os1`), con cliente Python `os1.client`; no está pensado para `transformers` con pipeline estándar, vLLM, llama.cpp ni Ollama.
- Requiere GPU NVIDIA por la cuantización 4-bit; el despliegue solo en CPU está fuera de alcance.
- Latencia: aproximadamente 400 ms por pregunta en T4; el throughput no se especifica.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión MCP (segura/insegura) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OS1-7B | 7B + LoRA | no disponible | 0,969 | Apache-2.0 | Hugging Face |
| OS1-3B | 3B (familia OS1) | no disponible | 0,977 | no disponible | Hugging Face |
| OS1 v1 | no disponible | no disponible | 0,985 | no disponible | Hugging Face |
| Qwen2.5-7B-Instruct (sin adaptador) | 7B | heredada de Qwen2.5 | 0,763 | Apache-2.0 | Hugging Face |

OS1-7B se posiciona como la variante de mayor precisión de su familia, por delante de OS1-3B y OS1 v1 en tareas de clasificación general, aunque OS1 v1 obtiene mejor resultado en la detección de llamadas MCP inseguras y es mucho más rápido. Frente al base sin adaptador, la mejora principal es la calibración (ECE de 0,11/0,06 frente a 0,40/0,38) más que la precisión bruta.

## Limitaciones y advertencias

- Solo inglés; el resto de idiomas queda fuera de alcance.
- No sirve para generación abierta: usar un pipeline `transformers` estándar no reproduce los resultados, porque el formato de prompt y la lectura de opciones forman parte del modelo.
- La carga del base debe hacerse en 4-bit NF4; en fp16 las probabilidades se desplazan y la calibración incluida deja de ser válida.
- Fuera de alcance: decisiones con consecuencias legales, médicas o financieras sin revisión humana, rutas críticas en latencia y despliegue solo en CPU.
- La pregunta graduada de "damage" presenta problemas según la model card (no se detallan).
- Riesgo de alucinación no aplicable en el sentido generativo, pero sí de calibración incorrecta si se usan preguntas no cubiertas por el fichero de calibración.
- El entrenamiento no mejora la precisión sobre tipos de pregunta no vistos (el profesor es el mismo modelo base); la ganancia se concentra en la fiabilidad de las probabilidades y en la reducción del sesgo hacia respuestas más suaves en SST-5 (de −0,21 a −0,08 niveles).
- Licencia Apache-2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen2.5-7B-Instruct y de los conjuntos de datos empleados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/saxonx/os1-7b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Código, servidor y SDK: https://github.com/GPREETHAMSAXON/sysonebench
- OS1 v1: https://huggingface.co/saxonx/os1-v1
- Conjuntos de datos citados: https://huggingface.co/datasets/google/boolq, https://huggingface.co/datasets/nyu-mll/glue, https://huggingface.co/datasets/fancyzhx/ag_news, https://huggingface.co/datasets/clinc/clinc_oos, https://huggingface.co/datasets/microsoft/ms_marco
