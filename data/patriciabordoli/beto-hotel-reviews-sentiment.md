# patriciabordoli/beto-hotel-reviews-sentiment

## Resumen

BETO hotel reviews sentiment es un modelo de clasificación de texto en castellano obtenido mediante fine-tuning de BETO (dccuchile/bert-base-spanish-wwm-cased) sobre reseñas de alojamientos turísticos de Andalucía. Lo desarrolla la usuaria de Hugging Face patriciabordoli y su propósito es asignar a cada reseña una de tres etiquetas de sentimiento: negativa, neutra o positiva. El modelo base BETO es un BERT base entrenado específicamente para castellano con enmascaramiento de palabras completas (whole word masking) por el equipo de dccuchile (Cañete et al., 2020).

Se trata de un transformer encoder de tipo BERT con 109.853.187 parámetros, secuencias de hasta 256 tokens y una cabeza de clasificación de tres clases. El ajuste se realizó con un bucle de PyTorch escrito a mano sobre 13.241 reseñas etiquetadas a partir de la puntuación en estrellas del alojamiento, con una división estratificada 80/20 y selección del checkpoint por macro F1 en validación.

Su relevancia es acotada pero concreta: ofrece un clasificador de sentimiento en castellano listo para usar vía `transformers`, con métricas publicadas sobre un conjunto de test de 2.647 reseñas y una mejora clara frente a una línea base de fastText (exactitud 0,893 frente a 0,829). Es un modelo pequeño, desplegable en CPU y en GPU de consumo, adecuado para tareas de análisis de opiniones en el dominio turístico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT (BETO, BERT base en castellano con whole word masking) con cabeza de clasificación de 3 clases |
| Parametros totales | 109.853.187 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 256 tokens (longitud de secuencia usada en entrenamiento; el modelo base admite hasta 512) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin variantes cuantizadas) |
| Idiomas soportados | es (castellano) |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors |
| Pipeline | text-classification |
| Modelo base | dccuchile/bert-base-spanish-wwm-cased |
| Etiquetas de salida | negative, neutral, positive |
| Tamano del repositorio | 0,4 GB |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

La arquitectura es la de BETO, un BERT base (12 capas, 768 dimensiones ocultas, 12 cabezas de atención, aproximadamente 110 millones de parámetros) preentrenado sobre un corpus extenso de castellano con la técnica de enmascaramiento de palabras completas. Sobre ese encoder se añade una capa de clasificación lineal que proyecta la representación del token `[CLS]` a tres logits, uno por clase de sentimiento. El modelo base emplea tokenización WordPiece con vocabulario en castellano.

El fine-tuning se llevó a cabo con un bucle de PyTorch manual: optimizador AdamW con tasa de aprendizaje 2e-5 y decaimiento de pesos 0,01, calentamiento lineal durante el 10 % de los pasos seguido de decaimiento lineal, tamaño de lote 32, secuencias de hasta 256 tokens, precisión mixta y recorte de gradiente a 1,0. Se entrenaron cuatro épocas en una GPU T4 de Kaggle y se seleccionó el checkpoint con mejor macro F1 en validación. Los datos de entrenamiento son 13.241 reseñas de hoteles, hostales, casas de huéspedes y campings de Andalucía, con título y cuerpo concatenados y etiquetadas a partir de la puntuación en estrellas (1-2 negativas, 3 neutras, 4-5 positivas). La división es 80/20 estratificada, reservando un 10 % del conjunto de entrenamiento para validación. No se documenta el uso de RLHF ni de DPO, algo esperable en un modelo de clasificación.

## Capacidades

- Clasificación de sentimiento en castellano en tres clases (negativa, neutra, positiva) para textos de reseñas.
- Procesamiento de pares título y cuerpo concatenados, con secuencias de hasta 256 tokens.
- Análisis de opiniones en el dominio de alojamiento turístico (hoteles, hostales, casas de huéspedes, campings).
- Integración directa con la librería `transformers` mediante el pipeline `text-classification`.
- No soporta tool calling ni function calling: es un encoder de clasificación, no un modelo generativo.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No dispone de modo de razonamiento (thinking), visión ni audio.
- Capacidad multilingüe limitada al castellano; no se ha entrenado ni evaluado en otras lenguas o variedades.

## Casos de uso

- Análisis de opiniones en plataformas de reservas: clasificar automáticamente reseñas de alojamientos en negativas, neutras y positivas para alimentar paneles de reputación y alertas tempranas cuando aumenta el volumen de reseñas negativas.
- Enrutamiento de reseñas a atención al cliente: las reseñas clasificadas como negativas pueden dirigirse a un equipo de soporte para respuesta prioritaria, reduciendo el tiempo de reacción ante quejas.
- Monitorización de la calidad por establecimiento: agregar las predicciones por hotel o por región para calcular índices de satisfacción y detectar establecimientos con tendencia negativa antes de que se refleje en la puntuación pública.
- Extracción de señales para modelos de ranking: usar la probabilidad de cada clase como característica adicional en sistemas de recomendación o de ordenación de alojamientos.
- Investigación académica sobre opiniones turísticas: el modelo sirve como línea base reproducible para estudios de análisis de sentimiento en castellano en el dominio de viajes, con métricas publicadas y código disponible.
- Filtrado previo en pipelines de análisis más complejos: descartar o priorizar reseñas antes de pasarlas a un modelo generativo de mayor coste, aprovechando que este clasificador es pequeño y rápido.
- Procesamiento por lotes en CPU: al tener unos 110 millones de parámetros, puede ejecutarse en servidores sin GPU para volúmenes moderados de reseñas, con un coste de infraestructura bajo.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de test (2.647 reseñas):

