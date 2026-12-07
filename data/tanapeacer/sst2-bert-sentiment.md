# TanaPeacer/sst2-bert-sentiment

## Resumen

TanaPeacer/sst2-bert-sentiment es un modelo de clasificación de texto basado en la arquitectura BERT y ajustado, según indica su nombre, sobre el conjunto de datos SST-2 (Stanford Sentiment Treebank, tarea de análisis de sentimiento binario). Lo publica el usuario TanaPeacer en Hugging Face con la librería transformers. El repositorio tiene un tamaño de 0,4 GB y contiene pesos en formato safetensors con 109.483.778 parámetros totales, cifra coherente con un BERT-base estándar (aproximadamente 110 millones de parámetros).

El modelo resuelve una tarea concreta y acotada: la clasificación binaria de sentimiento (positivo/negativo) sobre texto en inglés. No es un modelo generativo ni conversacional, sino un encoder que produce una etiqueta por secuencia de entrada. Su relevancia es la de un componente ligero y especializado, útil como clasificador dentro de pipelines mayores, no como modelo de propósito general.

La model card está generada automáticamente y no aporta información sustantiva: no documenta datos de entrenamiento, hiperparámetros, licencia, idiomas ni resultados de evaluación. La ficha siguiente refleja únicamente lo que puede inferirse de los metadatos del repositorio y de la arquitectura declarada, marcando como "no disponible" todo aquello que el autor no ha publicado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer, según tag `bert`) |
| Parámetros totales | 109.483.778 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (BERT-base admite típicamente 512 tokens, no confirmado por el autor) |
| Tipos de cuantización | no disponible (pesos publicados en safetensors, presumiblemente fp32/fp16) |
| Idiomas soportados | no disponible (el dataset SST-2 es en inglés, pero el autor no lo declara) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es BERT, un encoder transformer bidireccional. El recuento de 109.483.778 parámetros coincide con la configuración BERT-base (12 capas, 768 de dimensión oculta, 12 cabezas de atención) más una cabeza de clasificación para dos etiquetas, aunque el autor no confirma la configuración exacta. El tag `arxiv:1910.09700` corresponde al artículo de Lacoste et al. sobre impacto ambiental, citado en la plantilla de la model card, no a un paper del modelo.

No hay información publicada sobre el procedimiento de entrenamiento: ni número de tokens, ni composición del dataset (más allá de la referencia a SST-2 en el nombre), ni si hubo ajuste fino desde un checkpoint BERT preentrenado, ni hiperparámetros, ni técnicas de regularización. La model card conserva todos los campos de la plantilla por defecto con "[More Information Needed]". No se documenta ninguna innovación técnica.

## Capacidades

- Clasificación de texto binaria: presumiblemente sentimiento positivo/negativo, dado el nombre del modelo y el dataset SST-2.
- Codificación de texto: al ser un encoder BERT, puede extraer representaciones contextuales de secuencias.
- No dispone de generación de texto, razonamiento, código, matemáticas ni visión.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles ni declaradas; SST-2 es monolingüe en inglés.
- No dispone de modo thinking ni capacidades multimodales.

## Casos de uso

- Análisis de sentimiento en reseñas de producto: clasificar reseñas en inglés como positivas o negativas para agregar métricas de satisfacción. Adecuado por su tamaño reducido y su especialización en la tarea.
- Moderación de comentarios: filtrar automáticamente comentarios de tonalidad negativa en foros o secciones de opinión, siempre que el texto esté en inglés.
- Enrutamiento de tickets de soporte: etiquetar la polaridad de un mensaje entrante para priorizar respuestas a clientes insatisfechos.
- Extracción de señales en redes sociales: procesar grandes volúmenes de publicaciones cortas en inglés para medir sentimiento de marca a bajo coste computacional.
- Componente en pipelines de NLP: usar las representaciones del encoder como features para un clasificador downstream (por ejemplo, detección de toxicidad o análisis de opinión).
- Filtrado de datasets: clasificar corpus etiquetados automáticamente por polaridad antes de usarlos en el entrenamiento de otros modelos.
- Evaluación comparativa de clasificadores: servir como baseline BERT-base en experimentos de análisis de sentimiento frente a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de evaluación (accuracy, F1) sobre SST-2 ni sobre ningún otro conjunto.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32, aproximadamente 0,44 GB de pesos; en fp16, unos 0,22 GB. Con overhead de activaciones, cabe holgadamente en cualquier GPU con 2 GB o más.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) o incluso CPU para lotes pequeños; A100/H100 no son necesarias.
- Cabe en GPU consumer: sí, en todas las GPU con al menos 2 GB de VRAM; también ejecutable en CPU con latencia aceptable para clasificación.
- Opciones de despliegue: transformers, text-embeddings-inference (tag presente), endpoints compatibles, y potencialmente ONNX Runtime o TorchScript tras conversión.
- Latencia y throughput estimados: no disponibles; para un BERT-base en GPU moderna se espera un throughput de miles de secuencias por segundo en lotes, pero no hay medición publicada para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TanaPeacer/sst2-bert-sentiment | 109,5 M | no disponible | Clasificación de sentimiento | no disponible | Hugging Face |
| textattack/bert-base-uncased-SST-2 | ~110 M | 512 tokens | Clasificación de sentimiento SST-2 | Apache 2.0 (según su repo) | Hugging Face |
| distilbert-base-uncased-finetuned-sst-2-english | ~67 M | 512 tokens | Clasificación de sentimiento SST-2 | Apache 2.0 (según su repo) | Hugging Face |
| roberta-base (fine-tune SST-2 de referencia) | ~125 M | 512 tokens | Clasificación de sentimiento SST-2 | MIT (según su repo) | Hugging Face |

La comparación de rendimiento no es posible porque este checkpoint no publica métricas. Los alternativos citados son referencias habituales de la tarea; sus cifras de accuracy no se incluyen aquí para no inventar datos.

## Limitaciones y advertencias

- La model card está generada automáticamente y no documenta sesgos, datos de entrenamiento ni evaluación; no hay garantía sobre la calidad del ajuste fino.
- Riesgo de alucinación no aplica en sentido estricto (es un clasificador), pero sí de clasificaciones erróneas sin calibración documentada.
- Idioma: no se declara soporte multilingüe; SST-2 es en inglés, por lo que el uso en castellano probablemente dé resultados pobres.
- Licencia no disponible: no se puede asumir uso comercial sin contactar con el autor.
- Sin métricas publicadas: no se puede verificar que el modelo supere a un BERT-base sin ajustar ni a los checkpoints de referencia de SST-2.
- Repositorio sin descargas ni likes y creado recientemente: no hay evidencia de uso en producción ni de validación por la comunidad.
- Longitud de contexto no confirmada: aunque BERT-base admite 512 tokens, no se garantiza que este checkpoint se haya entrenado con esa ventana.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TanaPeacer/sst2-bert-sentiment
- Artículo citado en la model card (Lacoste et al., 2019, impacto ambiental): https://arxiv.org/abs/1910.09700
- Calculadora de impacto ambiental citada: https://mlco2.github.io/impact
- No se han encontrado papers, blogs, repositorios ni demos adicionales del autor en la información disponible.
