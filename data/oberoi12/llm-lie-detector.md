# oberoi12/llm-lie-detector

## Resumen

LLM Lie Detector es un conjunto de sondas (probes) lineales de 0,7 MB que leen los estados ocultos de Qwen3.5-4B para estimar, capa a capa, la probabilidad de que la respuesta generada sea inventada. No es un modelo de chat: es un adaptador de interpretabilidad que se acopla al modelo base y devuelve una puntuación de riesgo antes de que se escriba la primera palabra del token de respuesta, además de puntuar cada pieza de palabra individualmente.

Lo desarrolla Ratish Oberoi (usuario `oberoi12` en Hugging Face) y se publica bajo licencia Apache 2.0. Su relevancia radica en que aborda la detección de alucinaciones mediante probing de estados internos en lugar de depender únicamente de señales de entropía o probabilidad del modelo, con una mejora medida de entre +0,012 y +0,037 de AUROC sobre la mejor señal simple en cuatro conjuntos de evaluación.

El repositorio tiene un tamaño de 0,0 GB (solo contiene los archivos `.npz` de las sondas) y no incluye el código de ejecución, que reside en un repositorio de GitHub externo. El modelo está pensado exclusivamente para preguntas factuales cortas en inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sondas lineales (regresiones logísticas) sobre los estados ocultos de Qwen3.5-4B; no es un transformer propio |
| Parametros totales | No disponible (las sondas ocupan 0,7 MB; los parámetros del modelo base no se indican en la información proporcionada) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Archivos NumPy `.npz` (`probes/demo_probe.npz`, `probes/demo_claim.npz`), cargables sin pickle |

## Arquitectura y entrenamiento

El sistema no es un modelo generativo sino un conjunto de sondas de interpretabilidad: una regresión logística por capa que lee los estados ocultos de Qwen3.5-4B (revisión `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a`) y produce dos tipos de señal: una puntuación de riesgo por pieza de palabra y una puntuación temprana (early warning) calculada antes de generar el primer token. Las sondas cubren desde la capa 6 hasta la capa 32 del modelo base.

El entrenamiento se realizó sobre estados ocultos extraídos de 14.712 respuestas etiquetadas, con 2.573 respuestas adicionales reservadas para test. Las preguntas provienen de Natural Questions (NQ-Open), PopQA, Mintaka y SimpleQA Verified. Las etiquetas se generaron de forma automática y, según el autor, no han sido verificadas por una persona. La puntuación final es una segunda versión del diseño, creada después de que la primera no alcanzara el objetivo, y se evaluó sobre las mismas preguntas.

## Capacidades

- Detección temprana de riesgo de alucinación: emite una puntuación antes de que se escriba la primera palabra, en aproximadamente 0,15 segundos sobre una RTX 5090.
- Puntuación por pieza de palabra: señala qué fragmento concreto de la respuesta conviene poner en duda.
- Escaneo por capas: muestra en qué capas de la red (de la 6 a la 32) se puede leer la señal de riesgo.
- Búsqueda de respaldo: cuando el riesgo es alto, busca en fuentes públicas y responde solo con lo que encuentra.
- No es un modelo de chat ni genera texto por sí mismo; requiere Qwen3.5-4B como modelo base.
- No soporta tool calling, agentes, visión, audio ni razonamiento multi-paso como capacidades propias.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Verificación de respuestas factuales en pipelines RAG: antes de mostrar al usuario la respuesta generada por Qwen3.5-4B, se consulta la sonda de riesgo temprano y, si supera el umbral, se activa la búsqueda de respaldo o se marca la respuesta como dudosa.
- Sistemas de atención al cliente con control de calidad: la puntuación por pieza de palabra permite resaltar los fragmentos concretos de una respuesta que probablemente contienen datos inventados (nombres, cifras, referencias), facilitando la revisión humana.
- Investigación en interpretabilidad: las sondas por capa (6 a 32) permiten estudiar en qué profundidad de la red se manifiesta la señal de incertidumbre y comparar con métricas de entropía o probabilidad.
- Evaluación de fiabilidad de asistentes basados en Qwen3.5-4B: el sistema puede integrarse en baterías de test para medir la tasa de alucinación de un despliegue concreto sobre dominios factuales en inglés.
- Enrutado de consultas en producción: las preguntas con riesgo bajo pueden responderse directamente, mientras que las de riesgo alto se derivan a un flujo de verificación con fuentes externas, reduciendo el coste de revisión manual.
- Análisis de dominios técnicos: el autor reporta una prueba con 42 preguntas técnicas propias en la que las respuestas correctas pasaron de 29 a 38 tras activar la búsqueda de respaldo, sin respuestas correctas que se rompieran.
- Monitorización de deriva en despliegues: al ser un adaptador ligero (0,7 MB) sobre un modelo fijo, puede ejecutarse en paralelo a la inferencia para registrar la distribución de puntuaciones de riesgo a lo largo del tiempo.

