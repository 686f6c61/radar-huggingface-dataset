# obikastanya/statickd-iptc

## Resumen
StaticKD es un clasificador de temas de noticias basado en embeddings estáticos, publicado por el desarrollador independiente obikastanya. Asigna un artículo periodístico en cualquiera de sus idiomas soportados a una de las 17 categorías de nivel superior de la taxonomía IPTC Media Topics. El modelo es, literalmente, una tabla de 500.353 filas (una por token del vocabulario) y 17 columnas de logits, más un vector de sesgo de 17 valores; la inferencia consiste en tokenizar, promediar las filas de los tokens y sumar el sesgo.

Es un destilado del clasificador `classla/multilingual-IPTC-news-topic-classifier`, un XLM-RoBERTa-large de 559,9 millones de parámetros que actúa como profesor. El alumno parte de los embeddings estáticos de `minishlab/potion-multilingual-128M` (Model2Vec, 256 dimensiones, 101 idiomas) y se entrena con pérdida KL a temperatura 1 sobre 285.999 artículos etiquetados en 69 idiomas. Tras el entrenamiento, la capa lineal se pliega dentro de los embeddings, de modo que el resultado final es una única tabla.

Su relevancia práctica es la eficiencia extrema: 8,5 millones de parámetros, ejecución en un solo núcleo de CPU a varios cientos de artículos por segundo y dependencias limitadas a `numpy`, `tokenizers` y `safetensors`. Es una opción realista para filtrar o enrutar flujos de noticias multilingües donde un transformer resultaría demasiado lento o pesado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Embeddings estáticos promediados (Model2Vec) con capa lineal plegada en la tabla de tokens; sin transformer en inferencia |
| Parametros totales | 8.506.018 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens (se truncan los primeros 1.024) |
| Tipos de cuantizacion | Tabla en float16 y sesgo en float32; no se documentan otras cuantizaciones |
| Idiomas soportados | 69 idiomas de entrenamiento sobre un vocabulario preentrenado en 101 idiomas (af, am, ar, az, be, bg, bs, ca, cs, cy, da, de, el, en, es, et, eu, fa, fi, fr, gl, gu, he, hi, hr, hu, hy, id, is, it, ja, ka, kk, kn, ko, ky, lt, lv, mk, ml, mn, mr, ms, my, ne, nl, no, or, pl, ps, pt, ro, ru, sk, sl, so, sq, sr, sv, sw, ta, te, th, tl, tr, uk, ur, vi, zh) |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | safetensors (`model.safetensors`), más `tokenizer.json` y `config.json` |

## Arquitectura y entrenamiento
El modelo no contiene un transformer. La representación de un texto es la media de los embeddings estáticos de sus tokens, y la clasificación es una única transformación lineal sobre esa media. Como la operación es lineal, la matriz de pesos de la capa de salida se puede multiplicar por la matriz de embeddings tras el entrenamiento: el producto `T = E Wᵀ` da una tabla con una fila de 17 logits por token, y los embeddings de 256 dimensiones dejan de ser necesarios en inferencia. El tokenizador es el Unigram de potion-multilingual-128M, sensible a mayúsculas y sin normalización a minúsculas.

El entrenamiento se hizo en tres fases. Primero, destilación: el profesor XLM-RoBERTa-large etiquetó una vez 285.999 artículos en 69 idiomas y almacenó sus 17 logits por artículo; el alumno imitó esa distribución con pérdida KL a temperatura 1, entrenando conjuntamente embeddings y capa lineal. Segundo, plegado de la capa lineal en la tabla. Tercero, ensamblado: se entrenaron tres alumnos con semillas 0, 1 y 2, y el modelo publicado es la media de sus tablas y sesgos, con el coste de un solo modelo. En inferencia se descartan los tokens desconocidos y, si no queda ninguno, se usa el id de token 0; la media se calcula en float32, se suma el sesgo y se aplica softmax.

## Capacidades
- Clasificación de tema de noticias en 17 categorías IPTC de nivel superior (arte y cultura, conflicto, crimen y justicia, desastres, economía, educación, medio ambiente, salud, interés humano, trabajo, estilo de vida, política, religión, ciencia y tecnología, sociedad, deporte y meteorología).
- Clasificación multilingüe en 69 idiomas de entrenamiento, con vocabulario compartido de 101 idiomas.
- Salida de una distribución de probabilidad completa sobre las 17 etiquetas, no solo la etiqueta ganadora, lo que permite umbrales de confianza y enrutamiento selectivo.
- Inferencia en CPU pura con tres dependencias (`numpy`, `tokenizers`, `safetensors`), sin GPU ni framework de deep learning.
- No soporta tool calling, function calling, agentes, generación de texto, razonamiento multi-paso, visión ni audio: es exclusivamente un clasificador.

