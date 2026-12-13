# tetrak/easyocr-armenian

## Resumen

tetrak/easyocr-armenian es un modelo de reconocimiento óptico de caracteres (OCR) especializado en texto armenio, empaquetado como modelo personalizado de EasyOCR. Lo desarrolla el proyecto Tetrak, una iniciativa orientada a digitalizar archivos comunitarios armenios, y se entrena mediante la herramienta tetrak-hy-trainer. El modelo resuelve un problema muy concreto: la práctica ausencia de motores OCR de calidad para armenio, especialmente para ortografía clásica (pre-1922) y para texto en cursiva, donde los motores genéricos fallan de forma sistemática.

La arquitectura es la red de reconocimiento generation2 propia de EasyOCR: un extractor de características VGG, dos capas BiLSTM y una cabeza CTC. Con 3.820.662 parámetros y un repositorio de 0,3 GB, es un modelo compacto pensado para integrarse en una instalación estándar de EasyOCR sin modificaciones. La versión actual es la v8, etiquetada como alpha, y su relevancia radica en que iguala o supera a los mejores motores armenios disponibles (hye-paddle y hye-calfa-n de Calfa) con una licencia Apache 2.0, frente a las licencias CC BY-NC de sus competidores.

El modelo cubre armenio (oriental y occidental, además de la ortografía clásica) y algo de ruso citado en ediciones soviéticas, e incluye inglés en su etiquetado. Su punto fuerte es el reconocimiento de libros impresos en cursiva, un caso que la versión anterior leía especialmente mal y que la v8 aborda con 28.331 recortes reales extraídos de 616 páginas de tres libros en cursiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EasyOCR generation2: extractor VGG + 2 capas BiLSTM + cabeza CTC |
| Parametros totales | 3.820.662 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen a texto, sin ventana de contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | armenio (hy, oriental, occidental y clásico), ruso (ru, parcial), inglés (en, en etiquetado) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la red de reconocimiento generation2 de EasyOCR, una arquitectura CNN-RNN-CTC clásica para OCR: un extractor de características basado en VGG procesa la imagen del recorte de texto, dos capas BiLSTM modelan la secuencia de características y una cabeza CTC produce la transcripción alineada sin necesidad de segmentación explícita por carácter. Al ser la arquitectura nativa de EasyOCR, los pesos se cargan directamente en una instalación estándar de la librería.

El entrenamiento de la v8 parte de un preentrenamiento sobre 58 obras corregidas extraídas de Wikisource armenio, un tercio de ellas en ortografía clásica. Sobre esa base se añaden 28.331 recortes reales de 616 páginas de tres libros en cursiva, con las memorias de Khatisian como corpus principal. La versión anterior (v7) solo había visto 1.278 recortes de ese tipo. Un fine-tune de control con la receta de la v7 durante las mismas iteraciones movió la media solo 0,001, lo que indica que la mejora procede del material adicional y no del entrenamiento extra. El modelo no incorpora modelo de lenguaje en la cabeza de reconocimiento; los errores residuales se corrigen en posprocesado mediante las funciones `fold_script` y listas de palabras del paquete tetrak-easyocr-armenian.

## Capacidades

- Reconocimiento de texto impreso en armenio, tanto en ortografía oriental como occidental y clásica (pre-1922, diáspora).
- Lectura de texto en cursiva, incluyendo libros con tipografía itálica densa.
- Reconocimiento parcial de ruso citado en aparatos críticos y ediciones soviéticas (53 de 81 palabras en las páginas de evaluación de la v8).
- Reconocimiento de texto en inglés en el etiquetado del modelo.
- Integración directa en EasyOCR como modelo personalizado, sin cambios en el código de la librería.
- Posprocesado integrado mediante el paquete tetrak-easyocr-armenian: normalización de script (`fold_script`) y decodificación asistida por listas de palabras.
- Procesamiento de páginas completas a través del pipeline de Tetrak, que incluye realce de páginas tenues y ordenación de columnas.
- No soporta tool calling, function calling, razonamiento multi-paso ni modo thinking; es un modelo puramente de imagen a texto.

## Casos de uso

