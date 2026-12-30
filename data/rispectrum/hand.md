# rispectrum/Hand

## Resumen
Hand by Matter, publicado por el usuario rispectrum en Hugging Face, es un modelo de investigación para estimación de pose de mano a partir de un recorte RGB de 256 × 256 píxeles y parámetros de cámara. Predice 21 puntos clave (landmarks) con coordenadas 2D y 3D, además de puntuaciones de visibilidad y confianza, y está orientado a visión egocéntrica e interacción mano-objeto. El pipeline declarado en Hugging Face es keypoint-detection y el repositorio tiene 0.0 GB, es decir, los pesos y el código de inferencia no están disponibles en esta publicación.

Lo relevante de esta ficha es que se trata de una release de investigación centrada en resultados agregados: tres estudios y 59 mediciones. El autor reporta un 88,06% de PCK@10 sobre 25.807 observaciones de mano en vídeo en primera persona, pero advierte que el modelo de comparación le supera en 6,45 puntos porcentuales y que todos los participantes evaluados aparecieron en los datos de entrenamiento. Además, no se abordan la detección de mano, la precisión métrica en 3D ni el seguimiento temporal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (no se especifica la familia de red) |
| Parametros totales | No disponible |
| Parametros activos | No aplica / no disponible |
| Longitud de contexto | No disponible (entrada de imagen única de 256 × 256 más parámetros de cámara) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (etiqueta de idioma del repositorio) |
| Licencia | No disponible |
| Formato de pesos | No disponible (los pesos no están incluidos en el repositorio) |

## Arquitectura y entrenamiento
La información disponible no describe la arquitectura interna del modelo. La model card especifica únicamente la interfaz de entrada y salida: una entrada de un recorte RGB de 256 × 256 normalizado por lateralidad de mano junto con tres parámetros de recorte y cámara, y una salida de 21 ubicaciones de articulaciones con puntuaciones de visibilidad y confianza. El pipeline de Hugging Face indica keypoint-detection y las etiquetas incluyen computer-vision, hand-pose-estimation, 3d-hand-pose, hand-object-interaction y egocentric-vision.

Respecto al entrenamiento, el repositorio no incluye datos de entrenamiento ni código, aunque el autor menciona que los ocho participantes de la evaluación aparecieron en el material de entrenamiento de Hand. No hay información sobre número de tokens, composición del dataset, RLHF, DPO ni técnicas de optimización.

## Capacidades
- Estimación de pose de mano con 21 landmarks por observación.
- Predicción de coordenadas 2D y 3D de articulaciones.
- Puntuaciones de visibilidad y confianza por articulación.
- Normalización por lateralidad de mano mediante parámetros de recorte y cámara.
- Clasificadores experimentales, mantenidos con Hand congelado, para distinguir un dedo próximo a una superficie anotada de uno situado a más distancia.
- Capacidad de combinarse con información de movimiento entre fotogramas y apariencia local en los experimentos de proximidad.
- No se documentan capacidades de generación de texto, razonamiento, código, tool calling, agentes ni multilingüismo.

## Casos de uso
- Investigación en visión egocéntrica: usar el modelo sobre recortes de mano de vídeo en primera persona para analizar la disposición de las articulaciones en estudios de comportamiento.
- Análisis de interacción mano-objeto en laboratorio: emplear los clasificadores de proximidad descritos en los estudios para comparar dedos cercanos y lejanos a una superficie anotada.
- Generación de anotaciones de keypoints de mano para conjuntos de datos: aprovechar la salida de 21 landmarks y sus puntuaciones de confianza como punto de partida en anotación asistida.
- Validación de protocolos de evaluación de pose de mano: usar PCK@10 y las reglas de puntuación documentadas para comparar resultados de forma reproducible.
- Estudio de robustez a parámetros de cámara: utilizar los análisis de sensibilidad a cámara publicados para diseñar experimentos controlados.
- Benchmarks internos de localización 2D: emplear el conjunto de 25.807 observaciones y el criterio de error menor al 10% de la dimensión mayor de la mano marcada como referencia en pruebas de investigación.

