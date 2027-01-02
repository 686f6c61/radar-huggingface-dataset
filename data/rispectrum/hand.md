# rispectrum/Hand

## Resumen

Hand by Matter es un modelo de estimación de pose de manos que predice 21 puntos clave (landmarks) a partir de una única imagen RGB. Lo desarrolla el usuario rispectrum y se publica en Hugging Face con el identificador `rispectrum/Hand`, bajo una licencia de investigación no comercial denominada hand-research. El modelo no realiza detección de manos: recibe un recorte o una caja delimitadora de una sola mano junto con su lateralidad (izquierda o derecha) y devuelve coordenadas 2D en píxeles, coordenadas 3D relativas a la muñeca, visibilidad y confianza para cada articulación.

El checkpoint ocupa 61,1 MB en PyTorch (el repositorio completo, 0,1 GB) y trabaja sobre entradas redimensionadas a 256 × 256 píxeles, con espejado interno para manos izquierdas. Su relevancia actual reside en que cubre el pipeline de keypoint-detection con soporte explícito de visión egocéntrica (primera persona), un caso de uso creciente en investigación de interacción y robótica, y publica de forma transparente sus mediciones de evaluación junto con las limitaciones del desarrollo.

La evaluación principal reporta un 88,06 % de PCK@10 sobre 25 807 recortes de mano procedentes de vídeo en primera persona, promediando a ocho participantes. El propio autor advierte de que todos esos participantes aparecieron en el material de entrenamiento y que un modelo de comparación superó a Hand por 6,45 puntos porcentuales, por lo que el rendimiento sobre personas nuevas y vídeo sin recortar queda sin validar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio etiqueta `timm`, sin detalle de backbone en la informacion disponible) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen redimensionada a 256 × 256) |
| Tipos de cuantizacion | no disponible (solo se distribuye checkpoint PyTorch `model.pt`) |
| Idiomas soportados | en |
| Licencia | hand-research (licencia `other`; uso exclusivo de investigacion no comercial) |
| Formato de pesos | PyTorch (`model.pt`, 61,1 MB) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura más allá de etiquetar el modelo con `timm` y describirlo como un modelo PyTorch para estimación de pose de manos. La entrada es un recorte de mano al que el script de inferencia añade contexto, redimensiona a 256 × 256 y espeja internamente cuando la lateralidad es izquierda. La salida son 21 landmarks: el índice 0 es la muñeca y cada dedo aporta cuatro puntos ordenados de base a punta, empezando por pulgar, índice, corazón, anular y meñique; las puntas corresponden a los índices 4, 8, 12, 16 y 20. El modelo devuelve además `xy_pixels`, `xyz_wrist_relative`, `visibility` y `confidence`.

Los datos de entrenamiento, su número de tokens o imágenes y su composición no se detallan en la información disponible; el autor indica que las imágenes de entrenamiento, las etiquetas y los clasificadores experimentales quedan excluidos de la publicación. Sí se declara que los ocho participantes de la evaluación aparecieron en el material de entrenamiento, lo que invalida la evaluación como medida de generalización a personas nuevas. No consta información sobre RLHF, DPO ni otras técnicas de ajuste. Respecto a la cámara, el modelo admite intrínsecos explícitos (`--camera FX FY CX CY`); en su defecto asume una cámara centrada con focal igual a la diagonal de la imagen, y el autor señala que la evaluación principal empleó una focal fija distinta, por lo que esta sensibilidad debe tenerse en cuenta.

## Capacidades

- Estimación de 21 landmarks de mano por imagen RGB: muñeca más cuatro puntos por dedo.
- Predicción simultánea de coordenadas 2D en píxeles y coordenadas 3D relativas a la muñeca.
- Scores de visibilidad (0 a 1) y de confianza (0 a 1) por articulación; el autor indica que la confianza es una estimación y no debe asumirse como probabilidad calibrada.
- Acepta lateralidad explícita de la mano (izquierda o derecha), con espejado interno para la mano izquierda.
- Acepta intrínsecos de cámara opcionales para el cálculo de la salida 3D.
- Orientado a visión egocéntrica (primera persona) y a recortes con contexto alrededor de muñeca y yemas.
- No incluye detector de manos, tracker temporal ni clasificador físico de contacto.

## Casos de uso

- Investigación en visión egocéntrica: análisis de gestos y manipulación en vídeo de primera persona, procesando recortes de mano extraídos por separado y asociando predicciones entre fotogramas.
- Reconstrucción de pose 3D sin calibración completa: uso de `xyz_wrist_relative` para inferir la configuración espacial de la mano cuando no se dispone de intrínsecos precisos, teniendo presente que la precisión métrica no está establecida.
- Estudio de proximidad entre dedos y superficies: el autor documentó un análisis complementario con el modelo congelado en el que añadir movimiento y apariencia local mejoró la precisión media (AP) de la clasificación "cerca frente a flotando" en 1,24 puntos porcentuales sobre cinco personas, considerando "cerca" una altura de 6 mm.
- Línea base de evaluación de modelos de hand pose: al publicar 59 mediciones en `metrics.csv` y código de evaluación, sirve como referencia reproducible para comparar nuevos estimadores.
- Análisis de interacción persona-objeto en robótica de investigación: el modelo puede alimentar experimentos de agarre o seguimiento de puntos clave, siempre que el sistema externo aporte detección de mano y seguimiento temporal.
- Anotación asistida de conjuntos de datos: dado un recorte de mano ya anotado, generar automáticamente landmarks 2D y visibilidad para acelerar el etiquetado en proyectos de investigación no comercial.
- Validación de sensibilidad a intrínsecos de cámara: experimentos controlados comparando la salida con focal asumida frente a focal suministrada, un análisis que el propio autor señala como dependiente de la cámara.

