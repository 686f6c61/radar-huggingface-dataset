# sdrfsh/contradiction-check

## Resumen

`contradiction-check` es un modelo de clasificación de texto para detección de contradicciones (natural language inference) publicado por el usuario `sdrfsh` en Hugging Face. Se trata de un fine-tuning de `microsoft/mdeberta-v3-base` sobre el dataset `nyu-mll/multi_nli`, especializado en determinar si dos textos cortos se contradicen entre sí, más allá de si tratan el mismo tema. El modelo devuelve una puntuación de 0 a 1 y el autor recomienda un umbral de 0,24 para decidir si hay desacuerdo.

La relevancia del modelo radica en que resuelve una limitación habitual de los sistemas de similitud semántica: dos frases como "The phone is waterproof" y "The phone is not water resistant" son semánticamente cercanas pero contradictorias. Este modelo distingue entre "dicen lo mismo" y "se contradicen", lo que lo hace útil para validación de descripciones, detección de inconsistencias en bases de conocimiento y anotación de resultados de búsqueda.

Con 278.811.651 parámetros de pesos completos y un tamaño de repositorio de 1,1 GB, es un modelo de tamaño medio que puede ejecutarse en CPU sin GPU dedicada, según indica el propio autor. El modelo está entrenado únicamente en inglés y se distribuye bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa-v3, base_model: microsoft/mdeberta-v3-base) |
| Parametros totales | 278.811.651 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenado para textos cortos: una frase o párrafo breve) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en `microsoft/mdeberta-v3-base`, un transformer encoder de la familia DeBERTa-v3 con atención disentangled y embedding de posiciones mejorado. Sobre esa base se ha realizado un fine-tuning como clasificador de secuencias (`AutoModelForSequenceClassification`) para la tarea de natural language inference, con tres clases típicas de NLI (entailment, neutral, contradiction). La inferencia del autor evalúa ambas direcciones del par de textos (`[text1, text2]` y `[text2, text1]`) y toma la puntuación máxima de la clase de contradicción (índice 2) como señal de desacuerdo.

El entrenamiento utiliza el dataset `nyu-mll/multi_nli` como fuente principal. Según la model card, también se emplearon datos de English Wikivoyage (CC BY-SA 4.0) y WordNet 3.0, cuyos detalles de atribución se recogen en un archivo `NOTICE.md` del repositorio. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO (poco habituales en modelos encoder de clasificación).

## Capacidades

- Clasificación de pares de textos en la tarea de detección de contradicciones (NLI).
- Devuelve una puntuación de 0 a 1; el autor recomienda umbral 0,24 para decidir si los textos se contradicen.
- Distingue entre "mismo tema" y "misma afirmación", superando a herramientas de similitud semántica simples.
- Evaluación bidireccional del par de textos (ambos órdenes) para mayor robustez.
- Funciona con textos cortos: una frase o un párrafo breve.
- Según el autor, acierta aproximadamente 9 de cada 10 casos en temas no vistos durante el entrenamiento, tanto para "desacuerdo" como para "acuerdo".
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento extendido (es un clasificador, no un modelo generativo).
- Capacidad multilingüe: no disponible; solo inglés.

## Casos de uso

