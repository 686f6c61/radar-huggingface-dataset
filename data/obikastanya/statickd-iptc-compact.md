# obikastanya/statickd-iptc-compact

## Resumen

StaticKD-compact es un clasificador de temas periodísticos multilingüe desarrollado por obikastanya. Asigna un artículo de noticias a una de las 17 categorías de nivel superior de la taxonomía IPTC Media Topic. No es un transformer generativo: es una tabla estática que contiene 17 logits por cada token de su vocabulario. La inferencia consiste en tokenizar el texto, promediar las filas correspondientes a sus tokens y sumar un vector de sesgo, de modo que solo requiere `numpy`, `tokenizers` y `safetensors`.

El modelo se construye por destilación de conocimiento a partir de `classla/multilingual-IPTC-news-topic-classifier`, un XLM-RoBERTa-large de 559,9 millones de parámetros que actúa como profesor. Las embeddings de partida provienen de `minishlab/potion-multilingual-128M`, un modelo Model2Vec que sitúa los tokens de 101 idiomas en un espacio compartido de 256 dimensiones. La variante compact recorta el vocabulario del modelo StaticKD completo, eliminando los tokens que aparecen menos de 10 veces en los datos de entrenamiento.

Con 5.702.514 parámetros reales en safetensors, un fichero de 23 MiB y 277 MiB de RAM en inferencia, el modelo está pensado para pipelines de altísimo volumen sobre CPU. Su relevancia radica en el coste: procesa unos 601 artículos por segundo en un solo núcleo, pero a cambio de una pérdida notable de precisión frente a la versión completa en idiomas con tokens poco frecuentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tabla estática de embeddings promediados (Model2Vec) con capa lineal plegada; sin transformer |
| Parametros totales | 5.702.514 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | primeros 1.024 tokens del texto |
| Tipos de cuantizacion | float16 para la tabla de tokens, float32 para el sesgo; sin otras cuantizaciones publicadas |
| Idiomas soportados | 69 idiomas de entrenamiento; lista declarada de 101 idiomas en las embeddings base (af, am, ar, az, be, bg, bs, ca, cs, cy, da, de, el, en, es, et, eu, fa, fi, fr, gl, gu, he, hi, hr, hu, hy, id, is, it, ja, ka, kk, kn, ko, ky, lt, lv, mk, ml, mn, mr, ms, my, ne, nl, no, or, pl, ps, pt, ro, ru, sk, sl, so, sq, sr, sv, sw, ta, te, th, tl, tr, uk, ur, vi, zh) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors |
| Modelo base | minishlab/potion-multilingual-128M |
| Tarea | text-classification (17 etiquetas IPTC Media Topic) |
| Tamano de fichero | 23 MiB |
| RAM en inferencia | 277 MiB |
| Vocabulario | 335.441 tokens (frente a 500.353 en StaticKD) |
| Dependencias de inferencia | numpy, tokenizers, safetensors |

## Arquitectura y entrenamiento

El modelo no emplea una arquitectura transformer. Se trata de una destilación en tres fases. Primero, el profesor XLM-RoBERTa-large etiquetó 285.999 artículos de noticias en 69 idiomas una sola vez, almacenando sus 17 logits por artículo. Después se entrenó un estudiante que imita la distribución del profesor con una pérdida de divergencia KL a temperatura 1: el estudiante promedia las embeddings estáticas de los tokens del artículo y aplica una única capa lineal, partiendo de las embeddings de potion-multilingual-128M y entrenando embeddings y capa de forma conjunta.

Segundo, como la capa de clasificación es lineal, se pliega dentro de las embeddings tras el entrenamiento, produciendo una tabla `T = E Wᵀ` con una fila de 17 logits por token. Tercero, se entrenaron tres estudiantes con semillas 0, 1 y 2, y se promediaron sus tablas y sesgos en un único modelo. La variante compact recorta además el vocabulario sin reentrenar: elimina todo token que aparezca menos de 10 veces en los datos de entrenamiento, conservando siempre los caracteres individuales para que cualquier texto siga siendo tokenizable. El tokenizador es un Unigram sensible a mayúsculas, sin normalización a minúsculas. La inferencia descarta los tokens desconocidos y, si no queda ninguno, usa el id 0.

## Capacidades

- Clasificación de artículos de noticias en 17 temas de nivel superior de la taxonomía IPTC Media Topic.
- Procesamiento multilingüe sobre 69 idiomas de entrenamiento, con embeddings compartidas de 101 idiomas.
- Inferencia puramente CPU con dependencias mínimas (numpy, tokenizers, safetensors).
- Throughput alto: 601 artículos por segundo en un solo núcleo.
- Entrada de título y cuerpo, truncada a los primeros 1.024 tokens.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No genera texto, código ni matemáticas: es exclusivamente un clasificador.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Enrutado de un flujo de noticias en tiempo real: dado el throughput de 601 artículos por segundo en un núcleo, permite clasificar por tema un feed completo antes de derivarlo a secciones o colas de procesamiento, siempre que los idiomas estén bien cubiertos.
- Filtrado temático previo a indexación: en un pipeline de búsqueda o archivado, el modelo asigna el tema IPTC de forma barata y descarta o etiqueta artículos antes de pasarlos a modelos más costosos.
- Moderación y organización de agregadores multilingües: con 277 MiB de RAM, cabe en el mismo servidor que otros servicios y clasifica titulares y cuerpos de varios idiomas sin GPU.
- Etiquetado masivo de corpus históricos: al no necesitar acelerador, se puede ejecutar sobre lotes de cientos de miles de artículos en máquinas modestas para generar metadatos IPTC.
- Componente de bajo coste en sistemas de recomendación de noticias: la etiqueta de tema sirve como señal de filtrado colaborativo o de perfilado de usuario sin añadir latencia perceptible.
- Clasificación en entornos con restricciones de memoria: cuando la RAM es la restricción principal y todos los idiomas objetivo tienen datos de entrenamiento abundantes, la variante compact reduce el consumo a la mitad frente a StaticKD.
- Preetiquetado para anotación humana: genera una primera categoría IPTC que el anotador revisa, acelerando la curación de datasets periodísticos.

