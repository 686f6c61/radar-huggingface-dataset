# SudiptaSanki/trustgate-url-signal

## Resumen
TrustGate URL signal es un clasificador binario de URLs (legítima frente a sospechosa de phishing) desarrollado por Sudipta Sanki como uno de los componentes del proyecto TrustGate, una herramienta de comprobación de confianza pensada tanto para humanos como para agentes de IA. No es un modelo de lenguaje generativo: es un pipeline clásico de scikit-learn formado por una vectorización TF-IDF de n-gramas de caracteres (2-5, con límites de palabra, `char_wb`) limitada a 60.000 características, alimentada a una regresión logística con `C=1.0`. El artefacto ocupa unos 2,5 MB y se ejecuta exclusivamente en CPU.

El problema que resuelve es acotado pero útil: estimar a partir únicamente del texto de la URL (sin visitar el sitio) cuánto se parece su patrón a una URL de phishing. Dentro de TrustGate se combina con patrones de texto de mensajes y comprobaciones estructurales de la URL; su contribución está deliberadamente limitada, de modo que esta señal por sí sola puede elevar un veredicto a "revisar", pero nunca a "bloquear".

Su relevancia actual es más metodológica que de rendimiento bruto: el autor documenta de forma inusualmente honesta el sesgo de los dos corpus empleados (PhiUSIIL y PhreshPhish), cambia a una partición por dominio registrable (`StratifiedGroupKFold`, semilla 42) que evita fugas de dominio entre entrenamiento y test, y publica tasas de falsos positivos junto a la matriz de confusión en lugar de solo métricas agregadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline clásico de scikit-learn: TF-IDF de n-gramas de caracteres (`char_wb`, 2-5) con 60.000 características máximas + regresión logística (`C=1.0`) |
| Parametros totales | No disponible en número de parámetros; el artefacto serializado ocupa aproximadamente 2,5 MB |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (entrada de una sola URL, sin ventana de contexto) |
| Tipos de cuantizacion | No aplica; el modelo no usa pesos neuronales y se distribuye sin cuantizar |
| Idiomas soportados | Inglés (`en`) |
| Licencia | CC BY 4.0 |
| Formato de pesos | Serialización de scikit-learn mediante `joblib` |

## Arquitectura y entrenamiento
El modelo es un clasificador lineal sobre una representación dispersa de la URL. El preprocesado normaliza el texto a minúsculas y elimina el esquema (`http://`, `https://`) y el prefijo `www.`. Sobre el resultado se aplica un `TfidfVectorizer` con n-gramas de caracteres de 2 a 5 con límites de palabra (`char_wb`) y un máximo de 60.000 características, seguido de una regresión logística con `C=1.0`. La salida es una probabilidad por clase: 1 (patrón de phishing) y 0 (patrón de URL legítima).

El entrenamiento se realizó con dos corpus, ambos verificados en su licencia original y ambos bajo CC BY 4.0: el `PhiUSIIL Phishing URL (Website)` del repositorio UCI y `PhreshPhish` de Hugging Face. El autor documenta el sesgo de cada uno por separado —PhiUSIIL tiene mayoritariamente páginas principales desnudas que empiezan por `https://www.`, por lo que penaliza URLs legítimas con ruta; PhreshPhish contiene sobre todo páginas reales con ruta, por lo que los dominios desnudos puntúan demasiado alto. La combinación cancela parte de ambos sesgos, pero no los elimina.

La versión v2 añadió 20.000 ejemplos de entrenamiento de solo host derivados de URLs legítimas, y un procedimiento de evaluación más estricto: el conjunto combinado de 679.074 URLs tras deduplicación se dividió por dominio registrable con `StratifiedGroupKFold` (semilla 42), de forma que ningún dominio de validación o test aparece en entrenamiento. La v1 compartía host entre test y entrenamiento en aproximadamente el 24 % de las filas de test de PhreshPhish, lo que inflaba sus métricas. Las muestras están equilibradas por origen y clase: 160.000 de entrenamiento, 40.000 de validación y 40.000 de test. La receta de la v2 se eligió sobre validación y el test se evaluó una sola vez.

