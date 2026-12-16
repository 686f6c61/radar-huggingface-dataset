# zjgkkn/frommhr

## Resumen

`frommhr` es un modelo de visión por computador desarrollado por el usuario zjgkkn que implementa una tarea de *image-to-3d* muy específica: leer dos fotografías de una cabeza calva (frontal y perfil izquierdo) sobre un fondo liso y extraer parámetros cuantitativos de forma y color. La salida no es una malla 3D directa, sino 20 coeficientes de identidad de la cabeza de Momentum Human Rig (MHR) de Meta y 14 controles de pigmentación (melanina, eumelanina, sangre, labios, cejas, iris y barba incipiente).

El modelo se apoya en un backbone DINOv2 ViT-S/14 a 518 px, un pequeño CNN para la franja ocular y un MLP de salida, con 25 M de parámetros totales. Se entrenó exclusivamente con renders sintéticos ortográficos de personas MHR aleatorias sobre la malla SOMA de NVIDIA, por lo que su dominio de aplicación está acotado a cabezas calvas, fondo uniforme y rostro neutro.

Su relevancia radica en que permite automatizar la creación de avatares 3D de personajes de videojuego a partir de imágenes conceptuales, sin necesidad de un pipeline de captura volumétrica ni de artistas manuales. El repositorio ocupa 0,2 GB, se distribuye bajo licencia Apache 2.0 y la inferencia corre en CPU en unos diez segundos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DINOv2 ViT-S/14 (backbone) + CNN para franja ocular + MLP de salida |
| Parámetros totales | 25 M |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`frommhr.safetensors`) |

## Arquitectura y entrenamiento

El modelo procesa dos imágenes de entrada (frontal y perfil izquierdo) redimensionadas a 518 px. Cada imagen pasa por un DINOv2 ViT-S/14 de timm (`vit_small_patch14_dinov2.lvd142m`). Adicionalmente, un CNN pequeño procesa la franja ocular de la imagen frontal. Las características resultantes se combinan en un MLP que predice 20 coeficientes de identidad de la cabeza MHR (coeficientes 20–39) y 14 logits de pigmentación. El total es de 25 M de parámetros.

El entrenamiento utiliza renders sintéticos ortográficos de personas MHR aleatorias: coeficientes de cuerpo y cabeza muestreados de N(0, 1) truncada a 2,5, sliders de pigmentación de una distribución previa plausible, iluminación aleatoria y fondo gris. Cada paso aplica desplazamientos, escalas, desenfoque, gamma y ruido aleatorios. La función de pérdida reconstruye la piel de la cabeza a partir de los coeficientes predichos y mide la distancia en milímetros, sumando errores cuadráticos de coeficientes y sliders más la diferencia de color CIE76.

Se entrenó durante 6,8 horas en una RTX 3070 Laptop GPU con 6 502 pasos de 32 personas, tasa de aprendizaje 2e-5 con schedule coseno y pesos EMA. El punto de partida fue un lector anterior del mismo autor entrenado sobre el modelo corporal Anny (no publicado). El paquete de inferencia incluye `predict.py`, que usa MediaPipe Face Landmarker para localizar la línea ocular y el fondo para la coronilla, encuadra cada imagen a su propia cabeza, evalúa nueve recortes ligeramente desplazados y escalados y promedia las salidas.

## Capacidades

- Extracción de 20 coeficientes de identidad de la cabeza MHR (coeficientes 20–39) a partir de dos fotografías.
- Predicción de 14 parámetros de pigmentación: melanina y eumelanina de la piel, sangre de la dermis, factores para mejillas, nariz y zona bajo los ojos, melanina y sangre de los labios, eumelanina y feomelanina de cejas e iris, y proporción de barba incipiente.
- Exportación opcional de la cabeza reconstruida como malla OBJ sobre el cuerpo medio de MHR con la topología SOMA (en metros, eje Y hacia arriba, cara hacia +Z, sin globos oculares).
- Detección automática de la línea ocular mediante MediaPipe Face Landmarker y de la coronilla mediante el fondo.
- Espejado automático de perfiles que miran hacia la derecha de la imagen.
- Robustez a variaciones de encuadre mediante promedio de nueve recortes.
- Inferencia en CPU en aproximadamente diez segundos.

## Casos de uso

- Creación de avatares 3D para videojuegos a partir de imágenes conceptuales: el modelo convierte dos renders o ilustraciones de un personaje en coeficientes MHR y pigmentos que el servidor Assets Studio proyecta sobre una malla SOMA riggeada y texturizada, eliminando el modelado manual de la cabeza.
- Generación de personajes NPC a escala: en un pipeline de contenido procedural, el modelo permite poblar un juego con cientos de cabezas distintas a partir de un banco de imágenes conceptuales, manteniendo coherencia de forma y color entre la referencia 2D y el avatar 3D.
- Prototipado rápido en estudios de personajes: los diseñadores pueden iterar sobre bocetos frontales y de perfil y obtener inmediatamente una malla 3D con proporciones y tono de piel plausibles, antes de pasar a esculpido fino.
- Integración en herramientas de autoría de contenido: al devolver JSON con coeficientes y pigmentos, el modelo se puede insertar en un editor de personajes que aplique esos parámetros sobre un rig MHR/SOMA existente sin necesidad de un artista 3D.
- Evaluación de consistencia entre vistas: el modelo puede usarse para comprobar si dos imágenes de una misma cabeza (frontal y perfil) producen coeficientes compatibles, como control de calidad en pipelines de captura.
- Reconstrucción de cabezas para investigación en antropometría sintética: los 20 coeficientes MHR y los pigmentos permiten estudiar distribuciones de forma y color en poblaciones generadas, siempre que se trabaje con datos sintéticos.
- Generación de datasets de entrenamiento para otros modelos: las salidas del lector sirven como pseudoetiquetas para entrenar modelos de reconstrucción facial o de avatares con datos reales o generados.

