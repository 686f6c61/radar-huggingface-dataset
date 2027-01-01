# rafisbm/trademark-disclaimer-tagger

## Resumen

El Trademark Disclaimer Tagger es un modelo de clasificación de tokens (etiquetado BIO de dos clases, KEEP y DISCLAIM) desarrollado por el usuario rafisbm y publicado en Hugging Face. Dado un nombre de marca y la descripción de los productos o servicios a los que se aplica, el modelo marca aquellas palabras que la Oficina de Patentes y Marcas de Estados Unidos (USPTO) probablemente obligaría al solicitante a renunciar como exclusivas (disclaimer). Por ejemplo, en «REFORM INFRARED PILATES» para «pilates classes», señala «INFRARED PILATES».

El modelo parte de intfloat/e5-small-v2, un encoder BERT-like de 33.212.930 parámetros, y se ha afinado y destilado sobre el dataset rafisbm/trademark-disclaimers para una tarea de etiquetado de tokens con contexto. Incluye una versión cuantizada a 8 bits en formato ONNX, además de los pesos en safetensors, y está pensado para ejecutarse en el procesador de un portátil con una latencia aproximada de 10 milisegundos por nombre según la model card.

Su relevancia radica en que automatiza una parte tediosa y experta del examen de solicitudes de marca: identificar términos genéricos o descriptivos que deben renunciarse. Sobre un conjunto de test de 29.991 nombres registrados en 2024 y 2025, alcanza un 83,4 % de nombres exactamente correctos y una precisión media de 0,947, superando a árboles potenciados (79,5 %) y a la búsqueda por diccionario (69,6 %). La licencia es MIT y el idioma soportado es únicamente inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT-like (base: intfloat/e5-small-v2), clasificación de tokens (token-classification) |
| Parametros totales | 33.212.930 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP32/FP16 en safetensors; cuantización a 8 bits en ONNX (backend="onnx") |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors y ONNX |

## Arquitectura y entrenamiento

El modelo es un clasificador de tokens plano con etiquetas KEEP y DISCLAIM, construido sobre intfloat/e5-small-v2 (33,2 M de parámetros). Se carga con la librería `transformers` sin código remoto; el archivo `predict.py` incluido en el repositorio aporta el formato de entrada (nombre de marca + descripción de bienes o servicios, con opciones `classes`, `logo` y `careful`), la puntuación por palabra y los umbrales de decisión.

El entrenamiento combina afinado supervisado sobre el dataset rafisbm/trademark-disclaimers con destilación desde dos modelos maestros ("teachers") de mayor tamaño, cuyo nombre no se detalla. Según la model card, aprender de los maestros aportó 0,6 puntos porcentuales (intervalo del 95 %: 0,3 a 0,8) frente al mismo modelo entrenado solo con las etiquetas. Los maestros promediados siguen 1,0 punto por delante (0,7 a 1,4). La segmentación del dataset separa por propietarios ("owners") y por años de presentación: el test son presentaciones de 2024 y 2025, y la validación, de 2023. No se documentan datos de RLHF ni DPO.

## Capacidades

- Etiquetado de tokens para identificar términos que deben renunciarse (disclaimers) en nombres de marca estadounidenses.
- Clasificación con contexto: tiene en cuenta la descripción de los bienes o servicios asociados, no solo el nombre.
- Uso opcional de las clases internacionales de la presentación (`classes`) y del indicador de si el nombre se presenta con un diseño (`logo=True`).
- Modo `careful=True` con umbral más estricto (0,6075): en el test, el 94,1 % de las palabras marcadas eran correctas y se detectó el 77,8 % de las palabras objeto de renuncia.
- Puntuación por palabra interpretable como probabilidad (error medio de calibración de 0,018 en diez bandas).
- Backend ONNX de 8 bits con una precisión prácticamente idéntica a la versión de precisión completa.
- Funciona con `transformers` sin necesitar código remoto.
- No dispone de capacidades de generación de texto, código, razonamiento, visión, audio, tool calling ni agentes; es un clasificador puro.