## Benchmarks y rendimiento

| Metrica | StaticKD-compact | StaticKD | Profesor (XLM-R-large) |
|---|---|---|---|
| Macro-F1 en test | 0,484 | 0,545 | no disponible |
| Accuracy en test | 0,544 | 0,641 | no disponible |
| Accuracy en bengalí, malayalam, odia y panyabí | 0,013 | 0,624 | 0,738 |
| Accuracy en el resto de idiomas | 0,578 | no disponible | no disponible |
| Macro-F1 en conjunto de desarrollo (4 idiomas) | 0,754 | 0,761 | no disponible |
| RAM del modelo | 277 MiB | 501 MiB | no disponible |
| Tamano de fichero | 23 MiB | 34 MiB | no disponible |
| Throughput en un nucleo | 601 art./s | 539 art./s | no disponible |

La diferencia pareada de accuracy de 0,060 [0,003–0,100] no resulta significativa tras la corrección de Holm en el bootstrap principal del artículo (p = 0,090), pero sí lo es en el bootstrap estratificado por fuente del conjunto de test (p = 0,018).

## Requisitos de hardware

- VRAM: no aplica; la inferencia es en CPU y consume 277 MiB de RAM.
- GPU recomendadas: ninguna necesaria; el modelo no está diseñado para GPU.
- Cabe en cualquier GPU consumer, pero no aporta ventaja ejecutarlo en ella.
- Opciones de despliegue: inferencia directa con numpy, tokenizers y safetensors mediante `statickd_inference.py`; no hay soporte publicado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 601 artículos por segundo en un solo núcleo, frente a 539 de StaticKD.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Macro-F1 test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| StaticKD-compact | 5,7 M | 1.024 tokens | 0,484 | CC BY-SA 4.0 | Hugging Face |
| StaticKD | no disponible (tabla de 500.353 × 17) | 1.024 tokens | 0,545 | no disponible | Hugging Face |
| Profesor classla/multilingual-IPTC-news-topic-classifier | 559,9 M | no disponible | no disponible | no disponible | Hugging Face |

Frente a la versión completa, la compact gana en RAM (277 frente a 501 MiB), tamano (23 frente a 34 MiB) y throughput (601 frente a 539 artículos por segundo), pero pierde 0,061 puntos de macro-F1 y sufre un colapso casi total en idiomas con tokens poco frecuentes. El profesor, un XLM-RoBERTa-large, alcanza 0,738 de accuracy en esos cuatro idiomas frente a 0,013 de la variante compact.

## Limitaciones y advertencias

- Precisión casi nula en bengalí, malayalam, odia y panyabí: al menos el 67 % de las ocurrencias de tokens en esos idiomas proceden de tokens eliminados, y la accuracy cae a 0,013.
- El recorte del vocabulario altera la tokenización: las palabras con tokens eliminados se dividen en piezas más cortas, por lo que el modelo lee tokens distintos que StaticKD sobre el mismo texto.
- El autor recomienda usar el modelo StaticKD completo salvo que la RAM sea la restricción principal y todos los idiomas objetivo estén bien cubiertos.
- Riesgo de alucinación no aplicable en el sentido generativo, pero sí de clasificaciones erróneas en textos cortos, dominios alejados de noticias o idiomas poco representados.
- Sesgos potenciales derivados de la distribución de los 285.999 artículos de entrenamiento y de las etiquetas del profesor; no se documentan análisis de sesgo específicos.
- Licencia CC BY-SA 4.0: impone atribución y compartir bajo la misma licencia las obras derivadas, lo que puede condicionar el uso comercial.
- Entrada limitada a los primeros 1.024 tokens; el artículo de referencia usó título y cuerpo truncados a las primeras 512 palabras.
- Los artículos de entrenamiento tenían al menos 75 palabras (200 caracteres para chino, japonés y tailandés), lo que sugiere bajo rendimiento en textos muy breves.
- No hay soporte publicado para servidores de inferencia estándar (vLLM, TGI, Ollama), por lo que la integración requiere el script propio del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/obikastanya/statickd-iptc-compact
- Modelo StaticKD completo: https://huggingface.co/obikastanya/statickd-iptc
- Codigo y reproduccion: https://github.com/obikastanya/statickd-iptc
- Datos, anotaciones y predicciones (Zenodo): https://doi.org/10.5281/zenodo.24646310
- Modelo profesor: https://huggingface.co/classla/multilingual-IPTC-news-topic-classifier
- Embeddings base: https://huggingface.co/minishlab/potion-multilingual-128M
