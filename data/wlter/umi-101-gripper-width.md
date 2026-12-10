# wlter/umi-101-gripper-width

## Resumen

umi-101 gripper width es un modelo de vision ligero desarrollado por wlter (Walter Jansma) que estima la apertura de la pinza del brazo robotico SO-101 a partir de una unica imagen de la camara de muneca. El modelo resuelve un problema concreto de bajo coste: permite prescindir de motor o sensor de posicion en la pinza, ya que la camara deduce la apertura en cada fotograma. Forma parte de umi-101, un pipeline de recogida de datos y politicas de estilo UMI (Universal Manipulation Interface) para el SO-101 con una sola camara USB de muneca.

Tecnicamente es una ResNet-18 con dos salidas: la apertura de la pinza en la escala del propio servo (aproximadamente 1 cerrada y 40 en la maxima apertura visible) y un indicador de si la mordaza movil sale del encuadre. La entrada es un recorte del fotograma de muneca de 1280x720 (x del 20 % al 100 %, y del 47 % al 100 %) redimensionado a 384x144 con normalizacion ImageNet. Los pesos se distribuyen como un state dict de PyTorch de 45 MB bajo licencia Apache 2.0.

Su relevancia es practica para quien replica el stack UMI sobre el SO-101: sustituye un sensor fisico por inferencia visual con un error medio de 0,23 sobre la escala 0-100 en sesiones de brazo no vistas durante el entrenamiento. El modelo esta atado a una geometria concreta de pinza y montaje de camara, por lo que es una pieza de un sistema mayor mas que un modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-18 con dos cabezas de salida (apertura y mordaza fuera de vista) |
| Parametros totales | no disponible (pesos de 45 MB en el repositorio) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision por fotograma) |
| Tipos de cuantizacion | no disponible (state dict en PyTorch, sin variantes GGUF/ONNX publicadas) |
| Idiomas soportados | no aplica (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch state dict (`gripper_width.pt`) |

## Arquitectura y entrenamiento

El modelo es una ResNet-18 convolucional clasica adaptada a regresion: recibe un recorte del fotograma de muneca redimensionado a 384x144 con normalizacion ImageNet y produce dos valores, la apertura de la pinza en la escala del servo y una senal de "mordaza movil fuera de vista". El recorte se define sobre el fotograma original de 1280x720 tomando la region x del 20 % al 100 % e y del 47 % al 100 %, que es donde aparecen los dedos de la pinza en el montaje estandar.

El entrenamiento se realizo sobre tomas grabadas en el propio brazo. Cada fotograma se etiqueta con la lectura del servo de la pinza en ese instante, incluidos los momentos en que los dedos cierran sobre un objeto. Se descartaron los fotogramas con desenfoque por movimiento rapido de la pinza y se reservo cada quinta sesion como conjunto de test. No se documentan en la model card el numero de tokens, el volumen de datos ni el uso de RLHF/DPO, que no aplican a este tipo de modelo.

## Capacidades

- Regresion de apertura de pinza: estima la apertura en la escala del servo (aproximadamente 1 cerrada, 40 en la maxima apertura visible) a partir de una imagen.
- Deteccion de fuera de encuadre: segunda salida que indica si la mordaza movil ha salido del campo de vision; en ese caso la lectura se satura en 40.
- Robustez a cambios de iluminacion y reenfoque: segun la model card, sigue funcionando tras reenfocar la camara y con luz de lampara de tarde o luz de dia.
- Integracion en pipeline: se usa mediante el comando `umi101 width episodes/take01`, que genera `episodes/take01/width.csv`, o cargandolo directamente con `build_model`, `crop` y `read` de `src/umi101/width.py`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues; es un modelo puramente perceptivo de un solo fotograma.

## Casos de uso

- Reconstruccion de la apertura de pinza sin sensor: en una pinza manual (handheld) o en el brazo SO-101 sin motor en la pinza, el modelo deduce la apertura de cada fotograma de la camara de muneca y permite registrar la accion de agarre en las tomas de datos.
- Anotacion automatica de episodios de demostracion: durante la recogida de datos estilo UMI, el comando `umi101 width` recorre un episodio y escribe `width.csv` con la apertura por fotograma, evitando anotacion manual.
- Etiquetado de fuerza de agarre indirecta: al conocer la apertura en cada instante, se puede inferir cuando los dedos cierran sobre un objeto y cuando estan libres, util para segmentar fases de una tarea de manipulacion.
- Teleoperacion de bajo coste: en un montaje handheld sin electronica en la pinza, la camara y este modelo proporcionan la senal de apertura necesaria para mapear la demostracion al robot.
- Validacion de hardware impreso: comprobar que una copia impresa de la pinza y su montaje de camara producen lecturas coherentes (1 cerrada, 40 abierta) antes de usarla en produccion.
- Entrenamiento de politicas que consumen el estado de la pinza: alimentar al modelo de politica del pipeline umi-101 con la apertura estimada como parte de la observacion, sin anadir hardware.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Error en sesiones de brazo no vistas (escala 0-100, media) | 0,23 |
| Prueba de apertura y cierre en pinza handheld | Lee 1,0 cerrada y 40,0 totalmente abierta |
| Tomas handheld realizadas con el modelo | 100 |
| Robustez a reenfoque y cambios de luz | Funciona segun la model card |
| Otra copia impresa de la pinza u otra camara | No probado |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ya que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; una ResNet-18 con entrada 384x144 cabe holgadamente en menos de 1 GB, aunque la model card no publica cifras exactas.
- GPU recomendadas: cualquier GPU consumer moderna (por ejemplo RTX 3060, RTX 4090) es mas que suficiente; tambien puede ejecutarse en CPU para procesamiento por lotes de episodios.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con soporte PyTorch, e incluso en CPU.
- Opciones de despliegue: PyTorch nativo mediante el script `src/umi101/width.py` del repositorio umi-101; no se documentan exportaciones a ONNX, TensorRT, vLLM ni llama.cpp.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La model card no menciona modelos comparables de estimacion de apertura de pinza por vision, y no se dispone de datos de alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Acoplado a hardware concreto: solo funciona con la pinza estandar del SO-101, los dedos y el montaje de camara de la carpeta `hardware/` de umi-101, y la camara USB de muneca estandar de 1280x720. Si los dedos o el montaje difieren, hay que reentrenar con `umi101 width-data` y `umi101 width-train`.
- Sin validacion en otras copias: no se ha probado en otra copia impresa de la pinza ni con otra camara; el rendimiento en esos casos es incierto.
- Saturacion en el limite: por encima de 40 la mordaza movil sale del encuadre y la lectura queda fijada en 40, por lo que no distingue aperturas mayores.
- Dependencia de la iluminacion y el enfoque: aunque la model card reporta robustez, no se cuantifica el error en condiciones adversas ni con desenfoque.
- Sin datos de sesgos, alucinacion o contexto linguistico: no aplican, pero tampoco se documentan fallos sistematicos por tipo de objeto o textura.
- Licencia Apache 2.0: permite uso comercial y modificacion con atribucion; no se documentan restricciones adicionales.
- Caveat para produccion: al ser un modelo de regresion sobre un unico fotograma, no filtra ruido temporal; conviene suavizar las lecturas en el pipeline si se usa como senal de control.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wlter/umi-101-gripper-width
- Repositorio umi-101: https://github.com/walterjansma/umi-101
