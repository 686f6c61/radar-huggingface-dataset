# oahosoh/IWC-Qwen-27B-OW-V3-RP

## Resumen

IWC-Qwen-27B-OW-V3-RP es un artefacto de investigación publicado por Y.Y.N. Li (usuario oahosoh) que explora el *weight-space programming*: la idea de que los pesos congelados de una red preentrenada puedan actuar como operadores computacionales reutilizables capaces de seleccionar una instrucción lógica sin modificar el prompt. El trabajo se construye sobre un experimento controlado con un Qwen de 27B de parámetros, en el que un estado de pesos compartido y congelado (capas L7–L47) consigue 375/432 aciertos de dirección–operando (86,81 %) frente a 56/432 (12,96 %) de una línea base histórica R179 y 64/432 (14,81 %) de un control aleatorio emparejado.

El modelo no es un modelo generativo nuevo ni un ajuste fino convencional: el repositorio contiene pesos y documentación asociados a un experimento de edición de pesos con estado congelado, orientado a la reproducibilidad científica. Los propios autores advierten de que el criterio M3 no está certificado (solo 3/36 grupos de mapeo superan todas las condiciones, frente al umbral preregistrado de 22/36) y que el rendimiento depende del contexto lingüístico, por lo que no debe interpretarse como una mejora de razonamiento general.

