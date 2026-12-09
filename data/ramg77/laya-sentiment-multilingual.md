# Ramg77/laya-sentiment-multilingual

## Resumen

Laya Sentiment Multilingual es un modelo de clasificación binaria de sentimiento (positivo/negativo) afinado a partir de `convaiinnovations/laya-multilingual`, un modelo de decisión de 322 millones de parámetros construido sobre el encoder mmBERT-base. Lo desarrolla el usuario Ramg77 y está diseñado para ejecutarse en dispositivo (on-device) mediante CoreML en FP16 sobre Apple Silicon, con soporte para macOS 15+ e iOS 18+.

El modelo resuelve un problema acotado pero frecuente: asignar una probabilidad calibrada de sentimiento positivo a textos en inglés, español y alemán, usando la primitiva `noul` del modelo base, que devuelve P(sentimiento positivo) en lugar de una distribución sobre clases arbitrarias. La clase neutra se elimina del entrenamiento, de modo que el modelo siempre se pronuncia entre positivo y negativo.

Su relevancia práctica está en la combinación de tres factores: un tamaño contenido (322M parámetros, repo de 0,7 GB), una calibración medida con Expected Calibration Error de 0,0415 en el conjunto de test completo, y un pipeline de despliegue nativo para Apple Silicon. El autor publica además una evaluación honesta con intervalos de confianza Wilson al 95% y advierte explícitamente de que la cifra de 88,0% sobre 300 ejemplos está unos 2 puntos por encima de la estimación más fiable de 86,0% sobre 1740 ejemplos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (mmBERT-base) con cabeza de decisión `noul`; modelo de clasificación |
| Parametros totales | 321.908.998 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP16 para CoreML (documentado); otras cuantizaciones no disponibles |
| Idiomas soportados | Inglés (en), español (es), alemán (de); solo escritura latina |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`, 643.835.524 bytes); exportación CoreML en `coreml/` |

## Arquitectura y entrenamiento

El modelo parte de `convaiinnovations/laya-multilingual`, un encoder mmBERT-base de 322M parámetros. La tarea se formula mediante la primitiva `noul`, que produce directamente la probabilidad de que el texto exprese sentimiento positivo, en lugar de una clasificación multietiqueta convencional. La clase neutra se elimina del conjunto de entrenamiento, por lo que la salida es siempre binaria.

El ajuste fino se realizó sobre `tyqiangz/multilingual-sentiments` (revisión `a3080a58`, licencia Apache 2.0) con un split de 900 ejemplos de entrenamiento y 300 de holdout, balanceado a 150/150 por idioma con semilla 42. El método declarado es RLCD fine-tuning con tasa de aprendizaje 3e-5, presupuesto de 15 épocas y parada temprana con paciencia 4; la mejor época fue la 1. La calibración se aplicó con temperature scaling a T=0,9, ajustada minimizando la NLL sobre el holdout de 300 ejemplos. El autor documenta que la temperatura transferida rinde peor de lo que sugería el holdout pequeño: el ECE con T=0,9 en el test completo es 0,0338 frente a 0,0416 con T=1,0, mientras que la temperatura cruzada por validación (5 folds) se aproxima a 1,0 y deja el ECE en 0,0415.

## Capacidades

- Clasificación binaria de sentimiento (positivo/negativo) en inglés, español y alemán.
- Salida de probabilidad calibrada, apta para umbrales ajustables según el coste de falsos positivos y falsos negativos.
- Inferencia on-device mediante CoreML en FP16 sobre Apple Silicon (macOS 15+ / iOS 18+).
- Inferencia híbrida: el autor etiqueta el modelo como `hybrid-inference`, aunque no detalla en la información disponible qué componentes se ejecutan en cada ruta.
- Eliminación explícita de la clase neutra: el modelo no devuelve una categoría neutra.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni agentes; es un clasificador, no un modelo generativo.

## Casos de uso

- Moderación de reseñas en comercio electrónico: clasificar reseñas de producto en inglés, español y alemán y enrutar automáticamente las negativas a un equipo de atención al cliente, aprovechando la probabilidad calibrada para fijar el umbral de escalado.
- Análisis de sentimiento en redes sociales para marcas: procesar menciones multilingües en lotes y agregar la proporción de sentimiento positivo por mercado (EN, ES, DE) sin depender de servicios en la nube.
- Monitorización de opinión en apps móviles: integrar el modelo CoreML directamente en una app iOS 18+ para clasificar comentarios de usuarios en el propio dispositivo, sin enviar texto a servidores externos y cumpliendo requisitos de privacidad.
- Enrutamiento de tickets de soporte: usar P(positivo) como señal para priorizar tickets con tono negativo o frustrado, con la ventaja de que el ECE de 0,0415 permite interpretar la probabilidad como una frecuencia esperada razonable.
- Investigación en ciencias sociales: etiquetar corpus multilingües de encuestas abiertas con un modelo pequeño (322M) y licencia Apache 2.0, reproducible gracias a la semilla y a los hashes publicados en `split/`.
- Preprocesado en pipelines de análisis de datos: clasificar grandes volúmenes de texto antes de un análisis posterior, ejecutando el modelo en un Mac con Apple Silicon en lugar de aprovisionar GPUs dedicadas.
- Filtrado de feedback interno: clasificar encuestas de empleados o comentarios de clientes B2B en los tres idiomas soportados y generar métricas de satisfacción por región.

## Benchmarks y rendimiento

Resultados declarados por el autor (`verified: false` en el model-index). Intervalos de confianza Wilson al 95%.

| Conjunto | n | Accuracy | IC 95% |
|---|---|---|---|
| Base zero-shot (holdout 300) | 300 | 55,7% | [50,0–61,2%] |
| Afinado (holdout 300) | 300 | 88,0% | [83,8–91,2%] |
| Afinado (test completo) | 1740 | 86,0% | [84,3–87,5%] |

| Idioma (test completo) | n | Accuracy | IC 95% |
|---|---|---|---|
| Inglés (en) | 580 | 90,2% | [87,5–92,3%] |
| Alemán (de) | 580 | 84,3% | [81,1–87,0%] |
| Español (es) | 580 | 83,4% | [80,2–86,3%] |

| Clase (test completo) | Accuracy |
|---|---|
| Positivo | 86,8% (755/870) |
| Negativo | 85,2% (741/870) |

| Calibración | ECE @T=1,0 | ECE @T=0,9 | ECE cruzado (T≈1,0) |
|---|---|---|---|
| Holdout 300 | 0,0534 | 0,0254 | 0,0271 |
| Test completo 1740 | 0,0416 | 0,0338 | 0,0415 |

El autor advierte de que la diferencia entre 88,0% y 86,0% no es significativa y que la estimación sobre 1740 ejemplos es simplemente más estrecha. La simetría perfecta entre clases observada en el holdout (88,0%/88,0%) desaparece con n=1740, donde aparece una ligera ventaja de la clase negativa.

## Requisitos de hardware

- Pesos en safetensors de 643.835.524 bytes (aproximadamente 0,64 GB), lo que corresponde a unos 322M parámetros en FP16.
- VRAM estimada para inferencia en FP16: en torno a 0,7–1,0 GB incluyendo activaciones y overhead del runtime; no se publica una cifra oficial.
- GPU recomendadas: el despliegue documentado es CoreML FP16 sobre Apple Silicon (macOS 15+ / iOS 18+); no se documentan requisitos para CUDA.
- Cabe holgadamente en cualquier GPU de consumo actual (RTX 3060 12 GB, RTX 4060, RTX 4090) y en memoria unificada de Mac con chip M1 o superior.
- Opciones de despliegue: CoreML (ruta oficial, carpeta `coreml/`); la librería declarada es `laya`, específica del modelo base. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la información disponible. Como referencia de categoría, el modelo base `convaiinnovations/laya-multilingual` (322M, mmBERT-base) obtiene un 55,7% de accuracy zero-shot en el holdout de 300 ejemplos, frente al 88,0% de esta versión afinada, lo que cuantifica la ganancia del ajuste fino. No hay datos disponibles para comparar con clasificadores de sentimiento multilingües de otros autores.

## Limitaciones y advertencias

- Solo cubre tres idiomas (en, es, de) y únicamente escritura latina; cualquier otro idioma o alfabeto queda fuera del alcance declarado.
- El modelo no tiene clase neutra: siempre asigna una probabilidad de sentimiento positivo, incluso ante textos ambiguos o sin carga emocional.
- El español es el idioma con peor rendimiento de los tres (83,4% frente a 90,2% en inglés), con un intervalo que baja hasta el 80,2%.
- La calibración con T=0,9 está sobreajustada al holdout de 300 ejemplos: la validación cruzada sugiere T≈1,0 y un ECE de 0,0415, superior al 0,0338 aparente. En producción conviene recalibrar con datos propios.
- El conjunto de entrenamiento es pequeño (900 ejemplos, 300 por idioma), lo que limita la cobertura de dominios y registros; el propio autor señala que la estimación de 88,0% era optimista.
- Los resultados están marcados como `verified: false`: son cifras declaradas por el autor, no replicadas de forma independiente.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de clasificaciones erróneas confiadas en dominios alejados de la distribución de entrenamiento.
- No se documentan análisis de sesgos demográficos, culturales o de dominio.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el dataset tienen sus propias condiciones que conviene verificar.
- La ruta de despliegue oficial es CoreML sobre Apple Silicon; fuera de ese ecosistema el soporte es incierto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ramg77/laya-sentiment-multilingual
- Modelo base: https://huggingface.co/convaiinnovations/laya-multilingual
- Dataset de entrenamiento: https://huggingface.co/datasets/tyqiangz/multilingual-sentiments
- No se han encontrado en la información disponible otros enlaces a papers, blogs, repositorios o demos.
