# Sec365/sec365-match-analytics

## Resumen

Sec365 Match-Analytics es un pipeline de analítica de fútbol publicado por Sec365 que aborda la detección, el seguimiento y la asignación de equipo de jugadores sin recurrir a YOLO ni a modelos preentrenados. El sistema transforma el vídeo en eventos de una cámara neuromórfica simulada (DVS), agrupa esos eventos en posiciones candidatas, y utiliza una red neuronal de impulsos (SNN) de 595.154 parámetros para decidir qué agrupaciones corresponden a jugadores y cuáles a ruido. Sobre esa base, un filtro de Kalman implementado desde cero mantiene la identidad de cada jugador, un k-means separa los equipos por color de camiseta y una homografía de cuatro puntos proyecta las posiciones a un radar 2D en metros con zonas de control de Voronoi.

El modelo se distribuye como repositorio PyTorch con pesos en `checkpoints/player_snn.pt` y un detector experimental `snn_detector.pt`. No es un modelo de lenguaje ni un transformer: la tarea declarada es `object-detection` aplicada a analítica deportiva, con soporte de idiomas portugués e inglés en la documentación y licencia Apache-2.0. La relevancia actual reside en su enfoque neuromórfico y en que todo el stack (simulador DVS, SNN, Kalman, k-means, homografía) está escrito desde cero, lo que lo convierte en una referencia didáctica y reproducible para investigación en visión basada en eventos.

La cifra principal que reporta el autor es un 97,1% de concordancia del clasificador SNN con autoetiquetas generadas por reglas sobre 6.506 agrupaciones de test, junto con un detector extremo a extremo experimental de 185.603 parámetros con precisión 0,85 y recall 0,31 en un clip fuera de su distribución de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline híbrido: simulador de cámara de eventos (DVS) + SNN convolucional con neuronas LIF + filtro de Kalman + k-means + homografía; incluye un detector SNN estilo CenterNet experimental |
| Parametros totales | Clasificador de jugador: 595.154; detector extremo a extremo: 185.603 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, no de lenguaje); procesa 10 pasos de tiempo por agrupación de eventos en el clasificador |
| Tipos de cuantizacion | No disponible (pesos PyTorch en punto flotante; no se documentan variantes GGUF, ONNX ni cuantizadas) |
| Idiomas soportados | Portugués (pt) e inglés (en) en documentación y etiquetas del repositorio |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (`.pt`): `checkpoints/player_snn.pt` y `checkpoints/snn_detector.pt` |

## Arquitectura y entrenamiento

El clasificador de jugador es una SNN con dos capas convolucionales seguidas de neuronas de fuga e integración (LIF), una capa densa de 128 unidades y una salida que acumula potencial a lo largo de 10 pasos de tiempo. El detector extremo a extremo sigue un diseño estilo CenterNet con 185.603 parámetros, también basado en impulsos. Todo el código fuente está escrito desde cero: el simulador DVS (`src/events.py`) genera eventos ON/OFF a partir del contraste en log-intensidad con referencia adaptativa y compensación de movimiento de cámara por correlación de fase; el tracker (`src/tracker.py`) implementa un filtro de Kalman sobre el estado [x, y, vx, vy] con coste de color y forma para la asociación; el agrupamiento de equipos (`src/teams.py`) es un k-means en RGB sobre el tronco de la camiseta, excluyendo el verde del césped.

El entrenamiento no emplea anotación humana: las etiquetas se generan automáticamente con una regla (un jugador es una agrupación dentro del campo con proporción de persona). El clasificador se entrena sobre 43.377 agrupaciones autoetiquetadas, con un 15% reservado para test, y el detector extremo a extremo se entrena con autoetiquetas de tres clips y se evalúa en 600 fotogramas de un cuarto clip. No se documentan número de tokens (no aplica), composición del dataset más allá de los clips de fútbol, ni uso de RLHF o DPO. La innovación técnica destacable es la sustitución de detectores densos convencionales por un flujo basado en eventos con una SNN ligera y un tracker clásico, lo que reduce el coste computacional y elimina la dependencia de pesos preentrenados.

## Capacidades

- Detección de jugadores en vídeo de fútbol mediante agrupación de eventos DVS y clasificación SNN jugador/ruido.
- Seguimiento multiobjeto con identidad persistente gracias al filtro de Kalman y la asociación por color y forma.
- Asignación automática de equipo por color de camiseta mediante k-means en RGB.
- Proyección a radar 2D en metros (campo de 105×68) mediante homografía de cuatro puntos.
- Cálculo de zonas de control de Voronoi por equipo y distancia recorrida por equipo.
- Simulación de cámara de eventos (DVS) con compensación de movimiento de cámara por correlación de fase.
- Detector extremo a extremo experimental estilo CenterNet sobre eventos (precisión 0,85, recall 0,31).
- No soporta tool calling, function calling, razonamiento multi-paso ni generación de texto: es un modelo de visión y analítica deportiva.
- Capacidades multilingües limitadas a la documentación en portugués e inglés; no procesa lenguaje natural.

## Casos de uso

