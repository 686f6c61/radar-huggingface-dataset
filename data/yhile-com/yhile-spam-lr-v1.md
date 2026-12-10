# yhile-com/yhile-spam-lr-v1

## Resumen

yhile-spam-lr-v1 es un clasificador binario de texto orientado a la deteccion de spam, phishing y estafas con criptomonedas. Lo desarrolla el usuario yhile-com y no es un modelo neuronal: se trata de una regresion logistica de scikit-learn que combina caracteristicas TF-IDF (n-gramas de palabra y de caracter) con caracteristicas estructurales y de palabras clave disenadas a mano. Su relevancia es practica: ofrece un detector ligero, de licencia MIT y cargable de forma segura mediante skops, entrenado sobre unos 41.000 mensajes y con un pipeline de entrenamiento reproducible incluido en el repositorio.

El modelo cubre categorias especificas de fraude que los filtros genericos suelen dejar pasar: falsos sorteos (giveaway), estafas de inversion tipo pig-butchering, phishing de carteras cripto y sextorsion. Incluye ademas una senal de "lenguaje de cautela" pensada para reducir falsos positivos en conversaciones financieras legitimas.

Es un modelo de un solo mensaje, solo en ingles y sin analisis de cabeceras ni de contexto conversacional. Con 11 descargas y 1 like en Hugging Face, su madurez de adopcion es muy baja, por lo que debe evaluarse como componente experimental dentro de un sistema de filtrado mas amplio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresion logistica (scikit-learn) sobre caracteristicas TF-IDF y features de ingenieria manual |
| Parametros totales | no disponible (modelo lineal; el numero de coeficientes depende de las dimensiones de features) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (clasifica un mensaje individual; sin ventana de contexto definida) |
| Tipos de cuantizacion | no aplica (modelo clasico de scikit-learn, sin pesos cuantizables) |
| Idiomas soportados | ingles unicamente |
| Licencia | MIT |
| Formato de pesos | skops (`.skops`), con vectorizadores y umbral guardados en el mismo objeto |
| Dimension de features | 8.000 TF-IDF de palabra (1-2-gramas) + 4.000 TF-IDF de caracter (3-5-gramas) + features manuales |
| Tamano del repositorio | 0,0 GB |

## Arquitectura y entrenamiento

El modelo es una regresion logistica clasica, no un transformer. La entrada se transforma en dos representaciones TF-IDF paralelas: una de n-gramas de palabra (1-2-gramas, 8.000 dimensiones) y otra de n-gramas de caracter (3-5-gramas, 4.000 dimensiones). A estas se anaden caracteristicas de ingenieria manual que codifican estructura de URL, deteccion de direcciones de cartera de criptomonedas (BTC, ETH, TRON), senales de urgencia y de dinero, palabras clave por categoria de estafa (giveaway, inversion/pig-butchering, phishing de cartera, sextorsion) y un contador de lenguaje de cautela como senal contraria. El umbral de decision se ajusto para obtener al menos un 95% de precision en la clase spam, en lugar de usar el corte por defecto de 0,5.

El entrenamiento parte de tres corpus publicos combinados y deduplicados (SMS Spam Collection, Enron-Spam y SpamAssassin Public Corpus) mas unas 65 muestras escritas a mano para cubrir patrones de pig-butchering y ham legitimo con lenguaje de cautela. Tras limpieza de HTML, eliminacion de boilerplate y deduplicacion quedan unas 41.000 filas, con una proporcion aproximada de 59% ham y 41% spam. El pipeline completo, incluida la funcion `extract_features()` que debe mantenerse sincronizada entre entrenamiento e inferencia, se publica como `train.py` en el repositorio.

## Capacidades

- Clasificacion binaria de texto en spam / no spam para mensajes individuales.
- Deteccion de phishing y de estafas con criptomonedas: sorteos falsos, esquemas de inversion tipo pig-butchering y phishing de carteras.
- Deteccion de patrones de sextorsion.
- Extraccion de senales estructurales: analisis de formato de URL y reconocimiento de direcciones de cartera BTC, ETH y TRON (solo por formato, sin validacion de checksum).
- Senal de lenguaje de cautela para reducir falsos positivos en discusiones financieras legitimas.
- Carga segura de artefactos mediante skops, con verificacion de tipos no confiables.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision ni audio.
- No mantiene contexto multi-turno: puntua cada mensaje de forma aislada.
- Monolingue: solo ingles.

## Casos de uso

