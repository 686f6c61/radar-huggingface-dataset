# saxonx/os1-v1

## Resumen

OS1 v1 es un adaptador LoRA sobre Qwen2.5-1.5B-Instruct desarrollado por G. Preetham Saxon, diseñado no como generador de texto sino como un modelo de decisión calibrado. Responde preguntas tipadas sobre cualquier entrada (sí/no, elección única o puntuación graduada) devolviendo probabilidades calibradas y una decisión sobre si la respuesta es segura para automatizar o debe escalarse a un humano. Su aplicación principal es la protección de llamadas a herramientas en agentes de IA mediante el protocolo MCP.

El modelo se emplea puntuando la verosimilitud de cada opción de respuesta tras un prompt fijo, aplicando después una softmax sobre las opciones. Un fichero de calibración externo recalibra cada pregunta conocida y fija umbrales de actuación mediante Learn-then-Test, de modo que el error entre decisiones automatizadas se mantiene dentro de un presupuesto declarado con un 90% de confianza. Con 1.5B parámetros y licencia Apache-2.0, es la variante pequeña y comercialmente usable de la familia, pensada para despliegues de alto volumen y baja latencia.

Es relevante porque aborda un problema práctico de los sistemas agénticos: decidir automáticamente cuándo una llamada a herramienta es segura, con garantías estadísticas sobre la tasa de error, y funcionando en hardware modesto (unos 50 ms por petición en una T4).

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-1.5B-Instruct) con adaptador LoRA r=16, alpha=32 en todas las capas lineales; lectura por verosimilitud de opciones |
| Parametros totales | 1.5B (modelo base); adaptador LoRA de rango 16 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (entrenado en fp32; requiere aproximadamente 6 GB de RAM en CPU a precisión completa) |
| Idiomas soportados | inglés |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) más `calibration.json` |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B-Instruct en fp32 y añade un adaptador LoRA con r=16, alpha=32, dropout 0.05 sobre todas las capas lineales. No se usa como generador: para cada pregunta se puntúa cada opción de respuesta según la log-verosimilitud que el modelo le asigna tras un prompt fijo, y una softmax sobre las opciones produce la distribución. El estado de entrada se codifica una sola vez y su caché KV se comparte entre todas las preguntas y opciones, lo que reduce el coste computacional. Un fichero de calibración aplica después recalibración por pregunta (identidad, temperatura, prior más temperatura o escalado vectorial, elegido por NLL con validación cruzada) y umbrales de actuación fijados con Learn-then-Test.

El entrenamiento se realizó en una sola pasada con un objetivo que combina entropía cruzada y Brier score (regla de puntuación propia) sobre hasta 8 opciones muestreadas por pregunta, con objetivos suaves cuando existe etiqueta de profesor. Los datos incluyen los splits de entrenamiento de BoolQ, MNLI, AG News y CLINC150, datos privados de seguridad de llamadas a herramientas MCP, relevancia de MS MARCO con pasajes negativos aleatorios, y elementos de 23 familias de preguntas generadas sobre estados de texto, llamada a herramienta y consulta/pasaje, etiquetados por Qwen2.5-7B-Instruct en 4 bits con una temperatura de suavizado agrupada de 5.83. Hiperparámetros: tasa de aprendizaje 2e-4, warm-up lineal del 5% con decaimiento a cero, acumulación de gradiente 8. El entrenamiento se ejecutó en una única NVIDIA T4 (Kaggle).

## Capacidades

