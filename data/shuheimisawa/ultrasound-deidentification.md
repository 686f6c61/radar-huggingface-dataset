# shuheimisawa/ultrasound-deidentification

## Resumen

Ultrasound de-identification es un par de redes neuronales ONNX desarrolladas por shuheimisawa para la desidentificación de imágenes de ecografía en modo B. El primero, `burned_in_text.onnx`, es un detector de texto quemado en la imagen (nombres, fechas, números, ajustes del escáner y letras sueltas) y el segundo, `ultrasound_area.onnx`, segmenta el área de ecografía dentro de una captura de pantalla del escáner. Ambos modelos están pensados para ejecutarse en CPU con OpenCV o ONNX Runtime, sin necesidad de GPU.

El problema que resuelven es la eliminación de identificadores personales impresos en la imagen (burned-in text), un paso crítico para el cumplimiento de normativas como HIPAA o el GDPR antes de compartir o publicar datos ecográficos. El modelo de detección de texto tiene 0,44 millones de parámetros (1,8 MB) y el de segmentación de región 17,1 millones de parámetros (18 MB). Ambos tienen licencia Apache 2.0.

La propuesta es relevante porque los modelos convencionales de OCR fallan en texto ecográfico de bajo contraste o muy pequeño, y el autor aporta validaciones exhaustivas sobre datos sintéticos y repositorios públicos como el Clinical Ultrasound Image Repository de la Universidad de Iowa. Aun así, el autor advierte explícitamente de que se trata de un borrador que requiere revisión humana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes neuronales convolucionales (CNN), formato ONNX; arquitectura concreta no disponible |
| Parametros totales | burn_in_text: 0,44 M; ultrasound_area: 17,1 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelos de visión, no texto) |
| Tipos de cuantizacion | No disponible (modelos distribuidos en ONNX float32) |
| Idiomas soportados | No disponible (detector de texto genérico, sin dependencia de idioma) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

Los modelos son redes convolucionales entrenadas para tareas de detección y segmentación. `burned_in_text.onnx` recibe una entrada de 4 canales (RGB y un cuarto canal de variación temporal para secuencias de vídeo) de cualquier tamaño divisible por 32 y devuelve puntuaciones entre 0 y 1 por cada bloque de 4x4 píxeles. `ultrasound_area.onnx` recibe una imagen de 2 canales de 256x256 píxeles (intensidad y máscara) y devuelve una segmentación por píxel con probabilidades entre 0 y 1.

El texto del modelo indica que el entrenamiento y la evaluación usan un programa complementario (`ultrasound-deidentification`) que añade procesamiento de cabeceras DICOM, búsqueda entre fotogramas de vídeo cine, ajuste de forma de la región y revisión. No se especifica el número de tokens ni la composición exacta del dataset, ni si se usó RLHF o DPO (no aplica). El autor menciona que los modelos se validaron con fuentes de imagen y fuentes tipográficas que no se usaron en entrenamiento.

## Capacidades

- Detección de texto quemado en imágenes de ecografía: nombres, fechas, números, ajustes del escáner y letras sueltas.
- Segmentación del área de ecografía dentro de capturas de pantalla del escáner.
- Soporte de vídeo cine mediante el cuarto canal de variación temporal (diferencia entre fotogramas).
- Ejecución en CPU con OpenCV o ONNX Runtime.
- No incluye OCR: no lee el texto, solo lo marca.
- No procesa cabeceras DICOM, nombres de archivo ni metadatos.
- No es un dispositivo médico.

## Casos de uso

- **Anonimización previa a la publicación de imágenes ecográficas en repositorios públicos**: el detector marca líneas de texto quemado y el segmentador delimita el área ecográfica; después un revisor humano valida la salida antes de publicar. Es adecuado porque el modelo tiene alta sensibilidad en texto típico (0 identificadores perdidos de 1.700 en el conjunto de prueba).
- **Cumplimiento de HIPAA/GDPR en entornos sanitarios**: se integra en un pipeline que añade la eliminación de cabeceras DICOM y metadatos, como en el programa `ultrasound-deidentification`. El modelo cubre la parte de texto impreso y el programa el resto.
- **Procesamiento de vídeos cine**: el cuarto canal de variación temporal permite detectar identificadores que aparecen de forma intermitente entre fotogramas. El programa busca cada 8 fotogramas, calcula mínimos, máximos y variación por píxel.
- **Borrador automático para revisión humana**: genera una imagen enmascarada (`draft.png`) que el revisor valida, reduciendo el tiempo de anonimización manual. Es adecuado porque el modelo no pretende ser definitivo: el autor exige revisión humana explícita.
- **Preprocesado en entornos sin GPU**: ambas redes corren en CPU con OpenCV o ONNX Runtime, lo que permite desplegarlas en portátiles o servidores sin aceleración.
- **Detección de letras sueltas como identificadores**: el modelo marca iniciales, letras de panel o la «P» de la sonda, que el autor considera parte del texto a eliminar. Nueve de cada diez se marcan correctamente según la validación.
- **Descartar regiones negras no ecográficas**: el segmentador permite sustituir por negro todo lo que no es imagen ecográfica, no solo el texto, lo que elimina marcas de interfaz u otros elementos.

