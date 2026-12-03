# TheAutomatedTester/locator-model

## Resumen

El modelo `locator-model` (también llamado Cartographer locator model) es un ajuste fino de `sentence-transformers/all-MiniLM-L6-v2` desarrollado por TheAutomatedTester para la herramienta `get_element_locator` del proyecto Cartographer, un framework de automatización de pruebas web. Su función es recibir una descripción en lenguaje natural de un elemento de una página web (por ejemplo, "checkout button") y ordenar los elementos de la página según su similitud semántica con esa descripción.

Se trata de un modelo BERT pequeño (MiniLM, 6 capas, ~22,7 millones de parámetros) empaquetado en formato ONNX para su uso con Transformers.js. El repositorio incluye una copia en precisión completa (`onnx/model.onnx`, 90 MB) y una copia cuantizada a 8 bits (`onnx/model_quantized.onnx`, 23 MB), que es la que carga Cartographer por defecto.

Es relevante en el nicho de testing automatizado porque sustituye la búsqueda de selectores por coincidencia de texto exacta por una comparación semántica: convierte descripciones humanas en embeddings normalizados y los compara con la representación textual de cada elemento de la página mediante similitud coseno. Su licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer tipo BERT (MiniLM, base: `sentence-transformers/all-MiniLM-L6-v2`) |
| Parámetros totales | no disponible (modelo base MiniLM-L6: ~22,7 M) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base; no especificada en la información) |
| Tipos de cuantización | ONNX en precisión completa (90 MB) y 8 bits (23 MB) |
| Idiomas soportados | inglés únicamente |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`onnx/model.onnx` y `onnx/model_quantized.onnx`), cargable con Transformers.js |

## Arquitectura y entrenamiento

El modelo parte de `all-MiniLM-L6-v2`, un transformer encoder de tipo BERT con 6 capas y dimensión de embedding de 384, diseñado originalmente para sentence embeddings. Sobre esa base se aplica mean pooling y normalización de embeddings, y la similitud entre descripción y elemento se calcula con similitud coseno. El ajuste fino se realizó con `MultipleNegativesRankingLoss`, una función de pérdida de ranking que exige que el elemento correcto supere tanto a 5 elementos incorrectos de la misma página (seleccionados por ser los más próximos según el modelo base) como a todos los elementos del resto del lote (negativos en batch).

Los datos de entrenamiento consisten en 308 descripciones sobre 25 páginas: 14 escritas a mano y 11 recolectadas de automationexercise.com, parabank.parasoft.com, demowebshop.tricentis.com y selenium.dev. Cada fila contiene una descripción y los 5 elementos incorrectos de la misma página que el modelo base puntúa más alto. La configuración fue de 10 épocas, tamaño de lote 32, tasa de aprendizaje 2e-5, 10 % de warmup y semilla 42. Las descripciones se comparan con el texto de los elementos en el formato que genera `describeElement` de Cartographer, por ejemplo `button, text: Log in` o `password input, placeholder: Password, name: pass`.

## Capacidades

- Extracción de features y generación de embeddings de frases para similitud semántica.
- Ranking de elementos de una página web según su proximidad semántica a una descripción en inglés.
- Comparación de descripciones con texto estructurado de elementos (rol, texto, placeholder, atributo `name`).
- Inferencia en navegador o en Node.js mediante Transformers.js y ONNX Runtime.
- Uso con la versión cuantizada a 8 bits para despliegues ligeros.
- No soporta tool calling, agentes, razonamiento multi-paso, visión ni audio.
- No es un modelo generativo: no produce texto, solo embeddings.

## Casos de uso