- Validación de descripciones de producto: comparar la descripción de un artículo con los requisitos o especificaciones solicitadas por el usuario y emitir un aviso cuando no encajan. El modelo detecta contradicciones como "waterproof" frente a "not water resistant", algo que la similitud semántica no captura.
- Detección de inconsistencias en bases de conocimiento: cruzar pares de afirmaciones extraídas de fichas, artículos o registros para localizar declaraciones mutuamente contradictorias antes de publicarlas.
- Anotación de resultados de búsqueda: añadir una etiqueta de "puede no coincidir" a resultados cuya descripción contradice la consulta del usuario, mejorando la transparencia del ranking.
- Verificación de respuestas en sistemas de QA extractivo: comprobar si la respuesta candidata contradice el contexto recuperado, como filtro previo a la entrega al usuario.
- Control de calidad en atención al cliente: detectar si una respuesta plantilla contradice la política o la información del ticket, marcando conversaciones para revisión humana.
- Moderación de contenido factual: señalar afirmaciones que contradicen hechos registrados en una base interna (por ejemplo, políticas de empresa o condiciones contractuales).
- Enriquecimiento de pipelines de datos: etiquetar pares de frases en corpus de entrenamiento para tareas de consistencia factual o detección de alucinaciones en sistemas de generación aumentada por recuperación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta una estimación cualitativa del autor: aproximadamente 9 de cada 10 aciertos en temas no vistos en entrenamiento, tanto para "desacuerdo" como para "acuerdo". No se proporcionan métricas numéricas sobre MultiNLI, MNLI-matched, MNLI-mismatched ni otros conjuntos estándar.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 278,8 M de parámetros en fp32 el modelo ocupa aproximadamente 1,1 GB, y en fp16 alrededor de 0,55 GB, más el overhead de activaciones para textos cortos.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU con al menos 2 GB de VRAM es suficiente (GTX 1650, RTX 3050, RTX 4090, A100, H100).
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna; el autor indica que funciona en un ordenador normal sin tarjeta gráfica.
- Opciones de despliegue: `transformers` (AutoTokenizer + AutoModelForSequenceClassification), según el ejemplo de la model card. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; al ser un encoder de clasificación, las opciones habituales son `transformers`, TorchServe o FastAPI con ONNX Runtime.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sdrfsh/contradiction-check | 278,8 M | no disponible (textos cortos) | Detección de contradicciones (NLI) | MIT | Hugging Face |
| microsoft/mdeberta-v3-base | ~278 M | 512 tokens (típico en DeBERTa-v3) | Modelo base (encoder) | MIT | Hugging Face |
| Modelos NLI basados en DeBERTa-v3 (p. ej. fine-tunes sobre MNLI) | ~278 M | 512 tokens | NLI de 3 clases | variable | Hugging Face |

No se dispone en la información proporcionada de comparativas numéricas con alternativas concretas. La comparación con `microsoft/mdeberta-v3-base` es directa porque es el modelo base del que deriva este fine-tuning; la diferencia principal es la especialización en detección de contradicciones y el umbral calibrado de 0,24.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al entrenarse con MultiNLI, Wikivoyage y WordNet, hereda los sesgos de esas fuentes (dominio inglés, sesgo hacia textos de dominio general y turístico).
- Riesgo de alucinación: no aplica en sentido generativo (es un clasificador), pero sí existe riesgo de falsos positivos y falsos negativos en la clasificación de contradicciones, especialmente con textos largos o con matices.
- Limitaciones de contexto e idioma: solo inglés; funciona mejor con textos cortos (una frase o un párrafo breve). No se especifica la longitud máxima de contexto.
- Restricciones de licencia: MIT, permite uso comercial con atribución. El modelo base `microsoft/mdeberta-v3-base` también es MIT. Los datos de English Wikivoyage están bajo CC BY-SA 4.0 y WordNet 3.0 tiene su propia licencia; el autor remite a `NOTICE.md` para los detalles de atribución.
- Caveats para producción: el umbral de 0,24 está calibrado por el autor y podría requerir ajuste según el dominio; el modelo indica que los textos se contradicen, pero no cuál de los dos es correcto; la evaluación bidireccional duplica el coste de inferencia; no se han publicado benchmarks numéricos que permitan validar el rendimiento en dominios específicos.

## Enlaces

- Hugging Face: https://huggingface.co/sdrfsh/contradiction-check
- Modelo base: https://huggingface.co/microsoft/mdeberta-v3-base
- Dataset MultiNLI: https://huggingface.co/datasets/nyu-mll/multi_nli
- Archivo NOTICE.md del repositorio: https://huggingface.co/sdrfsh/contradiction-check/blob/main/NOTICE.md
- Resultados de búsqueda web: no se han encontrado enlaces relevantes al modelo en la búsqueda proporcionada (los resultados devueltos tratan sobre checklists de alquiler de apartamentos y no guardan relación con el modelo).
