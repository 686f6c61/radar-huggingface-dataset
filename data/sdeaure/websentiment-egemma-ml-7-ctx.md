# SDeaure/websentiment-egemma-ml-7-ctx

## Resumen

WebSentiment EmbeddingGemma ML-7 con contexto es un clasificador de sentimiento de siete niveles (de -3 a +3) para texto web en ingles, frances, espanol, aleman, italiano y portugues. Lo desarrolla el usuario independiente SDeaure como variante "con contexto" de su modelo principal websentiment-egemma-ml-7, y su proposito es resolver un problema concreto: la clasificacion de sentimiento a nivel de segmento cuando el significado depende del documento completo (por ejemplo, a quien se refiere un pronombre o una ironia preparada dos frases antes).

Tecnicamente no es un transformer entrenado de cero, sino una sonda lineal (regresion logistica multinomial) montada sobre el encoder congelado google/embeddinggemma-300m. Para cada segmento se calculan dos vectores de 768 dimensiones L2-normalizados (uno del segmento, hasta 256 tokens, y otro del documento completo, hasta 2.048 tokens) que se concatenan en 1.536 dimensiones; la cabeza resultante es un unico fichero JSON de 240 KB. El modelo base tiene 300 millones de parametros y una ventana de contexto de 2.048 tokens.

Es relevante por su enfoque de coste minimo: en lugar de afinar un LLM, reutiliza embeddings congelados y demuestra con un control experimental que la mejora proviene realmente del contexto y no de la dimensionalidad extra. Esta marcado como experimental y solo se ha evaluado contra etiquetas generadas por un LLM, no contra anotaciones humanas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sonda lineal (regresion logistica multinomial) sobre encoder congelado google/embeddinggemma-300m |
| Parametros totales | 300 M (encoder base) + cabeza logistica de 240 KB |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens para el documento; 256 tokens para el segmento |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, fr, es, de, it, pt |
| Licencia | CC BY 4.0 |
| Formato de pesos | head-ctx.json y head-ctx.npz (cabeza); script websentiment_ctx.py; encoder en safetensors via Hugging Face |

## Arquitectura y entrenamiento

La arquitectura es un pipeline de dos etapas con encoder congelado. Primero, google/embeddinggemma-300m genera dos embeddings por segmento usando el prefijo `task: classification | query: `, L2-normalizados a 768 dimensiones: uno del segmento (maximo 256 tokens) y otro del documento completo (maximo 2.048 tokens). Ambos se concatenan en un vector de 1.536 dimensiones. Sobre ese vector se aplica una regresion logistica multinomial de scikit-learn con `LogisticRegression(C=1)`, sin ponderacion de clases, sobre embeddings centrados con medias propias por vector (`mean_segment` y `mean_document` almacenadas en `head-ctx.json`).

El entrenamiento usa la parte web del split `train` del dataset WebSentiment ML-7: 367.667 segmentos procedentes de FineWeb y FineWeb-2, etiquetados de -3 a +3 por Claude Sonnet 5.5 con el documento completo a la vista. Se entreno sobre la version 1.0 del dataset, antes del filtrado de contenido de la version 1.1 (que elimino 555 pasajes con contenido sexual, de odio o graficamente violento). La innovacion destacable es el diseno del control experimental: una cabeza entrenada igual pero con el documento de otra pagina del mismo idioma no obtiene mejora, lo que aísla el efecto del contexto frente al de la dimensionalidad.

## Capacidades

- Clasificacion de sentimiento en 7 niveles (-3 a +3) de segmentos de texto web.
- Lectura "en contexto": puntua cada segmento teniendo en cuenta el documento completo del que procede.
- Multilingue en 6 idiomas: ingles, frances, espanol, aleman, italiano y portugues.
- Funciona tambien con textos aislados (una frase como su propio documento), rindiendo a nivel del modelo principal.
- Codificacion del documento una sola vez por llamada, con reutilizacion de embeddings precalculados mediante `segment_embeddings=` y `document_embedding=`.
- Centrado sobre corpus propio mediante `means=(mean_segment, mean_document)`.
- No soporta tool calling, function calling, agentes, vision ni audio: es un clasificador, no un modelo generativo.

## Casos de uso

- Analisis de sentimiento SEO a nivel de seccion: para una pagina larga, se divide en parrafos y se puntua cada uno con el documento completo como contexto, lo que permite detectar secciones con tono negativo dentro de una pagina globalmente positiva.
- Monitorizacion de reputacion de marca en sitios web: al procesar articulos o resenas con estructura compleja, el modelo captura referencias pronominales e ironias que una clasificacion por frase aislada perderia.
- Auditoria de contenido editorial multilingue: con soporte para seis idiomas, permite puntuar de forma homogenea un corpus de paginas en en, fr, es, de, it y pt con un unico pipeline.
- Filtrado de resenas de producto en marketplaces: para resenas largas con varios parrafos, el modelo contextualiza cada afirmacion respecto al conjunto y reduce falsos positivos por frases sarcasticas o condicionales.
- Etiquetado de datasets de sentimiento a bajo coste: al ser una cabeza de 240 KB sobre un encoder congelado, se puede aplicar a grandes volumenes de texto sin GPU de gama alta y servir como preetiquetador para revision humana.
- Investigacion en sondas lineales: sirve como caso de estudio reproducible de como el contexto documental mejora una sonda lineal sobre embeddings, con control experimental incluido (documento ajeno como linea base).
- Enriquecimiento de pipelines de analitica web: integrable en un proceso que ya tenga el HTML o el texto de la pagina, ya que el documento se codifica una sola vez por llamada y los embeddings pueden precargarse.

