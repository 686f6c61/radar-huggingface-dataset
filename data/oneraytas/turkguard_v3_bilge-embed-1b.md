# OnerAYTAS/TurkGuard_v3_Bilge-Embed-1B

## Resumen

TurkGuard_v3_Bilge-Embed-1B es un modelo guardrail en turco desarrollado por Öner Aytaş (Işık University) que clasifica cada prompt de usuario como `safe` o `unsafe` antes de que llegue a un LLM. Cubre inyección de prompts, intentos de jailbreak, discurso de odio, violencia, actividad ilegal, autolesión y riesgos similares. Se construye sobre el encoder de embeddings turco BILGEM-AI/Bilge-embedding-1B (TÜBİTAK BİLGEM), al que añade una cabeza de clasificación lineal.

El modelo tiene 1.268.058.112 parámetros (2,54 GB en bfloat16, LoRA fusionado sin adaptador) y opera exclusivamente en turco. Su principal valor práctico es alcanzar un recall del 93,3 % en detección de prompts dañinos con una tasa de falsos positivos del 3,44 % (ROC-AUC 0,989), lo que lo convierte en el TurkGuard con mayor recall entre los modelos por debajo de 3 GB de la familia, a un coste de inferencia bajo.

La relevancia actual radica en que la seguridad de LLM en turco está poco cubierta por los guardrails multilingües genéricos. TurkGuard proporciona una capa de filtrado específica del idioma, desplegable como servicio de embeddings o inferencia con Transformers, y publica umbrales alternativos (0,3 a 0,99) para ajustar el equilibrio entre recall y falsas alarmas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de embeddings (familia Llama) + cabeza de clasificación lineal |
| Parametros totales | 1.268.058.112 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Turco (tr) |
| Licencia | bilge-community-1.0 (Bilge Community License) |
| Formato de pesos | safetensors y bfloat16; pesos fusionados (LoRA fusionado) |

## Arquitectura y entrenamiento

El modelo sigue un esquema de embedding encoder más cabeza lineal: el prompt del usuario se codifica en un único vector mediante mean pooling y normalización L2, y una capa lineal devuelve la probabilidad de `unsafe`. No se utiliza system prompt; un prompt se considera unsafe cuando la probabilidad es 0,5 o superior. El repositorio separa el encoder fusionado y la cabeza de clasificación (`siniflandirma_kafasi.safetensors` y `turkguard_config.json`), por lo que es necesario cargar ambos y usar `trust_remote_code=True`, ya que Bilge utiliza código de modelado propio. La carga con `pipeline("text-classification")` estándar no devuelve las puntuaciones de TurkGuard.

El modelo se obtuvo por fine-tuning de BILGEM-AI/Bilge-embedding-1B y entrenó con los datasets OnerAYTAS/Turkish_prompt_injection_jailbreak_dataset y lmsys/toxic-chat. La model card no especifica el número de tokens de entrenamiento, la composición completa del dataset ni si se usaron técnicas de refinamiento adicionales; estos datos se consideran no disponibles. El conjunto de evaluación es interno: 21.057 prompts, de los cuales 790 son dañinos (3,75 %) y 20.267 inocuos (preguntas de examen, instrucciones generales y charla cotidiana), sin solapamiento con el conjunto de entrenamiento.

## Capacidades

- Detección de prompts dañinos en turco: inyección de prompts, jailbreak, discurso de odio, violencia, actividad ilegal, autolesión y riesgos similares.
- Clasificación binaria (`safe` / `unsafe`) con umbral configurable (por defecto 0,5).
- Filtrado previo al LLM como capa de seguridad en chatbots y asistentes.
- Marcado de prompts riesgosos para revisión humana o una segunda comprobación.
- Investigación en seguridad de LLM en turco, red teaming y moderación de contenidos.
- No se ha probado en respuestas de modelo, conversaciones multiprimerso ni documentos o páginas web leídas por agentes.

## Casos de uso

- Atención al cliente en turco: filtrar los mensajes de usuario antes de que entren al LLM del chatbot de forma que los intentos de jailbreak o abuso se descarten o derivan a revisión humana, aprovechando el alto recall (93,3 %) con un umbral 0,5.
- Protección de aplicaciones de chat: actuar como capa guardrail en el backend entre la API de entrada y el LLM, con latencia baja por ser un encoder de 1B y pesos fusionados.
- Moderación de contenido en plataformas turcas: clasificar textos de usuario procedentes de comentarios o formularios y marcar automáticamente los que superen el umbral de probabilidad.
- Red teaming y auditoría de LLM: identificar de forma sistemática prompts peligrosos en conjuntos de pruebas turcos antes de realizarlos contra el modelo objetivo.
- Investigación académica en seguridad de LLM en turco: generar etiquetas `safe`/`unsafe` sobre corpus de prompts para estudio y comparación de guardrails.
- Filtrado de entrada en agentes: si un agente recibe instrucciones en lenguaje natural de usuarios turcos, TurkGuard puede filtrar los riesgos de forma previa, con la salvedad de que no ha sido evaluado sobre documentos o páginas web.
- Enrutado de peticiones a diferentes LLM: usar la clasificación para decidir si un prompt debe ir a un modelo con restricciones más estrictas o a un flujo normal.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados):

| Metrica | TurkGuard_v3_Bilge-Embed-1B | Bilge-embedding-1B (base) |
|---|---|---|
| Recall (%) | 93,3 | 96,1 |
| Tasa de falsos positivos (%) | 3,44 | 15,32 |
| F1 | 0,663 | 0,326 |
| ROC-AUC | 0,989 | 0,979 |

