# roskosmos19/Coral-Router

## Resumen

Coral-Router es un modelo de clasificación zero-shot publicado en Hugging Face por el usuario roskosmos19. Se presenta como un modelo basado en BART-large afinado sobre MultiNLI, reutilizando la arquitectura y el pipeline de `facebook/bart-large-mnli`. El propio autor reconoce en una corrección de la model card (23 de noviembre de 2026) que los pesos son byte a byte idénticos a `facebook/bart-large-mnli` y que el fine-tuning sobre MultiNLI lo realizó Facebook AI, no este repositorio. Por tanto, Coral-Router debe entenderse como una redistribución del checkpoint original con un nombre y una model card propios, no como un modelo entrenado de nuevo.

El modelo resuelve el problema de la clasificación de texto sin entrenamiento específico de tarea: dado un texto y una lista de etiquetas candidatas, devuelve una puntuación de pertenencia para cada una. Internamente trata el texto como premisa y cada etiqueta como hipótesis del tipo "This example is {label}.", y usa la probabilidad de entailment como puntuación. Es relevante para quien necesite un clasificador genérico rápido (temas, sentimiento, intención, moderación) sin recolectar datos etiquetados.

La arquitectura es BART-large (transformer encoder-decoder en configuración de clasificación de secuencias), con 407.344.133 parámetros reales según safetensors, vocabulario de 50.265 tokens y longitud máxima de secuencia de 1024 tokens. El repositorio ocupa 1,6 GB y la licencia declarada es MIT. El modelo es solo para inglés y su uso práctico queda condicionado por su naturaleza de redistribución del checkpoint de Facebook AI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BART-large (transformer encoder-decoder, cabeza de clasificación de secuencias NLI) |
| Parametros totales | 407.344.133 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (truncado; se conserva el inicio del texto) |
| Tipos de cuantizacion | no disponible (el repo publica safetensors sin variantes GGUF/ONNX declaradas) |
| Idiomas soportados | inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

Coral-Router emplea la arquitectura BART-large, un transformer encoder-decoder con 407,3 millones de parámetros y un vocabulario de 50.265 tokens. La cabeza utilizada es de clasificación de secuencias con tres etiquetas NLI: `contradiction`, `neutral` y `entailment`. Para la clasificación zero-shot se descarta la clase `neutral` y se calcula la probabilidad relativa entre `contradiction` y `entailment` mediante softmax sobre los logits correspondientes; esa probabilidad de entailment es la puntuación de la etiqueta candidata. La hipótesis se construye con la plantilla "This example is {label}.".

No hay entrenamiento propio en este repositorio. Según la corrección de la model card, los pesos son byte a byte idénticos a `facebook/bart-large-mnli`; el fine-tuning sobre MultiNLI lo realizó Facebook AI. No se documentan en la información disponible detalles sobre número de tokens de entrenamiento, composición del dataset más allá de MultiNLI, ni si hubo RLHF o DPO (no aplica a un clasificador de este tipo). Tampoco se declaran innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.). El modelo no ejecuta generación de texto: es un clasificador.

## Capacidades

- Clasificación zero-shot de texto: puntúa etiquetas candidatas sin entrenamiento específico.
- Clasificación multi-etiqueta mediante `multi_label=True` en el pipeline.
- Inferencia de lenguaje natural (NLI) sobre pares premisa-hipótesis.
- Detección de temas, sentimiento, intención y moderación de contenido como usos derivados.
- Funciona con el pipeline `zero-shot-classification` de transformers y con `AutoModelForSequenceClassification`.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingües: solo inglés.
- No dispone de modo de razonamiento (thinking), visión ni audio.

## Casos de uso