## Capacidades
- Clasificación binaria de URL como texto: devuelve probabilidad de patrón de phishing (clase 1) y de patrón legítimo (clase 0).
- Normalización interna de la entrada: minúsculas, eliminación de esquema y de prefijo `www.`.
- Inferencia en CPU con una huella de memoria de unos 2,5 MB, sin dependencia de GPU.
- Integración como señal parcial dentro de una herramienta de comprobación de confianza (`check_link_or_message`), unida a patrones de texto de mensajes y a comprobaciones estructurales de URL.
- Salida apta para política de decisión graduada: contribución limitada a "revisar", nunca a "bloquear" por sí sola.
- No analiza el contenido de la página, ni HTML, ni certificados, ni comportamiento de red: solo el texto de la URL.
- No dispone de tool calling, razonamiento multi-paso, modo de pensamiento ni capacidades multimodales.

## Casos de uso
- Filtro previo en formularios y chats: antes de que un usuario o un agente abra un enlace recibido, el modelo puntúa el texto de la URL y eleva a revisión manual las candidatas que superen el umbral, con coste de cómputo casi nulo en CPU.
- Herramientas de agentes de IA que consumen enlaces externos: el clasificador actúa como una compuerta barata antes de que el agente visite una URL que podría contener instrucciones maliciosas, combinándose con patrones de mensaje para cubrir estafas sin enlace.
- Moderación de correos y mensajería: corre en el servidor junto al análisis de texto del mensaje; su tasa de falsos positivos documentada (3,93 % sobre 40.000 URLs de test) permite calibrar el umbral según el coste relativo de bloquear en exceso frente a dejar pasar.
- Priorización de alertas en un SOC: el score se usa como característica de triaje entre otras señales, no como veredicto, de modo que los analistas revisan primero las URLs con probabilidad alta.
- Sistemas con restricciones de despliegue: entornos edge o contenedores mínimos sin GPU pueden incorporar el artefacto de 2,5 MB con scikit-learn y joblib sin añadir dependencias de inferencia pesadas.
- Detección de dominios desnudos sospechosos frente a URLs con ruta: el conjunto de ejemplos de solo host de la v2 reduce específicamente los falsos positivos en dominios legítimos cortos, un patrón que el autor documenta como problemático en la v1.
- Prototipado de investigación en phishing: la receta reproducible (`train.py`) y la partición por dominio registrable sirven como línea base honesta para comparar nuevos clasificadores sin fugas de dominio.

## Benchmarks y rendimiento
Evaluación sobre test disjunto por host de 40.000 URLs. La línea base es la receta de la v1 reentrenada sobre la misma partición de entrenamiento.

| Métrica | Línea base (receta v1) | v2 |
|---|---|---|
| Accuracy | 0,8831 | 0,8879 |
| Precisión (phishing) | 0,9404 | 0,9540 |
| Recall (phishing) | 0,8181 | 0,8151 |
| F1 (phishing) | 0,8750 | 0,8791 |
| Tasa de falsos positivos (legítimas) | 0,0518 | 0,0393 |

Matriz de confusión de la v2 sobre 40.000 URLs: 19.214 verdaderos negativos, 786 falsos positivos, 3.698 falsos negativos y 16.302 verdaderos positivos. La línea base registró 1.036 falsos positivos, es decir, 250 falsas alarmas más, con un recall ligeramente superior.

Desglose por origen en la v2: PhiUSIIL F1 0,8074 (desde 0,8043) y tasa de falsos positivos 0,0244 (desde 0,0531); PhreshPhish F1 0,9410 (desde 0,9379) y tasa de falsos positivos 0,0542 (desde 0,0505), ligeramente peor en ese subconjunto. En el subconjunto de dominios desnudos legítimos (10.776 URLs de test), la probabilidad media de phishing baja de 0,2139 a 0,1609 y la tasa de falsos positivos con umbral 0,5 baja de 0,0643 a 0,0436.

Sondas fijas (probabilidad de phishing): `example.com` 0,4877 (era 0,5629); un dominio de búsqueda conocido 0,5941 (era 0,8093); un perfil de alojamiento de código 0,2932 (era 0,7262); una URL construida que imita a un banco 0,9900 (era 0,9958); una URL de inicio de sesión con dirección IP 0,9474 (era 0,9075).

