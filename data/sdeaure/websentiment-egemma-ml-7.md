# SDeaure/websentiment-egemma-ml-7

## Resumen

WebSentiment EmbeddingGemma ML-7 es una cabeza de clasificación de sentimiento de siete niveles (de -3, muy negativo, a +3, muy positivo) para texto web en ingles, frances, espanol, aleman, italiano y portugues. No se trata de un modelo generativo ni de un encoder afinado: es una regresion logistica multinomial entrenada sobre embeddings congelados de google/embeddinggemma-300m. El encoder no se modifica en ningun momento, y la cabeza en si ocupa un unico fichero JSON de 119 KB (7 x 768 pesos, 7 sesgos y un vector de medias).

El modelo resuelve un problema muy concreto: asignar una polaridad fina y graduada a fragmentos de texto web (resenas, descripciones de producto, parrafos de paginas) sin necesidad de desplegar un LLM. Al mantener el encoder congelado, los mismos embeddings pueden servir simultaneamente para busqueda, clustering y sentimiento, y la cabeza se ejecuta en el navegador mediante transformers.js. Es relevante para pipelines de SEO, analisis de opiniones a escala y clasificacion en el borde (edge) donde el coste por inferencia y la latencia importan.

El autor es SDeaure y el modelo se publica bajo licencia CC-BY-4.0. El repositorio tiene un tamano de 0.0 GB (solo contiene la cabeza y el codigo de inferencia), y el modelo base es google/embeddinggemma-300m, que esta sujeto a sus propios terminos de acceso restringido en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresion logistica multinomial (linear probe) sobre embeddings congelados de EmbeddingGemma-300m |
| Parametros totales | 7 x 768 pesos + 7 sesgos + 1 vector de medias (119 KB en JSON); el encoder base tiene 300M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens maximo por texto (recorte del encoder) |
| Tipos de cuantizacion | El encoder base admite q8 en transformers.js; la cabeza es JSON en coma flotante, sin cuantizacion propia |
| Idiomas soportados | Ingles, frances, espanol, aleman, italiano, portugues |
| Licencia | CC-BY-4.0 |
| Formato de pesos | JSON (head.json y head-noprefix.json); el encoder se obtiene aparte en safetensors u ONNX |

## Arquitectura y entrenamiento

La arquitectura es un clasificador lineal de siete clases entrenado sobre representaciones de EmbeddingGemma-300m. Cada texto se codifica con el prefijo `task: classification | query: ` (equivalente a `prompt_name="Classification"` en sentence-transformers), se trunca a 256 tokens, se normaliza en L2 y se mantiene a 768 dimensiones sin truncamiento Matryoshka. Sobre ese vector se aplica una regresion logistica multinomial que devuelve una probabilidad por cada nivel de sentimiento. Antes de la cabeza, el embedding se centra restando la media del corpus o la media de referencia incluida en head.json.

Se proporcionan dos cabezas: head.json, que espera embeddings con prefijo, y head-noprefix.json, para embeddings sin prefijo. Mezclarlas cuesta entre 3 y 10 puntos de macro-F1, segun la model card. El dataset de entrenamiento es SDeaure/websentiment-ml-7. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO (no aplica a un clasificador lineal). La innovacion tecnica principal es el desacoplamiento encoder/cabeza: el encoder congelado permite reutilizar los mismos embeddings para varias tareas y ejecutar la clasificacion en el navegador.

## Capacidades

- Clasificacion de sentimiento en siete niveles (-3 a +3) con probabilidad por clase.
- Resumen `expected`: media ponderada por probabilidad, de -3 a +3, util para ranking y promediado.
- Etiqueta ternaria (`label`) por masa de probabilidad: negativo, neutral o positivo, sin umbral ajustado.
- Soporte multilingue en seis idiomas: en, fr, es, de, it, pt.
- Ejecucion en navegador y Node mediante transformers.js con el encoder en q8.
- Inferencia en Python con sentence-transformers y transformers.
- Acepta embeddings precalculados (`ws.predict(embeddings=X)`) para reutilizar codificaciones.
- Centrado configurable: `center="corpus"` para lotes grandes o texto no web, `center="reference"` para textos sueltos.
- Variante experimental con contexto de pagina (websentiment-egemma-ml-7-ctx) para puntuar segmentos usando la pagina como contexto.
- No soporta tool calling, agentes, vision ni audio: es un clasificador, no un modelo generativo.

## Casos de uso

