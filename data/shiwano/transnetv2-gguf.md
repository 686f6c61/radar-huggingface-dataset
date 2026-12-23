# shiwano/transnetv2-gguf

## Resumen

TransNet V2 en formato GGUF es una conversión del detector de fronteras de plano (*shot boundary detection*) TransNet V2, desarrollado originalmente por Tomáš Souček y Jakub Lokoč y publicado bajo licencia MIT. El modelo procesa secuencias de vídeo y produce, para cada fotograma, una probabilidad de que se trate de un corte o transición de plano, lo que permite segmentar automáticamente vídeo en planos individuales.

La aportación de este repositorio es el empaquetado del checkpoint original de TensorFlow/PyTorch a GGUF para su uso con `imaging.cpp`, una implementación en C++ que evita la dependencia de TensorFlow en producción. El modelo es una red convolucional 3D con 7.615.233 parámetros y una ventana de proceso de 100 fotogramas a resolución 48 × 27 RGB8, de los que retiene las 50 predicciones centrales.

Es relevante para pipelines de vídeo que necesitan segmentación de planos rápida y ligera en CPU, sin infraestructura de deep learning pesada, por ejemplo para indexado, generación de miniaturas, detección de escenas o preprocesado de datasets de vídeo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red convolucional 3D (transnetv2) para detección de fronteras de plano |
| Parametros totales | 7.615.233 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; ventana de 100 fotogramas (se retienen las 50 predicciones centrales) |
| Tipos de cuantizacion | F32 y F16 (no se ofrecen cuantizaciones de menor precisión) |
| Idiomas soportados | no disponible (modelo de visión, no lingüístico) |
| Licencia | MIT |
| Formato de pesos | GGUF (transnetv2-f32.gguf de 29,1 MiB y transnetv2-f16.gguf de 14,5 MiB) |

## Arquitectura y entrenamiento

El modelo es la red convolucional 3D de TransNet V2, diseñada específicamente para detección rápida de transiciones de plano en vídeo. Procesa bloques de 100 fotogramas redimensionados a 48 × 27 en RGB8 y emite una probabilidad por fotograma; el pipeline retiene las 50 predicciones centrales de cada bloque para evitar artefactos en los bordes de la ventana. La conversión a GGUF elimina los ejes singleton de convolución, precalcula las escalas y sesgos de *batch normalization* y descarta la cabeza *many-hot* del modelo original. La variante F16 almacena los pesos de convolución y capas lineales en media precisión.

El checkpoint original proviene del repositorio oficial de TransNetV2 (revisión `85cef72af9a916bdfd7cc94a670c9cdfbf12d1ed`), convertido primero a PyTorch y después a GGUF mediante un script incluido en `imaging.cpp`. No se documentan en la información disponible detalles sobre el dataset de entrenamiento, el número de tokens o fotogramas vistos ni si se aplicó ajuste fino posterior. El artículo de referencia es Souček y Lokoč (2020), *TransNet V2: An effective deep network architecture for fast shot transition detection* (arXiv:2008.04838).

## Capacidades

- Detección de fronteras de plano (*shot boundary detection*) fotograma a fotograma con una probabilidad por fotograma.
- Segmentación de vídeo en intervalos de planos inclusivos y con índice base cero, exportados como `shots.json`.
- Procesamiento por bloques de 100 fotogramas a 48 × 27 RGB8, con retención de las 50 predicciones centrales.
- Umbral de puntuación configurable (`--score-threshold`) para ajustar la sensibilidad de la detección.
- Ejecución en C++ mediante `imaging.cpp` con FFmpeg en el `PATH`, sin dependencia de TensorFlow en inferencia.
- No dispone de generación de texto, razonamiento, código, tool calling, agentes ni capacidades multilingües: es un modelo puramente de visión orientado a vídeo.

## Casos de uso

