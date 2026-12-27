# vyacheslav114514/PlatonicGram-Digits-UCI-v1

## Resumen

PlatonicGram-Digits-UCI-v1 es un codificador de imágenes extremadamente compacto (156.048 valores aprendidos o ajustados en total, 636.480 bytes de checkpoint) desarrollado por el usuario de Hugging Face vyacheslav114514. Su tarea es convertir una imagen de un dígito manuscrito aislado, o una etiqueta de texto con un único dígito, en un vector unitario de 96 dimensiones, pensado para la coincidencia de dígitos entre fuentes distintas (cross-source digit matching).

El modelo se entrenó con supervisión en dos conjuntos de datos externos de UCI: 7.494 trayectorias de entrenamiento pen-based y 3.823 ejemplos ópticos, cubriendo las diez categorías de dígitos. No es un modelo de visión-lenguaje general: solo procesa un dígito brillante sobre fondo oscuro en imágenes o un único dígito ASCII aislado en texto.

Su relevancia reside en la eficiencia: un codificador CNN que se ejecuta en CPU sin servidor de modelos, tokenizador ni OpenCV, con 94,19% en MNISTZeroShot y 96,724% en la sonda lineal de MNIST según ejecuciones locales del autor con MTEB 2.28.19. La licencia es MITNC-1.0 (categoría "other") y el modelo solo soporta inglés para las etiquetas de texto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CNN (145.776 parámetros de CNN, proyección residual 96 × 96, codificador a vector unitario de 96 dimensiones) |
| Parámetros totales | 156.048 valores aprendidos o ajustados (excluyendo buffers de batch-normalization) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no aplica; entrada de imagen de 20 × 20 píxeles con dígito de 15 píxeles de lado máximo) |
| Tipos de cuantización | No disponible (pesos en NPZ, sin cuantizaciones publicadas) |
| Idiomas soportados | Inglés (etiquetas: un único dígito ASCII aislado) |
| Licencia | MITNC-1.0 (licencia "other", enlace a LICENSE en el repo) |
| Formato de pesos | NPZ (`model.npz`, 636.480 bytes, SHA-256 `7e78926998729334baaa801871eff6331d2777f0ebf6b0469a3d305d295dc7b2`) |

## Arquitectura y entrenamiento

El modelo es un codificador convolucional compacto con un tallo CNN congelado de 96 dimensiones, una proyección residual de 96 × 96, una media de origen de 96 valores y 10 prototipos de texto ajustados de 96 × 96. El checkpoint contiene únicamente matrices numéricas y el cargador usa `allow_pickle=False`; el clasificador temporal de entrenamiento fue eliminado.

El entrenamiento se realizó en tres etapas. Primero, una CNN se entrenó durante 20 épocas con supervisión de 10 clases sobre los dos orígenes externos de UCI, congelando después su tallo. Cada prototipo de texto se formó normalizando por separado la media de clase de cada origen, sumando las dos medias unitarias y normalizando de nuevo. Segundo, para cada ejemplo pen-based se muestrearon cinco ejemplos de papel distintos del mismo dígito, cuyos embeddings congelados de la CNN actúan como positivos de un objetivo contrastivo bidireccional, con vectores unitarios de conteo 8 × 8 como profesor auxiliar. Tercero, se ajustó la geometría de la matriz Gram centrada y normalizada de los embeddings del estudiante a la de los vectores del profesor medio. El autor declara cero coincidencias exactas entre los 11.317 ejemplos de origen y ambos splits de test tras normalizar, redondear a raster de 8 bits y aplicar hash.

## Capacidades

- Extracción de características de imágenes de un único dígito manuscrito aislado, devolviendo un vector unitario de 96 dimensiones.
- Codificación de etiquetas de texto con un único dígito ASCII aislado (los demás términos se ignoran; texto no soportado lanza `ValueError`).
- Coincidencia entre fuentes mediante similitud coseno con los prototipos de clase ajustados.
- Procesamiento de imágenes con un dígito brillante sobre fondo oscuro: conversión a escala de grises, recorte de la región con brillo superior al 20%, preservación de aspecto y ajuste del lado mayor a 15 píxeles en un lienzo de 20 × 20.
- Integración con MTEB 2.28.19 mediante un adaptador que declara `training_datasets=set()` (solo hace referencia a conjuntos de MTEB).
- Integración de benchmark alternativa que puede representar una etiqueta desconocida con el vector cero y, para imagen y etiqueta proporcionadas juntas, suma y normaliza ambos vectores.
- No tiene capacidad de visión-lenguaje general, ni de reconocimiento de vocabulario abierto, ni de transferencia a categorías no vistas.

## Casos de uso