## Casos de uso
- Enrutamiento de un flujo de noticias multilingüe: clasificar cada artículo entrante por tema y dirigirlo a la sección o cola editorial correspondiente; el coste de un solo núcleo de CPU y varios cientos de artículos por segundo lo hace viable en tiempo real.
- Filtrado temático previo a indexación: descartar o etiquetar artículos por tema antes de almacenarlos en un buscador o un sistema de recomendación, reduciendo el volumen que llega a etapas más caras.
- Primera etapa delante del profesor: en el artículo, derivar al profesor cuantizado los artículos con probabilidad superior inferior a 0,8 igualó el macro-F1 de test del profesor (0,602 frente a 0,600) con 2,5 veces su throughput.
- Monitorización de medios para alertas: detectar de forma continua artículos de categorías sensibles (conflicto, desastres, crimen) en muchos idiomas con infraestructura mínima.
- Análisis de corpus históricos: etiquetar grandes archivos de noticias en lotes sobre CPU sin necesidad de GPU, algo relevante para proyectos de humanidades digitales o periodismo de datos.
- Clasificación en entornos con recursos restringidos: despliegue en dispositivos o contenedores sin acelerador, donde un XLM-RoBERTa-large de 559,9 millones de parámetros no cabría o sería demasiado lento.

## Benchmarks y rendimiento
La información proporcionada solo incluye un dato de evaluación: en el artículo, derivar al profesor cuantizado todos los artículos con probabilidad superior inferior a 0,8 alcanzó un macro-F1 de test de 0,602, frente a 0,600 del profesor, con 2,5 veces el throughput del profesor. No se han publicado en la información disponible resultados desglosados por idioma ni comparaciones con otros clasificadores en MMLU, HumanEval, GSM8K u otros benchmarks estándar, que además no aplican a esta tarea.

## Requisitos de hardware
- VRAM estimada: no aplica; la inferencia está diseñada para CPU. La tabla de 500.353 tokens × 17 etiquetas en float16 ocupa aproximadamente 17 MB, más el sesgo y el tokenizador.
- GPU recomendadas: ninguna necesaria; cualquier GPU serviría solo para acelerar marginalmente operaciones de búsqueda y media.
- Cabe en cualquier GPU de consumo y en CPU de un solo núcleo; no requiere acelerador.
- Opciones de despliegue: script propio `statickd_inference.py` con `numpy`, `tokenizers` y `safetensors`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no encajan con este tipo de modelo.
- Latencia y throughput: varios cientos de artículos por segundo en un solo núcleo de CPU, según la model card; no se proporcionan cifras más precisas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Notas |
|---|---|---|---|---|---|
| StaticKD (este modelo) | 8,5 M | 1.024 tokens | Embeddings estáticos promediados | cc-by-sa-4.0 | Destilado del profesor; CPU, cientos de artículos/s |
| classla/multilingual-IPTC-news-topic-classifier (profesor) | 559,9 M | no disponible en la información | XLM-RoBERTa-large | no disponible en la información | Mayor coste computacional; macro-F1 de test 0,600 |
| StaticKD-compact | no disponible en la información | no disponible | Variante con vocabulario podado | no disponible en la información | Falla en varios idiomas según su model card |
| potion-multilingual-128M | 128 M (según nombre) | no disponible | Model2Vec | no disponible en la información | Base de embeddings del alumno; no es un clasificador IPTC |

## Limitaciones y advertencias
- Solo clasificación de etiqueta única sobre los 17 temas de nivel superior; no cubre niveles inferiores de IPTC ni clasificación multietiqueta.
- Diseñado para artículos de noticias con título y cuerpo; no es fiable con titulares sueltos, publicaciones en redes sociales ni texto que no sea periodístico.
- El artículo usó título y cuerpo truncados a las primeras 512 palabras; el modelo solo procesa los primeros 1.024 tokens, por lo que el contenido posterior se ignora.
- Los artículos de entrenamiento tenían al menos 75 palabras (200 caracteres en chino, japonés, tailandés y birmano); textos más cortos quedan fuera del dominio previsto.
- Idiomas ausentes tanto en los datos de entrenamiento como en el preentrenamiento de XLM-R pueden degradar la precisión sin aviso; la model card recomienda monitorización por idioma.
- Riesgo de alucinación en el sentido de asignar con alta confianza un tema incorrecto en textos atípicos o ambiguos; conviene usar umbrales de confianza y revisión humana.
- La licencia cc-by-sa-4.0 impone compartir bajo la misma licencia las obras derivadas, lo que puede condicionar su uso comercial en productos propietarios.
- No debe usarse para decisiones sobre personas ni usos de alto riesgo sin revisión humana.
- La variante StaticKD-compact, publicada por separado, falla en varios idiomas según su propia model card; no debe confundirse con este modelo.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/obikastanya/statickd-iptc
- Código y reproducción: https://github.com/obikastanya/statickd-iptc
- Datos, anotaciones y predicciones del artículo: https://doi.org/10.5281/zenodo.24646310
- Variante compacta: https://huggingface.co/obikastanya/statickd-iptc-compact
- Modelo profesor: https://huggingface.co/classla/multilingual-IPTC-news-topic-classifier
- Modelo base de embeddings: https://huggingface.co/minishlab/potion-multilingual-128M
