# sthanika-ai/Sieve-31B-v4

## Resumen

Sieve-31B-v4 es un modelo de decisión de la familia Sieve, desarrollado por Sthānika AI. No es un modelo generativo al uso: recibe un estado (texto o JSON) y una lista de preguntas tipadas, y devuelve una probabilidad calibrada para cada opción de cada pregunta. Lee el estado una sola vez, puntúa las opciones directamente y nunca genera texto. Se apoya en `google/gemma-4-31B-it` (revisión `842da37`) mediante un fine-tune completo seguido de una etapa de mejora con LoRA de rango 32 fusionada en los pesos densos.

La innovación principal es que, al no generar texto, el modelo puede usar atención bidireccional en sus 10 capas de atención global (las otras 50 capas de ventana deslizante de 1.024 tokens permanecen causales). Además, todas las preguntas de una petición comparten una única lectura del estado, lo que reduce el coste cuando se hacen muchas preguntas sobre el mismo documento. La salida se obtiene leyendo los logits de la capa de salida del propio modelo en las etiquetas de opción (A, B, …, hasta 255 opciones), con un softmax a temperatura calibrada.

Con 31.273.086.512 parámetros (29,29B entrenados en la etapa 1) y pesos bf16 de 58,3 GiB, Sieve-31B-v4 se posiciona como una alternativa a los clasificadores y evaluadores LLM tradicionales para tareas de decisión múltiple, scoring ordinal y verificación binaria, con una licencia Apache 2.0 que permite uso comercial. Declara una puntuación de 72,01 en el Decision Index 0.3 (índice propio corregido por azar sobre 37 benchmarks).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso basado en Gemma-4 (60 capas decoder: 10 de atención global bidireccional + 50 de ventana deslizante causal de 1.024 tokens) |
| Parametros totales | 31.273.086.512 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no declarada explícitamente; entrenado con prompts de hasta 16.384 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (13 shards bf16) + `head.pt` con la política de lectura, regla de atención, política de serving y temperaturas |

## Arquitectura y entrenamiento

Sieve-31B-v4 parte de `google/gemma-4-31B-it` y se entrena en dos etapas. La primera es un fine-tune completo de todas las proyecciones lineales de las 60 capas decoder (29,29B parámetros), ejecutado dos veces y promediado, y después mezclado con el backbone original. La segunda etapa aplica un LoRA de rango 32 orientado a mejorar el rendimiento, que se fusiona en los pesos densos; el checkpoint publicado no requiere adaptador. Los embeddings de tokens (atados a la capa de salida) y todas las normas se mantienen del backbone.

La innovación arquitectónica clave es la atención bidireccional en las 10 capas de atención global. Como el modelo no genera texto, cada token puede atender a todos los demás tokens del bloque, antes y después, de modo que el estado se lee a la luz de la pregunta y sus opciones. En peticiones con varias preguntas, el bloque compartido (turno de sistema, lista de preguntas y estado) atiende solo a sí mismo, y cada bloque de pregunta atiende al compartido y a sí mismo, sin que las preguntas vean las opciones de las demás. Las 50 capas de ventana deslizante siguen siendo causales. `sieve` reutiliza las claves y valores del bloque compartido cuando este tiene 2.048 tokens o más, con resultado idéntico al cálculo por pregunta.

El prompt usa la plantilla de chat de Gemma con el modo de razonamiento desactivado. En cada slot `Answer: (` se calcula un softmax sobre los logits de las etiquetas de opción con una temperatura global de 1,167 y 22 temperaturas por categoría de pregunta (entre 0,850 y 1,333). Las preguntas `choice` con opciones reordenables se leen dos veces (orden original y rotado a la mitad) y se promedian los vectores de log-probabilidad para cancelar el sesgo de posición de etiqueta.

## Capacidades

- Clasificación de opción múltiple tipada (`choice`): devuelve la clave más probable, una confianza y una probabilidad por clave, con entre 2 y 255 opciones.
- Decisión binaria (`noul`): devuelve P(yes) para preguntas de sí/no.
- Evaluación ordinal (`score`): devuelve el nivel esperado, una confianza y una probabilidad por nivel, con listas ordenadas de 2 a 10 niveles.
- Calibración de probabilidades mediante temperaturas globales y por categoría de pregunta.
- Lectura compartida del estado entre múltiples preguntas de una misma petición, con reutilización de claves y valores.
- Cancelación del sesgo de posición mediante doble lectura con rotación de opciones.
- Procesamiento de entradas de texto y JSON como estado.
- No genera texto, no trunca opciones, no descarta ni reordena opciones y no ajusta prompts por benchmark.
- Capacidades multilingües limitadas al inglés.
- No soporta tool calling, agentes ni razonamiento multi-paso en el sentido generativo habitual.

## Casos de uso

