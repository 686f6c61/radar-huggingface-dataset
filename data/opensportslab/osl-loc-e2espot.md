# OpenSportsLab/OSL-loc-E2ESpot

## Resumen

OSL-loc-E2ESpot es un modelo de localización temporal de eventos deportivos (action spotting) publicado por OpenSportsLab dentro del ecosistema OpenSportsLib. No es un modelo de lenguaje: es un modelo de visión por computador entrenado para identificar con precisión milimétrica el instante exacto en el que ocurre un evento deportivo (un saque, un salto, un golpe) dentro de un vídeo. El repositorio actúa como catálogo de versiones: cada revisión (`tennis_small_rgb`, `tennis_big_rgb`, `finediving_small_rgb`, `finediving_big_rgb`, y variantes por longitud de clip) contiene sus propios pesos, configuración y predicciones de test.

El modelo se distribuye en dos configuraciones de backbone (200MF y 800MF, es decir, aproximadamente 2 y 8 millones de parámetros de extractor de características) y se evalúa sobre cuatro conjuntos de datos deportivos: Tennis, FS-Comp, FS-Perf, FineDiving y FineGym. Los resultados publicados en la model card muestran un rendimiento muy alto en tenis (hasta 95,74 % a tolerancia ±2 con el backbone pequeño) y mucho más modesto en saltos de trampolín (FineDiving, 35,69 % a ±2), lo que refleja la dificultad intrínseca de cada dominio.

La relevancia actual del modelo reside en su enfoque de localización de eventos de extremo a extremo con métricas medidas y publicadas por tolerancia, algo poco habitual en modelos de investigación deportiva. Su licencia no está declarada y el número de descargas es cero, por lo que debe tratarse como un artefacto de investigación reproducible más que como un componente listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de localización temporal de eventos sobre vídeo; backbone de 200MF u 800MF según versión) |
| Parametros totales | No disponible (el backbone se describe como 200MF / 800MF, no el total del modelo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; ventana de clip configurable: 16, 25 o 50 fotogramas |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | PyTorch (`model.pth`) más `config.yaml` y predicciones `.osl.json` |
| Librería | `opensportslib` |
| Tamaño del repositorio | 0,4 GB |
| Entrada | Clips RGB de vídeo deportivo |
| Salida | Instantes de evento (localización temporal) con métricas crudas y tras NMS |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna más allá de la nomenclatura de backbones (200MF y 800MF) y de la existencia de un pipeline de postprocesado con NMS (non-maximum suppression) por tolerancia. El patrón de resultados sugiere un modelo de detección de eventos por clip: se procesa una ventana de 16, 25 o 50 fotogramas y se predice la posición del evento dentro de esa ventana, con un paso posterior de supresión de no máximos para consolidar detecciones cercanas. Las variantes `small` y `big` corresponden a los dos backbones, y la tabla 3a confirma que la longitud de clip es un hiperparámetro entrenable por separado.

No se especifican en la información disponible el número de tokens o clips de entrenamiento, la composición exacta de los datasets, ni si se empleó aprendizaje por refuerzo o ajuste fino supervisado más allá del entrenamiento supervisado estándar de localización. Cada versión se publica con una semilla concreta (seed 1 en todas las entradas visibles), lo que facilita la reproducibilidad. La innovación destacable es la publicación conjunta de pesos, configuración y predicciones de test en formato `.osl.json`, lo que permite auditar los resultados sin reejecutar la inferencia.

## Capacidades

- Localización temporal precisa de eventos deportivos en vídeo, con tolerancias de ±1 y ±2 fotogramas.
- Action spotting de extremo a extremo sobre clips RGB.
- Soporte de múltiples deportes mediante versiones especializadas: tenis, saltos de trampolín (FineDiving) y gimnasia (FineGym, sin resultados publicados en la tabla principal).
- Configuración de longitud de clip ajustable (16, 25 y 50 fotogramas) para adaptarse a la duración típica del evento.
- Postprocesado NMS configurable por tolerancia, con métricas crudas y filtradas publicadas.
- Carga programática mediante `LocalizationModel.from_pretrained` de la librería `opensportslib`.
- No soporta tool calling, agentes, razonamiento multi-paso, generación de texto, código, matemáticas, visión general ni audio.

## Casos de uso

- Análisis táctico de tenis: detectar automáticamente saques, golpes y puntos a partir del vídeo de un partido, usando la versión `tennis_small_rgb` con tolerancia ±1 (93,18 %) para indexar momentos clave y generar clips de resumen.
- Etiquetado automático de datasets deportivos: preanotar eventos en vídeos nuevos con el modelo de tenis o de saltos y revisar manualmente solo las detecciones de baja confianza, reduciendo el coste de anotación.
- Generación de highlights: localizar los instantes de evento y cortar automáticamente fragmentos de vídeo para redes sociales o resúmenes de competición, aprovechando la ventana de 25 fotogramas.
- Arbitraje asistido y revisión de jugadas: marcar el fotograma exacto de un contacto o salto para que un operador humano revise la repetición con precisión de ±1 fotograma.
- Investigación en visión deportiva: usar las versiones publicadas como baseline reproducible (pesos, configuración y predicciones incluidas) para comparar nuevas arquitecturas de action spotting.
- Análisis de rendimiento en saltos de trampolín: pese a su menor precisión (35,69 % a ±2 en FineDiving), sirve para segmentar fases de un salto y estudiar la cinemática con anotaciones aproximadas.
- Despliegue en pipelines de vídeo bajo demanda: al ser un modelo pequeño (repo de 0,4 GB y backbones de 2-8 MF), puede ejecutarse en CPU o GPU modesta para procesar lotes de clips sin infraestructura pesada.

## Benchmarks y rendimiento

Resultados publicados en la model card (porcentajes, seed 1, test):

| Dataset | 200MF ±1 | 200MF ±2 | 800MF ±1 |
|---|---|---|---|
| Tennis | 93,18 | 95,74 | 94,46 |
| FS-Comp | — | — | — |
| FS-Perf | — | — | — |
| FineDiving | 19,00 | 35,69 | 18,73 |
| FineGym | — | — | — |

Resultados por longitud de clip (tolerancia ±1, postprocesado registrado):

| Variante | Tennis | FineDiving |
|---|---|---|
| 16 fotogramas | 94,23 | — |
| 25 fotogramas | 94,46 | 56,72 |
| 50 fotogramas | 94,49 | — |

No se han publicado resultados para FS-Comp, FS-Perf ni FineGym en la información disponible, ni comparaciones directas con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con backbones de 200MF y 800MF y un repositorio de 0,4 GB, la inferencia cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM para procesar clips en lote; A100 o H100 solo necesarias para throughput masivo.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060, RTX 4060, RTX 4090 y similares, dado el tamaño reducido del modelo.
- Opciones de despliegue: la librería `opensportslib` con `LocalizationModel.from_pretrained`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de visión).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La model card no incluye baseline alguno frente al que contrastar los resultados, y no se han publicado métricas de FS-Comp, FS-Perf ni FineGym que permitan una comparación cruzada fiable.

