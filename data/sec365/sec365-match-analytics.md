# Sec365/sec365-match-analytics

## Resumen

Sec365 Match-Analytics es un pipeline de analitica de futbol construido sobre una arquitectura neuromorfica simulada. Desarrollado por Sec365, el sistema transforma video convencional en eventos de camara DVS (Dynamic Vision Sensor) simulados, clasifica aglomerados de eventos mediante una red neuronal de impulsos (SNN) de 595.154 parametros, mantiene la identidad de cada jugador con un filtro de Kalman implementado desde cero, separa los equipos por color de uniforme con k-means y proyecta las posiciones a un radar 2D en metros mediante una homografia de cuatro puntos.

El modelo no emplea YOLO ni pesos preentrenados: todo el pipeline se entrena desde cero con rotulos automaticos generados por reglas geometricas. La SNN clasificadora alcanza un 97,1% de concordancia con esos auto-rotulos sobre 6.506 aglomerados de prueba, aunque esa metrica mide la reproduccion de la regla, no la precision frente a anotacion humana. Se incluye tambien un detector SNN experimental estilo CenterNet de 185.603 parametros con precision 0,85 y recall 0,31.

El repositorio pesa 0,0 GB y no redistribuye los videos de entrenamiento. La licencia declarada en la model card es Apache-2.0, mientras que la metadata de Hugging Face indica cc-by-nc-4.0, lo que supone una discrepancia relevante para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Spiking Neural Network (SNN) con capas LIF, 2 convoluciones y capa densa de 128; detector experimental estilo CenterNet |
| Parametros totales | 595.154 (clasificador de jugador); 185.603 (detector experimental) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa 10 pasos de tiempo en la SNN clasificadora) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | portugues (pt), ingles (en) |
| Licencia | Apache-2.0 segun la model card; cc-by-nc-4.0 segun metadata de Hugging Face |
| Formato de pesos | PyTorch (.pt): checkpoints/player_snn.pt y checkpoints/snn_detector.pt |

## Arquitectura y entrenamiento

El pipeline combina varias etapas secuenciales. Primero, un simulador DVS convierte el video en eventos ON/OFF mediante contraste en log-intensidad con referencia adaptativa, aplicando compensacion del movimiento de camara por correlacion de fase. Los aglomerados de eventos resultantes se interpretan como posiciones candidatas. Una SNN clasificadora (dos convoluciones, neuronas LIF, capa densa de 128 y salida que acumula potencial a lo largo de 10 pasos de tiempo) decide si cada aglomerado corresponde a un jugador o a ruido. El rastreo se realiza con un filtro de Kalman [x, y, vx, vy] escrito desde cero, con coste de asociacion basado en color y forma. La asignacion de equipos usa k-means en RGB sobre la zona del tronco, excluyendo el verde del cesped. Finalmente, una homografia de cuatro puntos calibrada manualmente por encuadre proyecta las posiciones a un campo de 105x68 metros, generando un radar 2D con zonas de Voronoi y distancia recorrida por equipo.

El entrenamiento se apoya exclusivamente en rotulos automaticos: la regla define jugador como aquel aglomerado dentro del campo con proporcion de persona. Se generaron 43.377 aglomerados auto-rotulados, de los que un 15% se reservo para prueba. El detector experimental se entreno con auto-rotulos de tres clips y se evaluo sobre 600 fotogramas de un cuarto clip fuera del conjunto de entrenamiento. No se reporta el numero de tokens ni un dataset de texto, al tratarse de un modelo de vision sobre eventos.

## Capacidades

- Deteccion y clasificacion de jugadores a partir de eventos DVS simulados.
- Rastreo multiobjeto con identidad persistente mediante filtro de Kalman.
- Separacion de equipos por color de uniforme con k-means en RGB.
- Proyeccion a coordenadas metricas del campo mediante homografia de cuatro puntos.
- Generacion de radar 2D con zonas de control de Voronoi y distancia recorrida por equipo.
- Detector SNN extremo a extremo experimental (precision 0,85, recall 0,31).
- Procesamiento de video de partidos de futbol en formato convencional (convertido internamente a eventos).
- No dispone de tool calling, function calling ni soporte de agentes.
- Capacidades multilingues limitadas a la documentacion en portugues e ingles; el modelo no procesa lenguaje natural.

