# Sec365/sec365-match-analytics

## Resumen

Sec365 Match-Analytics es un pipeline de analitica de futbol construido sobre datos de camara de eventos (DVS) simulada, sin modelos preentrenados y sin YOLO. El autor, Sec365, publica el repositorio bajo licencia CC-BY-NC-4.0 con codigo PyTorch y checkpoints propios. El modelo central es una red neuronal de impulsos (SNN) de 595.154 parametros y 10 pasos temporales que clasifica aglomerados de eventos como jugador o ruido, con un 97,1% de concordancia frente a auto-rotulos sobre 6.506 aglomerados de test.

Alrededor de esa SNN, el pipeline encadena generacion de eventos DVS con compensacion de movimiento de camara por correlacion de fase, un filtro de Kalman escrito desde cero para mantener identidades, un k-means en RGB para separar equipos por color de camiseta y una homografia de 4 puntos que proyecta las posiciones a un campo de 105x68 metros con radar 2D y zonas de Voronoi. Se incluye ademas un detector SNN experimental de extremo a extremo (estilo CenterNet, 185.603 parametros) con precision 0,85 y recall 0,31 fuera de su conjunto de entrenamiento.

Su relevancia radica en plantear una alternativa neuromorfica completa y reproducible para analitica deportiva: todos los rotulos son automaticos (sin anotacion humana), todo el codigo se entrena desde cero y el repositorio documenta metricas y limitaciones de forma explicita. El tamano del repositorio es 0,0 GB, lo que sugiere que los pesos y datos derivados no estan redistribuidos en el hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SNN con 2 convoluciones + neuronas LIF, capa densa de 128 y salida acumulando potencial (10 pasos temporales); detector experimental SNN estilo CenterNet |
| Parametros totales | 595.154 (clasificador de jugador); 185.603 (detector experimental) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesamiento por eventos y aglomerados, no ventana de tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | pt, en (en la model card; no son idiomas del modelo sino de la documentacion) |
| Licencia | cc-by-nc-4.0 |
| Formato de pesos | PyTorch (checkpoints player_snn.pt y snn_detector.pt) |

## Arquitectura y entrenamiento

El pipeline convierte video en eventos DVS simulados mediante contraste en log-intensidad con referencia adaptativa, compensa el movimiento de camara por correlacion de fase y agrupa los eventos en celdas que representan posiciones candidatas. Esas posiciones alimentan una SNN con dos capas convolucionales, neuronas LIF, una capa densa de 128 unidades y una salida que acumula potencial a lo largo de 10 pasos temporales. La clasificacion resultante se pasa a un filtro de Kalman de 4 estados [x, y, vx, vy] que asocia detecciones usando coste de color y forma; el k-means separa los equipos por color de camiseta excluyendo el verde del cesped; y una homografia calibrada con 4 puntos (`calib_*.json`) lleva las trayectorias a un radar 2D con zonificacion de Voronoi y calculo de distancia recorrida.

No hay anotacion humana en ninguna etapa: los rotulos se generan mediante una regla (jugador = dentro del campo y con proporcion de persona) y el 97,1% mide la concordancia de la SNN con esa regla, no contra verdad anotada. Los datos de entrenamiento originales (videos y derivados) no se redistribuyen en el repositorio. El detector puntual de extremo a extremo se entrena con auto-rotulos de tres clips y se evalua en 600 fotogramas de un cuarto clip. No se documentan fases de RLHF ni DPO, ni datos de preentrenamiento masivos.

## Capacidades

- Deteccion y clasificacion de aglomerados de eventos como jugador o ruido mediante SNN.
- Seguimiento multimarca con filtro de Kalman y asociacion por color y forma.
- Compensacion de movimiento de camara por correlacion de fase.
- Separacion de equipos por color de uniforme con k-means en RGB.
- Proyeccion de posiciones a coordenadas de campo en metros mediante homografia de 4 puntos.
- Generacion de radar 2D con zonas de control de Voronoi.
- Calculo de distancia recorrida por equipo.
- Pipeline completo reproducible con scripts de entrenamiento, evaluacion y demo.
- Detector SNN de extremo a extremo experimental con precision 0,85 y recall 0,31.
- Etiquetado automatico de datos a partir de reglas geometricas del campo.

## Casos de uso