- Segmentación automática de vídeo en planos para indexado y búsqueda: el modelo emite una probabilidad por fotograma y el CLI genera `shots.json` con intervalos inclusivos, lo que permite construir un índice de planos para catálogos de vídeo o sistemas de búsqueda por escena.
- Generación de miniaturas y *storyboards*: a partir de los intervalos detectados se puede extraer un fotograma representativo por plano para previsualizaciones, carátulas o resúmenes visuales.
- Preprocesado de datasets de vídeo para entrenamiento: la detección de cortes permite dividir vídeos largos en clips coherentes antes de etiquetado, anotación o extracción de características.
- Detección de escenas en herramientas de edición y montaje: integrado en un pipeline de edición no lineal, marca automáticamente los cortes para acelerar el montaje o la revisión.
- Monitorización y análisis de contenido en servidores: al ejecutarse en C++ sobre CPU con un modelo de 29,1 MiB en F32 (14,5 MiB en F16), es viable procesar flujos de vídeo en entornos sin GPU.
- Control de calidad de material grabado: detectar cortes inesperados, saltos de plano o transiciones anómalas en material de archivo o grabaciones de cámara.
- Anonimización o censura por planos: combinar la segmentación con reglas posteriores para aplicar tratamientos (desenfoque, recorte, sustitución) a planos concretos identificados por sus intervalos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio no incluye métricas de precisión, recall, F1 ni comparativas con otros detectores de fronteras de plano.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el sentido habitual; el modelo pesa 29,1 MiB en F32 y 14,5 MiB en F16, por lo que cabe en memoria de CPU o GPU con margen amplio.
- GPU recomendadas: no se especifican; el despliegue documentado es mediante `imaging.cpp`, orientado a CPU.
- Cabe en cualquier GPU de consumo (incluso integradas) y en CPU sin requisitos especiales de memoria.
- Opciones de despliegue: `imaging.cpp` con arquitectura `transnetv2` y FFmpeg en el `PATH`; no se documentan soportes para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la información proporcionada. El procesamiento se realiza por bloques de 100 fotogramas a 48 × 27 RGB8.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Licencia | Disponibilidad |
|---|---|---|---|---|
| TransNet V2 GGUF (este repositorio) | 7.615.233 | 100 fotogramas (50 retenidos) | MIT | GGUF para `imaging.cpp` |
| TransNet V2 original (TensorFlow/PyTorch) | 7.615.233 | 100 fotogramas | MIT | Checkpoint TensorFlow y conversión PyTorch en el repo oficial |
| TransNet V2 F16 GGUF | 7.615.233 | 100 fotogramas (50 retenidos) | MIT | GGUF de 14,5 MiB, misma arquitectura en media precisión |

No se dispone de datos de rendimiento comparativo entre estas variantes ni frente a otros detectores de fronteras de plano en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo de visión para detección de planos, no un modelo de lenguaje: no genera texto, no razona y no soporta tool calling ni agentes.
- La resolución de entrada es muy baja (48 × 27 RGB8), lo que puede degradar la detección en vídeos con transiciones graduales, fundidos o planos visualmente similares.
- El procesamiento por bloques de 100 fotogramas con retención de las 50 predicciones centrales implica solapamiento y puede introducir latencia en el análisis en tiempo real.
- No se documentan sesgos específicos, pero al ser un modelo entrenado sobre vídeo genérico puede comportarse peor en dominios muy distintos (animación, vídeo médico, cámaras de vigilancia).
- Riesgo de falsos positivos y negativos en función del umbral `--score-threshold`; el valor 0,5 es solo una recomendación del ejemplo y no está validado en la información disponible.
- La licencia MIT permite uso comercial, pero la atribución a Tomáš Souček (Copyright 2020) debe mantenerse.
- Requiere compilar `imaging.cpp` con soporte para la arquitectura `transnetv2` y tener FFmpeg disponible; no hay binarios precompilados documentados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/shiwano/transnetv2-gguf
- Repositorio original TransNetV2: https://github.com/soCzech/TransNetV2
- Checkpoint original (revisión fijada): https://github.com/soCzech/TransNetV2/tree/85cef72af9a916bdfd7cc94a670c9cdfbf12d1ed/inference/transnetv2-weights
- Implementación `imaging.cpp`: https://github.com/shiwano/imaging.cpp
- Artículo: Souček y Lokoč, *TransNet V2: An effective deep network architecture for fast shot transition detection* (2020): https://arxiv.org/abs/2008.04838
- Ficheros GGUF: `./transnetv2-f32.gguf` y `./transnetv2-f16.gguf` (en el repositorio de Hugging Face)