- Analisis de resenas de producto a escala: codificar cada resena con EmbeddingGemma y clasificar con la cabeza para obtener una distribucion de polaridad por producto; el coste es una pasada del encoder de 300M mas una multiplicacion matricial de 7x768.
- Monitorizacion de reputacion de marca: procesar menciones web y noticias en los seis idiomas soportados y agregar la puntuacion `expected` por fuente y por dia para detectar cambios de tono.
- SEO y analisis de contenido: puntuar parrafos de paginas competidoras para medir el tono editorial y comparar con el propio contenido, reutilizando los mismos embeddings para busqueda semantica y clustering.
- Clasificacion en el navegador: integrar la cabeza con transformers.js en una extension o widget para etiquetar texto del usuario sin enviar datos a un servidor, gracias a que la cabeza es un JSON de 119 KB.
- Moderacion de comentarios en foros: usar la etiqueta ternaria como primer filtro para derivar los casos negativos a revision humana, con la ventaja de que el encoder ya esta desplegado para otras tareas.
- Enrutado de tickets de soporte: clasificar el tono de mensajes entrantes en seis idiomas para priorizar clientes con sentimiento muy negativo (-3) y asignar recursos.
- Investigacion en ciencias sociales: analizar corpus multilingues de texto web con una escala graduada y reproducible, aprovechando el centrado por corpus para normalizar entre fuentes.
- Puntuacion de segmentos con contexto de pagina: usar la variante ctx para evaluar secciones concretas de una pagina teniendo en cuenta el resto del documento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona perdidas de 3 a 10 puntos de macro-F1 al mezclar cabezas o al usar centrado de referencia en textos cortos, pero no incluye tablas numericas de resultados.

## Requisitos de hardware

- VRAM estimada para inferencia: el encoder EmbeddingGemma-300m en fp16 ocupa aproximadamente 0.6 GB; en q8, alrededor de 0.3 GB. La cabeza anade 119 KB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; A100, H100, RTX 4090, RTX 3090, RTX 4060 o incluso GPUs integradas para lotes pequenos.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna e incluso en CPU para volumenes moderados.
- Opciones de despliegue: sentence-transformers y transformers en Python; transformers.js en navegador y Node; ONNX Runtime con el modelo onnx-community/embeddinggemma-300m-ONNX; vLLM y TGI no aplican porque no es un modelo generativo.
- Latencia y throughput: no disponibles de forma oficial. La cabeza es una operacion de 7x768 por texto, despreciable frente al coste del encoder; el cuello de botella es la codificacion del encoder de 300M.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WebSentiment EmbeddingGemma ML-7 | Cabeza de 119 KB + encoder 300M | 256 tokens | Linear probe sobre embeddings congelados, 7 niveles | CC-BY-4.0 | Hugging Face |
| Modelos de sentimiento basados en BERT/RoBERTa afinados | 100M-300M | 512 tokens | Fine-tuning completo del encoder | Variable | Hugging Face |
| LLMs generativos con prompting de sentimiento | Miles de millones | 8K-128K | Prompt zero/few-shot | Variable | APIs y Hugging Face |

La ventaja frente a un BERT afinado es el coste de despliegue y la reutilizacion de embeddings; la desventaja es que la cabeza no aprende representaciones nuevas y depende de la calidad del encoder. Frente a un LLM generativo, la cabeza es orders de magnitud mas barata y determinista, pero no explica sus decisiones ni maneja instrucciones.

## Limitaciones y advertencias

- No es un modelo generativo: no responde preguntas, no razona ni genera texto.
- Dependencia estricta del prefijo y del centrado: usar head.json sin prefijo o con el centrado incorrecto degrada el macro-F1 entre 3 y 10 puntos.
- La longitud de contexto esta limitada a 256 tokens; textos mas largos se truncan y pueden perder informacion relevante.
- El centrado por corpus requiere un lote representativo; en textos sueltos conviene el centrado de referencia.
- Riesgo de sesgo heredado del encoder EmbeddingGemma y del dataset de entrenamiento; no se documentan analisis de sesgo en la informacion disponible.
- La escala de siete niveles es subjetiva y puede no coincidir con las convenciones de otros datasets.
- El encoder base esta sujeto a terminos de acceso restringido en Hugging Face y requiere aceptar condiciones y autenticacion.
- Licencia CC-BY-4.0: permite uso comercial con atribucion, pero conviene revisar los terminos del encoder base por separado.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion externa publica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SDeaure/websentiment-egemma-ml-7
- Modelo base: https://huggingface.co/google/embeddinggemma-300m
- Variante con contexto: https://huggingface.co/SDeaure/websentiment-egemma-ml-7-ctx
- Dataset de entrenamiento: https://huggingface.co/datasets/SDeaure/websentiment-ml-7
- Demo en Spaces: https://huggingface.co/spaces/SDeaure/websentiment-demo
- Encoder ONNX para transformers.js: https://huggingface.co/onnx-community/embeddinggemma-300m-ONNX
