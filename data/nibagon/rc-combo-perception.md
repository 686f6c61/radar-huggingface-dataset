# nibagon/rc-combo-perception

## Resumen

rc-combo-perception es un paquete de pesos orientado a percepcion robotica, publicado por el usuario nibagon en Hugging Face bajo el pipeline `robotics`. No se trata de un modelo de lenguaje generativo, sino de un conjunto de artefactos de vision por computador pensados para alimentar una politica de control denominada Reality Check, implementada en el repositorio `nibagon/starter` sobre las ramas `devin/c64-yolo-mesh` y `devin/c64-yolo-mesh-16de`. El paquete combina tres componentes: un clasificador de pixeles basado en bosque aleatorio para mascaras de partes, un modelo ONNX de mascaras densas emparejadas y un detector YOLO11s-pose afinado para 14 clases de piezas.

El interes del artefacto reside en su caracter modular y en el enfoque "box-first" con refinador de malla proyectada, que sugiere un pipeline de percepcion por etapas: deteccion de cajas, clasificacion densa de partes y refinamiento geometrico. El repositorio ocupa aproximadamente 0,1 GB y esta etiquetado con `reality-check`, lo que indica un uso muy especifico dentro del ecosistema del autor. La licencia AGPL-3.0 impone obligaciones copyleft relevantes para cualquier integracion en producto.

La documentacion publica es minima: no se declaran idiomas soportados, no hay resultados de benchmarks y la model card se limita a describir la procedencia de los pesos. Cualquier evaluacion cuantitativa del rendimiento debera realizarse por parte del integrador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline multi-componente: bosque aleatorio (clasificador de pixeles), modelo ONNX de mascaras densas y detector YOLO11s-pose |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX y pesos nativos del detector) |
| Idiomas soportados | no disponible |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX (`dense_masks_v3/masks.onnx`) y pesos del detector YOLO11s-pose; clasificador en formato de bosque aleatorio |

## Arquitectura y entrenamiento

El paquete agrupa tres artefactos independientes. En primer lugar, `part_masks_v1/` contiene un clasificador de pixeles basado en bosque aleatorio junto con la calibracion de la camara de objetivo, procedente de `Shawn404/realitycheck-policy@97c43f4`. En segundo lugar, `dense_masks_v3/masks.onnx` es un modelo ONNX que genera mascaras densas emparejadas de partes, tambien heredado de esa misma referencia. En tercer lugar, `yolo_pose/` aloja un detector YOLO11s-pose con 14 clases, afinado a partir de `nibagon/rc-modular-perception@806fd58` durante 15 epocas sobre 8.166 renders de las 13 piezas del kit SimReady Hardware, con tareas publicas y aleatorias.

No se especifican en la informacion disponible el numero de tokens de entrenamiento (no aplica al componente de vision), la composicion exacta del dataset mas alla de los renders mencionados, ni si se emplearon tecnicas de RLHF o DPO. La innovacion destacable es el enfoque "box-first lists" con refinador de malla proyectada, que combina deteccion de cajas con refinamiento geometrico mediante proyeccion de malla, un diseno habitual en percepcion robotica para estimacion de pose de objetos conocidos.

## Capacidades

- Deteccion de objetos con estimacion de pose (YOLO11s-pose) sobre 14 clases de piezas del kit SimReady Hardware.
- Segmentacion densa de partes mediante modelo ONNX (`dense_masks_v3/masks.onnx`).
- Clasificacion de pixeles por parte mediante bosque aleatorio (`part_masks_v1/`).
- Calibracion de camara de objetivo incluida en el paquete de mascaras.
- Refinamiento geometrico mediante malla proyectada (enfoque "projected-mesh refiner").
- Integracion con la politica Reality Check del repositorio `nibagon/starter` (ramas `devin/c64-yolo-mesh` y `devin/c64-yolo-mesh-16de`).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni procesamiento de lenguaje natural.

## Casos de uso

