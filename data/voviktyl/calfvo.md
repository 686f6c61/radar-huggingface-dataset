# voviktyl/CalfVO

## Resumen

CalfVO es un modelo de odometría visual monocular desarrollado por Vladimir Yugay, Duy-Kien Nguyen, Theo Gevers, Cees G. M. Snoek y Martin R. Oswald (Universidad de Ámsterdam, entre otras instituciones), presentado en el artículo "Monocular Visual Odometry without Calibration or Test-time Optimization". Resuelve la estimación de trayectoria de cámara a partir de vídeo sin calibrar, sin intrínsecos conocidos, sin optimización en tiempo de test, sin bundle adjustment y sin cierre de bucle. Es relevante porque elimina el pipeline clásico de SLAM geométrico y lo sustituye por una única pasada forward a 53 FPS.

Arquitectura transformer que regresa poses relativas de cámara sobre ventanas de imágenes solapadas, con confianzas separadas para rotación y traslación, supervisada únicamente con poses de cámara. Un módulo de agregación ponderado por confianza fusiona las predicciones solapadas en una trayectoria única. La escala se recupera de priors aprendidos, con precisión suficiente para evaluar sin alineamiento con ground truth.

El repositorio contiene dos checkpoints que difieren solo en el encoder de imagen congelado y, por tanto, en licencia: `calfvo_croco.pth` (encoder CroCo v2, CC BY-NC-SA 4.0, no comercial) y `calfvo_dinov2.pth` (encoder DINOv2 ViT-L/14, Apache-2.0, uso comercial permitido). El artículo reporta resultados con el checkpoint CroCo, que es el más fuerte en la mayoría de métricas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer para regresión de poses relativas sobre ventanas de 8 imágenes, con cabezas separadas de rotación y traslación y confianzas por tarea; agregación ponderada por confianza |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventana de 8 fotogramas RGB a 224x224 px |
| Tipos de cuantizacion | no disponible (checkpoints en punto flotante PyTorch) |
| Idiomas soportados | no aplica (modelo de visión, sin entrada de texto) |
| Licencia | mixta por fichero: `calfvo_croco.pth` CC BY-NC-SA 4.0 (no comercial, share-alike); `calfvo_dinov2.pth` Apache-2.0 (uso comercial); código de entrenamiento MIT |
| Formato de pesos | PyTorch `.pth` (state dict sin estado del optimizador) |

## Arquitectura y entrenamiento

CalfVO procesa ventanas de ocho fotogramas RGB a 224x224 y regresa poses relativas de cámara entre fotogramas solapados. El modelo incorpora un encoder de imagen congelado (CroCo v2 o DINOv2 ViT-L/14 según el checkpoint) y un transformer que predice rotación y traslación junto con confianzas independientes para cada una. Un módulo de agregación ponderado por confianza combina las predicciones de ventanas solapadas en una trayectoria global. No hay intrínsecos de cámara en la entrada: el preprocesado recorta al centro cada fotograma hasta su lado más corto y redimensiona, de modo que cualquier relación de aspecto es válida. La escala métrica se recupera de priors aprendidos, lo que permite evaluar trayectorias sin alineamiento con el ground truth.

El entrenamiento usa supervisión exclusivamente con poses de cámara (sin profundidad ni intrínsecos) y mezcla de datos: ScanNet, TartanAir v2, KITTI odometry 00-08 y Virtual KITTI 2 en proporciones 32/36/16/16 %. La evaluación reserva el split de test de ScanNet, TartanAir v1, TUM RGB-D, KITTI 09-10 y EuRoC MAV. Ambos checkpoints corresponden al paso 57000 del mismo schedule y los mismos datos. No se menciona RLHF ni DPO, al no ser un modelo de lenguaje. Innovación destacable: inferencia en una sola pasada a 53 FPS sin optimización en tiempo de test ni cierre de bucle. Los dos checkpoints no son intercambiables: CroCo emite una rejilla de tokens de 14x14 a 224 px y DINOv2 de 16x16, por lo que las tablas posicionales difieren en tamaño.

## Capacidades

- Odometría visual monocular: estimación de trayectoria métrica de cámara a partir de vídeo sin calibrar.
- Predicción de pose relativa (rotación y traslación) entre fotogramas con confianzas separadas por componente.
- Recuperación de escala métrica a partir de priors aprendidos, sin alineamiento con ground truth.
- Funcionamiento sin intrínsecos de cámara ni calibración previa.
- Inferencia en una sola pasada forward, sin bundle adjustment ni cierre de bucle.
- Procesamiento a 53 FPS según el autor.
- Robustez a cualquier relación de aspecto de entrada gracias al recorte central y redimensionado.
- No soporta tool calling, agentes, texto, visión semántica ni audio: es un modelo geométrico específico de odometría.

## Casos de uso

- Robótica móvil y navegación de robots: estimación de trayectoria en tiempo real a 53 FPS a partir de la cámara monocular de un robot, sin necesidad de calibrar intrínsecos ni ejecutar optimización en el dispositivo.
- Drones y UAV: odometría visual para estabilización y localización relativa en entornos donde el GPS no está disponible, aprovechando la ventana de ocho fotogramas y el bajo coste computacional de una sola pasada.
- Reconstrucción 3D y fotogrametría: generación de trayectorias de cámara para alimentar pipelines de estructura desde movimiento, sin el paso previo de calibración de la cámara.
- Vehículos autónomos y ADAS: estimación de movimiento ego a partir de vídeo monocular como señal redundante frente a otros sensores, con evaluación métrica directa gracias a la escala recuperada.
- Realidad aumentada y virtual: seguimiento de cámara en dispositivos con vídeo sin calibrar, donde el recorte central permite usar cualquier resolución o relación de aspecto.
- Procesado offline de vídeo: extracción de trayectorias de cámara de grabaciones existentes (por ejemplo, para análisis de movimiento o estabilización) usando el script `scripts/run_vo_demo.py` con `--stride` para submuestrear clips que se muevan más rápido que unos 30 fps.
- Investigación en SLAM y odometría visual: baseline reproducible sin optimización en tiempo de test para comparar frente a métodos geométricos clásicos.

