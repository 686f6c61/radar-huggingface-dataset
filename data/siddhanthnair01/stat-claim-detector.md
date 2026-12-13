# SiddhanthNair01/stat-claim-detector

## Resumen

Stat Claim Detector es un modelo de clasificación de texto en inglés, un DistilBERT afinado por SiddhanthNair01 para detectar afirmaciones estadísticas verificables ("checkable statistical claims") en frases periodísticas. Dado un enunciado, devuelve la etiqueta `1` si contiene un dato numérico que un verificador podría comprobar (por ejemplo, "Unemployment fell to 3.2% in 2025") y `0` en caso contrario (opiniones, fechas sueltas, definiciones o contexto genérico).

El modelo es la primera etapa de Stat Context Checker, una aplicación que comprueba si las estadísticas citadas en noticias e informes vienen acompañadas de contexto suficiente. Se trata de una pieza de infraestructura para pipelines de fact-checking, no de un modelo generativo: su función es filtrar y priorizar frases candidatas antes de pasarlas a un verificador humano o a un sistema mayor.

Con 66,9 millones de parámetros, una ventana de contexto de 512 tokens y un tamaño de repositorio de 0,3 GB, es un modelo ligero pensado para ejecutarse en CPU o en GPU de consumo. Su relevancia radica en el equilibrio entre coste y precisión: con un F1 de 0,953 en su conjunto de test, supera ampliamente a una línea base clásica de TF-IDF más regresión logística (F1 0,780) con un coste de entrenamiento de unos tres minutos en una T4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, destilación de BERT-base) |
| Parametros totales | 66.955.010 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (límite estándar de DistilBERT) |
| Tipos de cuantizacion | no disponible (el repo solo publica safetensors en fp32) |
| Idiomas soportados | en (inglés) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Tarea | Clasificación de texto binaria (claim / no claim) |
| Etiquetas | `1` = afirmación estadística verificable; `0` = no es una afirmación |
| Modelo base | distilbert/distilbert-base-uncased |
| Tamaño del repositorio | 0,3 GB |

## Arquitectura y entrenamiento

La arquitectura es un encoder transformer DistilBERT, la versión destilada de BERT-base con 6 capas y 66,9 millones de parámetros, sobre la que se añade una cabeza de clasificación binaria. El modelo parte de los pesos de `distilbert-base-uncased` y se afina de extremo a extremo para la tarea de detección de afirmaciones estadísticas.

El conjunto de entrenamiento combina dos fuentes: ClaimBuster (frases de debates estadounidenses anotadas por crowdsourcing, donde una frase cuenta como afirmación si fue valorada como verificable y contiene un número) y frases de noticias indias procedentes de 47 artículos, etiquetadas con Gemini y revisadas manualmente en 300 filas con un 97,3 % de acuerdo. En total, 23.502 frases de entrenamiento, de las cuales 2.053 son afirmaciones. Para compensar el fuerte desbalanceo de clases se aplicó una pérdida ponderada con peso 1,0 para "no afirmación" y 3,0 para "afirmación". El ajuste consistió en 3 épocas en una GPU Colab T4 (unos 3 minutos), seleccionando el checkpoint de la época 2 según el F1 de validación. No se documenta uso de RLHF, DPO ni decodificación especulativa, algo esperable en un clasificador.

## Capacidades

- Clasificación binaria de frases en inglés: distingue afirmaciones estadísticas verificables de texto no verificable.
- Detección de afirmaciones que contienen cifras, porcentajes, magnitudes o cantidades susceptibles de comprobación.
- Integración directa con la librería `transformers` mediante el pipeline `text-classification`.
- Uso como etapa de filtrado previo en pipelines de fact-checking y verificación de contexto estadístico.
- Ejecución en CPU con latencia baja, apta para procesar lotes grandes de frases.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio.
- Capacidad multilingüe limitada al inglés; no se ha entrenado ni evaluado en otros idiomas.

## Casos de uso