## Casos de uso

- Analisis tactico de partidos: el pipeline genera un radar 2D en metros con zonas de Voronoi, lo que permite a un analista estudiar la ocupacion de espacios y la presion de cada equipo sin anotacion manual.
- Seguimiento de distancia recorrida: la homografia proyecta cada trayectoria a metros reales del campo (105x68), habilitando metricas de carga fisica por jugador y por equipo.
- Investigacion en vision neuromorfica: la SNN clasificadora de 595K parametros sirve como banco de pruebas para estudiar redes de impulsos en tareas de deteccion con datos de eventos.
- Prototipado de camaras DVS: el simulador de eventos permite evaluar algoritmos neuromorficos sobre video convencional antes de disponer de hardware DVS real.
- Deteccion de eventos en entornos de bajo coste: al no depender de YOLO ni de pesos preentrenados, el pipeline puede ejecutarse en equipos modestos con PyTorch.
- Educacion y docencia: el codigo incluye filtro de Kalman, k-means y homografia implementados desde cero, lo que lo convierte en material didactico para cursos de vision por computador.
- Analisis de clips con camara fija: con una calibracion `calib_*.json` adecuada al encuadre, el sistema procesa partidas completas y produce video anotado con IDs y colores de equipo.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| Concordancia general del clasificador SNN | 97,1% | 6.506 aglomerados de prueba (15% de 43.377 auto-rotulados) |
| Concordancia clase jugador | 96,8% | mismo conjunto |
| Concordancia clase ruido | 97,4% | mismo conjunto |
| Precision del detector experimental | 0,85 | 600 fotogramas de un clip fuera de entrenamiento |
| Recall del detector experimental | 0,31 | mismo conjunto |

Nota: la concordancia del 97,1% mide cuanto reproduce la SNN la regla de auto-rotulado, no la precision frente a anotacion humana. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; por el tamano de los checkpoints (595K y 185K parametros) el modelo es muy ligero y cabe en cualquier GPU consumer.
- GPU recomendadas: no se especifican; cualquier GPU con soporte PyTorch es suficiente.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU consumer moderna e incluso en CPU, aunque no se aportan cifras concretas.
- Opciones de despliegue: PyTorch (unica libreria declarada); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han proporcionado modelos comparables en la informacion disponible. Se trata de un pipeline especifico de analitica de futbol con SNN y camara de eventos, sin alternativas equivalentes documentadas en la ficha.

## Limitaciones y advertencias

- Un jugador parado no genera eventos DVS; el filtro de Kalman mantiene la traza unos fotogramas, pero el detector extremo a extremo no lo detecta.
- Los rotulos son automaticos: el clasificador hereda tanto los aciertos como los errores de la regla geometrica.
- La homografia se calibra manualmente para cada encuadre; camaras con zoom o movimiento de plano requieren recalibracion.
- Discrepancia de licencia: la model card declara Apache-2.0, pero la metadata de Hugging Face indica cc-by-nc-4.0 (no comercial). Debe aclararse antes de cualquier uso comercial.
- El repositorio no redistribuye los videos de entrenamiento; el usuario debe aportar videos sobre los que tenga derechos.
- El detector extremo a extremo tiene recall bajo (0,31) y se marca como experimental; la demostracion usa la ruta aglomerado mas clasificador.
- El modelo no procesa lenguaje natural ni soporta tool calling; su ambito es exclusivamente vision sobre eventos.
- No se dispone de datos de sesgo, alucinacion o rendimiento en condiciones de iluminacion o camara variables.

## Enlaces

- Hugging Face: https://huggingface.co/Sec365/sec365-match-analytics
- DOI: doi:10.57967/hf/12699