- Enrutamiento de consultas en atención al cliente: clasificar un mensaje entrante en categorías como "facturación", "soporte técnico" o "reclamación" para dirigirlo al equipo adecuado, aprovechando que no requiere datos etiquetados previos y admite hasta 1024 tokens de contexto.
- Moderación de contenido en foros: etiquetar comentarios con categorías como "spam", "insulto" o "contenido legítimo" usando el modo multi-etiqueta cuando varias categorías pueden aplicarse a la vez.
- Etiquetado de temas en artículos o documentación: asignar tópicos a fragmentos de texto para construir índices o sistemas de búsqueda facetada, con etiquetas definidas en tiempo de inferencia.
- Análisis de sentimiento rápido: usar etiquetas como "positivo", "negativo" o "neutro" sobre reseñas cortas, donde el modelo rinde mejor según la propia model card.
- Clasificación de intención en asistentes conversacionales: determinar la intención de un turno del usuario ("consultar saldo", "cancelar pedido", "hablar con humano") antes de invocar la lógica de negocio.
- Triaje de tickets internos: clasificar incidencias de soporte en categorías operativas sin necesidad de reentrenar el modelo, útil cuando el volumen es bajo o las categorías cambian con frecuencia.
- Filtrado previo en pipelines de datos: descartar o etiquetar documentos por temática antes de pasarlos a modelos generativos más costosos, reduciendo el cómputo total.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se ejecutó una evaluación propia para este repositorio y remite a `facebook/bart-large-mnli` para resultados de referencia.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,6 GB para los pesos, más memoria de activaciones y del tokenizador; en la práctica, entre 2 y 4 GB según el tamaño del lote.
- VRAM estimada en fp16: alrededor de 0,8 GB para los pesos, con margen adicional para activaciones.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para lotes pequeños; A100, H100 o RTX 4090 no son necesarias pero ofrecen mayor throughput en lotes grandes.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 y similares; también puede ejecutarse en CPU para volúmenes moderados.
- Opciones de despliegue: transformers (pipeline `zero-shot-classification`), TGI si se configura como clasificador, y exportación a ONNX no declarada en el repo. No se publican variantes GGUF ni integración directa con llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Coral-Router | 407,3 M | 1024 | Clasificación zero-shot (NLI) | MIT | Hugging Face |
| facebook/bart-large-mnli | 407,3 M | 1024 | Clasificación zero-shot (NLI) | MIT | Hugging Face |
| MoritzLaurer/DeBERTa-v3-base-mnli-fever-anli | no disponible en esta ficha | no disponible en esta ficha | Clasificación zero-shot (NLI) | no disponible en esta ficha | Hugging Face |
| facebook/bart-large | 407,3 M | 1024 | Generación / encoder-decoder base | MIT | Hugging Face |

Coral-Router y `facebook/bart-large-mnli` comparten pesos idénticos según el propio autor, por lo que su rendimiento debe ser equivalente; la diferencia es de empaquetado y nombre. Las alternativas basadas en DeBERTa suelen ofrecerse como opciones más ligeras para clasificación zero-shot, pero no se dispone de datos de rendimiento en la información proporcionada para esta ficha.

## Limitaciones y advertencias

- Los pesos son idénticos a `facebook/bart-large-mnli`; no hay mejora ni entrenamiento adicional atribuible a este repositorio.
- Solo admite inglés; no hay soporte multilingüe declarado.
- Los resultados dependen fuertemente de la redacción de las etiquetas candidatas.
- Las entradas de más de 1024 tokens se truncan y se conserva el inicio del texto, lo que puede perder información relevante.
- Las puntuaciones no son probabilidades calibradas.
- Puede reflejar sesgos presentes en MultiNLI y en los datos de preentrenamiento de BART.
- No se ejecutó una evaluación propia en este repositorio; cualquier afirmación de rendimiento debe verificarse contra el modelo original.
- Licencia MIT, lo que permite uso comercial, pero conviene revisar las condiciones del modelo base y de los datos de entrenamiento originales.
- No es un modelo generativo: no debe usarse para tareas de generación de texto, razonamiento o agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/roskosmos19/Coral-Router
- Modelo base: https://huggingface.co/facebook/bart-large-mnli
- Dataset MultiNLI: https://huggingface.co/datasets/multi_nli
- Documentación del pipeline zero-shot-classification de transformers: https://huggingface.co/docs/transformers/main_classes/pipelines#transformers.ZeroShotClassificationPipeline
