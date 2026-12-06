# Sec365/sec365-snn-tracker

## Resumen

Sec365 SNN-Tracker es un sistema de detección, rastreo, clasificación y conteo de objetos en movimiento orientado a vídeo de cámara fija, desarrollado por Sec365. Su particularidad es que prescinde de una CNN de detección: el vídeo se convierte en un flujo de eventos ON/OFF mediante un simulador software de cámara neuromórfica (DVS), la detección se resuelve geométricamente por aglomeración de eventos, el rastreo emplea un filtro de Kalman implementado desde cero y la clasificación de cada objeto rastreado la realiza una red neuronal de impulsos (SNN) de 595.412 parámetros.

El modelo resuelve el problema del conteo y seguimiento de tráfico (personas, coches, bicicletas, camiones/autobuses) en escenarios de cámara estática, con un enfoque de bajo coste computacional: solo los píxeles que cambian de brillo generan eventos, de modo que un objeto detenido no consume procesamiento. Es relevante como ejemplo reproducible de pipeline neuromórfico completo en PyTorch puro, con licencia Apache-2.0 y código de entrenamiento incluido.

La arquitectura combina procesamiento de eventos tipo DVS, visión geométrica clásica (componentes conectados, filtro de densidad), filtrado de Kalman con asociación gulosa por centroide predicho y una SNN convolucional con neuronas LIF y gradiente substituto. El clasificador reporta una accuracy del 87,2% sobre 576 recortes de eventos de un split débilmente etiquetado, cifra que el propio autor advierte como optimista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline híbrido: simulador DVS + detección geométrica por aglomerados + filtro de Kalman + SNN convolucional (LIF, gradiente substituto) |
| Parametros totales | 595.412 (solo el clasificador SNN) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesamiento por fotograma; voto mayoritario sobre los últimos 15 fotogramas) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | portugués (pt), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (`checkpoints/blob_snn.pt`) |
| Entrada del clasificador | recorte de eventos 2×48×48 (canales ON/OFF) |
| Pasos de tiempo SNN | 10 |
| Clases | persona, coche, bicicleta, camión/autobús |
| Tarea (pipeline) | object-detection |
| Librería | PyTorch |

## Arquitectura y entrenamiento

El pipeline se compone de cuatro etapas encadenadas. Primero, un simulador DVS convierte el vídeo en eventos ON/OFF calculando el contraste en log-intensidad con referencia adaptativa. Segundo, la detección aplica dilatación, componentes conectados y un filtro de densidad para producir cajas, sin red neuronal alguna. Tercero, un filtro de Kalman con estado [x, y, vx, vy] y asociación gulosa por centroide predicho genera pistas con identificador. Cuarto, la SNN clasifica el recorte de eventos de cada pista y se aplica voto mayoritario sobre los últimos 15 fotogramas.

La SNN clasificadora consta de dos convoluciones con neuronas LIF, una capa densa de 128 neuronas y una salida que acumula potencial durante 10 pasos de tiempo, entrenada con gradiente substituto en PyTorch puro. El entrenamiento del clasificador se realizó sobre 2.880 recortes (720 por clase) obtenidos mediante `harvest_blobs`, que descarga vídeos públicos de YouTube con `yt-dlp`, usa los primeros 40 segundos y guarda el mayor aglomerado de eventos de cada fotograma. Las etiquetas son débiles: cada recorte hereda la clase de la búsqueda que trajo el vídeo, sin anotación manual. No se especifica el número de tokens ni composición de dataset en el sentido de modelos de lenguaje; tampoco se documenta RLHF ni DPO.

## Capacidades

- Detección de objetos en movimiento en vídeo de cámara fija sin CNN de detección, mediante aglomeración geométrica de eventos.
- Rastreo multiobjeto con asignación de identificadores estables mediante filtro de Kalman y asociación por centroide predicho.
- Clasificación de cuatro clases: persona, coche, bicicleta y camión/autobús.
- Conteo por sentido mediante cruce de línea con margen.
- Procesamiento basado en eventos: solo los píxeles que cambian de brillo generan cómputo.
- Generación de vídeo de salida con tres paneles (cámara con pistas, eventos y estadísticas).
- Entrenamiento reproducible del clasificador desde cero con código incluido.
- No soporta tool calling, function calling, agentes ni razonamiento multi-step en el sentido de modelos de lenguaje.
- Capacidades multilingües limitadas a la documentación en portugués e inglés; el modelo no procesa texto.

## Casos de uso