- Manipulacion robotica de piezas SimReady Hardware: el detector YOLO11s-pose con 14 clases permite localizar y estimar la pose de cada pieza del kit, alimentando un planificador de agarre.
- Segmentacion de partes para control de calidad: el modelo ONNX de mascaras densas permite aislar cada componente de un ensamblaje renderizado y verificar su presencia y posicion.
- Calibracion de camara en celulas robotizadas: el paquete incluye la calibracion de la camara de objetivo, reutilizable en montajes con la misma configuracion optica.
- Pipeline de percepcion por etapas en entornos simulados: la combinacion c64 + YOLO + refinador de malla encaja en bucles de simulacion a realidad (sim-to-real) donde se requiere deteccion rapida seguida de refinamiento geometrico.
- Clasificacion de pixeles en imagenes de baja resolucion: el bosque aleatorio de `part_masks_v1/` es adecuado para tareas de segmentacion gruesa con recursos computacionales limitados.
- Investigacion en politicas de control visual: al estar montado en `/weights` de forma de solo lectura, sirve como base reproducible para experimentos con la politica Reality Check.
- Entrenamiento de detectores especificos de dominio: el detector afinado sobre 8.166 renders puede servir como inicializacion para nuevos kits de piezas con pocas epocas de ajuste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el detector YOLO11s-pose es un modelo pequeno (variante "s" de la familia YOLO11) y el modelo ONNX de mascaras densas es ligero, por lo que se espera un consumo moderado, aunque no se documenta una cifra concreta.
- GPU recomendadas: no disponible; por el tamano del paquete (0,1 GB) y la naturaleza de los componentes, es probable que funcione en GPU de gama media, pero no se confirma.
- Compatibilidad con GPU de consumo: no confirmada; el detector YOLO11s y el modelo ONNX podrian ejecutarse en GPUs de consumo, pero no hay datos publicados.
- Opciones de despliegue: el formato ONNX sugiere ONNX Runtime; el detector YOLO11s-pose puede desplegarse con Ultralytics o exportarse a TensorRT/ONNX. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a vision).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rc-combo-perception (nibagon) | no disponible | no aplica | no disponible | AGPL-3.0 | Hugging Face |
| YOLO11s-pose (Ultralytics, base) | no disponible | no aplica | no disponible | AGPL-3.0 | Ultralytics |
| Modelos de segmentacion de partes (genericos) | no disponible | no aplica | no disponible | variable | variable |

No se dispone de datos cuantitativos para establecer una comparativa rigurosa con alternativas de la misma categoria. La comparacion con la variante base YOLO11s-pose es pertinente por ser el punto de partida del afinamiento, pero no se publican metricas del proceso de ajuste.

## Limitaciones y advertencias

- Documentacion muy escasa: no se declaran idiomas, benchmarks, ni detalles de entrenamiento mas alla de los renders y las epocas.
- El modelo esta especializado en las 13 piezas del kit SimReady Hardware; su generalizacion a otros objetos no esta validada.
- El detector fue afinado sobre renders sinteticos (8.166 imagenes), lo que puede introducir una brecha sim-to-real no cuantificada.
- La licencia AGPL-3.0 impone obligaciones copyleft: el uso en servicios en red puede requerir la publicacion del codigo fuente derivado, lo que es un caveat importante para produccion comercial.
- No se documentan sesgos, riesgos de alucinacion (no aplica a vision) ni limitaciones de contexto o idioma.
- El paquete depende de la politica Reality Check del repositorio `nibagon/starter`; su uso fuera de ese ecosistema requiere adaptacion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso comunitario ni validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/nibagon/rc-combo-perception
- Repositorio de la politica: https://github.com/nibagon/starter (ramas `devin/c64-yolo-mesh` y `devin/c64-yolo-mesh-16de`)
- Referencia de pesos base: `Shawn404/realitycheck-policy@97c43f4`
- Referencia del detector afinado: `nibagon/rc-modular-perception@806fd58`
