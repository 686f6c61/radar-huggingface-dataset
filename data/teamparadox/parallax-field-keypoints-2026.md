# TeamParadox/parallax-field-keypoints-2026

## Resumen

Parallax field keypoints (FRC 2026) es un modelo de deteccion de puntos clave (keypoint detection) desarrollado por TeamParadox (FRC Team 2102) para localizar 55 puntos conocidos del campo de competicion FIRST Robotics Competition de la temporada 2026 (REBUILT) en imagenes de retransmision. Concretamente detecta 32 centros de AprilTag, 7 referencias del suelo y 16 esquinas de los hubs, cada uno con una probabilidad de visibilidad asociada. El modelo forma parte de Parallax, el sistema de vision de codigo abierto del equipo para hacer scouting automatico de robots a partir del directo del evento.

La relevancia practica es concreta: a partir de esos puntos, el modulo de calibracion de Parallax resuelve la pose de camara y la lente, de modo que las camaras de un evento nuevo se calibran sin intervencion manual. Esto elimina el trabajo de marcado manual de puntos que normalmente requiere calibrar cada plano de camara en un evento de robotica.

Arquitectura: backbone ConvNeXt-S preentrenado (`convnext_small.fb_in22k_ft_in1k_384`), decodificador FPN hasta stride 4, mapas de calor decodificados con DSNT para posiciones subpixel y una cabeza de visibilidad. Con entrada de 512x1024 produce mapas de calor de 128x256. El entrenamiento se hizo exclusivamente con vistas sinteticas renderizadas en Blender del campo 2026, con aumentacion agresiva de estilo broadcast.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN: ConvNeXt-S (backbone) + FPN decoder a stride 4 + DSNT para subpixel + cabeza de visibilidad |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada 512x1024 px) |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch `.pt`) |
| Idiomas soportados | no aplica (vision; sin capacidades de texto) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (`.pt`), checkpoint `field_keypoints_2026.pt` |

## Arquitectura y entrenamiento

El modelo es una red convolucional de deteccion de keypoints. Usa un backbone ConvNeXt-S inicializado desde pesos ImageNet-22k afinados (`convnext_small.fb_in22k_ft_in1k_384`), un decodificador FPN que lleva la resolucion hasta stride 4 y decodificacion DSNT (Differentiable Spatial to Numerical Transform) para obtener coordenadas subpixel a partir de los mapas de calor. Una cabeza adicional estima la probabilidad de visibilidad de cada uno de los 55 puntos. Con entrada de 512x1024 se generan mapas de calor de 128x256.

El entrenamiento se realizo unicamente con vistas sinteticas del campo 2026 renderizadas en Blender, partiendo de una escena de partido simulada cedida por el equipo FRC 3128. Se aplico aumentacion intensa de estilo broadcast (desenfoque, compresion, recortes y oclusores) para reducir la brecha entre render y video real. Los frames reales no se usaron para entrenar, solo para seleccionar el checkpoint. Los scripts de entrenamiento estan en `scripts/calib_kp/`.

## Capacidades

- Deteccion de 55 keypoints del campo FRC 2026: 32 centros de AprilTag, 7 referencias del suelo y 16 esquinas de hub.
- Estimacion de probabilidad de visibilidad por keypoint, util para descartar puntos ocluidos.
- Localizacion subpixel de puntos mediante decodificacion DSNT.
- Entrada de imagenes de retransmision broadcast (planos principales y de esquina).
- Salida pensada para alimentar un solver de pose de camara e intrinsicos de lente (modulo `web/field/auto_calibrate.py`).
- No soporta tool calling, agentes, generacion de texto, codigo, matematicas, vision general ni audio: es un modelo especializado de vision.

## Casos de uso