## Benchmarks y rendimiento

Resultados de detección de respuestas incorrectas frente a correctas, medidos como AUROC (0,5 equivale a azar, 1,0 es perfecto). "Unseen" indica que el conjunto completo se excluyó del entrenamiento.

| Test | Mejor señal simple | Esta sonda | Ganancia (IC 95%) | Objetivo |
|---|---:|---:|---:|---:|
| Preguntas nuevas | 0,874 | 0,910 | +0,037 (0,028 a 0,046) | cumplido |
| Natural Questions, unseen | 0,845 | 0,873 | +0,028 (0,020 a 0,036) | cumplido |
| Mintaka, unseen | 0,840 | 0,870 | +0,030 (0,022 a 0,039) | cumplido |
| PopQA, unseen | 0,908 | 0,920 | +0,012 (0,007 a 0,017) | no cumplido |

En preguntas nuevas, el 73 % de las respuestas incorrectas se marcan en rojo, junto con el 9 % de las correctas.

Resultados de la prueba de búsqueda de respaldo:

| Prueba de búsqueda | Antes | Después | Corregidas | Rota |
|---|---:|---:|---:|---:|
| 200 preguntas generales | 33,0 % | 44,0 % | 22 | 0 |
| 42 preguntas técnicas propias | 29 correctas | 38 correctas | 9 | 0 |

## Requisitos de hardware

- GPU NVIDIA con PyTorch compilado para CUDA; el autor indica que solo se ha probado en una RTX 5090.
- El tiempo de advertencia temprana reportado es de aproximadamente 0,15 segundos en RTX 5090.
- VRAM estimada: no disponible en la información proporcionada (depende del modelo base Qwen3.5-4B, no de las sondas, que ocupan 0,7 MB).
- GPU recomendadas: no disponible; el único hardware citado es RTX 5090.
- Compatibilidad con GPU de consumo: no confirmada más allá de la RTX 5090.
- Opciones de despliegue: el proyecto se ejecuta mediante el repositorio de GitHub (`python ask.py "..." --rescue`), que incluye los pesos; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: solo se indica el tiempo de advertencia temprana (0,15 s en RTX 5090); no hay datos de throughput.

## Comparativa con modelos similares

No se han publicado comparativas con otros sistemas de detección de alucinaciones en la información disponible. La única referencia comparativa interna son las señales simples de entropía y probabilidad del propio modelo base, frente a las cuales la sonda obtiene las ganancias de AUROC indicadas en la sección de benchmarks.

| Sistema | Tipo | Modelo base | Licencia | Disponibilidad |
|---|---|---|---|---|
| LLM Lie Detector | Sondas lineales sobre estados ocultos | Qwen3.5-4B | Apache 2.0 | Hugging Face + GitHub |
| Señal de entropía del modelo | Métrica de incertidumbre | Cualquiera | No aplica | Integrada en el modelo |
| Señal de probabilidad del modelo | Métrica de confianza | Cualquiera | No aplica | Integrada en el modelo |

## Limitaciones y advertencias

- Funciona únicamente con la versión exacta de Qwen3.5-4B indicada (revisión `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a`); no puede inspeccionar ChatGPT, Claude ni otros modelos.
- Diseñado para preguntas factuales cortas en inglés; respuestas largas, opiniones, matemáticas, código y otros idiomas no están probados.
- Las etiquetas de entrenamiento se generaron automáticamente y no han sido verificadas por una persona.
- Las puntuaciones pueden ser ligeramente optimistas: la puntuación final es una segunda versión diseñada después de que la primera no alcanzara el objetivo y se evaluó sobre las mismas preguntas.
- La calibración numérica no es fiable en tipos de pregunta desconocidos; el autor recomienda leer el riesgo como bajo, medio o alto.
- "Fuente encontrada" no implica "verdadero": de 37 respuestas con fuente en la prueba general, 24 eran correctas, 9 incorrectas y 4 poco claras.
- No debe usarse para decisiones médicas, legales, financieras o de seguridad.
- La licencia Apache 2.0 permite uso comercial, pero las limitaciones de alcance y calibración restringen su aplicación en producción.
- El repositorio de Hugging Face tiene 0 descargas y 0 likes en el momento de la consulta; el proyecto es reciente (creado el 23 de diciembre de 2026).

## Enlaces

- Hugging Face: https://huggingface.co/oberoi12/llm-lie-detector
- Repositorio GitHub: https://github.com/ratishoberoi/llm-lie-detector
- Reglas de test (features): https://github.com/ratishoberoi/llm-lie-detector/blob/main/docs/TEST_RULES_FEATURES.md
- Reglas de test (early warning): https://github.com/ratishoberoi/llm-lie-detector/blob/main/docs/TEST_RULES.md
- Resultados completos: https://github.com/ratishoberoi/llm-lie-detector/blob/main/docs/RESULTS_FEATURES.md
- Perfil del autor: https://github.com/ratishoberoi
