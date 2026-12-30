# oasis555/owlv2-ui-base

## Resumen
OWLv2-UI Base es un modelo de deteccion de objetos de vocabulario abierto (zero-shot object detection) especializado en interfaces de usuario, publicado por el usuario oasis555 en Hugging Face como fine-tune de google/owlv2-base-patch16-ensemble. Su funcion es localizar componentes de UI en capturas de pantalla a partir de consultas de texto cortas en ingles, como `table`, `record`, `cell` o `modal dialog`, devolviendo rectangulos con puntuacion en coordenadas de la imagen original.

El modelo resuelve un problema concreto: los detectores genericos de OWLv2 tienen un rendimiento muy bajo sobre elementos de interfaz, mientras que este ajuste sobre datos anotados de Android y web (RICO, WebUI y AMEX) mejora de forma notable la localizacion de componentes. Con 154.966.791 parametros y un repositorio de 0,6 GB, es ligero suficiente para ejecutarse en CPU o en GPU de consumo.

Es relevante ahora para equipos que construyen agentes de automatizacion de interfaz, pipelines de anotacion de maquetas o parsers de capturas: el modelo permite obtener regiones candidatas sin entrenar un detector propio y bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | OWLv2 (detector de objetos open-vocabulary con backbone ViT de patch 16 y cabecera de grounding basada en texto) |
| Parametros totales | 154.966.791 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; la ventana de imagen no se documenta como tokens de contexto) |
| Tipos de cuantizacion | no disponible (no se publican versiones cuantizadas) |
| Idiomas soportados | en (consultas textuales en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura OWLv2 de Google: un codificador de imagen tipo Vision Transformer con parches de 16x16 acoplado a un codificador de texto, con una cabecera que predice cajas y puntuaciones de pertenencia para cada consulta textual. Las consultas se puntuan de forma independiente y el script de ejemplo aplica supresion de no maximos (NMS) por consulta con IoU 0,5, usando una unica vista de fotograma completo; para pantallas anchas el evaluador anade recortes solapados de anchura 1,2 veces la altura de la imagen y despues aplica NMS.

El ajuste fino parte de google/owlv2-base-patch16-ensemble y se entrena con capturas anotadas de Android y web procedentes de RICO, WebUI y AMEX, muestreadas en proporciones del 25 %, 40 % y 35 % respectivamente en la ejecucion final. La version publicada corresponde al checkpoint del paso 10.000 de una ejecucion final de 12.000 pasos, tras varias continuaciones previas. El vocabulario incluido contiene 46 entradas de componentes y 98 entradas de iconos con variantes de prompt; Figma se reservo para evaluacion. No se documenta el numero de imagenes de entrenamiento ni el uso de RLHF o DPO.

## Capacidades
- Deteccion zero-shot de componentes de interfaz a partir de consultas en ingles, devolviendo cajas `[left, top, right, bottom]` en pixeles de la imagen original con su puntuacion.
- Localizacion de elementos estructurales de tablas (`table`, `record`, `cell`).
- Reconocimiento de dialogos y modales (`modal dialog`, `dialog box`), con cierta transferencia entre sinonimos.
- Vocabulario abierto: la consulta se define en tiempo de inferencia, sin reentrenar.
- Consultas multiples puntuadas de forma independiente en una misma imagen.
- Suministro de regiones candidatas para parsers de capturas y para anotacion asistida.
- Capacidad multilingue: no disponible; solo ingles.

## Casos de uso
- Anotacion asistida de conjuntos de datos: generar cajas candidatas para componentes en capturas con consultas del vocabulario (46 componentes y 98 iconos), reduciendo el trabajo manual de etiquetado antes de la revision humana.
- Automatizacion de agentes de interfaz: localizar botones, dialogos y campos por nombre para alimentar un planificador que decida donde hacer clic, con puntuaciones de confianza por region.
- Inspeccion de sistemas de diseno: pasar capturas de maquetas y detectar tablas, modales o filas para comprobar consistencia de layout de forma automatizada.
- Extraccion de datos de tablas en capturas: combinar `table`, `record` y `cell` para segmentar la estructura antes de ejecutar OCR o un parser posterior.
- QA visual en CI de aplicaciones web: ejecutar el modelo sobre capturas de pantalla de regresion y verificar presencia y posicion de componentes criticos sin modelos especificos por pantalla.
- Preprocesado para scraping de interfaces: obtener regiones candidatas de interaccion en capturas de aplicaciones, que despues se pasan a un modelo de vision-lenguaje o a un parser estructural.
- Localizacion con cambio de formulacion: usar sinonimos de un mismo concepto para ampliar la cobertura (con la perdida de precision que se detalla en la seccion de benchmarks).

## Benchmarks y rendimiento
AP50 es la precision media a un umbral de IoU de 0,5 en escala 0-1. AP canonico usa un nombre de vocabulario de entrenamiento por clase; AP de sinonimo lejano promedia primero los prompts lejanos dentro de cada clase y despues entre clases elegibles (prompts con similitud coseno inferior a 0,85 respecto al sintagma de entrenamiento mas cercano segun el codificador de texto original de OWLv2).

| Conjunto de validacion del proyecto | Imagenes | AP50 canonico | AP50 sinonimo lejano | Clases con prompt lejano |
|---|---:|---:|---:|---:|
| WebUI | 511 | 0,518 | 0,255 | 20 |
| RICO | 1.000 | 0,658 | 0,338 | 14 |
| Figma playground | 118 | 0,250 | 0,092 | 8 |
| AMEX | 1.000 | 0,219 | 0,168 | 4 |

Comparativa emparejada sobre las mismas 16 capturas de validacion de RICO (cada 64 entradas de las 1.000, empezando en cero), mismo evaluador, consultas, regla de elegibilidad y configuracion de teselado en CPU:

| Modelo | AP50 canonico | AP50 sinonimo lejano |
|---|---:|---:|
| Google OWLv2-base-patch16-ensemble | 0,125 | 0,076 |
| OWLv2-UI Base | 0,733 | 0,397 |

En este subconjunto solo cuatro clases cumplieron los requisitos para AP de sinonimo lejano. Ejemplos cualitativos de la model card: con la consulta `modal dialog` el modelo obtiene 0,410 y con `dialog box` 0,285 (a umbral 0,30 solo sobrevive la primera), con un IoU de 0,994 frente al dialogo renderizado; con la consulta `table` a umbral 0,25, el modelo base devolvio cero detecciones y este modelo una a 0,256. No se publican resultados en benchmarks generales como COCO, MMLU o HumanEval.

## Requisitos de hardware
- Inferencia en CPU: viable, es el modo por defecto del script `detect.py` incluido en el repositorio.
- GPU: con 154,97 millones de parametros, los pesos en fp32 ocupan aproximadamente 0,62 GB (el repositorio completo mide 0,6 GB), por lo que cabe con holgura en cualquier GPU de consumo, incluidas RTX 4090, RTX 3090 y modelos de gama media con 8 GB o menos de VRAM.
- Aceleracion: se activa con `--device cuda` en el script de ejemplo.
- Opciones de despliegue: `transformers` con PyTorch es el soporte documentado; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (al tratarse de un modelo de vision, esas herramientas no son el camino habitual).
- Latencia y throughput: no disponibles. El repositorio incluye un script de inferencia por lotes de consultas, pero no se publican cifras de latencia ni de imagenes por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / imagen | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OWLv2-UI Base | 154.966.791 | no disponible | AP50 canonico 0,733 en subconjunto RICO de 16 capturas; 0,658 en RICO completo | Apache 2.0 | Hugging Face, 0 descargas, 0 likes en el momento de la consulta |
| google/owlv2-base-patch16-ensemble | no disponible en la informacion proporcionada | no disponible | AP50 canonico 0,125 en el mismo subconjunto RICO | Apache 2.0 (licencia upstream citada por el autor) | Hugging Face (modelo base de Google) |
| Otros detectores open-vocabulary de UI | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Sesgos y cobertura: evaluado y entrenado sobre interfaces mayoritariamente Android y web; el AP50 en AMEX (0,219) y Figma playground (0,250) es bajo frente a RICO (0,658), lo que indica dependencia del dominio.
- Transferencia de formulacion limitada: la AP50 con sinonimos lejanos cae de forma marcada (0,255 frente a 0,518 en WebUI; 0,092 frente a 0,250 en Figma). En el ejemplo de dialogo, el sinonimo queda por debajo del umbral de 0,30.
- Generalizacion a clases no vistas: no evaluada; la model card lo senala expresamente como pendiente de una evaluacion separada.
- Idiomas: solo consultas en ingles; no hay soporte documentado para otros idiomas.
- Umbrales sensibles: la diferencia entre 0,25 y 0,30 cambia el numero de detecciones en los ejemplos, por lo que los umbrales deben calibrarse por dominio.
- Metodologia de evaluacion: los resultados de la tabla principal provienen de divisiones de validacion propias del proyecto y de un conjunto interno fijo de Figma; la comparativa emparejada usa solo 16 imagenes y cuatro clases elegibles, por lo que es un diagnostico, no una medicion robusta.
- Licencia: pesos y codigo de inferencia bajo Apache 2.0, pero los conjuntos de entrenamiento conservan sus propios terminos (la ficha de AMEX indica CC BY 4.0; los terminos de RICO y WebUI no se detallan en la informacion disponible). Verificar antes de uso comercial.
- Repositorio recien creado (29 de diciembre de 2026) con 0 descargas y 0 likes: sin validacion de la comunidad.
- No se documentan cuantizaciones ni versiones optimizadas, ni cifras de latencia para planificacion de produccion.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/oasis555/owlv2-ui-base
- Modelo base: https://huggingface.co/google/owlv2-base-patch16-ensemble
- Repositorio del modelo (archivos incluidos: `detect.py`, `requirements.txt`, `categories.json`, `evaluation/validation.json`, `evaluation/synonym-distance.json`, `evaluation/rico-paired-subset.json`, carpeta `examples/`): https://huggingface.co/oasis555/owlv2-ui-base/tree/main
- Licencia Apache 2.0: https://huggingface.co/oasis555/owlv2-ui-base/blob/main/LICENSE
- Papers y blogs: no disponibles en la informacion proporcionada (la model card cita, sin enlace completo, a Deka et al. por RICO, Wu et al. por WebUI y Chai et al. por AMEX).