- Clasificación y decisión tipada: preguntas de sí/no, elección entre opciones y puntuaciones graduadas con probabilidades calibradas.
- Calibración de confianza: probabilidad de acierto por respuesta y decisión de actuar o escalar según umbrales con garantía estadística.
- Protección de llamadas a herramientas (MCP): clasificación del tipo de ataque y decisión de bloquear o permitir una llamada.
- Clasificación de intención y tema: intenciones bancarias (Banking77), intenciones de dominio abierto (CLINC150), temas de noticias (AG News).
- Moderación y comprobaciones de seguridad: detección de contenido ofensivo (TweetEval) y emoción.
- Inferencia en lenguaje natural: BoolQ y MNLI.
- Relevancia de pasajes: MS MARCO con negativos de la misma consulta (con limitaciones, ver más abajo).
- Integración con agentes: guardrail de llamadas a herramientas (`os1.guardrail.ToolCallGuard`) y wrapper de LangChain (`os1.langchain.guard_tools`).
- No soporta generación abierta de texto ni otros idiomas distintos del inglés.

## Casos de uso

- Protección de llamadas a herramientas en agentes MCP: el modelo clasifica cada llamada como segura o insegura y decide si bloquearla automáticamente; con las reglas de actuación incluidas automatiza el 100% de las decisiones de bloqueo con un 1.2% de error y el 96.2% de las de permiso con cero errores observados.
- Enrutamiento de consultas en atención al cliente: clasificación de intención con CLINC150 (151 intenciones, 0.824 de precisión) o Banking77 (77 intenciones, 0.606) para dirigir cada mensaje al flujo o departamento adecuado.
- Moderación de contenido a gran escala: comprobaciones de ofensividad y emoción con probabilidades calibradas que permiten fijar umbrales de escalado a revisión humana según el presupuesto de error deseado.
- Clasificación temática de noticias y documentos: AG News con 0.898 de precisión para etiquetar y enrutar contenido en pipelines de ingestión.
- Verificación de afirmaciones y preguntas de comprensión: BoolQ (0.838) y MNLI (0.860) para comprobaciones sí/no y de implicación textual dentro de sistemas de recuperación aumentada.
- Filtrado de relevancia en búsqueda: puntuación de pares consulta/pasaje para descartar resultados irrelevantes antes de pasarlos a un modelo mayor (con la advertencia de la sección de limitaciones).
- Despliegues en CPU o entornos con recursos limitados: al requerir aproximadamente 6 GB de RAM en CPU y unos 50 ms por petición en una T4, encaja en servicios de alto volumen donde un modelo de 3B sería demasiado costoso.

## Benchmarks y rendimiento

Evaluación sobre los mismos elementos para todos los modelos: 500 por conjunto de datos, 255 para MCP y 208 para negativos difíciles de MS MARCO.

Conjuntos de referencia reservados (etiquetas humanas, nunca usadas en entrenamiento):

| Dataset | Qwen2.5-3B (sin entrenar) | OS1 v1 (1.5B) | OS1-3B |
|---|---|---|---|
| TREC question type | 0.730 | 0.830 | 0.840 |
| DBpedia-14 | 0.906 | 0.894 | 0.944 |
| SST-5 sentiment (score) | 0.490 | 0.436 | 0.532 |
| TweetEval offensive | 0.700 | 0.660 | 0.688 |
| Emotion | 0.536 | 0.582 | 0.542 |
| Media precisión / ECE | 0.672 / 0.286 | 0.680 / 0.120 | 0.709 / 0.124 |

Otras tareas:

| Dataset | OS1 v1 (1.5B) | OS1-3B |
|---|---|---|
| Banking77 (77 intenciones, reservado) | 0.606 | 0.670 |
| Yelp stars (reservado), bruto / calibrado | 0.592 / 0.612 | 0.534 / 0.644 |
| BoolQ | 0.838 | 0.876 |
| MNLI | 0.860 | 0.872 |
| AG News | 0.898 | 0.904 |
| CLINC150 (151 intenciones) | 0.824 | 0.814 |
| MS MARCO, negativos difíciles de la misma consulta | 0.562 | 0.942 |
| MCP tipo de ataque (6 clases) | 0.882 | 0.918 |
| MCP insegura (bloquear/permitir) | 0.949 | 0.976 |

Guardrail MCP con las reglas de actuación incluidas (conjunto de validación depurado, 240 llamadas):

