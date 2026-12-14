# weikaih/WildTrack3D

## Resumen

WildTrack3D es un modelo de seguimiento y deteccion de objetos en 3D metrico a partir de video, desarrollado por investigadores de la University of Washington, NVIDIA, Cornell University, UNC-Chapel Hill y el Allen Institute for AI. El modelo recibe un video y una caja 2D dibujada sobre un objeto en el primer fotograma donde aparece, y devuelve su mascara y una caja 3D metrica (centro, tamano y rotacion) en cada fotograma, trabajando solo con RGB o con RGB-D cuando hay sensor de profundidad disponible. Los mismos pesos tambien realizan deteccion 3D en una unica imagen a partir de prompts de texto, caja o punto.

La arquitectura combina un tracker SAM 3.1, el modelo de profundidad LingBot-Depth y una cabeza 3D que eleva cada objeto seguido a una caja 3D metrica, con una memoria 3D de 8 fotogramas que mantiene estable la caja durante movimiento y oclusion. El modelo tiene 1.28B parametros en total y se distribuye como checkpoints de aproximadamente 5.13 GB el modelo principal. Es relevante porque aborda el seguimiento 3D metrico "in the wild" (videos de conduccion, egocentricos, robots y escenas naturales) superando claramente a baselines por fotograma, y porque libera tanto los pesos como el dataset WildTrack3D-2M (238K videos).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline hibrido: tracker SAM 3.1 + modelo de profundidad LingBot-Depth + cabeza 3D con memoria de 8 fotogramas |
| Parametros totales | 1.28B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de memoria de 8 fotogramas; fase de contexto largo sobre clips de 16 fotogramas) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, no de lenguaje) |
| Licencia | SAM License (license_name: sam-license) |
| Formato de pesos | Checkpoints PyTorch (`.ckpt`) |

## Arquitectura y entrenamiento

WildTrack3D integra tres componentes: un tracker SAM 3.1 que sigue al objeto a lo largo del video, LingBot-Depth que aporta la geometria de profundidad, y una cabeza 3D que eleva cada objeto seguido a una caja 3D metrica. Una memoria 3D almacena los tokens de caja, apariencia y puntos de los ultimos 8 fotogramas para mantener estable la caja 3D frente a movimiento y oclusion. El modelo completo suma 1.28B parametros.

El entrenamiento es por etapas: primero una etapa de imagen (12 epocas de deteccion 3D en imagen unica, partiendo de SAM 3.1 y LingBot-Depth), despues una etapa de video (8 epocas sobre clips de 8 fotogramas, con inicializacion de la cabeza 3D), y finalmente una etapa de contexto largo (1 epoca sobre clips de 16 fotogramas). El checkpoint liberado `model.ckpt` corresponde a la receta extendida del paper: 8 epocas de la etapa de video en lugar de 4, seguidas de una epoca sobre clips de 16 fotogramas. Se entrena sobre el dataset WildTrack3D-2M, compuesto por 238K videos. No se detalla en la informacion disponible si hubo RLHF, DPO u otras tecnicas de ajuste.

## Capacidades

- Seguimiento 3D metrico de objetos a lo largo de un video a partir de una caja 2D en el primer fotograma.
- Salida de mascara y caja 3D metrica (centro, tamano, rotacion) por fotograma.
- Funcionamiento solo con RGB o con RGB-D cuando se dispone de sensor de profundidad.
- Deteccion 3D en imagen unica con prompts de texto, caja o punto (interfaz de WildDet3D).
- Memoria temporal de 8 fotogramas para robustez ante oclusion y movimiento.
- Uso en dominios "in the wild": conduccion, video egocentrico, robotica y escenas naturales.
- No es un modelo de lenguaje: no ofrece generacion de texto, tool calling ni capacidades multilingues.

## Casos de uso

- Robotica de manipulacion: seguimiento 3D metrico de objetos en video RGB-D para estimar pose y tamano real antes de planificar agarres, aprovechando la memoria temporal de 8 fotogramas frente a oclusiones.
- Conduccion autonoma y analisis de trafico: seguimiento 3D de vehiculos y peatones en video de camara con cajas 2D iniciales, obteniendo cajas 3D metricas por fotograma en escenas de calle.
- Video egocentrico (wearables): seguimiento de manos u objetos manipulados en grabaciones en primera persona, con deteccion 3D estable a lo largo del clip.
- Anotacion automatica de datasets 3D: generar cajas 3D y mascaras pseudoetiquetadas a partir de videos con una unica caja 2D por objeto, acelerando la creacion de datos de entrenamiento.
- Deteccion 3D en imagen unica para inspeccion o inventario: usar prompts de texto ("chair", "mug") para localizar objetos y estimar sus cajas 3D en una sola imagen.
- Realidad aumentada y reconstruccion: obtener cajas 3D metricas por fotograma para anclar contenido virtual o inicializar reconstrucciones de escena.
- Analisis de video en el borde con RGB: funcionar sin sensor de profundidad gracias al modulo LingBot-Depth, reduciendo requisitos de hardware.