- Localización de elementos en tests E2E: dado "checkout button", el modelo ordena los elementos de la página y devuelve el más probable, integrándose en el flujo de `get_element_locator` de Cartographer para reducir la dependencia de selectores CSS/XPath frágiles.
- Migración de suites de pruebas: al cambiar el DOM o los identificadores de una aplicación, las descripciones en lenguaje natural siguen funcionando sin reescribir selectores, ya que el modelo compara significado y no cadenas exactas.
- Automatización de pruebas en CI/CD: al ejecutarse en Node.js vía Transformers.js con el modelo cuantizado de 23 MB, puede incorporarse a pipelines sin GPU ni dependencias pesadas.
- Pruebas en navegador (in-browser testing): el formato ONNX y la integración con Transformers.js permiten ejecutar la inferencia del lado del cliente en herramientas de testing basadas en navegador.
- Prototipado de asistentes de testing: un agente que recibe instrucciones en inglés y necesita identificar controles de formulario (inputs, botones, enlaces) en páginas de práctica o entornos de staging.
- Filtrado previo en pipelines de scraping o RPA: para priorizar candidatos antes de aplicar reglas deterministas, usando el umbral de similitud recomendado de 0,44.

## Benchmarks y rendimiento

Evaluación sobre `training/data/eval.jsonl`: 55 descripciones y 20 no relacionadas, en 8 páginas de sitios no vistos en entrenamiento (the-internet.herokuapp.com, quotes.toscrape.com y una tienda construida a mano). Precisión top-1 con el código de localización de Cartographer, en el umbral recomendado de cada modelo:

| Matcher | IDs descriptivos | IDs neutros (`el0`, `el1`, …) | Umbral |
|---|---|---|---|
| Solo palabras clave | 22/55 | 16/55 | — |
| all-MiniLM-L6-v2 (original) | 34/55 | 28/55 | 0,50 |
| Este modelo | 40/55 | 34/55 | 0,44 |

La similitud máxima para una descripción no relacionada fue de 0,41. El propio autor advierte que ambos conjuntos de datos son pequeños y escritos por la misma persona, por lo que deben tratarse como una prueba de humo y no como un benchmark. Fallos conocidos: "sign up link" selecciona un botón Sign In, "complete purchase" no encuentra el botón de pago y "stop the camera" elige Start.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en cualquiera de las dos variantes; el modelo cuantizado ocupa 23 MB en disco y el de precisión completa 90 MB.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU sin problema dado su tamaño (MiniLM de 6 capas).
- Cabe en cualquier GPU de consumo e incluso en entornos sin GPU (navegador, contenedores ligeros).
- Opciones de despliegue: Transformers.js (principal, con ONNX Runtime), y en general cualquier runtime compatible con ONNX.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (eval del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `TheAutomatedTester/locator-model` | ~22,7 M (base MiniLM-L6) | no disponible | 40/55 descriptivos, 34/55 neutros | Apache 2.0 | Hugging Face, ONNX |
| `sentence-transformers/all-MiniLM-L6-v2` | ~22,7 M | no disponible | 34/55 descriptivos, 28/55 neutros | Apache 2.0 | Hugging Face, ampliamente disponible |
| Búsqueda por palabras clave (baseline) | no aplica | no aplica | 22/55 descriptivos, 16/55 neutros | no aplica | no aplica |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo inglés: no soporta descripciones ni elementos en otros idiomas.
- Entrenado con sitios de práctica de testing, no con sitios de producción reales; el rendimiento puede degradarse en DOMs complejos o aplicaciones modernas con componentes dinámicos.
- Diseñado para ordenar elementos de una única página, no para búsqueda semántica general.
- Riesgo de falsos positivos: sin aplicar el umbral de 0,44, una descripción que no coincide con nada puede recibir una respuesta con alta confianza; es obligatorio configurar `CARTOGRAPHER_LOCATOR_MIN_SIMILARITY`.
- El conjunto de evaluación es pequeño y fue escrito por el mismo autor que los datos de entrenamiento, por lo que las métricas no son representativas de un benchmark independiente.
- Fallos documentados en descripciones ambiguas o con verbos de acción ("sign up link", "complete purchase", "stop the camera").
- Licencia Apache 2.0: permite uso comercial, modificación y redistribución con atribución y aviso de cambios; no impone restricciones adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TheAutomatedTester/locator-model
- Modelo base: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
- Repositorio Cartographer: https://github.com/AutomatedTester/cartographer
- Documentación de Transformers.js: https://huggingface.co/docs/transformers.js