## Benchmarks y rendimiento

Resultados del autor (paso 57000, mismos datos y schedule). `t_rel` y `r_rel` son el error relativo de pose de `evo` con delta de un fotograma sobre todos los pares, en metros y grados por fotograma. Menor es mejor.

| Conjunto de test | croco t_rel | dinov2 t_rel | croco r_rel | dinov2 r_rel |
|---|---|---|---|---|
| ScanNet (97 seq) | **0.0054** | 0.0061 | **0.1634** | 0.2010 |
| TUM RGB-D (9 seq) | **0.0052** | 0.0054 | **0.3355** | 0.3593 |
| TartanAir v1 (18 seq) | 0.1027 | **0.0919** | **0.2815** | 0.3962 |
| KITTI 09-10 (2 seq) | **0.1620** | 0.1867 | **0.1231** | 0.2141 |
| EuRoC MAV (11 seq) | 0.0207 | **0.0177** | 0.3133 | **0.2584** |

CroCo es mejor en rotación en cuatro de los cinco conjuntos, con una mejora del 7 % al 74 %. En traslación el resultado está repartido y DINOv2 gana en TartanAir y EuRoC. El autor atribuye la ventaja de CroCo en rotación a su preentrenamiento en cross-view completion, una tarea de correspondencia geométrica, frente a las características semánticas de DINOv2. No se han publicado en la información disponible comparaciones numéricas con otros métodos de odometría visual.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El repositorio ocupa 4,2 GB y contiene dos checkpoints completos (encoder congelado incluido), lo que sugiere un tamaño por checkpoint del orden de 1-2 GB en punto flotante.
- GPU recomendadas: no especificadas por el autor. Por el tamaño de los encoders (ViT-L/14) y la ventana de ocho imágenes a 224x224, es razonable esperar que quepa en GPU de consumo, aunque no se confirma en la información disponible.
- GPU de consumo: probablemente viable en tarjetas con suficiente VRAM para un ViT-L/14, pero no confirmado por el autor.
- Opciones de despliegue: PyTorch con los scripts del repositorio (`scripts/run_vo_demo.py`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 53 FPS según el autor, en la GPU de referencia no especificada.
- Nota de despliegue: la primera ejecución descarga tanto el encoder desde su repositorio original como el checkpoint, que después sobrescribe los pesos del encoder.

## Comparativa con modelos similares

No se han publicado en la información disponible comparaciones con otros modelos de odometría visual monocular (por ejemplo, DROID-SLAM, TartanVO o MAC-VO). Los datos disponibles solo permiten comparar los dos checkpoints internos del propio CalfVO, recogidos en la tabla de benchmarks.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| CalfVO (CroCo) | no disponible | ventana de 8 fotogramas | CC BY-NC-SA 4.0 | Hugging Face |
| CalfVO (DINOv2) | no disponible | ventana de 8 fotogramas | Apache-2.0 | Hugging Face |
| Alternativas de odometría visual | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El checkpoint `calfvo_croco.pth` hereda la licencia CC BY-NC-SA 4.0 del encoder CroCo v2 de Naver: prohibido el uso comercial y obligación de compartir igual, pese a que el código de entrenamiento sea MIT.
- Solo `calfvo_dinov2.pth` es apto para uso comercial (Apache-2.0), pero es el más débil en la mayoría de métricas.
- Los checkpoints no son intercambiables entre configuraciones: cargar uno bajo la config del otro lanza un error por el tamaño de las tablas posicionales.
- Los checkpoints no incluyen estado del optimizador: sirven solo para inferencia, no para reanudar entrenamiento.
- Entrenado con fotogramas consecutivos de vídeo a unos 30 fps; para clips con movimiento más rápido hay que submuestrear con `--stride`, lo que puede degradar la estimación si el solapamiento entre ventanas se reduce demasiado.
- Sin cierre de bucle ni bundle adjustment: la deriva acumulada en secuencias largas no se corrige, y la trayectoria global puede desviarse aunque el error relativo por fotograma sea bajo.
- La escala se recupera de priors aprendidos, no de una medición física; la precisión métrica depende de la similitud entre el dominio de test y los datos de entrenamiento (ScanNet, TartanAir, KITTI, Virtual KITTI).
- No se reportan sesgos específicos ni tasas de alucinación, pero al ser un modelo geométrico puro, los fallos se manifiestan como deriva o poses erróneas en escenas fuera de distribución (texturas repetitivas, poca textura, movimiento dinámico).
- No soporta entrada de texto ni instrucciones: no es un modelo de lenguaje y no tiene capacidades multilingües.
- El repositorio ocupa 4,2 GB por contener dos checkpoints completos con encoder incluido, lo que aumenta los requisitos de almacenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/voviktyl/CalfVO
- Página del proyecto: https://vladimiryugay.github.io/calfvo
- Artículo (arXiv): https://arxiv.org/abs/2510.03348
- Código: https://github.com/VladimirYugay/CalfVO
- Licencia del repositorio: https://huggingface.co/voviktyl/CalfVO/blob/main/LICENSE