- Analisis tactico automatizado de partidos: el pipeline genera un radar 2D con zonas de Voronoi y distancias recorridas por equipo, util para preparadores fisicos y analistas sin necesidad de anotacion manual ni de instalar modelos de deteccion pesados.
- Seguimiento de identidad de jugadores en transmisiones: el filtro de Kalman escrito desde cero mantiene IDs a lo largo de la secuencia, permitiendo reconstruir trayectorias individuales a partir de eventos DVS.
- Investigacion en vision neuromorfica: el repositorio sirve de referencia reproducible para comparar SNNs de 595K parametros frente a CNN clasicas en una tarea de deteccion de personas en eventos, con scripts de entrenamiento y evaluacion incluidos.
- Prototipos de analitica con camaras de eventos reales: la etapa de simulacion DVS se puede sustituir por datos de una camara neuromorfica fisica, reutilizando la SNN, el tracker y el k-means sin cambios.
- Segmentacion de equipos por indumentaria: el k-means en RGB permite agrupar jugadores por equipo tras excluir el verde del cesped, aplicable a postprocesado de estadisticas por equipo.
- Evaluacion de tareas de auto-etiquetado: los scripts `auto_label.py` y `harvest_players.py` generan datasets etiquetados a partir de video propio, utiles para investigadores con clips propios que quieran entrenar variantes del clasificador.
- Docencia en filtros de Kalman y homografias: el codigo de `tracker.py` y `homography.py` esta escrito desde cero, lo que lo convierte en material didactico para entender asociacion de detecciones y proyeccion geometrica en un caso real.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Concordancia general del clasificador SNN | 97,1% |
| Concordancia en jugador | 96,8% |
| Concordancia en ruido | 97,4% |
| Tamano del conjunto de evaluacion | 6.506 aglomerados de test (15% de 43.377 auto-rotulados) |
| Detector extremo a extremo (experimental) | precision 0,85 / recall 0,31 sobre 600 fotogramas de un clip fuera de entrenamiento |

No se han publicado resultados de benchmarks en la informacion disponible comparables con MMLU, HumanEval o GSM8K: el modelo no es de lenguaje y su evaluacion se limita a metricas propias del pipeline de analitica deportiva. Las cifras de concordancia del clasificador miden la reproduccion de la regla de auto-etiquetado, no el acuerdo con anotacion humana.

## Requisitos de hardware

- VRAM estimada para inferencia: el clasificador SNN tiene 595.154 parametros, lo que supone del orden de 2-3 MB en float32; el detector experimental tiene 185.603 parametros. La memoria dominante no sera el modelo sino el procesamiento de video y eventos DVS simulados.
- GPU recomendadas: no disponible; con modelos de este tamano cualquier GPU consumer reciente (RTX 3060 o superior) es suficiente, y el pipeline tambien es ejecutable en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con soporte PyTorch; tambien en CPU para clips cortos.
- Opciones de despliegue: PyTorch directo mediante los scripts del repositorio (`python -m src.demo_match partida.mp4 --calib calib_m02.json --use-events -o saida.mp4`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de vision.
- Latencia y throughput: no disponibles. El autor no publica cifras de FPS ni de tiempo de procesamiento por fotograma.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto / ventana | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sec365 Match-Analytics (SNN) | 595.154 (clasificador) | Deteccion y seguimiento de jugadores en eventos DVS | No aplica (procesamiento por aglomerados) | CC-BY-NC-4.0 | Repo en Hugging Face sin pesos redistribuidos (0,0 GB) |
| Detector basado en YOLO (referencia mencionada por el autor) | No disponible | Deteccion de objetos en fotogramas RGB | No aplica | Variable segun implementacion | Ampliamente disponible |
| Detector SNN experimental del mismo repo | 185.603 | Deteccion extremo a extremo en eventos DVS | No aplica | CC-BY-NC-4.0 | Incluido en el mismo repo |

No se dispone de datos publicados de otros modelos neuromorficos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa con alternativas de la misma categoria no disponible.

## Limitaciones y advertencias

- Los rotulos son automaticos y provienen de una regla geometrica; el clasificador hereda tanto los aciertos como los errores de esa regla, por lo que el 97,1% no equivale a precision frente a anotacion humana.
- Un jugador parado no genera eventos en una camara DVS: el filtro de Kalman mantiene la traza durante algunos fotogramas, pero el detector extremo a extremo directamente no lo detecta. Su recall de 0,31 refleja esta limitacion estructural.
- La homografia se calibra manualmente para cada encuadre mediante un fichero `calib_*.json` con 4 puntos; camaras que hacen zoom o cambian de plano requieren recalibracion y rompen la proyeccion fija.
- La licencia CC-BY-NC-4.0 prohibe el uso comercial; cualquier despliegue en produccion comercial requiere permiso explicito del autor.
- Los videos y datos derivados usados en el entrenamiento original no se redistribuyen, por lo que no es posible reproducir exactamente los resultados publicados sin datos propios.
- El repositorio figura con 0 descargas y 0 likes y un tamano de 0,0 GB en el hub, lo que indica que los checkpoints podrian no estar disponibles aunque la model card los mencione.
- La documentacion esta mayoritariamente en portugues; las capacidades multilingues del modelo no aplican, ya que no es un modelo de lenguaje.
- El tamano de evaluacion del detector (600 fotogramas de un unico clip) es reducido, por lo que las metricas de precision y recall tienen alta incertidumbre.

## Enlaces

- Hugging Face: https://huggingface.co/Sec365/sec365-match-analytics
- DOI: https://doi.org/10.57967/hf/12699
- Repositorio de codigo: el propio repositorio de Hugging Face (clonable con `git clone https://huggingface.co/Sec365/Sec365-match-analytics`)
- Demo: `demo/match-events.gif` incluida en el repositorio