## Casos de uso

- Automatización del preexamen de solicitudes de marca ante la USPTO: un despacho introduce nombre y descripción de servicios y obtiene en milisegundos las palabras candidatas a renuncia, reduciendo el trabajo manual previo a la presentación.
- Validación de carteras de marcas: procesar en lote decenas de miles de nombres registrados para detectar cuáles contienen términos habitualmente renunciados y priorizar revisiones legales.
- Sistemas de búsqueda de anterioridades: enriquecer índices de marcas con anotaciones de qué partes del nombre son genéricas o descriptivas, mejorando el filtrado semántico.
- Asistencia a redacción en plataformas de registro en línea: sugerir al usuario, mientras rellena el formulario, qué palabras de su nombre son probables candidatas a renuncia.
- Evaluación de nuevos autores/startups antes de invertir en una marca: detectar en una fase temprana si el nombre elegido contiene términos que el examinador exigirá abandonar, ajustando la estrategia de naming.
- Sistemas de gestión de propiedad intelectual: alimentar un flujo de trabajo automatizado que marque expedientes con alto riesgo de objeción por parte del examinador, usando el modo `careful=True` cuando se necesite alta precisión.
- Investigación en derecho de marcas: uso del modelo para cuantificar en grandes conjuntos de registros la prevalencia de términos genéricos y su evolución por años y sectores, con la versión ONNX de 8 bits en entornos sin GPU.

## Benchmarks y rendimiento

Los resultados provienen del plan de test escrito el 1 de enero de 2027; el conjunto de test son 29.991 nombres registrados en 2024 y 2025 de dos o más palabras (15.804 con renuncia), más 48.191 nombres de una sola palabra, de 56.461 propietarios, sin solapamiento con entrenamiento ni validación. Un nombre cuenta como correcto solo si todas sus palabras lo son.

| Sistema | Nombres exactamente correctos | Con renuncia | Precisión media |
|---|---|---|---|
| No marcar nada | 47,3 % | 0,0 % | 0,291 |
| Marcar palabras presentes en la lista de productos + palabras como COMPANY y USA | 58,4 % | 36,8 % | 0,583 |
| Búsqueda por diccionario | 69,6 % | 55,6 % | 0,829 |
| Modelo lineal con contexto | 76,5 % | 64,2 % | 0,903 |
| Árboles potenciados | 79,5 % | 70,4 % | 0,923 |
| e5-small-v2 sin cambios, solo capa de salida entrenada | 69,5 % | 55,3 % | 0,840 |
| Modelo pequeño sin maestros | 82,8 % | 74,8 % | 0,941 |
| Este modelo | 83,4 % | 75,8 % | 0,947 |
| Este modelo, 8 bits | 83,5 % | 75,9 % | 0,946 |
| Dos maestros grandes promediados | 84,4 % | 77,1 % | 0,951 |

El 83,4 % tiene un intervalo del 95 % de 83,0 a 83,9 (remuestreo por propietarios). Frente a los árboles potenciados, la ventaja es de 3,9 puntos (intervalo 3,5 a 4,3, emparejado), y en los nombres con renuncia, de 5,4 puntos (4,8 a 6,0). La cuantización a 8 bits obtiene 83,5 % frente a 83,4 %, diferencia de 0,1 puntos con intervalo de -0,2 a 0,0.

Puntos débiles declarados en el test:

| Segmento | Nombres | Este modelo | Árboles potenciados |
|---|---|---|---|
| 2 palabras | 15.493 | 86,6 % | 83,7 % |
| 3 palabras | 7.811 | 83,0 % | 78,7 % |
| 4 palabras | 3.314 | 80,8 % | 75,6 % |
| 5 o más palabras | 3.373 | 72,3 % | 65,9 % |
| Presentados con diseño | 7.941 | 77,1 % | 72,9 % |
| Sin renuncia en el registro | 14.187 | 91,9 % | 89,7 % |
| Con renuncia en el registro | 15.804 | 75,8 % | 70,4 % |

