# Thox-ai/ThoxMythos-9B

## Resumen

ThoxMythos-9B es una redistribución comunitaria en formato GGUF de un fine-tune sin censura de Qwen/Qwen3.5-9B, identificado en los ficheros como "Qwythos 9B Claude Mythos 5 1M Uncensored Heretic" (Empero AI). El repositorio lo publica Thox-ai (THOX.ai), que declara explícitamente que no ha entrenado los pesos y que no emite ninguna garantía de calidad sobre ellos. Se distribuye con licencia Apache 2.0 y acceso público sin gating.

El modelo tiene 8.953.803.264 parámetros (aproximadamente 9B) y se ofrece únicamente en dos cuantizaciones GGUF: Q4_K_M (6,22 GB) y Q5_K_M (6,62 GB). Está pensado para ejecución local con llama.cpp y Ollama, con despliegue probado en Ollama 0.40.22, y su orientación es "local-first" y "on-device". El único idioma declarado es el inglés.

Su relevancia actual es doble: por un lado, sirve como caso de estudio de redistribución de pesos derivados con comportamiento de rechazo reducido (etiquetas "abliterated" y "minimal-refusal"); por otro, publica una evaluación estandarizada propia (GSM8K, MATH niveles 1-4, ARC-Challenge y function calling) con conjuntos pequeños y semillas fijas, lo que permite contextualizar sus cifras con los márgenes de error declarados por el propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-9B; detalles de la arquitectura base no disponibles en la informacion proporcionada) |
| Parametros totales | 8.953.803.264 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (la cadena de origen menciona "1M" en el nombre del fine-tune, pero no se confirma como ventana de contexto efectiva) |
| Tipos de cuantizacion | GGUF Q4_K_M y Q5_K_M |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp / Ollama) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Qwen/Qwen3.5-9B ni del fine-tune intermedio. Lo que sí se documenta es la cadena de procedencia: un fine-tune completo de Qwen3.5-9B etiquetado como "Qwythos 9B Claude Mythos 5 1M Uncensored Heretic" (Empero AI), del que Thox-ai redistribuye los GGUF Q4_K_M y Q5_K_M. El autor declara explícitamente que no ha entrenado estos pesos y que no forma parte del catálogo ThoxOS ni MeshStack.

No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF, DPO u otras etapas de alineamiento. Las etiquetas "uncensored", "abliterated" y "minimal-refusal" indican que el fine-tune reduce deliberadamente el comportamiento de rechazo respecto al modelo base, pero no se documenta la técnica concreta empleada. Las plantillas de servicio publicadas en el repositorio usan un template ChatML plano que no renderiza llamadas a herramientas.

## Capacidades

- Generación de texto conversacional en inglés, con modo de razonamiento activable ("thinking on" en la evaluación publicada).
- Razonamiento aritmético y matemático de nivel escolar y competición básica (GSM8K, MATH niveles 1-4).
- Razonamiento científico de opción múltiple (ARC-Challenge).
- Function calling nativo a nivel de pesos: la evaluación reporta un 95,9% de llamadas nativas emitidas sobre 146 prompts retenidos, aunque solo un 46,6% de coincidencia exacta con la llamada esperada.
- Discriminación de no-llamada: 100% de acierto al no invocar herramienta cuando ninguna encaja (100 preguntas).
- Comportamiento de rechazo reducido, orientado a revisión de seguridad y evaluación interna.
- Capacidades multilingües: no disponibles; solo se declara inglés.
- Visión y audio: no disponibles.

## Casos de uso

- Evaluación interna de robustez y seguridad: el modelo sirve para probar capas de moderación y filtros propios, ya que su reducido comportamiento de rechazo permite generar contenido que un modelo alineado bloquearía, y así medir la eficacia de las salvaguardas externas antes de producción.
- Investigación sobre alineamiento y abliteration: comparar las respuestas de este fine-tune con las de Qwen3.5-9B original permite estudiar qué capacidades y sesgos se alteran al eliminar el comportamiento de rechazo.
- Despliegue local en estaciones de trabajo: con 6,22-6,62 GB en GGUF, cabe en GPUs de consumo con 8 GB o más y en CPU con RAM suficiente, lo que facilita prototipado sin conexión ni costes de API.
- Generación de datos sintéticos para pruebas: útil para crear corpus de casos límite o prompts adversarios en pipelines de evaluación de sistemas de moderación.
- Asistente conversacional interno en inglés: para entornos controlados donde el operador asume la responsabilidad del filtrado de salida y no hay exposición directa a usuarios finales.
- Razonamiento matemático y científico de nivel medio: adecuado para tareas de resolución de problemas con verificación humana posterior, dado su 56,0% en GSM8K y 48,0% en MATH L1-4.
- Integración en flujos con Ollama: `ollama run Thox-ai/thoxmythos` permite levantar el modelo en minutos para pruebas de integración y demos locales.

## Benchmarks y rendimiento

