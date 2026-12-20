# nhaZzz/khmer-doctr

## Resumen

`nhaZzz/khmer-doctr` es un modelo de reconocimiento óptico de caracteres (OCR) especializado en líneas de texto manuscrito en jemer (khmer), desarrollado por el usuario nhaZzz en el contexto de un curso de visión por computador de CADT. El modelo resuelve la transcripción de una única línea de texto por inferencia, convirtiendo una imagen de línea manuscrita en su cadena de texto correspondiente, con normalización NFC y limpieza de caracteres de ancho cero.

Técnicamente se basa en la implementación CRNN de docTR (`crnn_vgg16_bn`): un extractor de características VGG16 con normalización por lotes, seguido de una BiLSTM y entrenado con pérdida CTC y decodificación greedy. Se entrenó desde cero sobre 12.614 líneas verificadas de jemer procedentes de varias fuentes anotadas, y se descartó la inicialización con pesos preentrenados de docTR por ofrecer un CER de validación notablemente peor (35,3 % frente al 15,96 % del modelo desde cero).

Su relevancia radica en que el jemer es un idioma de bajos recursos con escasez de modelos OCR públicos de calidad, y este modelo publica pesos, vocabulario, configuración de preprocesado y métricas de evaluación de forma abierta bajo licencia MIT, lo que facilita su reutilización y su integración en pipelines de digitalización documental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (`doctr.models.crnn_vgg16_bn`): VGG16-BN + BiLSTM + CTC |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen a texto; entrada de imagen de altura 32 px y anchura entre 32 y 736 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | jemer (km) |
| Licencia | MIT |
| Formato de pesos | checkpoint PyTorch `.pth` (`doctr_scratch_best.pth`, 63 MB) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura CRNN de docTR: un backbone VGG16 con normalización por lotes extrae características de la imagen de la línea, una BiLSTM modela la secuencia y la salida se entrena con pérdida CTC y se decodifica de forma greedy. El preprocesado convierte la imagen a escala de grises, aplica auto-contraste con recorte del 1 %, redimensiona a altura 32 manteniendo la relación de aspecto (anchura limitada a 32–736 px), replica a tres canales y normaliza. El texto se normaliza a NFC, se eliminan caracteres de ancho cero y se colapsan espacios.

El entrenamiento se realizó desde cero en una GPU Kaggle T4 con 12.614 líneas verificadas de jemer: 1.606 del split de entrenamiento de la clase, 4.189 de Laysopanha (palabras y líneas cortas), 4.202 de SoyVitou y 2.891 de Thareah. Se usó AdamW con schedule coseno one-cycle (10 % de warm-up), learning rate 1e-3, weight decay 1e-4, clipping de gradiente 5, batch de 32, hasta 60 épocas con paciencia de 10 para early stopping, semilla 42 y aumentación ligera (rotación, shear, escala, brillo/contraste, desenfoque y ruido). La ejecución completa duró unos 56 minutos y el mejor CER de validación se alcanzó en la época 57.

## Capacidades

- Reconocimiento de texto manuscrito en jemer, una línea de texto por imagen.
- Salida de texto normalizado en NFC, sin caracteres de ancho cero y con espacios colapsados.
- Métricas de evaluación integradas (CER y WER, con desglose para texto puro en jemer y texto mixto).
- Integración con la librería docTR y con el módulo `khmer_ocr` del proyecto (evaluación y descarga automática de pesos mediante `khmer_ocr.hub`).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multimodales más allá de la lectura de imágenes de línea.

## Casos de uso

