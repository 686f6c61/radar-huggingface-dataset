# NOSIBLE/world-v2-boilerplate

## Resumen

world-v2-boilerplate es un modelo de clasificación de texto desarrollado por NOSIBLE que etiqueta cada fragmento (bloque tipo párrafo) de una página web como contenido principal o como una de 15 categorías de boilerplate (navegación, banners de cookies, avisos legales, promociones de suscripción, etc.). El modelo lee la página completa de una vez, lo que le permite distinguir una historia ajena en el pie de página del texto propio de la página, o la firma de un autor de la de otra noticia. Para cada fragmento devuelve una probabilidad sobre 16 clases.

Se trata de un fine-tune de jhu-clsp/mmBERT-small, un encoder ModernBERT multilingüe de aproximadamente 140 millones de parámetros, entrenado sobre páginas web en 75 idiomas. El modelo resuelve un problema clásico de extracción de contenido web: separar el texto periodístico o editorial relevante del ruido estructural (menús, avisos de cookies, disclaimers financieros, secciones de comentarios) que contamina los pipelines de scraping, indexación y análisis documental.

Es relevante ahora porque los pipelines de extracción de contenido para RAG, monitorización de medios y datasets de entrenamiento necesitan clasificadores ligeros, multilingües y con contexto de página completa que funcionen en GPU de consumo. Con 140M de parámetros y salida calibrada (ECE de 0,0104), cubre ese hueco sin requerir modelos generativos grandes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), fine-tune de jhu-clsp/mmBERT-small |
| Parametros totales | 140.647.696 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventanas de hasta 2.048 tokens por llamada (empaquetado de página completa) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; inferencia de referencia en bfloat16) |
| Idiomas soportados | multilingüe; entrenado sobre páginas web en 75 idiomas, evaluado en 71 idiomas |
| Licencia | MIT |
| Formato de pesos | safetensors (carga como ModernBertForSequenceClassification) |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT de unos 140M de parámetros, inicializado desde jhu-clsp/mmBERT-small y adaptado a clasificación de secuencias con 16 clases de salida. La innovación clave no está en la arquitectura sino en el procedimiento de inferencia: la página se empaqueta en ventanas de hasta 2.048 tokens y se promedia la representación de los tokens propios de cada fragmento antes del clasificador, de modo que cada etiqueta se predice con el contexto del resto de la página. Por eso el autor insiste en pasar el título y todos los fragmentos en orden de página en una sola llamada, y en usar el script `boilerplate_inference.py` en lugar del forward estándar del modelo.

Los datos de entrenamiento consisten en páginas web multilingües (75 idiomas). Las etiquetas de referencia (gold labels) provienen de modelos de lenguaje grandes, no de anotación humana. La evaluación se realizó sobre 654.796 fragmentos de validación procedentes de 59.697 páginas no vistas durante el entrenamiento, en 71 idiomas, con un subconjunto específico de "texto nunca visto" (fragmentos cuyo texto exacto no aparece en ninguna página de entrenamiento) para medir la generalización a sitios nuevos.

## Capacidades

- Clasificación multietiqueta de fragmentos de página web en 16 clases: contenido, firma de autor, atribución de fuente, pie de foto, otra historia, navegación, prompt de suscripción, compartir en redes, publicidad, banner de cookies, disclaimer legal, disclaimer de asesoramiento financiero, disclaimer de declaraciones prospectivas, información del editor, sección de comentarios y otros.
- Comprensión del contexto de página completa: distingue el texto propio de la página de historias ajenas o firmas de otras noticias presentes en la misma página.
- Salida probabilística por clase (softmax sin calibración adicional), con error de calibración esperado de 0,0104.
- Capacidad multilingüe: entrenado en 75 idiomas y evaluado en 71.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un clasificador de secuencias, no un modelo generativo.
- No dispone de modo de razonamiento (thinking), visión ni audio.

## Casos de uso