## Benchmarks y rendimiento
Los resultados disponibles provienen de los estudios publicados en el repositorio y no son comparables entre sí, según advierte el autor.

| Metrica / estudio | Resultado | Contexto |
|---|---|---|
| PCK@10 (localizacion 2D) | 88,06% | 25.807 observaciones de mano en vídeo en primera persona, ocho participantes, peso igual por participante |
| Modelo de comparacion | +6,45 puntos porcentuales sobre Hand | El modelo de comparación lideró la métrica PCK@10 |
| Clasificador de proximidad en imagen única | Mejora marginal frente al uso solo de pistas de grabación | Dos participantes de evaluación |
| Clasificador de proximidad con movimiento | +1,24 puntos de precisión media (AP) en cercano frente a lejano | Cinco personas; objetivo del estudio era +2 puntos; no alcanzado |

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible (los pesos no están publicados y no se indican parámetros).
- GPU recomendadas: no disponible. Con una entrada fija de 256 × 256 y sin pesos liberados no es posible estimar requisitos.
- Viabilidad en GPU de consumo: no disponible.
- Opciones de despliegue: no disponibles; el repositorio no incluye código de inferencia ni formatos GGUF/safetensors.
- Latencia y throughput estimados: no disponibles. La model card indica explícitamente que la estabilidad de seguimiento y el rendimiento de vídeo quedan fuera del ámbito evaluado.

## Comparativa con modelos similares
No se proporcionan nombres ni especificaciones de modelos alternativos en la información disponible, salvo la referencia genérica a un "modelo de comparación" que supera a Hand en 6,45 puntos porcentuales de PCK@10.

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hand by Matter (rispectrum) | No disponible | Recorte RGB 256 × 256 + 3 parametros | 88,06% PCK@10 (ocho participantes) | No disponible | Resultados agregados; pesos no disponibles |
| Modelo de comparacion mencionado | No disponible | No disponible | +6,45 pp en PCK@10 | No disponible | No disponible |
| Otras alternativas | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias
- La evaluación se realizó sobre recortes de mano ya proporcionados y con los ocho participantes presentes en el material de entrenamiento; no hay evidencia sobre personas nuevas ni vídeo sin recortar.
- El modelo de comparación supera a Hand en 6,45 puntos porcentuales en PCK@10.
- La detección de mano, la precisión métrica en 3D, la estabilidad de seguimiento y el rendimiento de vídeo quedan fuera de la evaluación.
- En los experimentos de proximidad, un dedo situado a 6 mm de la superficie anotada cuenta como cercano; no se establece contacto físico real.
- La mejora de proximidad con movimiento (+1,24 pp) no alcanzó el objetivo de 2 puntos y la temporización en la release resultó poco fiable.
- No se han validado usos médicos, controles de seguridad ni aplicaciones donde un fallo de detección de mano o una falsa señal de contacto cause daño.
- Los porcentajes de los distintos estudios no deben interpretarse como una progresión de versiones del modelo, según el propio autor.
- No hay licencia declarada ni pesos disponibles, por lo que no es posible confirmar condiciones de uso comercial ni desplegar el modelo.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/rispectrum/Hand
- Resultados agregados (CSV): https://huggingface.co/rispectrum/Hand/resolve/main/research/metrics.csv?download=true
- Evaluación de pose: https://huggingface.co/rispectrum/Hand/research/pose.md
- Estudio de proximidad en imagen única: https://huggingface.co/rispectrum/Hand/research/proximity.md
- Estudio de movimiento: https://huggingface.co/rispectrum/Hand/research/motion.md
- Detalles del modelo y fuentes de entrenamiento: https://huggingface.co/rispectrum/Hand/research/pose.md#model-and-training-sources