| Modelo | Parámetros | Contexto/ventana | Licencia | Disponibilidad |
|---|---|---|---|---|
| OSL-loc-E2ESpot | No disponible (backbone 200MF/800MF) | 16-50 fotogramas | No disponible | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial permitido; es imprescindible contactar con OpenSportsLab antes de integrarlo en un producto.
- Rendimiento muy dependiente del dominio: excelente en tenis (95,74 % a ±2) pero bajo en FineDiving (35,69 % a ±2), por lo que no debe generalizarse a deportes no cubiertos.
- Sin resultados publicados para FS-Comp, FS-Perf ni FineGym, lo que impide evaluar su cobertura real en esos deportes.
- Una sola semilla publicada (seed 1) en las entradas visibles, lo que limita el análisis de varianza entre entrenamientos.
- Modelo de investigación con cero descargas y cero likes: no hay evidencia de uso en producción ni de mantenimiento continuado.
- No procesa lenguaje: no sirve para tareas de texto, código, razonamiento ni agentes; cualquier expectativa en ese sentido es un error de categoría.
- La fecha de creación del repositorio (2026-12-07) es posterior a la fecha actual, lo que sugiere metadatos inconsistentes o un repositorio de publicación programada; conviene verificar la integridad de los artefactos antes de usarlos.
- Riesgo de falsos positivos y negativos en eventos poco representados; se recomienda validar con el conjunto de predicciones `.osl.json` incluido antes de desplegar.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/OpenSportsLab/OSL-loc-E2ESpot
- Versión tenis small RGB: https://huggingface.co/OpenSportsLab/OSL-loc-E2ESpot/tree/tennis_small_rgb
- Versión tenis big RGB: https://huggingface.co/OpenSportsLab/OSL-loc-E2ESpot/tree/tennis_big_rgb
- Versión FineDiving small RGB: https://huggingface.co/OpenSportsLab/OSL-loc-E2ESpot/tree/finediving_small_rgb
- Versión FineDiving big RGB: https://huggingface.co/OpenSportsLab/OSL-loc-E2ESpot/tree/finediving_big_rgb
- Versión tenis clip 16: https://huggingface.co/OpenSportsLab/OSL-loc-E2ESpot/tree/tennis_length_16
- Versión tenis clip 25: https://huggingface.co/OpenSportsLab/OSL-loc-E2ESpot/tree/tennis_length_25
- Versión tenis clip 50: https://huggingface.co/OpenSportsLab/OSL-loc-E2ESpot/tree/tennis_length_50
- Versión FineDiving clip 25: https://huggingface.co/OpenSportsLab/OSL-loc-E2ESpot/tree/finediving_length_25