- Moderación de contenido con criterios múltiples: se pasa el texto a evaluar como estado y una batería de preguntas `choice` o `noul` (¿es spam?, ¿es ofensivo?, ¿qué categoría de riesgo aplica?), obteniendo probabilidades calibradas en una sola pasada sobre el documento.
- Enrutado de tickets de soporte: se envía el ticket como estado y una pregunta `choice` con las categorías del equipo o los equipos destino, y se usa la probabilidad por clave para decidir la asignación o escalar a revisión humana cuando la confianza es baja.
- Evaluación automática de respuestas de LLM (LLM-as-judge): se da el par pregunta/respuesta como estado y una pregunta `score` de 2 a 10 niveles para puntuar calidad, corrección o utilidad, con calibración que permite fijar umbrales.
- Verificación de hechos y consistencia: se pasa un fragmento de documento y una afirmación como estado, y una pregunta `noul` para obtener P(consistente), útil en pipelines de control de calidad documental.
- Extracción de decisiones en formularios y JSON estructurados: se envía el JSON como estado y preguntas `choice` sobre campos discretos (tipo de contrato, categoría fiscal, nivel de urgencia), aprovechando que el modelo acepta JSON como entrada.
- Clasificación de documentos legales o financieros: con prompts de hasta 16.384 tokens, se puede analizar un contrato o informe completo y hacer varias preguntas `choice` sobre cláusulas o riesgos compartiendo una única lectura del estado.
- Encuestas y anotación asistida: se presenta una respuesta abierta como estado y preguntas `score` para codificar actitudes o sentimiento en escalas ordinales, con distribución de probabilidad por nivel para medir incertidumbre de anotación.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index; no verificados de forma independiente ni presentes aún en el leaderboard.

| Benchmark | Metrica | Valor | Verificado |
|---|---|---|---|
| Decision Index 0.3 public suite (140.178 peticiones puntuadas; media de 37 benchmarks) | Decision Index 0.3, índice público corregido por azar | 72,01 | No |

No se han publicado en la información disponible resultados desglosados por benchmark individual (MMLU, HumanEval, GSM8K u otros) ni comparaciones directas con modelos de referencia.

## Requisitos de hardware

- Pesos en bf16: 58,3 GiB, por lo que no cabe en GPUs de consumo de 24 GB ni de 48 GB.
- GPU recomendadas: una A100 80 GB o H100 80 GB para servir el modelo completo en una sola tarjeta; también válido en H200.
- `sieve` 0.5.2 permite repartir las capas entre varias GPU, de modo que es viable en configuraciones multi-GPU con GPUs de 24 GB o 48 GB (por ejemplo, varias RTX 4090 o L40S), a costa de mayor latencia por comunicación entre dispositivos.
- No cabe en GPU de consumo individual; requiere al menos dos RTX 4090 (48 GB combinados) para una configuración ajustada, o más para margen de activaciones.
- Opciones de despliegue: el paquete `sieve-decisions[serve]` desde el repositorio de GitHub, con dependencias probadas (torch 2.8.0). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La reutilización de claves y valores del bloque compartido reduce el coste en peticiones con muchas preguntas sobre el mismo estado, pero no se publican cifras.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de rendimiento ni de especificaciones de modelos comparables de la misma categoría (modelos de decisión con salida calibrada). La siguiente tabla recoge únicamente lo conocido del modelo frente a alternativas genéricas de razonamiento, sin datos de benchmark comparables.

| Modelo | Parametros | Contexto | Tipo de salida | Licencia |
|---|---|---|---|---|
| Sieve-31B-v4 | 31,27B | hasta 16.384 tokens en entrenamiento | Probabilidades calibradas por opción, sin generación | apache-2.0 |
| google/gemma-4-31B-it (backbone) | ~31B | no disponible | Generación de texto | Gemma (términos propios) |
| LLM generativo como juez (p. ej. modelos de 30B) | ~30B | variable | Texto libre, requiere parseo | variable |

Comparativa detallada con modelos de la misma tarea: no disponible.

## Limitaciones y advertencias

- Solo soporta inglés; no se declaran capacidades multilingües.
- El modelo no genera texto, por lo que no sirve para tareas generativas, resumen, traducción ni diálogo abierto.
- El Decision Index de 72,01 es una puntuación declarada por el autor, no verificada de forma independiente y no publicada aún en el leaderboard.
- Las preguntas de tipo `score` no formaron parte del entrenamiento (solo `choice` y `noul`), por lo que su calibración puede ser menos fiable que la de los tipos entrenados.
- La calibración depende de las temperaturas registradas en `head.pt`; modificar la política de lectura o el prompt puede degradar las probabilidades.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de calibración errónea: una probabilidad alta no garantiza corrección fuera de la distribución de entrenamiento.
- No se documentan sesgos específicos; al heredar el backbone Gemma-4, puede arrastrar sesgos presentes en sus datos de preentrenamiento.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar los términos del modelo base Gemma-4 para el uso de pesos derivados.
- Requiere hardware de gama alta (58,3 GiB en bf16); el despliegue en una sola GPU exige 80 GB.
- El ecosistema de serving es propio (`sieve`); no hay soporte documentado en vLLM, llama.cpp, Ollama ni TGI, lo que limita la integración con infraestructura estándar.
- El límite de contexto no está declarado explícitamente; los prompts de más de 16.384 tokens quedan fuera de lo entrenado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sthanika-ai/Sieve-31B-v4
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Repositorio de código: https://github.com/sthanika-ai/Sieve
- Colección de la familia Sieve: https://huggingface.co/collections/sthanika-ai/sieve-6abb93a61dd495f69811c586
- Sitio de Sthānika AI: https://sthanika.ai/
- Sitio de Sieve: https://sieve.one/