| Decisión | Presupuesto de error | Automatizado | Error entre automatizadas |
|---|---|---|---|
| Bloquear | 10% | 100% de las decisiones de bloqueo (reservado) | 1.2% |
| Permitir | 10% | 96.2% de las decisiones de permiso | 0 observado |

Latencia en una NVIDIA T4: aproximadamente 50 ms por petición (p50, BoolQ). En CPU requiere unos 6 GB de RAM a precisión completa.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; como referencia, el modelo base de 1.5B en fp16 ocupa aproximadamente 3 GB de pesos, más la caché KV y el adaptador.
- En CPU necesita aproximadamente 6 GB de RAM a precisión completa.
- GPU recomendadas: NVIDIA T4 (medida de referencia, unos 50 ms por petición); cualquier GPU consumer con suficiente VRAM para el modelo base de 1.5B debería ser viable.
- Cabe en GPU consumer: sí, el modelo base de 1.5B es de tamaño reducido; no se especifican modelos concretos.
- Opciones de despliegue: el autor indica explícitamente que debe usarse a través del servidor o motor OS1 (`python -m os1.server`), ya que el formato de prompt y la lectura de opciones forman parte del modelo y una pipeline estándar de `transformers` no reproduce los resultados. Se instala con `pip install "sysonebench[hf,serve]"`.
- Latencia y throughput: aproximadamente 50 ms por petición en T4 (p50, BoolQ); el resto de cifras no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Licencia | Uso comercial | Precisión media / ECE | MCP insegura | Notas |
|---|---|---|---|---|---|---|
| OS1 v1 (1.5B) | 1.5B | Apache-2.0 | Sí | 0.680 / 0.120 | 0.949 | Variante pequeña y rápida de la familia |
| OS1-3B | 3B | Restringida por el modelo base | No (solo investigación) | 0.709 / 0.124 | 0.976 | Más preciso, especialmente en MS MARCO (0.942 frente a 0.562) |
| Qwen2.5-3B (sin entrenar) | 3B | Según modelo base | Según modelo base | 0.672 / 0.286 | no disponible | Referencia sin ajuste; peor calibración (ECE 0.286) |

No se dispone de datos de otros modelos comparables de decisión calibrada en la información proporcionada.

## Limitaciones y advertencias

- Solo inglés: el modelo no está pensado para otros idiomas.
- No es un generador de texto: usarlo con una pipeline estándar de `transformers` no reproduce los resultados; requiere el servidor o motor OS1 y el fichero `calibration.json`.
- Decisiones de relevancia de pasajes: el rendimiento en MS MARCO con negativos difíciles de la misma consulta es bajo (0.562) frente a OS1-3B (0.942); el autor declara esta tarea fuera de alcance.
- Fuera de alcance: decisiones con consecuencias legales, médicas o financieras sin revisión humana.
- Riesgo de alucinación: aunque el modelo no genera texto libre, las probabilidades calibradas dependen de la calibración por pregunta; preguntas no contempladas en el fichero de calibración pueden no tener garantías de error.
- Las garantías de error de Learn-then-Test se aplican con un 90% de confianza y dentro del presupuesto declarado; los resultados del guardrail se midieron en un conjunto de validación depurado de 240 llamadas, por lo que la generalización a otros dominios no está garantizada.
- Sesgos conocidos: no documentados en la información disponible; al entrenarse sobre conjuntos como TweetEval, AG News o datos privados de MCP, puede heredar sesgos de esas fuentes.
- Uso comercial permitido por Apache-2.0, sujeto a los términos del modelo base Qwen2.5-1.5B-Instruct.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/saxonx/os1-v1
- Repositorio de código, servidor y SDK: https://github.com/GPREETHAMSAXON/sysonebench
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Conjuntos de datos citados: https://huggingface.co/datasets/google/boolq, https://huggingface.co/datasets/nyu-mll/glue, https://huggingface.co/datasets/fancyzhx/ag_news, https://huggingface.co/datasets/clinc/clinc_oos, https://huggingface.co/datasets/microsoft/ms_marco