- Extracción de contenido para RAG: filtrar navegación, banners de cookies, avisos legales y publicidad antes de trocear y vectorizar páginas web, de modo que los embeddings se generen solo sobre el texto principal y mejoren la precisión de la recuperación.
- Monitorización de medios y clipping de prensa: separar titulares y cuerpo de noticias de los teasers de otras historias y de los pies de foto, permitiendo construir resúmenes y alertas fiables a partir de fuentes heterogéneas.
- Construcción de datasets de entrenamiento: limpiar corpus web masivos multilingües eliminando boilerplate repetido (footers, disclaimers) que de otro modo sesga el entrenamiento de modelos de lenguaje.
- Cumplimiento y auditoría de contenido financiero: identificar los disclaimers de asesoramiento financiero y de declaraciones prospectivas en páginas de inversores, útil para revisiones regulatorias o para separar advertencias legales del contenido sustantivo.
- Análisis de accesibilidad y UX de sitios: cuantificar qué proporción de una página es navegación, promoción de suscripción o publicidad frente a contenido real, como métrica de calidad editorial o de densidad informativa.
- Detección de paywalls y prompts de conversión: clasificar mensajes de suscripción y muros de pago para medir su presencia y ubicación en medios digitales, o para adaptar pipelines de scraping que deban saltarlos.
- Enriquecimiento de metadatos editoriales: extraer automáticamente firmas de autor y fechas de publicación a partir de la clase author_byline, alimentando sistemas de catalogación o de atribución de autoría.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 654.796 fragmentos de validación de 59.697 páginas no vistas, en 71 idiomas (medias macro sobre las 16 clases; las etiquetas de referencia provienen de modelos de lenguaje grandes):

| Conjunto | Fragmentos | Macro P | Macro R | Macro F1 |
|---|---:|---:|---:|---:|
| Todos los fragmentos de validación | 654.796 | 0,8889 | 0,8837 | 0,8858 |
| Texto nunca visto | 560.130 | 0,8252 | 0,7927 | 0,8046 |

La calibración de la probabilidad de la clase predicha es buena, con un error de calibración esperado (ECE) de 0,0104. No se han publicado comparaciones con otros clasificadores de boilerplate en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 140M de parámetros en bfloat16 los pesos ocupan aproximadamente 0,28 GB, por lo que en la práctica cabe en cualquier GPU con 2 GB o más, incluyendo GPUs integradas modestas.
- GPU recomendadas: cualquier GPU moderna es suficiente; el autor indica ejecutar en GPU con bfloat16. Una RTX 4090, A100 o H100 ofrecen un throughput muy alto, pero no son necesarias.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo reciente (por ejemplo, series RTX 20xx en adelante) e incluso en CPU para volúmenes moderados.
- Opciones de despliegue: transformers (script `boilerplate_inference.py` proporcionado por el autor), text-embeddings-inference (el repo incluye el tag endpoints_compatible) y, en general, cualquier runtime que cargue safetensors con transformers>=5.0.
- Latencia y throughput: no disponibles de forma explícita; al ser un encoder de 140M con ventanas de 2.048 tokens, se espera un throughput alto en GPU, pero no se han publicado cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| world-v2-boilerplate | 140,6M | ventanas de 2.048 tokens | Clasificación de boilerplate en 16 clases, multilingüe | MIT | Hugging Face |
| jhu-clsp/mmBERT-small (modelo base) | ~140M | encoder ModernBERT multilingüe | Representaciones y clasificación genérica | no disponible en la información | Hugging Face |
| Clasificadores de contenido web tipo trafilatura/readability | no aplica (heurísticos) | página completa | Extracción de contenido principal (binaria) | varias licencias open source | Bibliotecas |

La comparación con alternativas específicas de clasificación de boilerplate multilingüe no está disponible en la información proporcionada. Frente a extractores heurísticos como readability o trafilatura, la diferencia principal es que este modelo ofrece 16 clases finas y salida probabilística en lugar de una decisión binaria de contenido/no contenido.

## Limitaciones y advertencias

- Las etiquetas de referencia del entrenamiento y la evaluación provienen de modelos de lenguaje grandes, no de anotadores humanos, por lo que heredan sus sesgos y errores de etiquetado.
- El rendimiento cae en texto nunca visto (F1 macro de 0,8046 frente a 0,8858 en el conjunto completo), que es el escenario realista en sitios nuevos.
- El modelo requiere pasar la página completa (título y todos los fragmentos en orden) en una sola llamada; usarlo fragmento a fragmento degrada la calidad porque pierde el contexto de página.
- No debe usarse el forward estándar de ModernBertForSequenceClassification: el script `boilerplate_inference.py` implementa el empaquetado en ventanas y el pooling por fragmento necesarios; una reimplementación incorrecta produce resultados erróneos.
- La salida es softmax sin calibración adicional; aunque la calibración global es buena (ECE 0,0104), no se garantiza por clase ni por dominio.
- Es un clasificador, no un generador: no razona, no sigue instrucciones ni soporta tool calling.
- La licencia MIT permite uso comercial, pero conviene revisar las condiciones del modelo base jhu-clsp/mmBERT-small, cuya licencia no se detalla en la información disponible.
- No se especifican los idiomas concretos soportados ni posibles sesgos por idioma o tipo de sitio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NOSIBLE/world-v2-boilerplate
- Modelo base jhu-clsp/mmBERT-small: https://huggingface.co/jhu-clsp/mmBERT-small
- Repositorio nosible-py (imagen de portada y utilidades): https://github.com/NosibleAI/nosible-py