- Filtrado de SMS y mensajes cortos: el modelo se integra como primera etapa de un pipeline de mensajeria para marcar mensajes con enlaces sospechosos o peticiones de dinero, aprovechando su entrenamiento sobre SMS Spam Collection.
- Moderacion de correo transaccional y marketing: como clasificador rapido y barato, puede prefiltrar correos antes de un modelo mas costoso; su umbral ajustado a alta precision limita el bloqueo de correos legitimos.
- Deteccion de estafas cripto en comunidades y foros: las features de direccion de cartera y de palabras clave de pig-butchering permiten senalar mensajes de inversion sospechosos en canales publicos.
- Capa de seguridad en formularios de contacto y comentarios: clasificacion en tiempo real con latencia minima al ser un modelo lineal, adecuada para filtrar spam en entradas de usuario.
- Triaje previo en sistemas antiphishing: uso como senal de entrada junto con reputacion de remitente y comprobaciones SPF/DKIM, que el modelo por si solo no cubre.
- Generacion de etiquetas para curación de datasets: aplicar el clasificador sobre corpus no etiquetados para preanotar candidatos a spam que luego revise un humano.
- Experimentacion y baseline reproducible: al incluir `train.py` y usar licencia MIT, sirve como linea base para comparar clasificadores mas complejos en tareas de deteccion de fraude.

## Benchmarks y rendimiento

Evaluacion del autor sobre un split de test estratificado del 20% (unas 8.235 filas):

| Metrica | Valor |
|---|---|
| Accuracy | 97,1% |
| ROC-AUC | 0,995 |
| Precision (spam) | 96% |
| Recall (spam) | 97% |
| Tasa de falsos positivos | ~3,1-3,6% |

No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU: al ser una regresion logistica con TF-IDF, no requiere GPU; el cuello de botella es el vectorizado de texto.
- VRAM: no aplica; el modelo se ejecuta en memoria RAM con un consumo del orden de decenas o pocos cientos de MB segun el tamano de los vocabularios.
- GPU recomendadas: no aplica.
- Cabe en cualquier equipo consumer, incluidos portatiles modestos y entornos serverless.
- Despliegue: carga via `skops.io` en Python; puede envolverse en un servicio FastAPI o similar. No es compatible con vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos neuronales.
- Latencia y throughput: no disponibles de forma medida; por la naturaleza del modelo se espera latencia de milisegundos por mensaje en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| yhile-spam-lr-v1 | Regresion logistica + TF-IDF | no disponible | no aplica | MIT | Solo ingles, sin contexto multi-turno |
| Clasificadores TF-IDF + Naive Bayes / SVM | Modelos clasicos | no disponible | no aplica | variable | Alternativas habituales en filtrado de spam; sin datos comparativos publicados frente a este modelo |
| Filtros antispam basados en transformers (p. ej. BERT) | Transformer encoder | cientos de millones | 512 tokens tipico | variable | Mayor coste computacional; no hay comparacion publicada en la informacion disponible |

No se dispone de datos de rendimiento de terceros para establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Los corpus base son de las decadas de 2000 y 2010; el texto de estafa generado por IA fluido y gramaticalmente correcto esta infrarrepresentado y depende de un suplemento manual pequeno.
- Tasa de falsos positivos de aproximadamente 3,6%: correos de marketing y transaccionales legitimos pueden compartir vocabulario con el spam y ser marcados erroneamente.
- La deteccion de direcciones de cartera comprueba solo el formato, no la validez criptografica del checksum.
- Puntua cada mensaje de forma aislada: sin contexto multi-turno ni analisis de cabeceras o metadatos (reputacion de remitente, SPF/DKIM).
- Solo funciona en ingles.
- El ajuste del umbral para reducir falsos positivos implica necesariamente menor recall sobre spam; el compromiso precision/recall es real.
- El dataset Enron-Spam contiene correspondencia privada real de personas, publicada por via judicial y no por consentimiento de los implicados; conviene tenerlo en cuenta en cualquier uso o redistribucion.
- La adopcion es muy baja (11 descargas, 1 like), sin evidencia de uso en produccion a escala.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en dominios distintos de los corpus de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yhile-com/yhile-spam-lr-v1
- SMS Spam Collection (UCI): https://archive.ics.uci.edu/dataset/228/sms+spam+collection
- Documentacion de skops: https://skops.readthedocs.io/
- Referencia de atribucion (Almeida et al., 2011): Almeida, T.A., Gomez Hidalgo, J.M., Yamakami, A. Contributions to the study of SMS Spam Filtering: New Collection and Results. 2011.
