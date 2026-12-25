# ybeach/hi-ocr-b265

## Resumen

HI-OCR B265 β es un modelo de reconocimiento óptico de caracteres (OCR) para manuscritos japoneses medievales escritos verticalmente, comercializado en su model card como herramienta de apoyo a la transcripción. Lo desarrolla el usuario de Hugging Face `ybeach` y se publica bajo el identificador `ybeach/hi-ocr-b265`, con un repositorio de solo 0,2 GB, lo que indica un modelo ligero pensado para ejecutarse en CPU mediante un script de Python incluido en el propio repositorio.

El modelo no depende de Sumi-OCR ni de otros servicios externos: utiliza pesos y vocabulario propios y realiza la inferencia en local, sin enviar imágenes a servicios de terceros. Su objetivo principal es el reconocimiento de texto manuscrito (kuzushiji) en documentos históricos japoneses, una tarea de nicho con muy pocas alternativas abiertas.

Su relevancia radica en el enfoque operativo recomendado por el autor: recortar manualmente cada línea de la imagen original, obtener una propuesta de transcripción por línea y revisarla posteriormente por una persona. La segmentación automática de páginas completas se etiqueta como funcionalidad experimental, ya que puede omitir líneas enteras. No se dispone de información sobre la arquitectura concreta, el número de parámetros ni la licencia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (modelo de imagen a texto, no de contexto textual) |
| Tipos de cuantización | no disponible; el autor indica que la inferencia se ejecuta sobre CPU con los pesos incluidos |
| Idiomas soportados | ja (japonés, centrado en escritura manuscrita vertical histórica) |
| Licencia | no disponible |
| Formato de pesos | no disponible; el repositorio incluye pesos y un script `hiocr265.py` con fichero `SHA256SUMS` y `requirements.txt` |

Otros datos relevantes: pipeline `image-to-text`, tamaño del repositorio de 0,2 GB, dataset asociado `ybeach/hi-ocr-dataset`, etiquetas `ocr`, `kuzushiji`, `handwritten-text-recognition`, `pytorch`, `japanese-history`.

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo, el número de capas, el tipo de red ni el procedimiento de entrenamiento. Sí se indica que el modelo utiliza pesos y un vocabulario propios, sin dependencia de Sumi-OCR, y que está implementado con PyTorch (`pytorch` aparece entre las etiquetas) y ejecutable en CPU.

Respecto a los datos, el autor referencia el dataset `ybeach/hi-ocr-dataset`, un conjunto de datos de entrenamiento propio, y documenta en ficheros separados (`SOURCES.md`, `HISTORY.md`) las fuentes y el histórico de desarrollo. La evaluación se realizó sobre los fondos de la colección Toji Hyakugo Bunsho (東寺百合文書) y sobre cinco conjuntos documentales usados durante el desarrollo. No se detalla el número total de tokens de entrenamiento, la composición del dataset, ni la presencia de fases de ajuste como RLHF o DPO.

## Capacidades

- Reconocimiento de texto manuscrito vertical japonés (kuzushiji) de documentos medievales, mediante entrada de imagen a texto.
- Modo línea (`line`): transcripción de una o varias líneas recortadas manualmente, pasadas en orden de derecha a izquierda; dentro de cada línea la lectura es de arriba abajo.
- Referencia de glifos entre líneas: al procesar varias líneas simultáneamente, el modelo consulta las formas de los caracteres de las demás líneas, por lo que conviene agrupar líneas del mismo documento.
- Modo página (`page`): segmentación y transcripción automática experimental de una página vertical completa, devolviendo rectángulos estimados y propuestas de transcripción; admite salida en JSON (`--json`).
- Funcionalidad `narrow`, un método anterior destinado a imágenes de 48 píxeles de ancho que el autor desaconséja para B265.
- Inferencia local en CPU sin envío de imágenes a servicios externos.
- No se mencionan capacidades de razonamiento, generación libre de texto, tool calling, agentes, visión general distinta del OCR ni multimodalidad más allá de imagen a texto.

## Casos de uso

- Transcripción asistida de archivos históricos: digitalización de documentos medievales japoneses mediante recorte manual de líneas y revisión humana de cada propuesta de transcripción, un flujo al que el modelo está explícitamente orientado.
- Investigación en historia japonesa y paleografía: generación de borradores de transcripción para documentos datados en el periodo medieval, donde el conocimiento de campo permite validar nombres, fechas y cantidades.
- Procesamiento de acervos documentales de colecciones como los archivos de Tōji: los estudios de evaluación del propio autor se basan en fondos de la colección Toji Hyakugo Bunsho, lo que identifica un caso de uso documentado.
- Tratamiento de documentos escritos en kuzushiji por parte de bibliotecas y centros de archivo que necesitan pistas de lectura, con verificación obligatoria frente al original.
- Flujos de trabajo sin conexión: uso en entornos con restricciones de privacidad o conectividad, ya que la inferencia corre en CPU local y no expone las imágenes a servicios externos.
- Prototipado de segmentación de páginas: uso del modo `page` para explorar la disposición de una página y detectar regiones de texto, sabiendo que puede omitir líneas completas y que sus resultados son experimentales.

