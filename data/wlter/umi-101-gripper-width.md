# wlter/umi-101-gripper-width

## Resumen

umi-101 gripper width es un modelo de vision por computador para robotica que estima la apertura de la pinza de un brazo SO-101 a partir de la imagen de una camara de muneca USB. Lo desarrolla el autor wlter (Walter Jansma) como componente del pipeline umi-101, un sistema de recogida de datos y politicas de estilo UMI para el brazo SO-101 con una unica camara.

El problema que resuelve es concreto: permite usar una pinza portatil sin motor ni sensor de posicion, ya que la camara deduce la apertura en cada fotograma. Esto simplifica la recogida de datos de demostracion para entrenar politicas de manipulacion robotica.

Tecnicamente es una ResNet-18 con dos salidas (apertura y "mandibula movil fuera de vista") que opera sobre un recorte de 384x144 de la imagen de muneca. El repositorio tiene 0 GB declarados y los pesos `gripper_width.pt` ocupan 45 MB. Es relevante ahora por su enfoque minimalista: sustituye hardware de sensorizacion por inferencia visual ligera y de bajo coste computacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-18 con dos salidas (apertura y mandibula fuera de vista) |
| Parametros totales | no disponible (ResNet-18 estandar, ~11,7 M en configuracion clasica, dato no confirmado en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision por fotograma) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch state dict (`gripper_width.pt`, 45 MB) |

Otros datos tecnicos de la model card:

| Parametro | Valor |
|---|---|
| Entrada | Recorte de la imagen de muneca 1280x720 (x de 20% a 100%, y de 47% a 100%), redimensionado a 384x144, normalizacion ImageNet |
| Salida | Apertura en la escala del servo de la pinza: ~1 cerrada, 40 maxima mostrable; por encima de 40 el valor se satura en 40 |
| Libreria | pytorch |
| Pipeline | robotics |

## Arquitectura y entrenamiento

El modelo es una ResNet-18 con dos cabezas de salida: una predice la apertura de la pinza en la escala del servo y otra indica si la mandibula movil ha salido del encuadre. La entrada no es la imagen completa, sino un recorte especifico de la region de los dedos (x de 20% a 100%, y de 47% a 100%) redimensionado a 384x144 con normalizacion ImageNet.

El entrenamiento se realizo con secuencias grabadas en el propio brazo SO-101. Cada fotograma se etiqueta con la lectura del servo de la pinza en ese instante, incluidos los momentos en que los dedos cierran sobre un objeto. Se descartaron los fotogramas con desenfoque por movimiento rapido de la pinza. Se reservo cada quinta sesion como conjunto de test (held-out). No se mencionan tecnicas de RLHF, DPO ni datos externos; es un entrenamiento supervisado puramente de regresion sobre datos propios.

## Capacidades

- Estimacion de la apertura de la pinza SO-101 por fotograma a partir de la camara de muneca.
- Deteccion de caso limite: indica si la mandibula movil esta fuera de vista (salida binaria), saturando la lectura en 40.
- Funciona en pinza portatil, sin motor ni sensor, para recogida de datos manual.
- Robustez declarada frente a reenfoque de camara y cambios de iluminacion (lampara de noche, luz de dia).
- Integracion en el pipeline umi-101 mediante el comando `umi101 width episodes/...`, que genera `width.csv`.
- API programatica: funciones `build_model`, `crop` y `read` en `src/umi101/width.py`.
- No dispone de capacidades de generacion de texto, razonamiento, codigo ni multilingues: es exclusivamente un modelo de vision para una tarea de regresion.

## Casos de uso

- Recogida de datos de demostracion con pinza portatil: sustituye el sensor de posicion del servo por la camara, generando `width.csv` por secuencia para etiquetar automaticamente la apertura durante las demostraciones.
- Entrenamiento de politicas de manipulacion estilo UMI: las lecturas de apertura alimentan el pipeline umi-101 para construir datasets de manipulacion con el brazo SO-101, sin anadir hardware de sensorizacion.
- Etiquetado automatico de objetos agarrados: al registrar la apertura por fotograma se puede reconstruir cuando y cuanto se cierra la pinza sobre un objeto, util para segmentar episodios de agarre.
- Verificacion de calidad de datos: detectar fallos de encuadre o fotogramas donde la mandibula sale de vista (salida binaria) y descartar secuencias incompletas antes de entrenar.
- Reproducibilidad en montajes estandar: en kits SO-101 con soporte de camara de serie y camara USB 1280x720, el modelo lee apertura sin calibracion adicional tras sustituir el sensor motor por inferencia.
- Prototipado de bajo coste en laboratorio: experimentos de imitacion con una sola camara de muneca y pinza sin electronica adicional, reduciendo coste y complejidad del montaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas propias de validacion:

| Metrica | Valor |
|---|---|
| Error medio en sesiones held-out del brazo | 0,23 en escala 0-100 |
| Prueba abrir/cerrar en pinza portatil | Lee 1,0 cerrado y 40 totalmente abierto |
| Uso en produccion | 100 secuencias portatiles |
| Robustez a reenfoque y cambio de luz | Funciona |
| Otro brazo SO-101 u otra camara | No probado |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explicitamente; por tratarse de una ResNet-18 (45 MB de pesos) es viable en CPU y en GPU consumer de gama baja.
- GPU recomendadas: no especificadas; el modelo cabe en cualquier GPU consumer moderna sin problemas por su tamano.
- Cabe en consumer GPU: si, practicamente en cualquier GPU, y tambien en CPU.
- Opciones de despliegue: PyTorch (state dict) y ejecucion via el pipeline umi-101 (`umi101 width episodes/...`); no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La model card no referencia modelos comparables y en la informacion proporcionada no hay alternativas con datos verificables. Se trata de un modelo altamente especifico para la pinza SO-101 y su montaje de camara, sin competidores documentados en la ficha.

## Limitaciones y advertencias

- Solo encaja con esta pinza y este montaje: la pinza SO-101 estandar, su soporte de camara de serie y la camara USB de muneca 1280x720 estandar. Con otra pinza o montaje hay que entrenar un modelo propio con `umi101 width-data` y `umi101 width-train`, que requieren secuencias grabadas en el brazo.
- Error medio de 0,23 en escala 0-100 en sesiones held-out del brazo; puede ser mayor fuera de las condiciones de entrenamiento.
- La salida se satura en 40 cuando la mandibula movil sale de vista: no mide aperturas superiores.
- Se excluyeron del entrenamiento los fotogramas desenfocados por movimiento rapido; el comportamiento en esos casos no esta documentado.
- No probado en otra pinza SO-101 distinta ni con otra camara: riesgo de degradacion si el montaje difiere, incluso minimamente.
- No aplica a tareas de lenguaje ni tiene capacidades generativas; es un regresor de vision de una sola tarea.
- Licencia Apache-2.0: permite uso comercial y modificacion con las obligaciones estandar de atribucion y aviso de cambios; revisar la aplicabilidad en productos donde se redistribuya el modelo.
- No se reportan sesgos ni riesgos de alucinacion propios de LLM (no aplica); el riesgo principal es la extrapolacion a montajes no vistos.

## Enlaces

- Hugging Face: https://huggingface.co/wlter/umi-101-gripper-width
- Repositorio del proyecto umi-101: https://github.com/walterjansma/umi-101
