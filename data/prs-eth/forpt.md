# prs-eth/ForPT

## Resumen

ForPT es un backbone de nubes de puntos preentrenado de forma auto-supervisada, desarrollado por el grupo de Fotogrametría y Teledetección de la ETH de Zúrich (prs-eth) junto con investigadores del Instituto Noruego de Bioeconomía. Se trata de un modelo de visión 3D especializado en escenas forestales, construido sobre la arquitectura LitePT, que procesa datos LiDAR aéreo (ALS), de dron (ULS) y móvil (MLS) para resolver tareas de inventario forestal. El modelo se presenta como el primer paso hacia un modelo fundacional para nubes de puntos de bosques.

La relevancia de ForPT radica en su enfoque de preentrenamiento auto-supervisado sobre un corpus grande de escaneos sin etiquetar, lo que permite reducir la dependencia de anotaciones costosas en un dominio donde el etiquetado manual de árboles individuales es extremadamente lento. El backbone LitePT-S tiene 12,4 millones de parámetros, lo que lo convierte en un modelo ligero y desplegable en hardware modesto, y se publica junto con los pesos de los modelos ajustados para cuatro tareas forestales: segmentación semántica, segmentación de instancias, clasificación de especies y regresión de edad.

El repositorio incluye tanto el checkpoint preentrenado como los modelos downstream entrenados con el 100 % de las etiquetas, además de las configuraciones de entrenamiento para reproducir los experimentos. Es un modelo de propósito específico: no es un modelo de lenguaje ni un modelo multimodal general, sino un extractor de características geométricas para nubes de puntos 3D de ecosistemas forestales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LitePT (backbone de nubes de puntos basado en transformer con atención local y point embedding) |
| Parametros totales | 12,4 M (variante LitePT-S) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (depende del numero de puntos por muestra; no es una ventana de tokens de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de vision 3D, sin capacidades linguisticas) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (.pth) |
| Datos de entrada | Nubes de puntos LiDAR (ALS, ULS, MLS) con coordenadas y atributos asociados |

## Arquitectura y entrenamiento

ForPT utiliza un backbone LitePT, una arquitectura para nubes de puntos que combina un esquema de point embedding con capas de atención para capturar relaciones locales y globales entre puntos. La variante publicada es LitePT-S, con 12,4 millones de parámetros. El preentrenamiento es auto-supervisado sobre un corpus de escaneos LiDAR aéreos, de UAV y móviles que cubre ecosistemas forestales diversos, lo que permite al modelo aprender representaciones geométricas transferibles sin necesidad de etiquetas.

El entrenamiento downstream se evalúa en cuatro tareas: segmentación semántica sobre FOR-instanceV2, segmentación de instancias (resultados pendientes de publicación), clasificación de especies sobre FOR-species20K y regresión de edad sobre FORage. Para cada tarea se publican checkpoints de tres regímenes: entrenamiento desde cero (LitePT-scratch), linear probing sobre el backbone congelado y ajuste fino completo (finetune). El paper reporta que el preentrenamiento auto-supervisado acelera la convergencia, mejora el rendimiento cuando hay pocas anotaciones y transfiere mejor que el preentrenamiento supervisado específico de tarea. No se detalla en la información disponible el número exacto de tokens ni la composición completa del corpus de preentrenamiento.

## Capacidades

- Extracción de características geométricas de nubes de puntos 3D de escenas forestales.
- Segmentación semántica de puntos (clasificación por clase de objeto o superficie).
- Segmentación de instancias de árboles individuales (checkpoints en preparación).
- Clasificación de especies arbóreas a partir de escaneos LiDAR.
- Regresión de edad de árboles.
- Transferencia a nuevas tareas forestales mediante linear probing o ajuste fino.
- Procesamiento de datos de múltiples plataformas: LiDAR aéreo (ALS), de dron (ULS) y móvil (MLS).
- No dispone de tool calling, razonamiento multi-paso, capacidades multilingües ni generación de texto: es un modelo puramente de visión 3D.

## Casos de uso

