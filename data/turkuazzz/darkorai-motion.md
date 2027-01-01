# turkuazzz/DarkorAi-Motion

## Resumen

DarkorAi-Motion v0.2.0 es un modelo pequeño de predicción de movimiento y actividad visual para grabaciones de gameplay de DarkOrbit, desarrollado por el usuario turkuazzz y publicado en Hugging Face bajo el ID `turkuazzz/DarkorAi-Motion`. Se trata de una GRU de 48 unidades con una cabeza SiLU de 32 unidades que, a partir de 12 transiciones de features extraídas mediante optical flow de Farnebäck, predice el desplazamiento horizontal y vertical aproximado de la siguiente transición y dos puntuaciones sigmoideas de actividad (movimiento y brillo en el centro de la pantalla).

El modelo no controla el cliente del juego ni genera acciones: solo estima métricas derivadas de fotogramas futuros a partir de vídeo grabado, con una ventana de aproximadamente 0,2 segundos hacia adelante. Está pensado para ejecutarse offline en CPU, lo que lo convierte en una herramienta de análisis de vídeo y series temporales más que en un agente jugador.

Su relevancia es limitada y experimental: el repositorio no contiene vídeos ni fotogramas, la evaluación se apoya en un conjunto de test pequeño (3.576 ventanas de dos vídeos), parte de los vídeos comparten estilos visuales y no existe ground truth anotado por humanos. Los recursos publicados y la cantidad de parámetros (en torno a 10.600 según los metadatos del Hub) indican que es un experimento reproducible de bajo coste más que un sistema listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GRU recurrente (48 unidades) con cabeza densa SiLU (32 unidades) |
| Parametros totales | 10.628 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 12 transiciones de features (ventana de entrada); predicción sobre la siguiente transición |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | en, tr (documentación y etiquetas del modelo; la tarea es de vídeo/series temporales) |
| Licencia | No disponible |
| Formato de pesos | Safetensors (solo pesos) |

## Arquitectura y entrenamiento

La arquitectura es una GRU de 48 unidades que recibe 12 transiciones de features por predicción y alimenta una cabeza de 32 unidades con activación SiLU. Cada transición aporta 12 features calculadas con optical flow de Farnebäck: flujo mediano, flags de movimiento y brillo, velocidad, saturación, diferencia entre fotogramas, dispersión del flujo, densidad de bordes y estadísticas de niveles de gris. El extractor muestrea aproximadamente a 5 Hz y extrae hasta 1.800 transiciones por vídeo.

El entrenamiento utiliza AdamW con aumentación de signo en los ejes, una pérdida combinada de 10 × MSE sobre el vector de desplazamiento más entropía cruzada binaria para las dos puntuaciones, semilla 1907 y 40 épocas; la época 40 minimizó la pérdida de validación. El umbral de decisión de movimiento se seleccionó maximizando el F1 de validación entre 0,05 y 0,95 en pasos de 0,01. Los datos provienen de cuatro vídeos de entrenamiento (5.564 ventanas), uno de validación (1.788 ventanas) y dos de test (3.576 ventanas). La definición operativa de "movimiento" es velocidad normalizada por encima de 0,12, y la de "actividad brillante" es que más del 1,2 % de los píxeles del recorte central superen saturación HSV 140 y valor 200.

## Capacidades

- Predicción de desplazamiento horizontal y vertical (proxies en el rango [-1, 1]) de la siguiente transición visible.
- Detección binaria de movimiento con puntuación sigmoidea (`moving_score`, umbral recomendado 0,32).
- Detección de actividad de brillo/color en el centro de la pantalla (`bright_activity_score`, umbral 0,5).
- Procesamiento offline de vídeo grabado en CPU.
- Extracción de features mediante optical flow de Farnebäck y estadísticas de fotogramas (OpenCV).
- No soporta tool calling, function calling ni uso como agente.
- No tiene modo de razonamiento ni capacidades de visión generativa (solo analiza vídeo).
- No controla el cliente del juego ni selecciona objetivos ni etiquetas de entrada del jugador.

## Casos de uso