- Conteo de tráfico urbano en cámara fija: el pipeline detecta y cuenta vehículos y peatones que cruzan una línea virtual, aprovechando que solo los objetos en movimiento generan eventos y reduciendo el coste computacional frente a un detector CNN por fotograma.
- Aforo y analítica de peatones en accesos: con cámara estática en una puerta o pasillo, el filtro de Kalman mantiene las pistas y el conteo por sentido permite medir flujos de entrada y salida.
- Vigilancia perimetral de bajo consumo: al procesar únicamente cambios de brillo, es adecuado para despliegues en dispositivos con recursos limitados donde un detector denso sería inviable.
- Investigación en visión neuromórfica: sirve como referencia reproducible de pipeline DVS + SNN con código de entrenamiento, útil para comparar simuladores de cámara de eventos y estrategias de gradiente substituto.
- Prototipado de sistemas embebidos con cámaras de eventos reales: la estructura modular (`events.py`, `detect.py`, `tracker.py`, `blob_snn.py`) permite sustituir el simulador DVS por una cámara física y recalibrar.
- Docencia y experimentación con filtros de Kalman: el tracker está escrito desde cero, lo que facilita su uso como material didáctico para asociación de datos y seguimiento multiobjeto.
- Análisis de vídeo archivado de tráfico: al requerir cámara fija, encaja en el procesamiento por lotes de grabaciones de CCTV con encuadre estático.

## Benchmarks y rendimiento

El autor reporta métricas del clasificador sobre un split aleatorio del 20% de los 2.880 recortes (576 de test), con la misma semilla del entrenamiento.

| Clase | Acierto |
|---|---|
| Persona | 90,2% |
| Coche | 93,3% |
| Bicicleta | 90,9% |
| Camión/autobús | 75,9% |
| **General** | **87,2%** |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, dado que el modelo no es un modelo de lenguaje. El propio autor advierte que la cifra es optimista: el split es por recorte y no por vídeo, y la época guardada fue la de mejor accuracy en ese mismo conjunto de test.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el clasificador tiene 595.412 parámetros (del orden de unos pocos MB en fp32), por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se especifican; cualquier GPU con soporte PyTorch es suficiente. Para el simulador DVS y el procesamiento de vídeo, el cuello de botella es la CPU y el decodificado de vídeo más que la GPU.
- Cabe en GPU consumer: sí, en cualquier modelo (RTX 3060, RTX 4090, etc.), e incluso en CPU para el clasificador.
- Opciones de despliegue: ejecución directa con PyTorch mediante `python -m src.demo`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El autor menciona otros modelos de la misma serie neuromórfica (SNN-OCR, SNN-Forecast, Match-Analytics, SNN-Pistas), pero no ofrece datos comparativos de rendimiento, parámetros ni contexto frente a ellos ni frente a trackers convencionales.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sec365 SNN-Tracker | 595.412 (clasificador) | no aplica | 87,2% accuracy clasificador (split débil) | Apache-2.0 | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Requiere cámara fija: con cámara en movimiento, todo el escenario genera eventos y la detección geométrica deja de funcionar.
- Los objetos detenidos desaparecen porque no generan eventos; el filtro de Kalman mantiene la pista solo unos fotogramas.
- Objetos muy próximos entre sí se fusionan en un único aglomerado y se pierden como entidades separadas.
- La clase camión/autobús es la más débil (75,9%), con confusión frecuente con bicicleta (23 de 162 casos de test).
- Etiquetas débiles: cada recorte hereda la clase de la búsqueda de vídeo, sin anotación manual.
- El split es por recorte y no por vídeo, y la época guardada se seleccionó sobre el mismo conjunto de test, por lo que la accuracy reportada es optimista para vídeos nuevos.
- La DVS es simulada a partir de vídeo convencional; con una cámara de eventos real la calibración cambia.
- Riesgo de alucinación no aplica en el sentido de modelos generativos, pero sí existe riesgo de falsos positivos y de identidades de pista incorrectas en escenas densas.
- Sesgos conocidos: no documentados; las clases y los vídeos de entrenamiento provienen de búsquedas en YouTube, lo que puede introducir sesgo de dominio y geográfico.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero los vídeos y recortes de entrenamiento no se redistribuyen y deben verificarse los términos de cada vídeo antes de reentrenar.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación externa conocida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sec365/sec365-snn-tracker
- Modelos abiertos de Sec365: https://Sec365.ia.br/modelos/
- SNN-OCR: https://huggingface.co/Sec365/Sec365-snn-ocr
- SNN-Forecast: https://huggingface.co/Sec365/Sec365-snn-forecast
- Match-Analytics: https://huggingface.co/Sec365/Sec365-match-analytics
- SNN-Pistas: https://huggingface.co/Sec365/Sec365-snn-pistas