- Calibracion automatica de camaras en eventos FRC: dado un frame de la retransmision, el modelo localiza los keypoints y el solver de Parallax calcula pose y lente sin marcado manual, lo que permite procesar un evento nuevo en minutos.
- Scouting automatico de robots: la calibracion obtenida permite proyectar posiciones del campo a la imagen y rastrear robots en el directo, base del sistema Parallax.
- Analisis post-partido de grabaciones: aplicar el modelo a frames de video archivado para reconstruir la geometria de la camara y habilitar analitica espacial (distancias, trayectorias, ocupacion de zonas).
- Deteccion de planos de camara: la visibilidad y el error de reproyeccion permiten clasificar si un plano es principal, de esquina u otra camara, y descartar frames no utilizables.
- Monitorizacion de calidad de retransmision: la probabilidad de visibilidad por keypoint sirve como senal de oclusion, desenfoque o compresion excesiva en un frame concreto.
- Herramientas para equipos y analistas: integracion en pipelines de vision de terceros (respetando AGPL-3.0) para calibrar camaras propias o de eventos regionales con menor infraestructura.

## Benchmarks y rendimiento

Evaluacion sobre frames reales reservados de cinco eventos (2026cur, 2026hop, 2026casnd, 2026cabl, 2026utwv; 28 frames, camaras principal y de esquina):

| Metrica | Mediana |
|---|---|
| Error de keypoint | 12.0 px |
| F1 de visibilidad | 0.90 |
| Pose resuelta | 24/28 frames |
| Error de posicion de camara | 0.41 m |

Sobre los 24 frames reales de otros cuatro eventos usados para seleccionar el checkpoint (2026cascmp, 2026casgv, 2026cass, 2026cc) el error mediano de keypoint es de 1.8 px. El propio autor advierte que la precision varia mucho de un recinto a otro.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. Por el tamano del repo (0.1 GB) y un backbone ConvNeXt-S, la inferencia es ligera y cabe con holgura en GPUs de consumo, pero no hay cifras oficiales.
- GPU recomendadas: no disponibles. Cualquier GPU con soporte CUDA y suficiente memoria para ConvNeXt-S a 512x1024 deberia servir; una RTX 3060 o superior es un punto de partida razonable, sin dato confirmado.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano del modelo y del checkpoint; sin cifra oficial de VRAM.
- Opciones de despliegue: PyTorch nativo mediante `web/students/field_keypoints.py` y `web/field/auto_calibrate.py` del repositorio Parallax. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de vision de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Como referencia cualitativa, el modelo es especifico del dominio FRC 2026 y no equivale a detectores de keypoints genericos (pose humana, facial o de objetos), por lo que una comparativa directa de parametros y rendimiento no esta disponible.

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia |
|---|---|---|---|---|
| Parallax field keypoints 2026 | no disponible | 512x1024 px | 12.0 px error mediano (5 eventos), 1.8 px (4 eventos de seleccion) | AGPL-3.0 |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Entrenado solo con render sintetico: la brecha con video real es el principal riesgo. El error mediano pasa de 1.8 px en los eventos usados para seleccionar el checkpoint a 12.0 px en eventos no vistos, y el autor avisa de variacion grande entre recintos.
- Especifico de la temporada 2026 (REBUILT): los 55 keypoints corresponden a ese campo; no sirve para otras temporadas ni para otros deportes sin reentrenar.
- Depende de la geometria de retransmision broadcast; planos atipicos, oclusiones severas o camaras muy distintas pueden degradar la deteccion.
- Riesgo de falsos positivos en puntos ocluidos: la cabeza de visibilidad mitiga el problema (F1 0.90) pero no lo elimina, y conviene validar la reproyeccion antes de usar la calibracion.
- Licencia AGPL-3.0: uso comercial permitido, pero obliga a liberar el codigo derivado que se distribuya o se ofrezca como servicio en red; revisar implicaciones antes de integrarlo en productos cerrados.
- Sin capacidades de texto, razonamiento ni tool calling: no es un modelo de lenguaje y no debe evaluarse como tal.
- No hay informacion publicada sobre sesgos, cuantizaciones soportadas ni latencias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TeamParadox/parallax-field-keypoints-2026
- Repositorio Parallax (FRC Team 2102): https://github.com/Paradox2102/frc-vision-scorer
- Checkpoint en el repositorio: `data/teacher/models/field_keypoints_2026.pt` (Git LFS)
- Codigo del modelo: `web/students/field_keypoints.py`
- Codigo de calibracion: `web/field/auto_calibrate.py`
- Scripts de entrenamiento: `scripts/calib_kp/`