Evaluación estándar THOX, ejecutada el 2026-12-13 sobre el modelo publicado en Ollama, 150 ítems por conjunto, Ollama 0.40.22, thinking activado, semilla por ítem y prompt de sistema plano. El autor advierte de márgenes de ±4 puntos a 150 ítems y ±7 a 50, y de que la columna base no fue evaluada.

| Test | Base (Qwen3.5-9B) | ThoxMythos-9B |
|---|---|---|
| GSM8K accuracy | no medido | 56,0% |
| MATH L1-4 accuracy | no medido | 48,0% |
| ARC-Challenge accuracy | no medido | 72,7% |
| Tool calls: llamada nativa emitida | no medido | 95,9% |
| Tool calls: coincidencia exacta | no medido | 46,6% |
| No llamada cuando ninguna herramienta encaja | no medido | 100,0% |
| GSM8K mediana de tokens de respuesta | no medido | 400 |
| MATH mediana de tokens de respuesta | no medido | 524 |
| ARC mediana de tokens de respuesta | no medido | 400 |

Desglose por cuantización (según la tabla de tamaños de la model card):

| Size | File | GSM8K | MATH L1-4 | ARC-C | Tool calls (native / exact) |
|---|---|---|---|---|---|
| Q5_K_M | 6,62 GB | 56,0% | 48,0% | 72,7% | 96% / 46,6% |
| Q4_K_M | 6,22 GB | no disponible | no disponible | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada: aproximadamente 6,5-7,5 GB para Q4_K_M y 7-8 GB para Q5_K_M, incluyendo overhead de contexto y caché KV (estimación a partir del tamaño de fichero; no publicada por el autor).
- GPU recomendadas: cualquier GPU con 8 GB o más de VRAM para Q4_K_M; 10-12 GB para Q5_K_M con contexto amplio. Modelos como RTX 3060 Ti, RTX 4060 Ti, RTX 4070, RTX 4080, RTX 4090, A100 y H100 pueden ejecutarlo; las GPU de datacenter no aportan ventaja significativa por el tamaño reducido del modelo.
- Consumer GPU: sí, cabe en GPUs de consumo de gama media con 8 GB o más en Q4_K_M. También puede ejecutarse en CPU con al menos 8-12 GB de RAM, con throughput notablemente menor.
- Opciones de despliegue: Ollama (probado en 0.40.22), llama.cpp; el repositorio es compatible con endpoints según los tags del Hub.
- Latencia y throughput: no disponibles. El autor no publica métricas de velocidad, solo la mediana de tokens de respuesta por tarea (400-524 tokens).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ThoxMythos-9B | ~8,95B | no disponible | Apache 2.0 | GGUF (Q4_K_M, Q5_K_M) | Redistribucion de fine-tune sin censura; sin evaluacion del base |
| Qwen/Qwen3.5-9B (base) | ~9B | no disponible | no disponible en la informacion proporcionada | safetensors y derivados | Modelo original; comportamiento alineado estandar; no evaluado en la tabla THOX |
| Otros fine-tunes "uncensored" de la familia Qwen | variable | variable | variable | GGUF mayoritario | Categoria equivalente; sin datos verificables en la informacion disponible |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que la comparación cuantitativa de rendimiento no es posible.

## Limitaciones y advertencias

- El autor declara explícitamente que no ha entrenado los pesos y no emite ninguna garantía de calidad; es una redistribución comunitaria.
- Comportamiento de rechazo reducido ("uncensored", "abliterated", "minimal-refusal"): no debe desplegarse ante usuarios finales sin una capa de seguridad propia.
- La evaluación se hizo con conjuntos pequeños (150 ítems) y un solo equipo, con márgenes de ±4 a ±7 puntos; las cifras cercanas deben tratarse como empates.
- La columna del modelo base no fue medida, por lo que no hay una referencia directa de cuánto se degrada o mejora respecto a Qwen3.5-9B.
- La coincidencia exacta en function calling es solo del 46,6%, pese al 95,9% de llamadas nativas: el modelo invoca herramientas pero a menudo con argumentos o formato incorrectos.
- Las plantillas de servicio publicadas usan ChatML plano sin renderizado de tool calls, por lo que el function calling no es una característica soportada en los despliegues de THOX.
- Solo se declara inglés; no hay soporte multilingüe documentado.
- Longitud de contexto no confirmada; la cadena "1M" del nombre del fine-tune no debe asumirse como ventana efectiva.
- Riesgo de alucinación y sesgos: no documentados específicamente, pero aplicables por herencia del modelo base y del fine-tune sin alineamiento.
- La licencia Apache 2.0 permite uso comercial, pero el operador asume toda la responsabilidad legal y ética sobre las salidas del modelo.
- El repositorio ocupa 12,8 GB, aunque los ficheros individuales son de 6,22 y 6,62 GB.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/ThoxMythos-9B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Ejecución en Ollama: `ollama run Thox-ai/thoxmythos`
- Imágenes de la model card (badges, stack, accuracy, tools, tokens): disponibles bajo `https://huggingface.co/Thox-ai/ThoxMythos-9B/resolve/main/assets/`
- Paper, blog o repositorio adicionales: no disponibles en la informacion proporcionada.