- Digitalización de manuscritos jemeres: el modelo transcribe líneas recortadas de documentos históricos o administrativos, y su entrenamiento sobre múltiples fuentes (Laysopanha, SoyVitou, Thareah y datos de clase) le permite generalizar a distintas manos y estilos de escritura.
- Extracción de campos en formularios: integrado en un pipeline que primero detecta y recorta líneas con un detector de texto y luego pasa cada recorte por este modelo, se obtienen los valores manuscritos de formularios en jemer.
- Archivado y búsqueda documental: al convertir imágenes de líneas en texto indexable, se habilita la búsqueda por palabras clave sobre acervos escaneados en jemer.
- Evaluación académica de OCR de bajos recursos: el modelo publica CER y WER por split (validación y test) y predicciones en CSV, lo que lo convierte en una línea base reproducible para comparar futuros modelos de OCR en jemer.
- Procesamiento por lotes en entornos con recursos limitados: con un checkpoint de 63 MB y una arquitectura CRNN ligera, puede ejecutarse en CPU o en GPU de gama media para digitalizar grandes volúmenes de líneas sin infraestructura pesada.
- Aplicaciones educativas y de accesibilidad: transcripción de apuntes o ejercicios manuscritos en jemer para su conversión a texto digital y posterior lectura por síntesis de voz o corrección automática.

## Benchmarks y rendimiento

| Split | n | CER | WER | CER jemer | CER mixto |
|---|---|---|---|---|---|
| Validación | 194 | 15,96 % | 75,40 % | 15,90 % | n/a |
| Test | 217 | 19,96 % | 83,82 % | 19,99 % | 17,14 % |

Como referencia interna del propio autor, la misma arquitectura inicializada con pesos preentrenados de docTR obtuvo un CER de validación del 35,3 % y de test del 40,5 %, claramente peor que el modelo entrenado desde cero. No se han publicado comparaciones con otros modelos OCR de jemer en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el checkpoint ocupa 63 MB y la arquitectura CRNN con backbone VGG16-BN es ligera, por lo que la huella de memoria es reducida.
- GPU recomendadas: el entrenamiento se realizó en una Kaggle T4; para inferencia son suficientes GPU de gama media o incluso CPU.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU de consumo con unos pocos GB de VRAM, aunque no se publican cifras exactas.
- Opciones de despliegue: librería docTR y el módulo `khmer_ocr` del proyecto (`python -m khmer_ocr.evaluate --model doctr --split val`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | CER test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nhaZzz/khmer-doctr | CRNN (VGG16-BN + BiLSTM + CTC) | Jemer | 19,96 % | MIT | Hugging Face (0 descargas, 0 likes) |
| docTR CRNN preentrenado (inicialización usada por el autor) | CRNN (VGG16-BN + BiLSTM + CTC) | Multilingüe (sin jemer específico) | 40,5 % (en el mismo test) | MIT (librería docTR) | Disponible vía docTR |
| Otros modelos OCR de jemer | no disponible | Jemer | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo procesa una sola línea de texto por imagen; no incluye detección de líneas ni de regiones, por lo que requiere un paso previo de recorte o detección.
- El WER es elevado (75,40 % en validación y 83,82 % en test), lo que indica que la segmentación en palabras y la exactitud a nivel de palabra son limitadas aunque el CER sea moderado.
- El conjunto de evaluación es pequeño (194 líneas de validación y 217 de test), por lo que las métricas tienen alta incertidumbre estadística.
- Los CSV de predicciones provienen de la ejecución del notebook y no de la evaluación con `python -m khmer_ocr.evaluate`, según indica el propio autor.
- Soporte exclusivo de jemer; no se ha validado para otros idiomas ni para texto impreso.
- Riesgo de alucinación y errores en escrituras manuscritas atípicas, ruido o imágenes de baja calidad, dado el tamaño moderado del conjunto de entrenamiento.
- La licencia MIT permite uso comercial sin restricciones, pero el modelo se publica sin garantías y con 0 descargas y 0 likes, lo que refleja una validación externa nula.
- No se dispone de información sobre sesgos ni sobre el rendimiento en dominios distintos a los del conjunto de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/nhaZzz/khmer-doctr
- Repositorio GitHub del proyecto: mencionado en la model card (carpeta `models/doctr`, clave de registro `doctr`), sin URL explícita en la información disponible.
- Notebook de entrenamiento: `notebooks/doctr_khmer_from_scratch_kaggle.ipynb` (en el repositorio del proyecto).
- Librería docTR: no se proporciona URL en la información disponible.