## Benchmarks y rendimiento

Resultados de detección de texto (conjunto sintético de 1.600 imágenes y vídeos cine, 35 diseños de escáner imitados; un identificador se considera perdido si más del 10% de sus trazos permanece visible):

| Tipo | Número | Perdidos (IC 95%) |
|---|---:|---:|
| Típico: ≥ 10 px de alto, horizontal, contraste claro | 1.700 | 0 (0,0%, 0,0–0,2%) |
| Difícil: débil, inclinado, vertical, invertido, 5–9 px, en movimiento o en pocos fotogramas | 1.549 | 9 (0,6%, 0,3–1,1%) |
| Del anterior, débil: contraste de 12 a 56 de 255 (mediana 31) | 245 | 8 (3,3%, 1,7–6,3%) |

En 350 archivos sin identificadores, el modelo eliminó de media el 0,03% de la imagen (máximo 3,5%). En 128 imágenes de informes de casos publicados con 1.393 textos no usados en entrenamiento, se perdieron 21 textos (1,5%). De 185 letras sueltas en imágenes publicadas, 10 no se marcaron. Las curvas ECG, calipers, flechas y escalas no se consideran texto; un segmento de ECG se marcó en 1 de 110 bucles de ecocardiografía.

Resultados de segmentación de región medidos con el programa completo (incluido el ajuste de forma) sobre un fichero DICOM de cada uno de 1.980 pacientes (992 vídeos cine, 988 imágenes fijas) del Clinical Ultrasound Image Repository de la Universidad de Iowa, ninguno usado en entrenamiento. Los errores completos no se detallan en la información disponible.

Tiempo de inferencia en procesador: la red de texto tarda aproximadamente 1,35 veces lo que la versión anterior.

## Requisitos de hardware

- **VRAM estimada**: los modelos son pequeños (1,8 MB y 18 MB) y están diseñados para CPU; no requieren VRAM significativa.
- **GPU recomendada**: no es necesaria; el autor indica ejecución en CPU con OpenCV u ONNX Runtime.
- **Consumer GPU**: cabe en cualquier GPU moderna, aunque su diseño es para CPU.
- **Opciones de despliegue**: OpenCV (`cv2.dnn.readNet`) o ONNX Runtime; no se mencionan vLLM, llama.cpp ni Ollama porque no son modelos de lenguaje.
- **Latencia y throughput**: en procesador, la red de texto tarda aproximadamente 1,35 veces la versión anterior; no hay cifras absolutas de latencia. La red de región mide 256x256 y es de 17,1 M de parámetros.

## Comparativa con modelos similares

| Modelo | Parámetros | Tarea | Licencia | Disponibilidad |
|---|---:|---|---|---|
| ultrasound-deidentification (este modelo) | 0,44 M + 17,1 M | Detección de texto + segmentación de región en ecografía | Apache 2.0 | Hugging Face ONNX |
| Modelos genéricos de OCR (p. ej., Tesseract, EasyOCR) | No disponible | OCR de texto en imagen | No disponible | No disponible |
| Modelos de segmentación tipo SAM | No disponible | Segmentación genérica de objetos | No disponible | No disponible |

No se dispone de benchmarks comparativos directos con estos modelos en la información proporcionada. El autor compara únicamente con la versión anterior de su propia red (8 identificadores difíciles perdidos frente a 9 ahora; 32 textos perdidos en informes de casos frente a 21 ahora) y señala que las imágenes publicadas se usaron para elegir entre versiones.

## Limitaciones y advertencias

- **Revisión humana obligatoria**: el autor indica que una persona debe revisar cada imagen; las redes fallan en algunos identificadores.
- **No procesa metadatos**: no elimina cabeceras DICOM, nombres de archivo ni metadatos; para ello hace falta el programa `ultrasound-deidentification`.
- **No es dispositivo médico**: su uso por sí solo no acredita cumplimiento de HIPAA ni del GDPR.
- **Texto débil**: los identificadores de bajo contraste (12–56 de 255) se pierden hasta en un 3,3% de los casos.
- **Falsos positivos**: en imágenes sin identificadores se eliminó hasta un 3,5% de la imagen (media 0,03%); se puede marcar un segmento de ECG en ecocardiografía (1 de 110 casos).
- **Letras sueltas**: no se distinguen de marcas; 10 de 185 letras sueltas no se marcaron, y el dato puede ser ligeramente favorable porque esas imágenes se usaron para elegir versión.
- **Idiomas no especificados**: no hay dependencia explícita de idioma, pero no se documentan los idiomas soportados.
- **Licencia**: Apache 2.0 permite uso comercial con atribución, pero no se concede garantía de exactitud.
- **Tamaño del repositorio**: se indica 0,0 GB, aunque los ficheros suman aproximadamente 19,8 MB.

## Enlaces

- Hugging Face: https://huggingface.co/shuheimisawa/ultrasound-deidentification
- Repositorio GitHub: https://github.com/shuheimisawa/ultrasound-deidentification
- Clinical Ultrasound Image Repository (Universidad de Iowa): https://registry.opendata.aws/clinical-ultrasound-image-data/
- Paper de referencia: arXiv 2206.03001 (https://arxiv.org/abs/2206.03001)
