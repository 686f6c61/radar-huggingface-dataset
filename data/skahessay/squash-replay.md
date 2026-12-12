# skahessay/squash-replay

## Resumen

RallyIQ Replay for squash es un sistema de visión por computador orientado a la retransmisión y el análisis de partidos de squash. No es un modelo de lenguaje: es un pipeline compuesto por siete redes neuronales, una regla de decisión aprendida y un tracker que estima, a partir de una única cámara fija situada detrás del cristal trasero, la posición en metros de cada jugador sobre la pista y la posición en píxeles de la pelota. Lo desarrolla el usuario skahessay y se publica bajo licencia Apache 2.0 en un repositorio de 0,1 GB.

El sistema combina modelos base propios (squash-court-keypoint-s para la homografía de la pista y squash-ball-s para la detección de la pelota) con un backbone timm/mobilenetv4_conv_medium.e500_r256_in1k. La innovación principal respecto al detector de pelota original de tres fotogramas es que Replay inspecciona ventanas de cinco fotogramas, compara píxeles locales contra un fondo mediano construido con fotogramas anteriores y valida cada candidato con las medidas vecinas, lo que resuelve casos de pelota rodando por el suelo que el modelo anterior perdía.

Es relevante porque cubre un nicho deportivo poco atendido con un pipeline completo y reproducible: exporta a ONNX y Core ML, incluye un runner de referencia que funciona offline y proporciona un visor HTML para inspeccionar la trayectoria de los jugadores. Se trata de una vista previa de investigación offline, no de un producto listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de siete redes neuronales (keypoint detection, deteccion de pelota y jugadores) sobre backbone MobileNetV4 conv medium; tracker con regla de decision aprendida |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; procesa segmentos de video de 0,2 a 60 segundos (se recomiendan 22 segundos de contexto previo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX y Core ML |

## Arquitectura y entrenamiento

El sistema es un ensemble de siete redes de visión por computador. La red de keypoints de pista (squash-court-keypoint-s) estima una transformación proyectiva de 3 × 3 que convierte coordenadas del suelo en metros a píxeles de imagen, con el origen en la esquina delantera izquierda y la T situada en (3,2; 5,465) metros. La red de pelota (squash-ball-s) se amplía en Replay con una ventana de cinco fotogramas, comparación contra un fondo mediano previo y validación por consistencia entre medidas vecinas. Dos detectores de jugador combinan evidencia de torso y pies con diferencias de fondo, y un tracker usa movimiento y ropa para mantener las dos identidades (slots) a través de cruces.

El pipeline incluye además una regla de decisión aprendida que filtra candidatos de pelota. El runner de referencia remuestrea el segmento a 30 fps y 1920 píxeles de ancho, construye el fondo mediano con fotogramas anteriores y ejecuta inferencia con ONNX Runtime. Las dos redes nuevas se publican con definiciones PyTorch y pesos safetensors para experimentación adicional. No se dispone de información sobre el volumen de datos de entrenamiento, la composición del dataset ni el uso de RLHF o DPO (no aplicable en este dominio).

## Capacidades

- Detección de keypoints de la pista de squash y estimación de homografía suelo-píxel en metros.
- Seguimiento de la pelota en píxeles, incluyendo pelotas rodando por el suelo y rebotes en pared.
- Detección y seguimiento de hasta dos jugadores con identidad mantenida en cruces.
- Cálculo de la distancia de cada jugador a la T en metros.
- Modo `--ball-only` para entrenamientos individuales o cuando falla el bloqueo de pista (Court Lock).
- Procesamiento por lotes de fotogramas ya extraídos (`replay.py frames`).
- Exportación a ONNX y Core ML para despliegue local.
- Visor HTML offline para graficar el movimiento de los jugadores; las medidas de pelota se leen directamente del JSON.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente perceptivo.

## Casos de uso

- Análisis post-partido de cobertura de pista: procesar segmentos de 22 segundos y graficar en el visor la distancia a la T de cada jugador para evaluar posicionamiento táctico.
- Scouting y comparación de jugadores: extraer secuencias de coordenadas en metros y comparar patrones de movimiento entre partidos o rivales.
- Entrenamientos individuales: con `--ball-only`, medir la trayectoria de la pelota en drills sin necesidad de que ambos jugadores estén en pista.
- Etiquetado semiautomático de datasets deportivos: usar las salidas JSON como preanotaciones de posición de pelota y jugadores para revisión manual posterior.
- Investigación en visión deportiva: reutilizar los pesos safetensors y las definiciones PyTorch de las dos redes nuevas para experimentar con variantes del tracker o del detector.
- Despliegue en dispositivo: exportar los modelos a Core ML para inferencia local en hardware Apple sin conexión.
- Retransmisión aumentada: alimentar el JSON de salida a una capa gráfica que muestre la posición de los jugadores y la pelota sobre el vídeo original.

## Benchmarks y rendimiento

Los resultados publicados en la model card comparan el detector de pelota original (v0.1, tres fotogramas, umbral 0,5) con el pipeline completo de Replay. Un acierto se define como un error de cinco píxeles o menos a escala equivalente a 1080p.

| Prueba de desarrollo | Ball v0.1 original | Replay |
|---|---:|---:|
| Cuatro rodadas lentas en tres pistas | 29 / 101 | 101 / 101 |
| Rebote en pared | 16 / 16 | 16 / 16 |
| Pelota visible en pista excluida del entrenamiento | 30 / 42 | 40 / 42 |
| Falsos positivos en esa pista (pelota ausente u oculta) | 5 / 67 | 3 / 67 |
| Pelota visible en pistas conocidas | 47 / 50 | 48 / 50 |
| Falsos positivos en pistas conocidas | 1 / 24 | 1 / 24 |

En las cuatro rodadas, dos de la misma pista pasaron de 0/48 aciertos con el modelo original a 48/48 con Replay. El benchmark de 183 fotogramas usa ventanas independientes con el estado del tracker reiniciado. En un drill individual separado, el modelo original encontró 38 de 47 centros visibles y Replay 39, con la mayoría de errores cerca de la suelta de mano o el contacto con la raqueta.

Para posiciones de jugador, un fotograma se considera correcto solo si ambos jugadores están a menos de 0,5 m de su posición de referencia con identidades correctas; las posiciones ausentes cuentan como fallo. No se publican cifras agregadas de esta métrica en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio completo ocupa 0,1 GB, por lo que el conjunto de pesos es ligero y cabe holgadamente en GPUs de consumo.
- GPU recomendadas: no se especifican; el runner de referencia usa ONNX Runtime y puede ejecutarse en CPU.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño del repositorio y el backbone MobileNetV4, aunque no se publican requisitos mínimos.
- Opciones de despliegue: ONNX Runtime (runner de referencia), Core ML (exportaciones individuales) y PyTorch con pesos safetensors para las dos redes nuevas.
- Latencia y throughput: no disponibles. El procesamiento es offline por segmentos, no en tiempo real.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La comparación interna disponible es contra el detector de pelota previo del mismo autor (squash-ball-s v0.1), resumida en la tabla de benchmarks. Otros sistemas de tracking deportivo comerciales o académicos no se mencionan en la información disponible.

## Limitaciones y advertencias

- Es una vista previa de investigación offline; no está pensada para producción ni para inferencia en tiempo real.
- Requiere una cámara fija tras el cristal trasero, vista horizontal, dos jugadores y marcas de suelo visibles.
- El segmento debe tener entre 0,2 y 60 segundos y al menos tres segundos de la misma vista previa; se recomiendan 22 segundos para construir un buen fondo mediano.
- Los cortes de cámara requieren iniciar un segmento nuevo con su propio fondo.
- Los primeros y últimos dos fotogramas carecen de ventana completa de pelota y quedan como huecos.
- Las puntuaciones de decisión no están calibradas.
- Una pelota en vuelo no puede mapearse a 3D con la transformación de suelo.
- El resumen solo compara dos jugadores medidos y reporta por separado las diferencias de distancia de 20 cm o menos.
- Los ejemplos del repositorio contienen solo secuencias de coordenadas; no incluyen grabaciones, fotografías ni identificadores personales.
- No se documentan sesgos específicos ni riesgos de alucinación (no aplicable a un modelo perceptivo), pero sí existe riesgo de falsos positivos y negativos en la detección de pelota, cuantificado en los benchmarks.
- La licencia Apache 2.0 permite uso comercial, pero el estado de investigación y la ausencia de garantías desaconsejan su uso directo en producción sin validación adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/skahessay/squash-replay
- Modelo base de keypoints de pista: https://huggingface.co/skahessay/squash-court-keypoint-s
- Modelo base de pelota: https://huggingface.co/skahessay/squash-ball-s
- Backbone: https://huggingface.co/timm/mobilenetv4_conv_medium.e500_r256_in1k