En 7.463 nombres con alguna palabra nunca vista en entrenamiento acierta el 83,9 % (frente a 80,7 % de los árboles potenciados); sobre esas 8.300 palabras nuevas, la precisión media es 0,609. En nombres de una sola palabra solo marca 33 de 48.191, con 28 aciertos.

## Requisitos de hardware

- Inferencia en CPU: aproximadamente 10 milisegundos por nombre en el procesador de un portátil, según la model card. Con 33,2 M de parámetros (unos 133 MB en FP32), cabe holgadamente en memoria de sistema.
- VRAM estimada para GPU: del orden de unos pocos cientos de MB en FP32 y menos de 200 MB en 8 bits; no se publica una cifra exacta.
- Cabe en cualquier GPU de consumo, incluso integradas; no requiere modelos como RTX 4090, A100 o H100.
- Opciones de despliegue: `transformers` con `predict.py` del repositorio; backend ONNX (`Tagger(folder, backend="onnx")`) con la copia de 8 bits; la pipeline `token-classification` de Hugging Face. vLLM, TGI, llama.cpp u Ollama no son aplicables a un clasificador de tokens de este tamaño.
- Rendimiento y latencia: 10 ms por nombre en CPU; el throughput en lote no se detalla en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Nombres exactos en test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rafisbm/trademark-disclaimer-tagger | 33,2 M | No disponible | 83,4 % | MIT | Hugging Face |
| intfloat/e5-small-v2 (base) | 33,2 M | No disponible | 69,5 % con solo capa de salida entrenada | MIT (modelo base) | Hugging Face |
| Árboles potenciados (sistema de referencia del autor) | No disponible | No aplica (depende de características) | 79,5 % | No disponible | No disponible |
| Dos maestros grandes promediados (destilados en este modelo) | No disponible | No disponible | 84,4 % | No disponible | No disponible |

No se dispone de otros modelos abiertos de etiquetado de disclaimers de marcas en la información proporcionada.

## Limitaciones y advertencias

- Solo inglés (en) y vocabulario de marcas estadounidenses (USPTO); no es aplicable a otras oficinas ni idiomas.
- No debe usarse en nombres de una sola palabra: de 48.191 nombres de una palabra en el test, solo 271 tienen renuncia y el modelo la marca en 33 casos (28 aciertos).
- Los nombres largos (5 o más palabras) y los presentados junto con diseño son los casos difíciles: 72,3 % y 77,1 % de aciertos respectivamente.
- Los resultados de validación (presentaciones de 2023) presentan una fiabilidad de marca distinta a la del test al mismo umbral de 0,978 (94,7 % frente a 99,3 %), atribuida por el autor a registros faltantes en los datos de validación.
- El umbral objetivo inicial del 95 % de precisión se abandonó antes del test y se rebajó al 90 %, por lo que el umbral `careful=True` (0,6075) prioriza cobertura sobre precisión (94,1 % de aciertos, 77,8 % de cobertura).
- No se ofrecen estimaciones de sesgos demográficos o geográficos; el riesgo de sesgo se deriva únicamente de la distribución histórica de decisiones del USPTO recogida en el dataset.
- Riesgo de alucinación limitado por ser un clasificador, pero puede marcar o dejar de marcar palabras correctamente en casos atípicos; el autor advierte de que no se use para nombres de una palabra.
- Licencia MIT: permite uso comercial con atribución y conservación del aviso de copyright; el modelo base e5-small-v2 también es MIT.
- El modelo no sustituye la revisión de un examinador o abogado; únicamente sugiere palabras candidatas a renuncia.
- No se documentan datos del conjunto de entrenamiento (número de ejemplos, composición) ni la identidad de los dos maestros destilados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rafisbm/trademark-disclaimer-tagger
- Modelo base: https://huggingface.co/intfloat/e5-small-v2
- Dataset: https://huggingface.co/datasets/rafisbm/trademark-disclaimers