Comprobación de negativos difíciles con `check_link_or_message` (este modelo más patrones de mensaje) sobre 28 casos escritos a mano: tras ampliar los patrones universales de mensaje y permitir que un único patrón fuerte alcance el estado de revisión, el resultado es 0 falsos positivos sobre 15 casos legítimos, 0 bloqueos indebidos sobre 20 casos legítimos y 0 omisiones sobre 8 casos con forma de estafa (6 bloqueos, 2 revisiones). Como control anti-sobreajuste, 12 casos adicionales con otra redacción dan 0 falsos positivos sobre 6 legítimos, 0 bloqueos indebidos sobre 6 y 0 omisiones sobre 6 estafas (4 bloqueos, 2 revisiones).

## Requisitos de hardware
- VRAM: 0 GB; la inferencia es exclusivamente en CPU.
- Almacenamiento y memoria: el artefacto serializado ocupa aproximadamente 2,5 MB; el vectorizador TF-IDF con 60.000 características añade una huella pequeña en RAM, del orden de decenas de MB durante la carga.
- GPU recomendadas: ninguna. Funciona en cualquier CPU, incluidos portátiles y contenedores con recursos mínimos.
- Cabe en GPU consumer y en entornos sin GPU por igual, al no requerir aceleración.
- Opciones de despliegue: servicio Python con scikit-learn y joblib cargando el pipeline; también es posible exportarlo a ONNX o serializarlo para servir mediante un microservicio. No aplica a vLLM, llama.cpp, Ollama ni TGI, que son runtimes de modelos de lenguaje.
- Latencia y throughput: no se han publicado mediciones. Por la naturaleza del pipeline (vectorización dispersa más regresión logística sobre una cadena corta), la latencia esperada es de milisegundos por petición en CPU, pero no hay cifras verificadas en la información disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Licencia | Estado |
|---|---|---|---|---|
| TrustGate URL signal v2 | TF-IDF de caracteres + regresión logística | Texto de una URL | CC BY 4.0 | Publicado en Hugging Face, 0 descargas, 1 like |
| Receta v1 (línea base del propio autor) | TF-IDF de caracteres (3-5) sin ejemplos de solo host | Texto de una URL | CC BY 4.0 | Referencia interna del proyecto, métricas publicadas |
| Clasificadores entrenados solo con PhiUSIIL | No especificado en la información disponible | URL | CC BY 4.0 (dataset) | Sesgo documentado hacia URLs con ruta |
| Clasificadores entrenados solo con PhreshPhish | No especificado en la información disponible | URL | CC BY 4.0 (dataset) | Sesgo documentado contra dominios desnudos |

No se dispone de datos de benchmarks de terceros ni de comparaciones con clasificadores comerciales de phishing en la información proporcionada.

## Limitaciones y advertencias
- El propio autor advierte que el modelo no es una garantía de seguridad: una puntuación baja no implica que el enlace sea seguro y una alta no demuestra que el sitio sea malicioso.
- Riesgo de alucinación en sentido estricto no aplica, pero sí de clasificación errónea: en el test de 40.000 URLs hay 786 falsos positivos y 3.698 falsos negativos.
- Sesgo residual de los corpus pese a la combinación: PhiUSIIL favorece páginas principales desnudas y PhreshPhish favorece páginas con ruta; el sesgo se reduce, no se elimina.
- El subconjunto de PhreshPhish empeora ligeramente en tasa de falsos positivos en la v2 (0,0542 frente a 0,0505), algo que el autor señala explícitamente.
- Solo inglés: los patrones de mensaje asociados a TrustGate son palabras clave en inglés, por lo que estafas reformuladas o en otros idiomas pueden pasar sin detección.
- Los conjuntos de prueba de negativos difíciles son pequeños y escritos a mano; el propio autor indica que los resultados son alentadores pero no una prueba.
- El modelo no visita la URL: no detecta phishing en sitios legítimos comprometidos, ni páginas con contenido malicioso servido tras una URL de aspecto inocuo.
- Restricción de licencia: CC BY 4.0 exige atribución; es compatible con uso comercial siempre que se cumplan las condiciones de atribución.
- En producción debe integrarse con otras señales y no usarse como único criterio de bloqueo, tal como hace TrustGate.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/SudiptaSanki/trustgate-url-signal
- Perfil del autor: https://huggingface.co/SudiptaSanki
- Dataset PhiUSIIL en UCI: https://archive.ics.uci.edu/dataset/967/phiusiil
- Artículo de PhiUSIIL: https://doi.org/10.1016/j.cose.2023.103545
- Dataset PhreshPhish: https://huggingface.co/datasets/phreshphish/phreshphish
- Artículo de PhreshPhish: https://arxiv.org/abs/2507.10854
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