## Benchmarks y rendimiento

3D AUC en los 11 benchmarks de video del paper (7 datasets vistos y 4 no vistos, 7.625 videos). Los numeros corresponden al modelo del paper (`weikaih/m-60c00c45b2`).

| Entrada | Modelo | Vistos (7) | No vistos (4) | Todos (11) |
|---|---|---|---|---|
| RGB | SAM 3.1 + WildDet3D (por fotograma) | 10.9 | 25.5 | 16.2 |
| RGB | SAM 3.1 + MoGe-2 lifting | 13.0 | 13.4 | 13.1 |
| RGB | WildTrack3D | 25.4 | 31.3 | 27.5 |
| RGB-D | SAM 3.1 + WildDet3D (por fotograma) | 15.2 | 28.0 | 19.9 |
| RGB-D | SAM 3.1 + depth lifting | 26.6 | 30.5 | 28.0 |
| RGB-D | WildTrack3D | 37.4 | 49.0 | 41.6 |

## Requisitos de hardware

- El modelo tiene 1.28B parametros; el checkpoint principal `model.ckpt` ocupa 5.13 GB en disco. La VRAM estimada para inferencia no esta publicada en la informacion disponible.
- No se especifican GPU recomendadas (A100, H100, RTX 4090, etc.) en la informacion proporcionada.
- Por tamano de pesos, es plausible su ejecucion en GPU consumer de gama alta, pero no hay confirmacion oficial en la model card.
- Opciones de despliegue: el codigo oficial esta en GitHub (`wildtrack3d`, paquete `wilddet3d.tracker`), con carga via `huggingface_hub`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponible. El ejemplo de la model card usa `fps=15.0` como parametro de entrada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (3D AUC, todos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WildTrack3D | 1.28B | Memoria de 8 fotogramas | 27.5 (RGB) / 41.6 (RGB-D) | SAM License | Pesos en HF + codigo en GitHub |
| SAM 3.1 + WildDet3D (por fotograma) | no disponible | Por fotograma | 16.2 (RGB) / 19.9 (RGB-D) | no disponible | Baseline del paper |
| SAM 3.1 + MoGe-2 lifting | no disponible | Por fotograma | 13.1 (RGB) | no disponible | Baseline del paper |
| SAM 3.1 + depth lifting | no disponible | Por fotograma | 28.0 (RGB-D) | no disponible | Baseline del paper |

## Limitaciones y advertencias

- Licencia SAM License: es necesario revisar los terminos del enlace de licencia antes de uso comercial; no es una licencia permisiva estandar.
- Riesgo de alucinacion y errores de estimacion: las cajas 3D dependen de la calidad de la profundidad (LingBot-Depth) y del seguimiento (SAM 3.1); en oclusiones prolongadas o cambios de apariencia puede haber deriva.
- La memoria temporal cubre 8 fotogramas; en clips muy largos o reapariciones tras oclusiones largas la identidad puede perderse.
- Requiere calibracion intrinseca de camara (`K`) para obtener cajas 3D metricas correctas.
- No es un modelo de lenguaje: no soporta generacion de texto, tool calling ni capacidades multilingues.
- Los benchmarks publicados corresponden al modelo del paper (`weikaih/m-60c00c45b2`), no necesariamente al checkpoint `model.ckpt` liberado, que se entreno con una receta extendida.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un lanzamiento reciente con soporte de la comunidad aun por consolidar.

## Enlaces

- Hugging Face: https://huggingface.co/weikaih/WildTrack3D
- Dataset: https://huggingface.co/datasets/weikaih/WildTrack3D-2M
- Paper (arXiv): https://arxiv.org/abs/2612.12963
- HF Paper: https://huggingface.co/papers/2612.12963
- Codigo (GitHub): https://github.com/weikaih04/wildtrack3d
- Project Page: https://weikaih04.github.io/wildtrack3d-page/
- Demo (HF Space): https://huggingface.co/spaces/weikaih/WildTrack3D
- Licencia SAM: https://github.com/facebookresearch/sam3/blob/main/LICENSE
- WildDet3D: https://github.com/allenai/WildDet3D
- LingBot-Depth: https://github.com/Robbyant/lingbot-depth
- Checkpoint del paper: https://huggingface.co/weikaih/m-60c00c45b2