- Análisis de partidas grabadas: procesar un MP4 local con `predict.py` para obtener un CSV con marcas temporales y puntuaciones de movimiento y brillo, útil para segmentar momentos de actividad en vídeos de DarkOrbit.
- Detección de actividad en el centro de la pantalla: usar `bright_activity_score > 0,5` para localizar episodios de brillo/color intenso en el recorte central, por ejemplo para filtrar escenas en un pipeline de anotación.
- Etiquetado débil de clips para entrenamiento posterior: generar etiquetas automáticas de "movimiento" y "actividad brillante" sobre grabaciones largas y usarlas como preetiquetas en un flujo de revisión humana.
- Investigación en predicción de series temporales de vídeo: servir como baseline reproducible de una GRU pequeña sobre features de optical flow para comparar frente a modelos más grandes.
- Prototipado de sistemas de análisis de gameplay: integrar el CSV de predicciones en un dashboard o script de análisis para estudiar correlaciones entre movimiento visual y eventos conocidos del juego.
- Docencia y experimentación con optical flow: el repositorio incluye `train.py`, `features.py`, `model.py` y `predict.py`, lo que permite reproducir el pipeline completo (extracción, entrenamiento, selección de checkpoint y evaluación) en CPU con Python 3.12, PyTorch 2.14, OpenCV 5.0, NumPy 2.3.5 y safetensors 0.8.
- Filtrado previo de vídeos: descartar fragmentos estáticos o sin actividad central antes de pasarlos a un modelo de visión más costoso.

## Benchmarks y rendimiento

Resultados agregados de 3.576 ventanas solapadas sobre dos vídeos de test retenidos (menor MSE mejor; mayor F1 mejor). Las predicciones se comparan contra mediciones calculadas del siguiente fotograma; no hay ground truth anotado por humanos.

| Metodo | Vector MSE | Moving F1 | Bright activity F1 |
|---|---:|---:|---:|
| GRU, umbral de validacion | 0,002955 | 0,512 | 0,981 |
| GRU, umbral 0,5 | 0,002955 | 0,439 | 0,981 |
| Repetir ultima medicion | 0,003373 | 0,474 | 0,980 |
| Movimiento cero e inactivo | 0,003211 | 0 | 0 |

Con el umbral seleccionado se obtienen 330 verdaderos positivos sobre 704 predicciones y 586 positivos reales. La grabación de Zeta concentra 1.141 de los 1.153 positivos de brillo, y en el vídeo de PvP el F1 de brillo baja a 0,400. El autor califica la evaluación como exploratoria.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 10.628 parámetros y ejecución en CPU documentada, la huella de memoria del modelo es mínima (kilobytes).
- GPU recomendadas: no disponible; el autor indica ejecución offline en CPU.
- Cabe en cualquier GPU consumer y en CPU sin GPU dedicada.
- Opciones de despliegue: script propio `predict.py` con PyTorch en CPU; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible; la extracción de features usa optical flow de Farnebäck a ~5 Hz, lo que domina el coste computacional frente a la inferencia de la GRU.
- Dependencias del entorno de referencia: Python 3.12, PyTorch 2.14 CPU, OpenCV 5.0, NumPy 2.3.5, safetensors 0.8.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (GRU pequeña sobre features de optical flow para predicción de movimiento en vídeo de gameplay).

## Limitaciones y advertencias

- Las puntuaciones no están calibradas; los umbrales (0,32 para movimiento, 0,5 para brillo) provienen de selección sobre validación.
- Un corte de plano, un zoom, un HUD o un fondo estático pueden invalidar las estimaciones.
- No debe interpretarse la salida como intención real del jugador: el modelo no modela controles ni acciones.
- El conjunto de test es pequeño (dos vídeos) y algunos vídeos comparten estilos visuales; la evaluación es exploratoria.
- El F1 de brillo está dominado por superposiciones persistentes: la grabación de Zeta aporta 1.141 de 1.153 positivos, y en el vídeo de PvP el F1 cae a 0,400.
- La definición de "brillo" no prueba que se haya disparado; el propio autor lo advierte.
- Codificaciones de vídeo distintas pueden alterar el optical flow y, por tanto, las predicciones.
- No se distribuyen vídeos, audio ni fotogramas individuales; la reproducción exige copias locales autorizadas con nombres `VIDEO_ID.mp4`.
- La licencia no está especificada, por lo que no puede asumirse uso comercial sin consultar al autor.
- El repositorio no documenta cuantizaciones ni formatos alternativos a safetensors.

## Enlaces

- Hugging Face: https://huggingface.co/turkuazzz/DarkorAi-Motion
- Vídeos de entrenamiento citados en la model card:
  - Alpha Gate: https://www.youtube.com/watch?v=w6JabzIAPcQ
  - Boss Kristallon: https://www.youtube.com/watch?v=3oIZxDVduyA
  - Beta Gate: https://www.youtube.com/watch?v=JijY3phuguQ
  - Cubikon Farm: https://www.youtube.com/watch?v=2WOC3xRprpo
- Vídeo de validación citado en la model card:
  - Gamma Gate: https://www.youtube.com/watch?v=TILd7uq8DHI
- Vídeos de test citados en la model card:
  - ORCUS PvP: https://www.youtube.com/watch?v=FO3w9_tBVbQ
  - Zeta Gate: https://www.youtube.com/watch?v=zTsAdH98hck
