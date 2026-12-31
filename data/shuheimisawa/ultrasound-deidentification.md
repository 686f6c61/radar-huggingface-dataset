# shuheimisawa/ultrasound-deidentification

## Resumen

`ultrasound-deidentification` es un conjunto de tres redes neuronales publicadas por el usuario shuheimisawa en Hugging Face, pensadas para apoyar la desidentificación de imágenes de ecografía en modo B (B-mode). No es un modelo generativo ni un LLM: son tres modelos pequeños en formato ONNX que realizan detección de texto quemado en la imagen, segmentación del área de ecografía dentro de una captura del escáner y lectura opcional de etiquetas clínicas escritas por el ecografista.

Las tres redes se ejecutan en CPU con OpenCV o ONNX Runtime, sin necesidad de GPU, y suman en total menos de 20 MB de pesos. Están orientadas a un flujo de trabajo de anonimización donde hay que localizar y eliminar identificadores incrustados en píxeles (nombres, fechas, ajustes del escáner) antes de compartir o almacenar imágenes médicas.

El proyecto es relevante para equipos de informática médica que necesitan un paso de preprocesado ligero, auditable y desplegable localmente, sin depender de servicios en la nube, dentro de pipelines de anonimización sujetos a normativas como HIPAA o el RGPD.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (redes convolucionales en formato ONNX; el autor no detalla la arquitectura interna) |
| Parámetros totales | 0,44 M (`burned_in_text.onnx`) + 17,1 M (`ultrasound_area.onnx`) + 0,36 M (`label_reader.onnx`) = aproximadamente 17,9 M en total |
| Parámetros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelos de visión, no de lenguaje) |
| Tipos de cuantización | No disponible (los pesos se distribuyen en ONNX; no se especifican variantes cuantizadas) |
| Idiomas soportados | No disponibles (el lector de etiquetas reconoce caracteres A-Z, 0-9 y '+'; no es un modelo multilingüe) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX |

Detalle por fichero:

| Fichero | Tarea | Parámetros | Tamaño | Entrada | Salida |
|---|---|---:|---:|---|---|
| `burned_in_text.onnx` | Detección de líneas de texto quemado (nombres, fechas, números, ajustes, letras sueltas) | 0,44 M | 1,8 MB | 4 canales, tamaño divisible por 32: RGB (0-255) y variación entre fotogramas de vídeo | Score 0-1 por cada bloque de 4x4 píxeles |
| `ultrasound_area.onnx` | Segmentación del área de ecografía dentro de una captura | 17,1 M | 18 MB | 2 canales, 256x256 píxeles | Score 0-1 por píxel |
| `label_reader.onnx` | Comparación de una línea de texto con una lista de etiquetas dada | 0,36 M | 1,5 MB | 1 canal, 32 píxeles de alto, ancho divisible por 16, rango 0-1 | Score por cada dos columnas para 41 clases (nada, espacio, signo, A-Z, 0-9, +, otra letra) |

## Arquitectura y entrenamiento

El autor no publica en la model card detalles sobre la arquitectura interna de las tres redes (número de capas, bloques convolucionales, mecanismos de atención o diseño exacto de las cabezas de salida), ni sobre el dataset de entrenamiento, el número de muestras, ni si se emplearon técnicas como RLHF, DPO o aumentación de datos. Tampoco describe el proceso de optimización ni la función de pérdida.

Sí se documenta la interfaz de inferencia y el preprocesado que espera cada red: `burned_in_text.onnx` consume cuatro planos (RGB más un plano de diferencia entre fotogramas, que en imagen fija se deja a cero y en vídeo captura la variación de píxel), `ultrasound_area.onnx` recibe la imagen en gris reescalada a 256x256, centrada en un cuadrado con máscara de validez y transformada mediante `sqrt(gris/255) - 0,4`, y `label_reader.onnx` recibe líneas de texto recortadas, en alto 32, normalizadas por percentiles (5 y 99,5) y con texto claro sobre fondo oscuro. La salida del lector de etiquetas se decodifica con CTC (probabilidad logarítmica de una etiqueta mediante suma logarítmica de trayectorias).

La model card referencia el paper arXiv:2206.03001 en los tags, aunque el contenido de la información disponible no confirma si ese paper corresponde al método de estas redes concretas. El proyecto asociado, `ultrasound-deidentification`, añade pasos que las redes no cubren: cabecera DICOM, búsqueda cruzada entre fotogramas de un cine loop, ajuste de la región, revisión humana y comparación con una lista de etiquetas.

## Capacidades

- Detección de texto quemado en imágenes de ecografía: localiza líneas de texto (nombres, fechas, números, ajustes del escáner, letras sueltas) sin leer su contenido.
- Segmentación del área de ecografía dentro de capturas de pantalla del escáner, separando la imagen clínica de los bordes de la interfaz.
- Sugerencia de etiquetas: compara una línea recortada con una lista cerrada de etiquetas (por ejemplo, R1, R2, L1, L2, Valsalva) y devuelve una puntuación por etiqueta, de modo que solo puede resultar una etiqueta de la lista proporcionada.
- Procesamiento de vídeo: el plano de variación entre fotogramas permite consolidar la detección a lo largo de un cine loop, considerando los 8 fotogramas consecutivos.
- Ejecución en CPU con OpenCV (`cv2.dnn`) o ONNX Runtime, sin dependencia de GPU.
- Preprocesado documentado y reproducible para cada red (reescalado, centrado en cuadrado, normalización por percentiles, umbralizado).
- No incluye generación de texto, razonamiento, tool calling, agentes, visión general ni capacidades multilingües: son modelos de visión especializados.