| Metrica | Linea base fastText | Este modelo |
|---|---|---|
| Exactitud (accuracy) | 0,829 | 0,893 |
| Kappa de Cohen | 0,615 | 0,755 |
| Macro F1 | 0,688 | 0,788 |
| F1 clase neutra | 0,402 | 0,555 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la informacion disponible, algo coherente con la naturaleza del modelo (clasificador de texto, no modelo generativo).

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32, aproximadamente 0,45 GB de pesos; en fp16, unos 0,22 GB. Con activaciones y overhead del runtime, cabe holgadamente en menos de 1 GB de VRAM.
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria, incluidas GTX 1650, RTX 3060, RTX 4090, A100 y H100. El modelo no aprovecha las GPU de gama alta por su tamano, pero se ejecuta sin problema en ellas.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna e incluso en iGPU con suficiente memoria compartida.
- Despliegue en CPU: viable con `transformers` en CPU; para lotes grandes conviene usar ONNX Runtime o cuantización dinámica.
- Opciones de despliegue: `transformers` pipeline, TorchServe, Triton Inference Server, ONNX Runtime, FastAPI con `transformers` y, con conversión previa, llama.cpp no aplica (no es un modelo generativo). vLLM y TGI están orientados a modelos generativos y no son la vía habitual para este clasificador.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Por el tamano del modelo, se espera un throughput alto en GPU y moderado en CPU, pero no se han publicado cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| patriciabordoli/beto-hotel-reviews-sentiment | 109,9 M | 256 tokens (entrenamiento) | Clasificacion de sentimiento en 3 clases, castellano, dominio turistico | cc-by-4.0 | Hugging Face |
| dccuchile/bert-base-spanish-wwm-cased (BETO) | 110 M | 512 tokens | Modelo base en castellano; requiere fine-tuning para clasificacion | cc-by-4.0 | Hugging Face |
| Linea base fastText del autor | no disponible | no disponible | Clasificacion de sentimiento en 3 clases, mismo dataset | no disponible | No publicada |
| Otros modelos BETO ajustados a sentimiento en castellano | ~110 M | 512 tokens | Clasificacion de sentimiento binaria o multiclase en castellano general | variable | Hugging Face |

La comparación directa con otros clasificadores de sentimiento en castellano no está disponible en la información proporcionada. Frente a BETO sin ajustar, este modelo aporta la cabeza de clasificación y el ajuste al dominio turístico; frente a la línea base fastText, mejora la exactitud en 6,4 puntos y el macro F1 en 10 puntos.

## Limitaciones y advertencias

- La clase neutra es difícil: aproximadamente la mitad de las reseñas de 3 estrellas se clasifican como negativas o positivas, con un F1 de 0,555. Muchas reseñas neutras mezclan elogios y quejas.
- Las etiquetas provienen de la puntuación en estrellas, que no siempre coincide con el tono del texto; esto introduce ruido en el entrenamiento y en la evaluación.
- El modelo se entrenó con reseñas de alojamientos de una sola región de España (Andalucía); su rendimiento puede degradarse en otros dominios o en otras variedades del castellano.
- El modelo base BETO puede presentar sesgos derivados de su corpus de preentrenamiento; no se documenta una evaluación específica de sesgos en la model card.
- Riesgo de alucinación no aplica en sentido estricto al ser un clasificador, pero sí existe riesgo de clasificaciones erróneas en textos ambiguos, irónicos o con mezcla de sentimientos.
- Longitud máxima de 256 tokens en entrenamiento; textos más largos se truncan y pueden perder información relevante.
- Solo soporta castellano; no se ha evaluado en otras lenguas.
- Licencia cc-by-4.0: permite uso comercial y modificación con atribución al autor y al modelo base. Conviene revisar también las condiciones del modelo base BETO.
- El conjunto de datos de entrenamiento no se publica con el modelo, lo que limita la reproducibilidad exacta de los resultados.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en producción ni validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patriciabordoli/beto-hotel-reviews-sentiment
- Modelo base BETO: https://huggingface.co/dccuchile/bert-base-spanish-wwm-cased
- Repositorio de código, notebook de entrenamiento y write-up: https://github.com/patriciabordoli/hotel-reviews-bert-pytorch
- Paper de BETO (Cañete et al., 2020): no disponible en la informacion proporcionada como enlace directo; se cita en la model card.
