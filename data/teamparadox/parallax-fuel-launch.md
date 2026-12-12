# TeamParadox/parallax-fuel-launch

## Resumen

Parallax fuel launch detector es un modelo de visión por computador desarrollado por TeamParadox (equipo FRC 2102, Team Paradox) para detectar acciones de lanzamiento de combustible (FUEL) en retransmisiones de partidos de la competición FIRST Robotics Competition (FRC) de 2026. Se trata de una CNN espaciotemporal pequeña que, a partir de un recorte de 96x96 píxeles sobre 5 fotogramas centrado en un robot, emite un único logit que representa la probabilidad de que ese robot esté lanzando FUEL hacia su objetivo.

El modelo forma parte de Parallax, el sistema de scouting visual open source del equipo, que rastrea a todos los robots del campo a partir del directo del evento y lee los bumpers para identificarlos. El detector de lanzamiento se usa dentro de ese sistema para contar tiros y pases por robot. No es un modelo de lenguaje ni un modelo generativo: es un clasificador binario de acción especializado en un dominio muy concreto.

La relevancia es acotada pero clara dentro de la comunidad de robótica educativa: ofrece un componente reutilizable para analítica automática de partidos FRC 2026, con pesos publicados y código integrado en el repositorio de Parallax. El repositorio de Hugging Face está vacío en el momento de redactar esta ficha (0,0 GB, 0 descargas), por lo que los pesos deben obtenerse desde el repositorio GitHub del proyecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN espaciotemporal (5 fotogramas, entrada de 18 canales 96x96 + 8 escalares) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (ventana temporal de ~0,8 s sobre 5 fotogramas) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de visión, sin entrada de texto) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (`fuel_launch_net.pt`) |

## Arquitectura y entrenamiento

El modelo es una CNN espaciotemporal que procesa un tensor de entrada con 18 canales y resolución 96x96 sobre 5 fotogramas consecutivos, más 8 escalares adicionales. Los canales codifican máscaras amarillas en movimiento, diferencias entre fotogramas, la caja del robot objetivo, las cajas de otros robots y contexto amarillo estático. La entrada se espeja para que todas las trayectorias de lanzamiento asciendan de izquierda a derecha, lo que reduce la variabilidad de la tarea. Los 8 escalares aportan posición en el campo, zona, tamaño de la caja y señales clásicas de tiro o pase. La salida es un único logit, P(launching); la distinción entre tiro y pase se decide aplicando las reglas de 2026 según la zona del robot.

El entrenamiento combina tres fuentes: 2.938 clips de un partido simulado de 2026 renderizado en Blender (proporcionado por el equipo FRC 3128, con verdad exacta de lanzamiento), dos partidos de Curie 2026 etiquetados a mano (qm22 y qm84) y pseudo-etiquetas generadas por Qwen3-VL-32B sobre 923 clips de otros partidos (2026cur, 2026cascmp y 2026cabl). El checkpoint publicado se entrena con ambos partidos etiquetados a mano. Los scripts de entrenamiento y destilación están en `scripts/fuel_launch_train.py` y `scripts/distill_launch_net.py`.

## Capacidades

- Clasificación binaria de lanzamiento de FUEL por robot y por ventana temporal de aproximadamente 0,8 s.
- Detección de tiros y pases a partir de la zona del robot y las reglas de 2026.
- Procesamiento de vídeo de retransmisión (broadcast) de partidos FRC 2026.
- Integración con el pipeline de seguimiento de Parallax, que identifica robots por sus bumpers.
- Conteo agregado de tiros y pases por robot dentro del sistema Parallax.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No procesa texto ni audio; su única modalidad de entrada es vídeo con metadatos escalares.

## Casos de uso