- Análisis táctico de partidos: el pipeline genera un radar 2D con posiciones en metros y zonas de Voronoi, lo que permite estudiar la ocupación de espacios y el control territorial de cada equipo a partir de un vídeo de retransmisión.
- Seguimiento de jugadores para métricas físicas: la distancia recorrida por equipo y por jugador se obtiene de las trayectorias del filtro de Kalman, útil para preparadores físicos y analistas de rendimiento.
- Investigación en visión neuromórfica: al incluir un simulador DVS y una SNN desde cero, sirve como banco de pruebas reproducible para comparar enfoques basados en eventos frente a detectores densos convencionales.
- Docencia y formación técnica: el repositorio separa cada etapa (eventos, autoetiquetado, SNN, Kalman, k-means, homografía) en módulos independientes, lo que facilita explicar un pipeline completo de visión por computador sin cajas negras.
- Prototipado de bajo coste en analítica deportiva: con 595.154 parámetros en el clasificador y sin pesos preentrenados, el sistema puede ejecutarse en hardware modesto y adaptarse a nuevos enquadres recalibrando la homografía con un `calib_*.json`.
- Detección de eventos y agrupaciones en secuencias de alta velocidad: el enfoque DVS es adecuado para escenas con movimiento rápido donde un detector por fotogramas perdería información entre cuadros.
- Evaluación comparativa de trackers: el filtro de Kalman con coste de color y forma puede sustituirse o compararse con alternativas (SORT, DeepSORT) manteniendo el resto del pipeline fijo.

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---|---|
| Concordancia del clasificador SNN (global) | 97,1% | 6.506 agrupaciones de test (15% de 43.377 autoetiquetadas) |
| Concordancia clase jugador | 96,8% | Mismo conjunto de test |
| Concordancia clase ruido | 97,4% | Mismo conjunto de test |
| Precisión del detector extremo a extremo | 0,85 | 600 fotogramas de un clip fuera de entrenamiento |
| Recall del detector extremo a extremo | 0,31 | Mismo clip fuera de entrenamiento |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, COCO mAP) en la información disponible. Las cifras de concordancia miden la reproducción de una regla de autoetiquetado, no la comparación con anotación humana.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 595.154 parámetros el clasificador ocupa del orden de unos pocos megabytes en punto flotante, por lo que la VRAM necesaria es mínima.
- GPU recomendadas: cualquier GPU con soporte PyTorch; el tamaño del modelo permite ejecución en GPUs de gama baja e incluso en CPU para el clasificador.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU consumer (GTX 1050, RTX 3050, RTX 4090) e incluso en CPU, dado el reducido número de parámetros; no se documentan requisitos mínimos oficiales.
- Opciones de despliegue: PyTorch nativo mediante los módulos `src/demo_match.py`, `src/train_player` y `src/train_detector`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplica a este tipo de modelo).
- Latencia y throughput: no disponibles; dependen del vídeo de entrada, de la resolución y del número de agrupaciones por fotograma.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Sec365 Match-Analytics | SNN + Kalman + k-means sobre eventos DVS | 595.154 (clasificador); 185.603 (detector) | 10 pasos de tiempo por agrupación; vídeo de fútbol | 97,1% concordancia con autoetiquetas; detector P 0,85 / R 0,31 | Apache-2.0 | Hugging Face (0 descargas) |
| YOLOv8 / YOLO11 (Ultralytics) | Detector denso CNN | Millones (según variante) | Fotogramas de imagen | mAP COCO publicado por el autor | AGPL-3.0 / licencia comercial | Amplia, pesos preentrenados |
| SORT / DeepSORT | Tracker clásico / con apariencia | No aplica (sin red o con CNN de reidentificación) | Secuencias de detecciones | Métricas MOT estándar | MIT / GPL según implementación | Repositorios públicos |

La comparación directa con YOLO no es equivalente: Sec365 no usa detector denso ni pesos preentrenados, y sus métricas se miden contra autoetiquetas, no contra anotación humana. Frente a trackers como SORT, la diferencia es que aquí el tracker forma parte de un pipeline completo con SNN y homografía. No se dispone de comparativas publicadas por el autor con estos sistemas.

## Limitaciones y advertencias

- Un jugador parado no genera eventos DVS: el Kalman mantiene la traza unos fotogramas, pero el detector extremo a extremo directamente no lo ve, lo que explica su recall de 0,31.
- Las etiquetas son automáticas: el clasificador hereda los aciertos y errores de la regla de autoetiquetado, por lo que el 97,1% no equivale a precisión frente a anotación humana.
- La homografía se calibra a mano para cada encuadre; una cámara que se mueve o cambia de plano invalida la calibración y requiere un nuevo `calib_*.json`.
- El detector extremo a extremo es experimental y no se recomienda como vía principal; la demo usa la ruta de agrupación más clasificador.
- Los vídeos y datos derivados del entrenamiento original no se redistribuyen; el usuario debe aportar vídeos sobre los que tenga derechos.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; el repositorio tiene 0 descargas y 0 likes, sin validación externa conocida.
- No es un modelo de lenguaje: no soporta generación de texto, tool calling ni razonamiento multi-paso, y su ámbito se limita a analítica de fútbol sobre vídeo.
- Riesgo de sesgo: el k-means por color de camiseta puede fallar con equipaciones de colores similares o con iluminación variable, y la regla de autoetiquetado puede introducir sesgos de encuadre.
- La documentación está en portugués e inglés; no hay versión en castellano ni guía de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sec365/sec365-match-analytics
- Repositorio clonable vía Git: https://huggingface.co/Sec365/Sec365-match-analytics (instrucciones en la model card)
- Demo incluida en el repositorio: `demo/match-events.gif`
- Archivos de calibración de ejemplo: `calib_m02.json`, `calib_f04.json`
- No se han encontrado papers, blogs, repositorios externos ni demos adicionales en la información disponible.
