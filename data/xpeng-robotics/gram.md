# xpeng-robotics/GRAM

## Resumen

GRAM (Geometric Relational Action Model) es un modelo de vision-language-action (VLA) desarrollado por XPeng Robotics para manipulacion robotica. Resuelve el problema de mapear observaciones visuales y lenguaje natural a acciones motrices ejecutables en un manipulador, incorporando informacion geometrica y relacional explicita en la prediccion de acciones. Se publica bajo el pipeline `robotics` de Hugging Face y esta asociado al preprint arXiv:2612.40603 (2026).

El modelo se distribuye con dos checkpoints diferenciados por paradigma de accion: `gram_geom`, que predice acciones relativas ejecutadas a traves de poses de muneca mediante cinematica inversa (IK), y `gram_official`, que predice posiciones articulares absolutas. El repo ocupa 50,1 GB e incluye ademas tres conjuntos de datos de entrenamiento y videos de ojo derecho para calculo de profundidad estereo.

Su relevancia radica en que separa la prediccion de acciones en un espacio geometrico y relacional, en lugar de limitarse a regresar directamente sobre trayectorias, lo que facilita la generalizacion a espacios de trabajo desplazados (out-of-distribution) en tareas de mesa. No se dispone de informacion sobre arquitectura interna, numero de parametros, contexto ni cuantizaciones en la documentacion publicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) para manipulacion robotica; detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible para el modelo; los datasets derivados se publican bajo CC BY-NC 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La documentacion describe GRAM como un modelo de vision-language-action orientado a manipulacion robotica, con una rama geometrica y relacional que estructura la prediccion de acciones. Se ofrecen dos cabezas o variantes de accion: acciones relativas ejecutadas mediante poses de muneca con cinematica inversa (`gram_geom`) y posiciones articulares absolutas (`gram_official`). No se detallan el backbone visual, el codificador de lenguaje, el numero de capas ni el regimen de entrenamiento (tokens, datos de preentrenamiento, RLHF o DPO).

En cuanto a datos, `gram_geom` se entrena con RoboCasa GR1 mas un conjunto sintetico propio, RoboCasa-Geom-Train, que contiene espacios de trabajo desplazados con 1.000 trayectorias por tarea en 24 tareas. `gram_official` se entrena solo con RoboCasa GR1. Los datasets derivan de PhysicalAI-Robotics-GR00T-Teleop-Sim de NVIDIA y se liberan bajo CC BY-NC 4.0. Los videos de ojo derecho (`RoboCasa-Geom-Train-right`, `RoboCasa-GR1-right`) se emplean unicamente para calcular profundidad estereo.

## Capacidades

- Manipulacion robotica en tareas de mesa (tabletop) con 24 tareas por conjunto de datos.
- Prediccion de acciones relativas en el marco de la muneca, ejecutables mediante IK.
- Prediccion de posiciones articulares absolutas para control directo.
- Condicionamiento por lenguaje natural (vision-language-action).
- Calculo de profundidad estereo a partir de pares de camaras (uso de los videos de ojo derecho).
- Evaluacion especifica en regimen fuera de distribucion con espacios de trabajo desplazados (RoboCasa-Geom).
- Soporte de tool calling, agentes multi-paso, modo thinking, audio y vision general: no disponible en la documentacion.

## Casos de uso

- Manipulacion de mesa en simulacion: ejecutar tareas de RoboCasa GR1 Tabletop con el checkpoint `gram_official` para obtener posiciones articulares absolutas y comparar frente a politicas de referencia.
- Generalizacion a espacios de trabajo desplazados: usar `gram_geom` en escenarios donde la posicion de los objetos varia respecto al entrenamiento, aprovechando el conjunto RoboCasa-Geom-Train con espacios desplazados.
- Control por IK sobre muneca robotica: integrar `gram_geom` en una pila de control que convierta acciones relativas en comandos de cinematica inversa para un brazo GR1 o equivalente.
- Generacion de datos sinteticos de entrenamiento: emplear los archivos de `datasets/RoboCasa-Geom-Train` (1.000 trayectorias por tarea, 24 tareas) como base para entrenar o evaluar otras politicas de manipulacion.
- Investigacion en percepcion estereo: utilizar los videos de ojo derecho (`RoboCasa-Geom-Train-right`, `RoboCasa-GR1-right`) para reproducir el calculo de profundidad estereo que alimenta al modelo.
- Evaluacion out-of-distribution en robotica: emplear la particion estandar y la desplazada de RoboCasa GR1 Tabletop como banco de pruebas comparativo de metodos VLA.
- Reproducibilidad academica: citar y reproducir los resultados del preprint arXiv:2612.40603 con los checkpoints y datasets publicados, una vez completada la subida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que la evaluacion se realizo sobre RoboCasa-Geom (`gram_geom`) y RoboCasa GR1 Tabletop estandar y out-of-distribution (`gram_official`), pero no se incluyen cifras de exito ni comparativas numericas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repo completo ocupa 50,1 GB, pero ese tamano incluye datasets (49 GB, 35 GB y 32 GB declarados) y no refleja el peso de los checkpoints.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no disponible; no se puede determinar sin conocer el numero de parametros.
- Opciones de despliegue: no se documentan servidores de inferencia (vLLM, TGI, Ollama, llama.cpp); la descarga se realiza con `hf download xpeng-robotics/GRAM --include "checkpoints/gram_geom/*" --local-dir .`. El procedimiento de desempaquetado de datasets se describe en el repositorio de codigo, aun no publicado.
- Latencia y throughput: no disponible.
- Nota operativa: la subida del repositorio estaba en curso en el momento de la consulta, por lo que algunos archivos listados pueden no estar disponibles todavia.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GRAM (xpeng-robotics) | VLA para manipulacion | no disponible | no disponible | no disponible (datasets CC BY-NC 4.0) | Hugging Face, subida en curso |
| Modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion suficiente para establecer una comparativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- No se declara licencia del modelo; no puede asumirse uso comercial sin confirmacion del autor.
- Los datasets derivados de PhysicalAI-Robotics-GR00T-Teleop-Sim estan bajo CC BY-NC 4.0, lo que restringe su uso a fines no comerciales.
- El repositorio estaba incompleto en el momento de la consulta ("The upload is still in progress"), por lo que la reproducibilidad inmediata no esta garantizada.
- El codigo de referencia aparece como "coming soon"; el procedimiento de desempaquetado de datasets y de ejecucion depende de ese repositorio.
- No hay informacion publicada sobre sesgos, tasas de alucinacion, cobertura linguistica ni comportamiento fuera de los entornos RoboCasa/GR1 evaluados.
- La evaluacion se limita a simulacion (RoboCasa); no se documenta transferencia a robot real.
- No se especifican requisitos de hardware ni regimen de cuantizacion, lo que dificulta planificar el despliegue en produccion.
- Al tratarse de un modelo de accion robotica, un fallo de prediccion tiene consecuencias fisicas; se requiere validacion en entorno seguro antes de cualquier uso real.

## Enlaces

- Hugging Face: https://huggingface.co/xpeng-robotics/GRAM
- Pagina del proyecto: https://xpeng-robotics.github.io/gram/
- Paper: https://arxiv.org/abs/2612.40603
- Codigo (proximamente): https://github.com/zhongyingji/gram
- Dataset base de NVIDIA: https://huggingface.co/datasets/nvidia/PhysicalAI-Robotics-GR00T-Teleop-Sim
- Licencia CC BY-NC 4.0: https://creativecommons.org/licenses/by-nc/4.0/