- Scouting automático de partidos FRC 2026: el detector se ejecuta sobre el directo del evento y, combinado con el seguimiento de Parallax, genera estadísticas de tiros y pases por robot sin anotación manual.
- Análisis post-partido de rendimiento ofensivo: a partir de los clips de un partido grabado, se cuenta cuántos lanzamientos hizo cada robot y en qué zonas, útil para preparar estrategias de alianza.
- Alimentación de métricas de scouting en tiempo real: el logit de lanzamiento se puede integrar en paneles de estadísticas durante el evento, con la ventaja de que el modelo es pequeño y rápido sobre recortes de 96x96.
- Etiquetado asistido de nuevos partidos: el detector sirve como preanotador para que analistas humanos revisen y corrijan, reduciendo el coste de generar nuevos conjuntos etiquetados.
- Investigación en detección de acciones deportivas: el modelo y sus scripts de entrenamiento y destilación son un ejemplo reproducible de destilación desde un VLM (Qwen3-VL-32B) hacia una CNN pequeña en un dominio con verdad sintética.
- Reutilización en otras competiciones de robótica con dinámica similar: la arquitectura de entrada (máscaras de color, diferencias de fotogramas, cajas de robots) es adaptable a otros juegos que impliquen lanzar objetos a un objetivo.

## Benchmarks y rendimiento

Evaluación por robot-segundo rastreado (average precision; segundos-robot lanzando entre paréntesis). El checkpoint publicado entrena con ambos partidos etiquetados a mano; los resultados siguientes corresponden a un entrenamiento con uno de ellos retenido:

| Partido retenido | AP de tiro | AP de pase |
|---|---|---|
| 2026cur_qm84 | 0,80 (167) | 0,30 (41) |
| 2026cur_qm22 | 0,78 (97) | sin pases |

El propio autor indica que la detección de tiros es fiable y la de pases todavía no.

## Requisitos de hardware

- VRAM estimada: no disponible; por el tamaño de entrada (18x96x96 sobre 5 fotogramas) y la naturaleza de CNN pequeña, la inferencia cabe holgadamente en cualquier GPU consumer, aunque no se publican cifras.
- GPU recomendadas: no disponible; cualquier GPU con soporte PyTorch y suficiente para un modelo de este tamaño debería servir, incluidas GTX/RTX de gama media.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU consumer moderna; sin cifras oficiales.
- Opciones de despliegue: PyTorch nativo; el modelo se carga mediante `web/field/fuel_launch.py` (configuración `FuelLaunchConfig.net_weights`). No se documentan exportaciones a ONNX, TensorRT ni otros runtimes.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Se trata de un detector de acción específico de un dominio (FRC 2026) sin equivalentes públicos identificados en la información disponible.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Parallax fuel launch detector | no disponible | ventana de 5 fotogramas (~0,8 s) | AP tiro 0,78-0,80; AP pase 0,30 | AGPL-3.0 | pesos en GitHub (LFS); repo HF vacío |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La detección de pases es poco fiable (AP de 0,30 en el único partido con pases evaluados); no debe usarse para métricas de pase en producción sin revisión humana.
- El repositorio de Hugging Face está vacío (0,0 GB) en el momento de la consulta: la descarga mediante `hf_hub_download` puede fallar; los pesos están en el repositorio GitHub de Parallax (`models/fuel_launch_net.pt`, Git LFS).
- El modelo está entrenado específicamente para partidos FRC 2026; su comportamiento fuera de ese dominio (otras temporadas, otras competiciones, otras retransmisiones) no está validado.
- El conjunto de evaluación es muy reducido (dos partidos etiquetados a mano), lo que limita la confianza en la generalización de las métricas.
- Parte del entrenamiento usa pseudo-etiquetas de Qwen3-VL-32B, con el riesgo de sesgo y error que ello implica.
- Licencia AGPL-3.0: el uso en servicios en red obliga a liberar el código derivado bajo la misma licencia; conviene revisar las implicaciones antes de integrarlo en productos comerciales.
- No se documentan sesgos demográficos ni de otro tipo, pero al operar sobre vídeo de retransmisión puede heredar sesgos de las condiciones de grabación (iluminación, ángulos de cámara, oclusiones).
- No hay información sobre cuantizaciones ni sobre latencia, lo que dificulta planificar despliegues con requisitos estrictos de tiempo real.

## Enlaces

- Hugging Face: https://huggingface.co/TeamParadox/parallax-fuel-launch
- Repositorio Parallax (GitHub): https://github.com/Paradox2102/frc-vision-scorer
- Pesos en el repositorio: `models/fuel_launch_net.pt` (Git LFS)
- Código del modelo: `web/field/fuel_launch_net.py` (en el repositorio Parallax)
- Código del detector: `web/field/fuel_launch.py` (en el repositorio Parallax)
- Scripts de entrenamiento: `scripts/fuel_launch_train.py` y `scripts/distill_launch_net.py` (en el repositorio Parallax)