- Inventario forestal automatizado: el modelo permite segmentar y clasificar árboles individuales a partir de escaneos LiDAR, sustituyendo parte del trabajo de campo manual en la estimación de volumen y composición de masas forestales.
- Monitorización de especies en parcelas de investigación: con el checkpoint de clasificación sobre FOR-species20K, se puede identificar la especie de cada árbol segmentado para estudios de biodiversidad y dinámica de bosques.
- Estimación de edad y crecimiento: el modelo de regresión sobre FORage permite predecir la edad de los árboles, útil para modelar tasas de crecimiento y planificar turnos de corta.
- Procesamiento de datos de dron (ULS): al soportar escaneos UAV, se integra en flujos de fotogrametría con drones para inventarios de alta resolución en plantaciones y bosques de montaña.
- Escaneo móvil para silvicultura de precisión: los datos MLS permiten desplegar el modelo en vehículos o plataformas móviles para caracterizar el arbolado en tiempo casi real.
- Preentrenamiento como base para nuevas tareas: investigadores pueden partir del backbone ForPT y aplicar linear probing o ajuste fino para tareas no cubiertas (por ejemplo, detección de daños, biomasa o combustible), reduciendo la necesidad de grandes conjuntos etiquetados.
- Sistemas de alerta y seguimiento de cubierta forestal: la segmentación semántica sobre FOR-instanceV2 permite separar suelo, vegetación y troncos para análisis de estructura del dosel y estimación de combustible.

## Benchmarks y rendimiento

No se han publicado resultados numéricos de benchmarks en la información disponible. La model card indica que el modelo se evalúa en cuatro tareas forestales y que el preentrenamiento auto-supervisado mejora la convergencia y el rendimiento frente al entrenamiento desde cero, pero no incluye cifras concretas (mIoU, accuracy, MAE, etc.) en el material proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un backbone de 12,4 M de parámetros, el peso del modelo en FP32 ocupa aproximadamente 50 MB; la VRAM real depende del número de puntos por muestra y del tamaño del batch, no disponible en la información.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM es suficiente para inferencia con lotes moderados; para entrenamiento y ajuste fino se recomiendan GPUs de 16-24 GB (RTX 4090, A5000, A100).
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 y similares, dado el reducido tamaño del modelo.
- Opciones de despliegue: PyTorch nativo; el repositorio usa la librería `pytorch` y el código base de LitePT (https://github.com/prs-eth/LitePT). No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Dominio | Tareas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ForPT (LitePT-S) | 12,4 M | Nubes de puntos forestales (ALS/ULS/MLS) | Segmentacion semantica, instancias, especies, edad | no disponible | Pesos y configs en Hugging Face y GitHub |
| LitePT (desde cero) | 12,4 M | Nubes de puntos generales | Segmentacion | no disponible | Codigo en GitHub (prs-eth/LitePT) |
| PointNet++ / Point Transformer | variable | Nubes de puntos generales | Segmentacion, clasificacion | distinta segun implementacion | Multiples repositorios publicos |

La comparación se limita a la familia LitePT y a backbones genéricos de nubes de puntos, ya que no se dispone de datos de benchmarks de ForPT frente a alternativas en la información proporcionada. No se conocen otros modelos fundacionales específicos para nubes de puntos forestales con los que comparar directamente.

## Limitaciones y advertencias

- Modelo de dominio específico: entrenado para escenas forestales; su rendimiento fuera de ese dominio (entornos urbanos, interiores, industria) no está validado.
- Licencia no especificada en la información disponible: es imprescindible verificar las condiciones de uso comercial antes de desplegarlo en producción.
- Sesgos potenciales derivados de la composición del corpus de preentrenamiento: si los ecosistemas representados no cubren todos los tipos de bosque, la transferencia a regiones no vistas puede degradarse.
- Riesgo de error en la segmentación de instancias: los checkpoints de segmentación de instancias están marcados como "coming soon", por lo que esa capacidad no está disponible todavía.
- Dependencia de la calidad de la nube de puntos: el rendimiento depende de la densidad y el ruido de los escaneos LiDAR de entrada.
- Sin capacidades lingüísticas ni multimodales: no puede usarse para tareas de texto, VQA ni generación.
- No se publican cifras de benchmarks en la información disponible, lo que dificulta una evaluación cuantitativa previa a su adopción.

## Enlaces

- Hugging Face: https://huggingface.co/prs-eth/ForPT
- Paper (arXiv): https://arxiv.org/abs/2609.24787
- Página del proyecto: https://prs-eth.github.io/ForPT
- Código base ForPT: https://github.com/prs-eth/ForPT
- Repositorio LitePT: https://github.com/prs-eth/LitePT