## Benchmarks y rendimiento

Evaluación sobre 256 personas MHR aleatorias de una semilla no usada en entrenamiento, renderizadas como en entrenamiento. El error de la piel de la cabeza es la distancia media de los vértices a la verdad, reconstruida con el cuerpo verdadero, ambas cabezas centradas y escaladas a tamaño adulto.

| Error de la piel de la cabeza (mm) | Media | Mediana | Percentil 90 |
|---|---|---|---|
| frommhr | 0,266 | 0,254 | 0,358 |
| Cabeza media de MHR sobre el cuerpo verdadero | 4,528 | 4,344 | 6,226 |
| Una cabeza media para todos | 4,518 | 4,290 | 6,098 |

R² de los 20 coeficientes de cabeza: 0,97–1,00.

| Diferencia de color CIE76 | Piel | Mejillas | Nariz | Bajo los ojos | Labios | Cejas | Iris |
|---|---|---|---|---|---|---|---|
| Media | 1,39 | 2,31 | 1,87 | 2,09 | 1,56 | 2,27 | 1,39 |
| Percentil 90 | 2,51 | 4,01 | 3,21 | 3,84 | 2,84 | 5,13 | 2,72 |

Error mediano de melanina: 6,5 % (log 0,063); de sangre: 14,3 % (log 0,134); error medio de la proporción de barba incipiente: 0,026. En 256 personas adicionales dibujadas en GPU se obtuvo un error medio de cabeza de 0,257 mm. Estas cifras miden el lector sobre su propio tipo de imagen; en imágenes reales o generadas no hay verdad de referencia y el rendimiento será peor.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 25 M de parámetros (unos 100 MB en fp32), por lo que cabe holgadamente en cualquier GPU con 2 GB o más; también funciona en CPU.
- GPU recomendadas: cualquier GPU moderna; el entrenamiento se realizó en una RTX 3070 Laptop GPU. Para inferencia, RTX 3060, RTX 4090, A100 o H100 son más que suficientes.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo actual e incluso en CPU.
- Opciones de despliegue: el paquete se ejecuta con `predict.py` usando PyTorch, timm, safetensors, mediapipe, numpy, pillow y huggingface_hub. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput estimados: aproximadamente diez segundos por par de imágenes en CPU; el rendimiento en GPU no está documentado en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| frommhr | 25 M | no aplica | Error de cabeza 0,266 mm (media) en datos sintéticos | Apache 2.0 | Hugging Face |
| MHR (Meta) | no disponible | no aplica | Cabeza media sobre cuerpo verdadero: 4,528 mm | no disponible | GitHub |
| SOMA (NVIDIA) | no disponible | no aplica | Malla base; no es un lector de imágenes | no disponible | Hugging Face |
| DINOv2 ViT-S/14 (timm) | ~21 M | no aplica | Backbone genérico; no predice coeficientes MHR | Apache 2.0 (según timm) | Hugging Face / timm |

No se dispone de otros lectores de coeficientes MHR publicados en la información proporcionada. La comparativa se limita a los componentes y referencias citados en la model card.

## Limitaciones y advertencias

- Las imágenes deben mostrar una cabeza calva, sin pelo, sombrero ni gafas, con la cabeza completa y algo de fondo por encima de la coronilla.
- El fondo debe ser liso y uniforme.
- El rostro debe ser neutro y con los ojos abiertos.
- La vista frontal debe mirar directamente a la cámara y el perfil debe estar a 90°.
- La perspectiva debe ser mínima: los renders de entrenamiento son ortográficos y la perspectiva de una cámara de móvil cercana se interpreta como forma.
- El modelo solo lee los coeficientes 20–39 (cabeza); no lee los coeficientes 0–19 del cuerpo ni los 40–44 de las manos.
- Los niños reciben la cabeza adulta más cercana, según se indica en la model card.
- El rendimiento en imágenes reales o generadas no está medido y será peor que en los renders sintéticos de evaluación.
- No se han documentado sesgos específicos, pero el entrenamiento con renders sintéticos de personas MHR aleatorias puede no cubrir la diversidad real de rostros, tonos de piel o morfologías.
- Riesgo de alucinación: al predecir coeficientes y pigmentos a partir de dos vistas, el modelo puede inventar detalles no observables (por ejemplo, la forma de la parte trasera de la cabeza o el color de zonas ocluidas).
- La licencia Apache 2.0 permite uso comercial, pero el modelo depende de MediaPipe Face Landmarker y de DINOv2, cuyas licencias deben verificarse por separado.
- El modelo no es un modelo de lenguaje y no procesa texto ni mantiene conversaciones.

## Enlaces

- Hugging Face: https://huggingface.co/zjgkkn/frommhr
- Código de datos, entrenamiento, evaluación y exportación: https://github.com/kvladsrc/gym/tree/main/frommhr
- Servidor Assets Studio: https://github.com/kvladsrc/gym/tree/main/assets_studio
- Momentum Human Rig (MHR) de Meta: https://github.com/facebookresearch/MHR
- Malla SOMA de NVIDIA: https://huggingface.co/nvidia/soma-x