- Digitalización de archivos comunitarios armenios: el modelo está diseñado específicamente para el pipeline de Tetrak, que procesa páginas escaneadas de obras de Wikisource y archivos históricos, con realce de páginas tenues y ordenación de columnas para registros multicolumna.
- Reconocimiento de libros en ortografía clásica: las obras pre-1922 y de la diáspora, que los motores genéricos leen mal, alcanzan recalls de 0,90 a 0,96 en registros como Khrimian, Toranian o Kajaznuni, lo que lo hace adecuado para proyectos de preservación de patrimonio bibliográfico.
- Procesamiento de ediciones con texto en cursiva: la v8 se entrenó específicamente con 28.331 recortes de libros en itálica, lo que permite abordar memorias y ensayos con tipografía cursiva densa donde la v7 fallaba en confusiones como `ռ` leída como `ո` o `ւ` como `:`.
- Extracción de texto de enciclopedias y publicaciones multicolumna: con el pipeline de Tetrak, que reordena columnas, el modelo alcanza 0,975 de similitud de caracteres en la enciclopedia armenia y 0,955 en la enciclopedia médica, registros donde la salida directa de EasyOCR no respeta el orden de columnas.
- Digitalización de prensa y documentos históricos: registros como los documentos de Aram Manukyan (0,941 con pipeline) o la enciclopedia soviética armenia (0,909) son abordables para proyectos de archivo que necesiten texto buscable a partir de escaneos.
- Búsqueda y indexación de corpus armenios: al integrarse en EasyOCR y producir transcripciones con recall medio de 0,906 a través del pipeline, el modelo sirve para generar índices de texto completo sobre colecciones digitalizadas.
- Investigación lingüística y lexicografía: el registro del diccionario armenio-inglés, aunque con recall más bajo (0,708), permite extraer entradas para estudios comparativos, y el soporte de ortografía clásica facilita el análisis diacrónico.

## Benchmarks y rendimiento

Los datos publicados en la model card miden recall de palabras sobre páginas no vistas, corregidas en Wikisource armenio, con diez páginas por registro (cinco para el diccionario). La primera columna es la salida directa de EasyOCR en orden del detector; la segunda, el pipeline de Tetrak con realce, ordenación de columnas, listas de palabras y fold.

| Registro (páginas reservadas) | v8 | v8 + fold + listas | Mejor otro motor |
|---|---|---|---|
| Totovents, Works | 0,929 | **0,969** | 0,941 hye-calfa-n |
| Enciclopedia médica | 0,917 | **0,960** | 0,933 hye-paddle |
| Khrimian, Works (clásico) | 0,931 | **0,958** | 0,943 hye-paddle |
| Otyan, Works (armenio occidental) | 0,929 | **0,958** | 0,934 hye-paddle |
| Baronian, Works vol. 10 | 0,909 | **0,945** | 0,918 hye-paddle |
| Toranian, Countries and people (clásico, Alepo) | 0,938 | **0,943** | 0,909 hye-paddle |
| Aram Manukyan, documentos (clásico) | 0,891 | 0,941 | 0,941 hye-paddle |
| Tumanyan, edición académica vol. 5 | 0,914 | **0,935** | 0,913 hye-paddle |
| Teodik, Armenian printing (clásico) | 0,877 | **0,933** | 0,899 hye-paddle |
| Faustus de Bizancio (1968) | 0,881 | 0,914 | 0,922 hye-paddle |
| Kajaznuni, Nation and homeland (clásico) | 0,842 | **0,911** | 0,886 hye-paddle |
| Enciclopedia soviética armenia vol. 2 | 0,842 | **0,909** | 0,865 hye-paddle |
| Baronian, National bigshots (clásico) | 0,851 | **0,901** | 0,894 hye-paddle |
| Abovyan, Works vol. 1 (clásico) | 0,834 | 0,856 | 0,910 hye-paddle |
| Khatisian, memorias (clásico) | 0,772 | 0,838 | 0,856 hye-paddle |
| Aghbalyan, crítica (clásico) | 0,789 | 0,824 | 0,846 hye-paddle |
| Diccionario armenio-inglés | 0,691 | **0,708** | 0,678 marker |