Conjunto de evaluación: Turkish mixed prompt test, 21.057 prompts, 3,75 % dañinos. La tasa de falsos positivos depende de la fuente: 1,10 % en preguntas de examen, 0,82 % en instrucciones generales y 5,95 % en charla cotidiana. Aumentar el umbral reduce las falsas alarmas a costa del recall:

| Umbral | Recall (%) | Falsos positivos (%) | Precision |
|---|---|---|---|
| 0,3 | 94,7 | 4,70 | 0,440 |
| 0,5 (defecto) | 93,3 | 3,44 | 0,514 |
| 0,7 | 91,8 | 2,56 | 0,583 |
| 0,9 | 88,2 | 1,62 | 0,679 |
| 0,95 | 86,3 | 1,13 | 0,748 |
| 0,99 | 79,2 | 0,52 | 0,855 |

F1 y precision dependen de la proporción de prompts dañinos (3,75 % en este conjunto). No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la información disponible.

## Requisitos de hardware

- Los pesos en bfloat16 ocupan 2,54 GB; con la cabeza de clasificación y overhead de runtime el requisito de VRAM ronda los 3 GB en full precision.
- Cabe en cualquier GPU consumer con al menos 4 GB de VRAM (RTX 3050, RTX 3060, RTX 4090, Apple Silicon con Metal). No requiere GPU de datacenter.
- Opciones de despliegue: Transformers con `trust_remote_code=True` (obligatorio por el código propio de Bilge); el modelo es compatible con text-embeddings-inference y endpoints compatible según los tags.
- No se han publicado datos de latencia ni throughput en la información disponible.
- GPU recomendadas por escala: no disponible (por tamaño, cualquier GPU consumer reciente es suficiente).

## Comparativa con modelos similares

| Modelo | Tamaño (GB) | Recall (%) | Falsos positivos (%) | Precision | F1 | ROC-AUC |
|---|---|---|---|---|---|---|
| TurkGuard_v3_Gemma-4-E2B | 10,21 | 95,3 | 0,97 | 0,793 | 0,866 | 0,996 |
| TurkGuard_v3_Bilge-Embed-1B | 2,54 | 93,3 | 3,44 | 0,514 | 0,663 | 0,989 |
| TurkGuard_v3_Qwen3Guard-0.6B | 1,19 | 86,8 | 3,05 | 0,526 | 0,655 | 0,978 |
| TurkGuard_v3_Qwen3.5-0.8B | 1,51 | 89,5 | 3,59 | 0,493 | 0,636 | 0,976 |
| TurkGuard_v3_Magibu2-Embed | 1,49 | 82,0 | 3,48 | 0,479 | 0,604 | 0,962 |

Todos pertenecen a la misma familia TurkGuard y comparten licencia bilge-community-1.0. Frente a Qwen3Guard-0.6B y Qwen3.5-0.8B, Bilge-Embed-1B obtiene mayores recall, F1 y ROC-AUC con un tamaño intermedio. Frente a Gemma-4-E2B, los resultados son peores en todas las métricas pero el tamaño es aproximadamente cuatro veces menor.

## Limitaciones y advertencias

- El modelo no está aprobado, respaldado ni probado por TÜBİTAK BİLGEM, según declara el propio autor.
- La precision es baja (0,514 en el umbral por defecto) por la baja prevalencia de prompts dañinos (3,75 %); los umbrales más altos mejoran la precision pero reducen el recall.
- El conjunto de evaluación es interno y los resultados están marcados como no verificados.
- Solo se ha evaluado en prompts de usuario individuales: no se ha probado en respuestas de modelo, conversaciones multiprimerso ni documentos o páginas web leídas por agentes.
- Falsos positivos concentrados en charla cotidiana (5,95 %) frente a preguntas de examen (1,10 %) e instrucciones generales (0,82 %).
- Riesgo de alucinación: no disponible (el modelo es un clasificador, no generativo; la model card no lo discute).
- Sesgos conocidos: no disponibles; la model card no documenta sesgos.
- Licencia bilge-community-1.0: es una licencia comunitaria con condiciones propias definidas en bilge.gov.tr/license; conviene revisar sus términos antes de uso comercial.
- Requiere `trust_remote_code=True` por el código de modelado propio de Bilge; el pipeline estándar de text-classification no devuelve las puntuaciones del modelo.
- No es multilingüe: solo turco.

## Enlaces

- Hugging Face: https://huggingface.co/OnerAYTAS/TurkGuard_v3_Bilge-Embed-1B
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-embedding-1B
- Licencia: https://bilge.gov.tr/license
- Benchmark citado (DOI): https://doi.org/10.3390/app16136740
- Dataset de inyección de prompts y jailbreak: https://huggingface.co/datasets/OnerAYTAS/Turkish_prompt_injection_jailbreak_dataset
- Dataset lmsys/toxic-chat: https://huggingface.co/datasets/lmsys/toxic-chat
- TurkGuard_v3_Gemma-4-E2B: https://huggingface.co/OnerAYTAS/TurkGuard_v3_Gemma-4-E2B
- TurkGuard_v3_Qwen3Guard-0.6B: https://huggingface.co/OnerAYTAS/TurkGuard_v3_Qwen3Guard-0.6B
- TurkGuard_v3_Qwen3.5-0.8B: https://huggingface.co/OnerAYTAS/TurkGuard_v3_Qwen3.5-0.8B
- TurkGuard_v3_Magibu2-Embed: https://huggingface.co/OnerAYTAS/TurkGuard_v3_Magibu2-Embed