## Casos de uso

- Anonimización por lotes de imágenes de ecografía antes de almacenarlas en un PACS o enviarlas a un estudio multicéntrico: las redes localizan y eliminan el texto quemado y los márgenes de interfaz del escáner, y el programa asociado añade la limpieza de la cabecera DICOM.
- Flujos de trabajo en hospitales con restricciones de conectividad o privacidad: al ejecutarse en CPU con ONNX Runtime y ocupar menos de 20 MB, el pipeline puede desplegarse en estaciones locales sin enviar datos de paciente a servicios externos.
- Preprocesado de cine loops de ecografía: el plano de variación entre fotogramas y la búsqueda cada 8 fotogramas permiten que un identificador que aparece solo en algunos fotogramas se detecte de forma consistente.
- Recuperación de metadatos clínicos antes de la anonimización: el lector de etiquetas sugiere etiquetas como R1 o Valsalva escritas por el ecografista, de modo que la información clínica útil se conserva en un fichero paralelo antes de borrar el texto de la imagen.
- Auditoría y revisión humana: la salida es un borrador (`draft.png`) que un revisor debe validar, por lo que encaja en un flujo con doble comprobación en entornos regulados.
- Integración en pipelines de investigación con requisitos de trazabilidad: el código de inferencia está documentado en la model card y se puede versionar junto con los pesos ONNX y la lista de etiquetas.
- Prototipado rápido en Python con OpenCV: el ejemplo de la model card permite obtener una máscara de texto y de región en pocas líneas, útil para evaluar la viabilidad de un sistema de desidentificación antes de invertir en infraestructura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor menciona que los resultados del proyecto asociado se obtuvieron con el programa `ultrasound-deidentification`, pero no se incluyen métricas (precisión, recall, IoU, tasa de falsos negativos) en la model card.

## Requisitos de hardware

- VRAM estimada: no aplica; las tres redes se ejecutan en CPU. Los tamaños de pesos son 1,8 MB, 18 MB y 1,5 MB.
- GPU recomendadas: no disponible; el autor indica explícitamente ejecución en CPU con OpenCV u ONNX Runtime.
- Compatibilidad con GPU de consumo: no es necesario; cabe en cualquier CPU moderna por la baja carga de parámetros (aproximadamente 17,9 M en total).
- Opciones de despliegue: OpenCV `cv2.dnn.readNet`, ONNX Runtime y el programa `ultrasound-deidentification` del repositorio de GitHub. No se documentan despliegues con vLLM, llama.cpp, Ollama o TGI, que no aplican a redes de visión.
- Latencia y throughput: no disponibles en la información proporcionada.
- Memoria de entrada: `ultrasound_area.onnx` trabaja a 256x256 en 2 canales; `burned_in_text.onnx` acepta cualquier tamaño divisible por 32 y en el ejemplo se reescala para que el lado mayor sea al menos 1024 píxeles; `label_reader.onnx` trabaja con alto 32 y ancho divisible por 16.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La model card no cita alternativas ni benchmarks frente a otros sistemas de desidentificación de ecografía.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `shuheimisawa/ultrasound-deidentification` | ≈17,9 M (tres redes) | No aplica | No disponible | Apache-2.0 | Hugging Face y GitHub |
| Alternativas similares | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Un revisor humano debe validar cada imagen: las redes omiten algunos identificadores.
- No procesan la cabecera DICOM, el nombre de fichero ni los metadatos asociados; esos pasos los cubre el programa `ultrasound-deidentification`.
- No son un dispositivo médico y su uso aislado no establece cumplimiento con HIPAA ni con el RGPD.
- `burned_in_text.onnx` marca líneas de texto pero no las lee, por lo que no puede distinguir entre texto sensible y texto clínicamente relevante.
- El lector de etiquetas solo puede devolver etiquetas presentes en la lista que se le pasa; no es un OCR general.
- El lector de etiquetas asume texto claro sobre fondo oscuro y un recorte ajustado de una sola línea.
- La detección de texto en imágenes fijas deja el cuarto plano a cero, de modo que pierde la información de variación entre fotogramas que sí usa en vídeo.
- El autor advierte de que las letras apenas unos niveles de gris por encima del negro son difíciles de detectar y recomienda elevar las zonas casi negras antes de la detección de texto.
- No hay métricas publicadas de precisión, recall ni falsos negativos, por lo que el rendimiento en un dominio clínico concreto debe medirse antes de producción.
- El repositorio aparece en Hugging Face con 0 descargas y 0 likes, por lo que no hay evidencia pública de adopción ni de validación externa.
- La licencia Apache-2.0 permite uso comercial, pero la ausencia de validación regulatoria limita su uso en entornos asistenciales sin controles adicionales.

## Enlaces

- Hugging Face: https://huggingface.co/shuheimisawa/ultrasound-deidentification
- Repositorio del programa asociado: https://github.com/shuheimisawa/ultrasound-deidentification
- Paper referenciado en los tags: https://arxiv.org/abs/2206.03001