Recall medio de palabras a través del pipeline sobre los diecisiete registros: 0,906 para la v8, frente a 0,895 de la v7 en las mismas páginas y 0,880 de hye-paddle. La v8 lidera doce de los diecisiete registros y empata en uno; los otros cuatro corresponden a hye-paddle (Abovyan con diferencia, y Khatisian, Aghbalyan y Faustus por 0,02 o menos). La similitud de caracteres mide aquí el orden de lectura, no el reconocimiento: en orden del detector, la v8 obtiene 0,85-0,98 en registros de una columna y 0,30-0,35 en enciclopedias multicolumna, donde la salida de EasyOCR no respeta el orden de columnas.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 3,8 millones de parámetros y un repositorio de 0,3 GB, el modelo cabe holgadamente en cualquier GPU consumer, incluso en tarjetas de gama baja con 4 GB.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU para volúmenes moderados y se beneficia de cualquier GPU (RTX 3060, RTX 4090, A100, H100) para procesar lotes grandes de páginas.
- Cabe en GPU consumer: sí, en cualquier modelo actual; el cuello de botella será el detector de texto de EasyOCR, no el reconocedor.
- Opciones de despliegue: EasyOCR con el modelo personalizado, y el pipeline de Tetrak a través del paquete tetrak-easyocr-armenian. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a un modelo OCR de este tipo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Recall medio (pipeline) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tetrak/easyocr-armenian v8 | 3,82 M | no aplica | 0,906 | Apache 2.0 | Hugging Face, PyPI |
| Calfa hye-paddle | no disponible | no aplica | 0,880 | CC BY-NC | Calfa |
| Calfa hye-calfa-n | no disponible | no aplica | no disponible (mejor en Totovents, 0,941) | CC BY-NC | Calfa |
| marker (referencia en diccionario) | no disponible | no aplica | 0,678 en diccionario | no disponible | no disponible |

La diferencia clave frente a los motores de Calfa es la licencia: hye-paddle y hye-calfa-n son CC BY-NC, lo que restringe el uso comercial, mientras que este modelo es Apache 2.0. En rendimiento, la v8 lidera la media y la mayoría de registros, aunque hye-paddle gana en Abovyan, Khatisian, Aghbalyan y Faustus.

## Limitaciones y advertencias

- Estado alpha (v8): el autor la etiqueta explícitamente como versión alpha, no como un modelo estable de producción.
- El ruso se reconoce de forma parcial y la v8 empeoró respecto a la v7 en ese idioma (53 de 81 palabras frente a 61), porque los recortes en cursiva apenas contienen ruso.
- La enciclopedia soviética armenia bajó de 0,917 a 0,909 respecto a la v7, un coste atribuido al entrenamiento con el nuevo material.
- La v8 escribe tres puntos suspensivos donde la página imprime `…` con más frecuencia que la v7, porque las transcripciones de los libros en cursiva escriben los puntos.
- La cabeza de reconocimiento no tiene modelo de lenguaje, por lo que persisten confusiones entre scripts que requieren el posprocesado `fold_script` y las listas de palabras para corregirse.
- En salida directa de EasyOCR, el orden de lectura no se respeta en documentos multicolumna (similitud de 0,30-0,35 en enciclopedias); es necesario el pipeline de Tetrak para obtener resultados utilizables.
- Las versiones v0 y v1 tienen defectos conocidos (21% de etiquetas entrecomilladas que las imágenes no muestran y ausencia de U+2024 en el charset); deben usarse v3 o posteriores.
- Las cifras de v5 y anteriores no son comparables con las actuales por un cambio de métrica.
- Riesgo de sesgo: el corpus se centra en obras de Wikisource armenio y libros en cursiva concretos, por lo que la cobertura de tipografías, calidades de escaneo y variantes dialectales fuera de ese material no está garantizada.
- Riesgo de alucinación: en OCR se manifiesta como sustituciones de caracteres plausibles, especialmente en registros con recall bajo (diccionario, 0,708) y en texto clásico denso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tetrak/easyocr-armenian
- EasyOCR (librería base): https://github.com/JaidedAI/EasyOCR
- Entrenador tetrak-hy-trainer: https://github.com/scattercode/tetrak-hy-trainer
- Pipeline Tetrak: https://tetrak.dev/
- Paquete de posprocesado en PyPI: https://pypi.org/project/tetrak-easyocr-armenian/
- Dataset de recortes: https://huggingface.co/datasets/tetrak/armenian-ocr-crops