## Benchmarks y rendimiento

| Evaluación | Caracteres de referencia | Tasa de error de caracteres (CER) |
|---|---:|---:|
| Toji Hyakugo Bunsho, 6 documentos, 64 líneas con posición indicada manualmente | 679 | 16,79 % |
| Mismos 6 documentos, página completa | 679 | 27,10 % |
| Toji Hyakugo Bunsho, 14 documentos, página completa | 1.811 | 32,91 % |
| Cinco documentos existentes usados en desarrollo, 1.163 líneas parciales | 7.456 | 29,59 % |

El CER se define como la suma de sustituciones, omisiones e inserciones dividida por el número de caracteres de referencia. El propio autor advierte de que las mediciones sobre Toji Hyakugo Bunsho son una reevaluación de materiales ya evaluados y no garantizan el rendimiento sobre documentos desconocidos; también señala que las transcripciones de referencia tienen incertidumbre. No se han publicado resultados de benchmarks en la información disponible más allá de esta tabla.

## Requisitos de hardware

- El autor indica que la inferencia se realiza en CPU mediante el script `hiocr265.py`; no proporciona requisitos de VRAM.
- El tamaño del repositorio es de 0,2 GB, lo que da una cota superior del espacio de disco necesario para pesos y recursos auxiliares; la memoria RAM concreta no está disponible.
- Entorno recomendado: Linux y Python 3.10, con instalación mediante `venv`, `huggingface_hub` y el fichero `requirements.txt` incluido en el repositorio.
- Compatibilidad con GPU, modelos de tarjeta gráfica concretos o memoria de VRAM estimada: no disponible.
- Opciones de despliegue documentadas: solo el CLI incluido (`hiocr265.py line` y `hiocr265.py page`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo de tarea | Idiomas | Licencia | Disponibilidad | Datos comparables |
|---|---|---|---|---|---|
| HI-OCR B265 | OCR de escribanía japonés medieval, imagen a texto | ja | no disponible | repositorio local de 0,2 GB, inferencia en CPU | CER entre 16,79 % y 32,91 % según el caso evaluado |
| Sumi-OCR | OCR de texto manuscrito japonés | ja | no disponible | mencionado por el autor como dependencia anterior de la que este modelo se ha desacoplado | no disponible en la información proporcionada |
| Otros modelos de OCR histórico japonés | OCR de kuzushiji | ja | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para construir una comparativa detallada con alternativas concretas.

## Limitaciones y advertencias

- La segmentación automática de páginas completas está calificada como experimental: puede omitir líneas enteras de texto.
- No debe usarse el modo `page` con imágenes de poco margen, tintas claras, texto insertado, firmas o sellos (kaō) ni líneas muy densas sin revisión adicional.
- Los nombres propios, fechas y cantidades deben contrastarse siempre con el original.
- El modelo puede fallar en documentos no representados en el conjunto de desarrollo; el autor indica explícitamente que las mediciones no garantizan el rendimiento en legajos desconocidos.
- Las transcripciones de referencia empleadas en la evaluación contienen incertidumbre, lo que afecta a la fiabilidad de las cifras de CER.
- Sesgos conocidos: no se documentan sesgos específicos, aunque el entrenamiento se limita a documentos japoneses medievales y el uso fuera de ese dominio no está evaluado.
- Idioma: japonés clásico manuscrito; no hay información sobre su comportamiento con japonés moderno ni con escritura horizontal.
- Licencia: el propio repositorio no indica una licencia y remite a `RIGHTS.md`; la información proporcionada no aclara las condiciones de uso comercial. Debe consultarse antes de cualquier despliegue en producción.
- No se documentan cuantizaciones alternativas ni formatos de pesos estandarizados (GGUF, safetensors), lo que limita la integración en ecosistemas de inferencia habituales.
- El autor recomienda usar `hiocr265.py` con B265 y desaconseja el modo `narrow`, diseñado para otro modo operativo.
- El repositorio se creó y actualizó el mismo día, con cero descargas y cero likes registrados: no existe validación independiente de la comunidad en el momento de la consulta.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ybeach/hi-ocr-b265
- Dataset asociado: https://huggingface.co/datasets/ybeach/hi-ocr-dataset
- Informe de evaluación: `REPORT265.md` (archivo del repositorio)
- Resultados por documento: `comparison265.csv` (archivo del repositorio)
- Histórico de desarrollo: `HISTORY.md` (archivo del repositorio)
- Fuentes y proceso de datos: `SOURCES.md` (archivo del repositorio)
- Condiciones de uso: `RIGHTS.md` (archivo del repositorio)
- Sumas de verificación: `SHA256SUMS` (archivo del repositorio)
- Script de inferencia: `hiocr265.py` (archivo del repositorio)
- Dependencias: `requirements.txt` (archivo del repositorio)