## Benchmarks y rendimiento

Evaluacion sobre el split `eval_natural` del dataset WebSentiment ML-7 (segmentos web aleatorios de FineWeb y FineWeb-2, 6 idiomas, documentos no vistos en entrenamiento). Las etiquetas proceden del mismo LLM que los datos de entrenamiento, por lo que el test favorece a ambas cabezas y no esta validado contra humanos.

| Cabeza | Centrado | Macro-F1, 7 niveles | Exacto dentro de ±1 | Macro-F1, 3 clases |
|---|---|---|---|---|
| Modelo principal (solo segmento) | corpus | 0.539 | 0.947 | 0.770 |
| Este modelo (segmento + documento) | corpus | 0.565 | 0.955 | 0.780 |
| Segmento + documento ajeno (control) | corpus | 0.534 | 0.946 | 0.767 |
| Modelo principal (solo segmento) | referencia | 0.532 | 0.952 | 0.775 |
| Este modelo (segmento + documento) | referencia | 0.544 | 0.960 | 0.781 |

Rendimiento por idioma (Macro-F1, 7 niveles):

| Idioma | Centrado corpus | Centrado referencia |
|---|---|---|
| EN | 0.582 | 0.541 |
| FR | 0.575 | 0.559 |
| ES | 0.572 | 0.547 |
| DE | 0.510 | 0.496 |
| IT | 0.548 | 0.549 |
| PT | 0.603 | 0.573 |

Sin contexto (frase como su propio documento): 0.676 con centrado corpus y 0.649 con referencia sobre los 9 benchmarks humanos del modelo principal, frente a 0.673 y 0.641 del modelo principal. La mejora contextual se concentra en los niveles extremos (F1 de -3: de 0.343 a 0.396; de +3: de 0.510 a 0.545).

## Requisitos de hardware

- VRAM estimada: el encoder EmbeddingGemma-300m en precision completa ocupa aproximadamente 1,2 GB (300 M de parametros en fp16); en fp32, alrededor de 2,4 GB. La cabeza logistica anade unos pocos MB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; A100, H100 o RTX 4090 no son necesarias para este modelo.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060 o superiores, e incluso en CPU para volumenes moderados.
- Opciones de despliegue: sentence-transformers >= 5 y transformers >= 4.56 para el encoder, mas el script websentiment_ctx.py para la cabeza. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo. El encoder EmbeddingGemma esta restringido (gated): hay que aceptar sus terminos en Hugging Face y autenticarse con `hf auth login`.
- Latencia y throughput: no disponible. El documento se codifica una sola vez por llamada, y se pueden pasar embeddings precalculados para evitar recodificaciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WebSentiment EmbeddingGemma ML-7 ctx (este) | 300 M + cabeza 240 KB | 2.048 tokens (documento) | Sonda lineal sobre encoder congelado, con contexto documental | CC BY 4.0 | Hugging Face |
| websentiment-egemma-ml-7 (modelo principal) | 300 M + cabeza | 256 tokens (segmento) | Sonda lineal solo sobre el segmento | CC BY 4.0 | Hugging Face |
| google/embeddinggemma-300m | 300 M | 2.048 tokens | Encoder de embeddings de proposito general | Terminos de EmbeddingGemma (gated) | Hugging Face |

No se dispone de datos de benchmarks de clasificadores de sentimiento comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Experimental: solo se ha medido contra etiquetas generadas por un LLM; no hay validacion contra anotaciones humanas.
- Los documentos de entrenamiento tienen una mediana de 391 tokens y un maximo de 1.502; el comportamiento en paginas mucho mas largas (truncadas a 2.048 tokens) o muy cortas no esta medido. Para paginas largas puede funcionar mejor una ventana de seccion o parrafo alrededor del segmento.
- Solo hay una cabeza, entrenada con el prefijo de clasificacion; no existe variante sin prefijo ni snippet para transformers.js.
- Hereda las limitaciones del modelo principal: dificultades con ironia y frases mixtas, y niveles extremos atraidos hacia su vecino.
- El dataset de entrenamiento es la version 1.0, anterior al filtrado de contenido que elimino 555 pasajes con contenido sexual, de odio o graficamente violento; el modelo puede haber absorbido patrones de ese material.
- El encoder base esta restringido y sujeto a sus propios terminos de uso, independientes de la licencia CC BY 4.0 de la cabeza.
- La licencia CC BY 4.0 permite uso comercial con atribucion, pero el uso del encoder EmbeddingGemma queda sujeto a las condiciones de Google.
- No es un modelo generativo: no admite tool calling, agentes ni razonamiento multi-paso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SDeaure/websentiment-egemma-ml-7-ctx
- Modelo principal: https://huggingface.co/SDeaure/websentiment-egemma-ml-7
- Dataset: https://huggingface.co/datasets/SDeaure/websentiment-ml-7
- Demo: https://huggingface.co/spaces/SDeaure/websentiment-demo
- Encoder base: https://huggingface.co/google/embeddinggemma-300m
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