- Normalización y firma de formularios históricos: codificar dígitos manuscritos extraídos de escaneos y compararlos con prototipos de clase para agrupar por dígito antes de un OCR posterior, aprovechando que el vector de 96 dimensiones permite similitud coseno directa sin clasificador externo.
- Verificación de consistencia entre fuentes de anotación: si dos fuentes de escritura (por ejemplo, trazos de tableta y formularios en papel) etiquetan el mismo dígito, el codificador permite medir la proximidad de sus embeddings y detectar discrepancias de etiquetado.
- Filtrado previo en pipelines de digitalización: descartar o marcar imágenes que no contengan un dígito aislado, usando la similitud coseno frente a los diez prototipos como señal débil (sin regla de rechazo calibrada, por lo que requiere umbral propio).
- Investigación en transferencia entre dominios: reproducir el protocolo de MNISTZeroShot y la sonda lineal de MNIST con el adaptador de MTEB para comparar codificadores compactos en tareas de clasificación de dígitos.
- Servicios de inferencia en CPU sin servidor de modelos: al ejecutarse con NumPy, PyTorch y Pillow y ocupar 636 KB, puede embeberse en scripts de línea de comandos o funciones serverless para codificar dígitos aislados con latencia mínima.
- Docencia y prototipado de métricas de embeddings: usar los 156.048 valores ajustados como ejemplo mínimo reproducible de entrenamiento contrastivo con profesor auxiliar y comparación de matrices Gram.

## Benchmarks y rendimiento

| Tarea | Resultado | Protocolo |
|---|---|---|
| MNISTZeroShot (10.000 imágenes) | 94,19% | MTEB 2.28.19, ejecución local del autor, transferencia zero-shot al conjunto objetivo con supervisión en etiquetas de origen |
| Sonda lineal de MNIST | 96,724% | MTEB 2.28.19, regresión logística estándar con split de entrenamiento propio, cinco extracciones de 16 imágenes por clase |
| Coincidencias exactas origen-test | 0 entre 11.317 ejemplos | Normalización, raster de 8 bits y hash de bytes |

El autor advierte que estas observaciones no establecen una posición en la clasificación pública. La categoría "zero-shot" se refiere al protocolo de la tarea MIEB, que compara un embedding de imagen con embeddings de etiquetas de texto directamente, sin ajustar lector, prompt, umbral, matriz de blanqueo ni clasificador sobre MNIST.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo se ejecuta en CPU y el checkpoint ocupa 636.480 bytes.
- GPU recomendadas: no disponibles ni necesarias; el autor describe el modelo como codificador de CPU.
- Cabe en cualquier GPU de consumo y en CPU; no se han publicado requisitos de memoria de inferencia.
- Despliegue: Python con NumPy, PyTorch y Pillow; no requiere servidor de modelos, tokenizador, OpenCV ni el paquete de benchmark para inferencia. Se incluye `smoke.py` para una comprobación sintética offline.
- Latencia y rendimiento: no disponibles; no se publican cifras de throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PlatonicGram-Digits-UCI-v1 | 156.048 valores | No aplica (20 × 20 píxeles) | 94,19% MNISTZeroShot; 96,724% sonda lineal MNIST | MITNC-1.0 | Hugging Face, repo de 0,0 GB |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de otros codificadores de dígitos comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo admite dígitos aislados: imágenes con un único dígito brillante sobre fondo oscuro y texto con exactamente un dígito ASCII aislado; otro texto lanza `ValueError`.
- No es un modelo multimodal general: no tiene capacidades de visión-lenguaje, reconocimiento de vocabulario abierto ni transferencia a categorías no vistas.
- Las puntuaciones coseno no están calibradas como probabilidades y no existe regla de rechazo para entradas en blanco, fuera de dominio o ambiguas.
- Conviene evitar su uso para transcripción desatendida o para tomar decisiones sobre personas, según advierte el propio autor.
- El campo `training_datasets=set()` del adaptador se refiere a conjuntos de MTEB y no implica ausencia de entrenamiento supervisado; sí hubo supervisión con los dos orígenes de UCI.
- La comprobación de duplicados entre origen y test no puede excluir duplicados cercanos ni autores compartidos.
- La licencia MITNC-1.0 está clasificada como "other"; deben revisarse sus términos en el archivo LICENSE antes de uso comercial.
- El modelo solo soporta inglés en las etiquetas de texto y no se han publicado datos de sesgo idiomático ni de idiomas distintos del inglés.
- Sin descargas ni "likes" en el momento de la consulta; el repositorio figura con tamaño 0,0 GB y el checkpoint real es de 636.480 bytes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vyacheslav114514/PlatonicGram-Digits-UCI-v1
- Licencia: https://huggingface.co/vyacheslav114514/PlatonicGram-Digits-UCI-v1/blob/main/LICENSE
- Atribución y modificaciones de orígenes: https://huggingface.co/vyacheslav114514/PlatonicGram-Digits-UCI-v1/blob/main/ATTRIBUTION.md
- Regla de entrenamiento compartida: https://huggingface.co/vyacheslav114514/PlatonicGram-Digits-UCI-v1/blob/main/shar (enlace truncado en la información disponible)
- Conjunto MNISTZeroShot: https://huggingface.co/datasets/mteb/MNISTZeroShot/tree/626ff684f46fd8fe0a6646c387f2d23455d9cea7
- Conjunto MNIST: https://huggingface.co/datasets/mteb/mnist/tree/cf6afcbae72cc3bb1fc07a9480fe0d8e0b615fcd
- Tarea MNIST de MTEB 2.28.19: https://github.com/embeddings-benchmark/mteb/blob/2.28.19/mteb/tasks/zeroshot_classification/eng/mnist.py
- `ModelMeta` de MTEB: https://github.com/embeddings-benchmark/mteb/blob/2.28.19/mteb/models/model_meta.py
- Protocolo MIEB: https://arxiv.org/html/2504.10471v1
- Paquete MTEB 2.28.19: https://pypi.org/project/mteb/2.28.19/