## Benchmarks y rendimiento

El único resultado publicado en la información disponible es el siguiente:

| Metrica | Valor | Detalle |
|---|---|---|
| PCK@10 (2D) | 88,06 % | 25 807 recortes de mano de vídeo en primera persona; umbral de error 2D inferior al 10 % del mayor de ancho y alto marcados; promedio equitativo de 8 participantes |
| Diferencia frente a modelo de comparación | −6,45 puntos porcentuales | El modelo de comparación lideró; todos los participantes estaban presentes en el entrenamiento de Hand |
| Proximidad cerca/hover (experimento aparte) | +1,24 pp de AP | Con movimiento y apariencia local, sobre 5 personas, con el modelo congelado |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo es de visión y no de generación de texto. El detalle completo de las 59 mediciones está enlazado en el repositorio.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el checkpoint ocupa 61,1 MB en `model.pt`, por lo que la inferencia cabe holgadamente en cualquier GPU convencional.
- GPU recomendadas: no disponible; el script de inferencia incluye una comprobación en CPU (`--check`), lo que indica que la ejecución en CPU es posible.
- Cabe en GPU de consumo: sí, dado el tamaño de los pesos; el autor no especifica modelos concretos.
- Opciones de despliegue: PyTorch nativo mediante `hand.py` y `requirements.txt`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hand (`rispectrum/Hand`) | no disponible (checkpoint de 61,1 MB) | imagen 256 × 256 | 88,06 % PCK@10 en 25 807 recortes (participantes vistos en entrenamiento) | hand-research, solo investigación no comercial | Hugging Face |
| Modelo de comparación citado por el autor | no disponible | no disponible | 6,45 puntos porcentuales por encima de Hand | no disponible | no disponible |

No se dispone de otros modelos comparables identificados en la información proporcionada.

## Limitaciones y advertencias

- Evaluación contaminada: los ocho participantes de la evaluación principal aparecieron en el material de entrenamiento, de modo que el 88,06 % PCK@10 no debe interpretarse como rendimiento esperado en personas nuevas.
- El modelo de comparación superó a Hand por 6,45 puntos porcentuales; no hay datos publicados sobre vídeo sin recortar.
- Licencia restrictiva: la licencia hand-research restringe el uso a investigación no comercial; se deben revisar `UPSTREAM_LICENSES.txt` para conocer las condiciones de los componentes de terceros.
- Precisión métrica 3D no establecida: `xyz_wrist_relative` son desplazamientos respecto a la muñeca sin validación métrica.
- Confianza no calibrada: los scores `confidence` son estimaciones del modelo, no probabilidades calibradas.
- Sensibilidad a la cámara: si no se proporcionan intrínsecos, se asume una cámara centrada con focal igual a la diagonal; la evaluación principal usó una focal fija distinta.
- Sin detección ni seguimiento: no incluye detector de manos, tracker temporal ni clasificador de contacto físico; el usuario debe aportar cajas y asociación entre fotogramas.
- No validado para usos con riesgo: el autor excluye explícitamente decisiones médicas, controles de seguridad y cualquier aplicación donde un punto clave omitido pueda causar daño.
- Sin documentación de sesgos demográficos ni de generalización fuera del dominio de primera persona; los idiomas de las etiquetas de metadatos se limitan a inglés.
- No se publican imágenes de entrenamiento ni etiquetas, lo que impide auditorías independientes del conjunto de datos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rispectrum/Hand
- Descarga directa de pesos: https://huggingface.co/rispectrum/Hand/resolve/main/model.pt?download=true
- Código de inferencia: https://huggingface.co/rispectrum/Hand/blob/main/hand.py
- Evaluación (research/pose.md): https://huggingface.co/rispectrum/Hand/blob/main/research/pose.md
- Arquitectura y fuentes de entrenamiento: https://huggingface.co/rispectrum/Hand/blob/main/research/pose.md#model-and-training-sources
- Mediciones (metrics.csv): https://huggingface.co/rispectrum/Hand/resolve/main/research/metrics.csv?download=true
- Estudio de proximidad (research/proximity.md): https://huggingface.co/rispectrum/Hand/blob/main/research/proximity.md
- Estudio de movimiento (research/motion.md): https://huggingface.co/rispectrum/Hand/blob/main/research/motion.md
- Licencias de componentes: https://huggingface.co/rispectrum/Hand/blob/main/UPSTREAM_LICENSES.txt