Su relevancia actual es metodológica: propone una vía distinta de condicionar el comportamiento de un LLM (mediante estados de pesos instalados por el host) frente al condicionamiento por prompt o por LoRA, y publica el protocolo, las mediciones y un script de verificación en CPU para que terceros puedan auditar las afirmaciones. El tamaño del repositorio es de 1,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen (27B); edición de pesos en espacio de pesos con selector congelado L7 y estado compartido L7–L47 |
| Parametros totales | 27B (según la denominación del modelo base Qwen 27B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (`en` en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (repositorio de 1,1 GB; no se detalla el formato de los ficheros) |

## Arquitectura y entrenamiento

El artefacto se apoya en un modelo Qwen de 27B de parámetros sobre el que se aplica una técnica de *weight-space programming*: en lugar de modificar el prompt o aplicar un adaptador LoRA, el host instala un estado de pesos congelado preseleccionado que condiciona qué instrucción lógica debe ejecutar el modelo. En la ejecución R229, el estado compartido congelado abarca las capas L7–L47 e incluye un componente selector congelado en L7, mientras que las matrices Q/K permanecen congeladas dentro del alcance medido. La única variable que cambia entre comparaciones emparejadas es el estado de pesos escribible designado.

La tarea evaluada consiste en tablas de instrucciones de seis filas con una dirección activa no especificada (`?`); dos estados externos instalados direccionan los ID lógicos 1 y 4, y el modelo debe emitir como token de máxima probabilidad en todo el vocabulario el dígito asociado a esa dirección. El protocolo comprende 36 mapeos generados de forma independiente × 2 órdenes de filas × 2 direcciones × 3 condiciones de contexto en inglés, es decir, 432 decisiones por brazo medido. No se realizaron ajustes en línea ni evaluaciones de gradiente durante la ejecución registrada, y se documentan 14 reinicios exactos. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Selección de dirección lógica condicionada por un estado de pesos congelado instalado externamente, sin cambiar el prompt.
- Producción del operando asociado a la dirección seleccionada como token top de vocabulario completo (criterio de margen estrictamente positivo; los empates fallan).
- Robustez parcial frente a la reordenación de filas (cuando las filas se reordenan, la respuesta persigue la dirección lógica y no la posición física).
- Evaluación bajo tres condiciones de contexto en inglés (U, W y N), con resultados fuertes en U (144/144) y W (143/144) y débiles en N (88/144).
- Capacidades de tool calling, agentes, visión, audio o modo de razonamiento extendido: no disponibles en la información proporcionada.
- Multilingüismo: limitado al inglés según la model card; no se documenta generalización entre idiomas.

## Casos de uso

- Reproducción de experimentos de weight-space programming: el repositorio incluye mediciones descargables (`evidence.json`) y un script de verificación en CPU (`verify.py`), lo que permite a un grupo de investigación auditar las cifras de 375/432 sin infraestructura de GPU.
- Estudio de mecanismos internos de selección de instrucciones: los resultados por capa (selector en L7, estado compartido L7–L47) sirven para diseñar experimentos de interpretabilidad sobre cómo un transformer codifica direcciones lógicas en sus pesos.
- Investigación sobre edición de modelos: comparar la edición de pesos congelados frente a líneas base como R179 y controles aleatorios emparejados permite dimensionar el efecto real de la técnica antes de llevarla a producción.
- Docencia y divulgación técnica: el ejemplo de la tabla de seis filas con dirección activa `?` y dos estados W₁/W₄ ilustra de forma compacta la diferencia entre condicionamiento por prompt y condicionamiento por pesos.
- Referencia metodológica para preregistro: el diseño con umbral fijo (22/36 grupos y tres tests exactos emparejados de una cola con p ≤ 0,05/3) sirve de plantilla para evaluaciones controladas que eviten el sesgo de selección.
- Evaluación de protección de capacidades históricas: el shard A publica márgenes positivos protegidos (208/212 en R179 frente a 207/212 en estado congelado) y KL ≤ 0,05 (274/288 frente a 275/288), útil como protocolo de comprobación de regresiones al editar pesos.
- Base para experimentos de dirección lógica en agentes de tabla: el escenario de tablas de instrucciones con direccionamiento indirecto es análogo a la resolución de referencias en sistemas de despacho, aunque en su estado actual (M3 no certificado) no es apto para despliegue productivo.

## Benchmarks y rendimiento

Resultados de la ejecución R229 (432 decisiones por brazo; criterio de margen positivo en vocabulario completo):

| Condición | U (144) | W (144) | N (144) | Total (432) | Grupos válidos en todo contexto (36) |
|---|---:|---:|---:|---:|---:|
| Estado compartido congelado L7–L47 | 144/144 | 143/144 | 88/144 | 375/432 (86,81 %) | 3/36 |
| Línea base R179 | 31/144 | 12/144 | 13/144 | 56/432 (12,96 %) | 0/36 |
| Control aleatorio emparejado | 34/144 | 19/144 | 11/144 | 64/432 (14,81 %) | 0/36 |
| Dirección incorrecta (derivada) | 0/144 | 0/144 | 0/144 | 0/432 (0 %) | 0/36 |

Protección histórica (shard A; el shard B no se ejecutó):

| Métrica | R179 | Estado congelado compartido |
|---|---:|---:|
| Márgenes positivos protegidos | 208/212 | 207/212 |
| KL ≤ 0,05 | 274/288 | 275/288 |
| Filas «keep» | 60/60 | 60/60 |
| Todos los márgenes positivos | 310/384 | 303/384 |

Puertas científicas: M3-Core **FAIL** (3/36 frente a ≥ 22/36 requeridos; p = 0,125 en cada comparación). El shard A de protección histórica no se superó y el shard B no se ejecutó. R231 cargó estados congelados pero se detuvo antes del diagnóstico por límite de tiempo. No hay datos de MMLU, HumanEval, GSM8K ni de otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el modelo base es de 27B parámetros y el repositorio ocupa 1,1 GB, lo que sugiere que no se distribuyen pesos completos en el repositorio.
- GPU recomendadas: no disponibles; no se documenta ningún entorno de ejecución.
- Cabe en GPU de consumo: no disponible; no se especifican requisitos ni cuantizaciones.
- Opciones de despliegue: no se documentan (vLLM, llama.cpp, Ollama, TGI no aparecen en la model card). Sí se menciona un script de verificación ejecutable en CPU para las mediciones.
- Latencia y throughput: no disponibles. La model card señala únicamente que R231 se detuvo antes del diagnóstico por límite de tiempo presupuestario.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Resultado en la tarea medida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IWC-Qwen-27B-OW-V3-RP | 27B (base Qwen) | no disponible | 375/432 (86,81 %) en R229 | Apache 2.0 | Hugging Face, espacio interactivo y script de verificación |
| Línea base histórica R179 | no disponible | no disponible | 56/432 (12,96 %) | no disponible | Solo como referencia interna del experimento |
| Control aleatorio emparejado | no disponible | no disponible | 64/432 (14,81 %) | no disponible | Solo como referencia interna del experimento |

No se han proporcionado datos de modelos comparables de terceros (por ejemplo, Qwen base sin edición, LoRA o condicionamiento por prompt) en la información disponible, por lo que no es posible establecer una comparativa externa con cifras verificables.

## Limitaciones y advertencias

- M3 **no está certificado**: solo 3 de 36 grupos de mapeo superan todas las condiciones, muy por debajo del umbral preregistrado de 22/36. Los resultados agregados no deben presentarse como certificación.
- El rendimiento depende del contexto lingüístico: en la condición N el acierto cae a 88/144, frente a 144/144 en U y 143/144 en W. No se sostiene una interpretación de invariancia universal al contexto.
- La protección histórica es incompleta: el shard A no se superó, el shard B no se ejecutó y no se demuestra la preservación de todas las capacidades del modelo base.
- El experimento no establece programas arbitrarios, HALT general, enrutamiento autónomo, composición arbitraria de operadores ni inteligencia general; tampoco reclama certificación M4 ni invariancia semántica universal.
- Los resultados son decisiones dirección–operando, no puntuaciones de ejecución completa de programas.
- La comparación con dirección incorrecta reutiliza el otro *forward* registrado del mismo prompt y no constituye un cuarto brazo medido independiente.
- El cambio de orden de filas constituye un renderizado distinto del prompt, no una comparación solo de pesos.
- No hay evidencia de generalización a otros idiomas distintos del inglés.
- Riesgo de alucinación y sesgos conocidos: no disponibles en la información proporcionada.
- No debe desplegarse en producción como sustituto de un modelo de razonamiento general, dado el estado de investigación y la advertencia explícita de los autores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oahosoh/IWC-Qwen-27B-OW-V3-RP
- Espacio interactivo de evidencia: https://huggingface.co/spaces/oahosoh/iwc-qwen-27b-ow-v3-m3-preview
- Mediciones descargables (`evidence.json`): https://oahosoh-iwc-qwen-27b-ow-v3-m3-preview.static.hf.space/evidence.json
- Script de verificación en CPU (`verify.py`): https://oahosoh-iwc-qwen-27b-ow-v3-m3-preview.static.hf.space/verify.py
- Paper, blog o repositorio adicional: no disponible en la información proporcionada.