- Filtrado previo en pipelines de fact-checking: el modelo procesa cada frase de un artículo y marca las que contienen afirmaciones estadísticas, de modo que los verificadores humanos solo revisan los candidatos relevantes en lugar de leer el texto completo.
- Verificación de contexto estadístico en prensa: integrado en Stat Context Checker, detecta las cifras del artículo y las pasa a la etapa siguiente, que comprueba si van acompañadas de la fuente, el periodo y la comparación adecuados.
- Monitorización de discursos y debates políticos: dado que se entrenó parcialmente con ClaimBuster, puede aplicarse a transcripciones de debates para extraer las afirmaciones numéricas de cada intervención y generar informes de verificación.
- Moderación y control de calidad editorial: en una redacción, marca automáticamente las frases con datos que requieren atribución de fuente antes de publicar, reduciendo el riesgo de afirmaciones sin respaldo.
- Extracción de datos para análisis de contenido: permite construir corpus de afirmaciones numéricas a partir de hemerotecas y medir la densidad de estadísticas por sección, medio o periodo.
- Enrutamiento en asistentes de búsqueda: en un sistema de respuesta a preguntas sobre noticias, el clasificador decide si una frase merece consulta a una base de datos o a un verificador externo, ahorrando llamadas a modelos mayores.
- Etiquetado asistido para creación de datasets: sirve como preanotador en la construcción de corpus de fact-checking, dejando la revisión humana para los casos dudosos y acelerando el etiquetado.

## Benchmarks y rendimiento

Los resultados publicados en la model card corresponden a un conjunto de test revisado a mano de 300 frases de noticias indias, 122 de ellas afirmaciones.

| Modelo | Precision | Recall | F1 |
|---|---|---|---|
| TF-IDF + regresión logística (línea base) | 0,665 | 0,943 | 0,780 |
| Stat Claim Detector | 0,917 | 0,992 | 0,953 |

La exactitud reportada es de 0,960 (12 errores sobre 300 frases). No se han publicado resultados en benchmarks estándar como MMLU, HumanEval o GSM8K, que además no aplican a un clasificador de este tipo.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en fp32 (66,9 M de parámetros, unos 268 MB de pesos); en fp16, alrededor de 134 MB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona sin problema en T4, RTX 3060, RTX 4090, A100 o H100, aunque no necesita ninguna de las grandes.
- Cabe holgadamente en cualquier GPU de consumo e incluso en CPU; el entrenamiento original se realizó en una T4 en unos 3 minutos.
- Opciones de despliegue: `transformers` con pipeline de clasificación, TorchServe, FastAPI con `transformers`, ONNX Runtime y, previa conversión, llama.cpp u Ollama no aplican de forma nativa por ser un encoder de clasificación; vLLM y TGI no están orientados a este tipo de modelo.
- Latencia y throughput: no se han publicado cifras oficiales; por el tamaño del modelo se espera un throughput alto en CPU y muy alto en GPU para lotes de frases de hasta 512 tokens.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Stat Claim Detector | 66,9 M | 512 tokens | Clasificación binaria de afirmaciones estadísticas | MIT | Hugging Face |
| DistilBERT base uncased | 66,9 M | 512 tokens | Clasificación genérica (modelo base) | Apache 2.0 | Hugging Face |
| BERT-base uncased | 110 M | 512 tokens | Clasificación genérica (modelo base) | Apache 2.0 | Hugging Face |
| Línea base TF-IDF + regresión logística | no aplica | no aplica | Clasificación binaria | no disponible | Código propio |

No se dispone de datos publicados de otros clasificadores específicos de detección de afirmaciones estadísticas comparables en la información proporcionada.

## Limitaciones y advertencias

- Sobremarca fechas y rangos temporales: aprendió el atajo "contiene un número → afirmación", por lo que frases como "The survey ran from 2022 to 2023" pueden clasificarse como afirmación.
- Puede pasar por alto números escritos con palabras, como "two-thirds".
- Entrenado principalmente con noticias de India y Estados Unidos, y solo en inglés; su rendimiento en otros dominios o idiomas no está evaluado.
- Riesgo de falsos positivos y negativos en frases con cifras que no son verificables (identificadores, años, coordenadas) o en afirmaciones estadísticas sin número explícito.
- Al ser un clasificador, no genera explicaciones ni contexto: solo asigna una etiqueta; la verificación real recae en etapas posteriores.
- Licencia MIT permite uso comercial, pero el modelo base DistilBERT y los datos de ClaimBuster tienen sus propias condiciones que conviene revisar antes de un despliegue en producción.
- El conjunto de evaluación es pequeño (300 frases) y de un único dominio, por lo que las métricas pueden no generalizar.
- No debe usarse como veredicto de veracidad: detecta que una frase es comprobable, no si es cierta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SiddhanthNair01/stat-claim-detector
- Repositorio de la aplicación Stat Context Checker: https://github.com/SiddhanthNair01/stat-context-checker
- Modelo base DistilBERT: https://huggingface.co/distilbert/distilbert-base-uncased
- ClaimBuster: https://idir.uta.edu/claimbuster/
