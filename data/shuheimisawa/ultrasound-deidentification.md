# shuheimisawa/ultrasound-deidentification

## Resumen

Ultrasound de-identification es un conjunto de dos redes neuronales en formato ONNX publicadas por el usuario shuheimisawa, orientadas a la desidentificación de imágenes de ultrasonido en modo B. El primero de los modelos, `burned_in_text.onnx`, detecta líneas de texto quemado en la imagen (nombres, fechas, números, ajustes del escáner) sin leerlas, y el segundo, `ultrasound_area.onnx`, segmenta el área de la ecografía dentro de una captura de pantalla del escáner.

Ambos modelos están disenados para ejecutarse en CPU con OpenCV o ONNX Runtime, lo que reduce los requisitos de despliegue en entornos clínicos sin GPU dedicada. El repositorio es muy ligero (0,0 GB) y los pesos ocupan 2,1 MB y 18 MB respectivamente, con 0,52 millones y 17,1 millones de parámetros.

Es relevante ahora porque aborda un problema práctico de privacidad en datos médicos: la eliminación de identificadores incrustados en imágenes de ecografía antes de compartirlas o almacenarlas, un paso necesario para el cumplimiento de marcos como HIPAA o el GDPR, aunque el propio autor advierte que no constituye por sí solo una solución de cumplimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional (segmentación de imágenes); detalles internos no disponibles |
| Parametros totales | 0,52 M (`burned_in_text.onnx`) y 17,1 M (`ultrasound_area.onnx`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | No disponible (pesos ONNX sin cuantización documentada) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |

Nota: el encoder de la red de región fue preentrenado en ImageNet, cuyas imágenes se publicaron para investigación no comercial (según la model card).

## Arquitectura y entrenamiento

La información disponible describe dos redes convolucionales independientes. `burned_in_text.onnx` recibe una imagen RGB de cualquier tamaño divisible por 32 y devuelve una puntuación de 0 a 1 para cada bloque de 4 x 4 píxeles, marcando las líneas de texto quemado. `ultrasound_area.onnx` recibe una entrada de 2 canales de 256 x 256 píxeles y devuelve una puntuación por píxel que indica si pertenece a la imagen de ecografía. El encoder de esta segunda red fue preentrenado en ImageNet.

El entrenamiento de la detección de texto utilizó 8.138 imágenes públicas de ecografía con texto sintético; la model card menciona además "imitated layouts of 35 scanners" en la evaluación, pero el detalle completo del entrenamiento no está disponible en la información proporcionada. No se documenta el uso de RLHF, DPO ni técnicas de afinamiento por preferencias, dado que son modelos de visión. El repositorio hace referencia al paper arXiv:2206.03001 en sus etiquetas.

## Capacidades

- Detección de líneas de texto quemado en imágenes de ecografía en modo B (nombres, fechas, números, ajustes del escáner), sin leer el contenido.
- Segmentación del área de ecografía dentro de capturas de pantalla de escáneres.
- Ejecución en CPU mediante OpenCV (`cv2.dnn`) u ONNX Runtime.
- Procesamiento de imágenes de tamaño variable: la red de texto acepta cualquier dimensión divisible por 32; la de región opera sobre una entrada fija de 256 x 256 píxeles.
- Soporte de imágenes individuales y fotogramas de bucles cine (según la descripción del programa asociado).
- No incluye lectura de texto (OCR), ni procesamiento de cabeceras DICOM, nombres de archivo o metadatos.
- No soporta tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Anonimización previa al almacenamiento: en un pipeline de ingestión de ecografías, aplicar ambos modelos para enmascarar texto quemado y recortar el área de ecografía antes de guardar la imagen en un repositorio compartido.
- Preparación de datasets de investigación: eliminar identificadores incrustados en imágenes de ecografía antes de publicar conjuntos de datos para entrenamiento o validación.
- Revisión en entornos sin GPU: al ejecutarse en CPU con OpenCV, los modelos pueden integrarse en estaciones de trabajo clínicas o servidores modestos donde no hay aceleración gráfica.
- Preprocesado en pipelines DICOM: combinados con el programa [ultrasound-deidentification](https://github.com/shuheimisawa/ultrasound-deidentification), que añade el tratamiento de la cabecera DICOM, la búsqueda en bucles cine y el ajuste de región.
- Filtrado de fotogramas en bucles cine: la detección de texto permite marcar fotogramas con identificadores visibles en vídeos de ecografía antes de su exportación.
- Auditoría y control de calidad: generar borradores enmascarados que un revisor humano valida antes de dar por buena la desidentificación.
- Recorte automático del área de interés: la red de región permite aislar la ecografía del resto de la captura del escáner para facilitar análisis posteriores o reducir el tamaño de almacenamiento.

## Benchmarks y rendimiento

Resultados de detección de texto (identificadores sintéticos en 1.600 imágenes y bucles cine, con diseños imitados de 35 escáneres; un identificador se considera perdido si más del 10% de sus trazos permanece visible):

| Categoría | Número | Perdidos (IC 95%) |
|---|---:|---:|
| Típicos: al menos 10 píxeles de alto, horizontales, contraste claro | 1.700 | 0 (0,0%; 0,0 a 0,2) |
| Difíciles: tenues, inclinados, verticales, invertidos, 5-9 píxeles, en movimiento o visibles en pocos fotogramas | 1.549 | 10 (0,6%; 0,4 a 1,2) |
| De estos, tenues: contraste de 12 a 56 sobre 255, mediana 31 | 245 | 9 (3,7%; 1,9 a 6,8) |

En 350 archivos sin identificadores se eliminó de media un 0,1% de la imagen (máximo 6,7%). La red anterior perdía 1 identificador típico y 16 difíciles.

Resultados de detección de región (medidos con el programa completo, incluido el ajuste de forma, sobre 1.980 archivos DICOM de pacientes del Clinical Ultrasound Image Repository de la Universidad de Iowa; 1.902 con una sola ecografía):

| Métrica | Todos | Imágenes sueltas | Bucles cine |
|---|---:|---:|---:|
| Contorno dentro del 2% del ancho en cada punto | 88,9% | 93,0% | 84,6% |
| Dentro del 4% | 96,5% | 96,6% | 96,3% |
| Dentro del 10% | 99,2% | 99,4% | 98,9% |
| Dice / IoU de la región | 0,991 / 0,983 | 0,989 / 0,981 | 0,993 / 0,986 |

## Requisitos de hardware

- VRAM estimada: no aplica de forma crítica; ambos modelos están pensados para CPU. Los pesos ocupan 2,1 MB y 18 MB, por lo que caben con holgura en memoria RAM convencional.
- GPU recomendadas: no se especifican; el uso indicado es CPU con OpenCV u ONNX Runtime. Cualquier GPU consumer (RTX 4090, RTX 3090, etc.) podría ejecutar ONNX Runtime con aceleración, aunque no es requisito.
- Cabe en GPU consumer: sí, con amplio margen, dado el reducido tamaño de los modelos.
- Opciones de despliegue: OpenCV (`cv2.dnn.readNet`), ONNX Runtime y, por extensión, cualquier runtime compatible con ONNX.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Los benchmarks de la model card solo comparan la versión actual de la red de detección de texto con una versión anterior de la misma.

## Limitaciones y advertencias

- Cada imagen debe ser revisada por una persona: las redes omiten algunos identificadores.
- No procesan la cabecera DICOM, el nombre de archivo ni los metadatos; el programa asociado cubre esos pasos.
- No son un dispositivo médico y su uso por sí solo no establece cumplimiento con HIPAA o el GDPR.
- El texto con contraste muy bajo sobre tejido puede pasarse por alto, igual que el texto inclinado de dos letras; la escritura manuscrita no se ha probado.
- En las pruebas, el texto se generó por software: no se dispuso de imágenes con identificadores reales.
- Las regiones verdaderas se marcaron con modelos de IA y pocos fabricantes están representados.
- La red de región suele fallar si parte de la imagen es negra con un borde nítido, si la escala de profundidad se extiende mucho por debajo del tejido visible o en pantallas con varias imágenes.
- El encoder de la red de región se preentrenó en ImageNet, cuyas imágenes se publicaron para investigación no comercial; revisar la implicación de esta restricción antes de un uso comercial.
- La evaluación de región no es un test independiente: errores de una versión anterior sobre esos archivos motivaron cambios en el programa, y los datos provienen de una única red hospitalaria (75% de escáneres Philips).
- Restricciones de licencia: Apache 2.0 para el modelo; sin embargo, la procedencia de los datos de entrenamiento debe verificarse para uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shuheimisawa/ultrasound-deidentification
- Programa asociado en GitHub: https://github.com/shuheimisawa/ultrasound-deidentification
- Repositorio de imágenes de ecografía clínica de la Universidad de Iowa: https://registry.opendata.aws/clinical-ultrasound-image-data/
- Paper referenciado (etiqueta de la model card): arXiv:2206.03001
