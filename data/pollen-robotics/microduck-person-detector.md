# pollen-robotics/microduck-person-detector

## Resumen

Microduck person detector es un modelo de deteccion de objetos publicado por Pollen Robotics, el fabricante del robot humanoide de bajo coste Reachy y de la plataforma Microduck. No se trata de un modelo entrenado desde cero ni de un fine-tuning: es el checkpoint preentrenado `yolo11n` de Ultralytics sobre COCO, al que se le ha recortado la rama de clasificacion de la cabeza para dejar unicamente el canal `person`. El resultado es un detector binario de personas con salida `[1, 5, N]` en formato centro-x, centro-y, ancho, alto y score, que encaja con el mismo pipeline que el robot ya usa para su detector de patos.

El objetivo es practico y muy acotado: dar al Microduck la capacidad de localizar personas en la imagen de su camara para comportamientos de interaccion social (seguimiento, proximidad, evitacion). La entrada es una imagen RGB de 320x320 con letterbox, y el modelo se distribuye en tres formatos: `.pt` (checkpoint recortado), `.onnx` (float, formas estaticas, opset 12) y `.rknn` (INT8, cuantizado para la NPU del RK3566 que monta el robot).

Su relevancia es la de un componente de ingenieria robotica listo para produccion en hardware empotrado: cuantizado contra fotogramas reales de la camara del Microduck, conserva el 97% de las detecciones de personas del modelo float en simulador y corre en torno a 22 ms por inferencia en la NPU. Es un ejemplo de reutilizacion de un modelo COCO generico mediante cirugia de la cabeza de salida, sin reentrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11n (Ultralytics), detector de una etapa con cabeza recortada a la clase `person` |
| Parametros totales | no disponible (el backbone corresponde a yolo11n; el recorte afecta solo a la rama de clasificacion) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (vision; entrada fija de 320x320 RGB con letterbox) |
| Tipos de cuantizacion | float32 (ONNX, opset 12, formas estaticas) e INT8 (RKNN para NPU RK3566) |
| Idiomas soportados | no aplica (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | `.pt` (checkpoint recortado), `.onnx` (float), `.rknn` (INT8 para NPU) |

## Arquitectura y entrenamiento

La arquitectura es la de YOLO11n de Ultralytics: un detector de objetos de una sola etapa con backbone convolucional y cuello de agregacion multi-escala, en su variante nano. No hay reentrenamiento ni ajuste fino. La unica modificacion es estructural: se corta la rama de clasificacion de la cabeza para conservar exclusivamente el canal correspondiente a la clase `person` de COCO, de modo que la salida queda en `[1, 5, N]` (cx, cy, w, h, score), identica al layout que espera el detector de patos del robot y que permite reutilizar el mismo codigo de inferencia.

Los pesos derivan del preentrenamiento original de Ultralytics sobre COCO, por lo que los datos de entrenamiento son los de ese dataset, no disponibles en detalle en la informacion proporcionada. La innovacion tecnica relevante no esta en el entrenamiento sino en el despliegue: la version RKNN se cuantiza a INT8 usando fotogramas capturados con la camara del propio Microduck, lo que alinea la calibracion con la distribucion real de entrada del robot y permite conservar el 97% de las detecciones de personas del modelo float en el simulador.

## Capacidades

- Deteccion de personas en imagen RGB: devuelve cajas delimitadoras con score para cada persona presente en el fotograma.
- Entrada fija de 320x320 con letterbox, adecuada para vision de robot de bajo consumo.
- Salida binaria de una sola clase (`person`), en formato `[1, 5, N]` compatible con el pipeline `duck-detect`.
- Inferencia en NPU: el modelo `.rknn` INT8 esta pensado para la NPU del RK3566, con unos 22 ms por inferencia.
- Despliegue en simulador mediante el modelo float ONNX.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es exclusivamente un detector visual.
- No dispone de modo thinking, vision generativa, audio ni ninguna capacidad multimodal mas alla de la deteccion.

## Casos de uso

- Interaccion social del Microduck: el robot localiza personas en su campo de vision para orientarse hacia ellas, mantener distancia de cortesia o iniciar comportamientos de saludo; el modelo esta calibrado con la camara real del robot.
- Seguimiento de persona en robot de sobremesa: con ~22 ms por inferencia en la NPU del RK3566, el detector permite un bucle de seguimiento a decenas de fotogramas por segundo sin cargar la CPU principal.
- Evitacion de colisiones con personas: las cajas y scores permiten definir zonas de seguridad y detener la locomocion cuando una persona entra en el radio proximo.
- Prototipado rapido en simulador: la version ONNX float con formas estaticas se integra directamente en el simulador del Microduck para validar comportamientos antes de desplegar en hardware.
- Demos educativas y de robotica social: al ser un componente pequeno y AGPL, sirve para ensenar pipelines de vision embebida (captura, letterbox, inferencia, post-proceso) en cursos y talleres.
- Deteccion de presencia en aplicaciones de bajo consumo: cualquier dispositivo con RK3566 puede reutilizar el `.rknn` para saber si hay una persona delante, por ejemplo en paneles interactivos o kioscos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato cuantitativo aportado por el autor es que la version INT8 conserva el 97% de las detecciones de personas del modelo float en el simulador, y que la inferencia en NPU tarda aproximadamente 22 ms.

## Requisitos de hardware

- VRAM estimada: no aplica para el despliegue objetivo; el modelo corre en la NPU integrada del RK3566, sin GPU dedicada. La variante ONNX float puede ejecutarse en CPU o GPU convencional con un consumo de memoria muy reducido, aunque no se especifica cifra.
- GPU recomendadas: no disponibles; el destino es la NPU del RK3566. Para pruebas en escritorio, cualquier GPU consumer moderna puede ejecutar el ONNX float con holgura.
- Cabe en GPU consumer: si, la variante ONNX float es un modelo nano de vision de 320x320 y se ejecuta sin problema en GPU de gama baja; no se dispone de cifras de VRAM.
- Opciones de despliegue: runtime RKNN en el robot (NPU RK3566), ONNX Runtime para la variante float, y el pipeline `duck-detect` del repositorio `pollen-robotics/microduck`.
- Latencia y throughput: aproximadamente 22 ms por inferencia en la NPU del RK3566, segun el autor; no se especifica throughput para otras plataformas.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Clases | Licencia | Despliegue |
|---|---|---|---|---|---|
| microduck-person-detector | yolo11n recortado (cifra no disponible) | 320x320 | 1 (`person`) | AGPL-3.0 | RKNN INT8, ONNX float |
| yolo11n (Ultralytics, COCO) | no disponible en la informacion | configurable | 80 | AGPL-3.0 | ONNX, TensorRT, RKNN, etc. |
| Detector de patos de Pollen Robotics (`duck_detector`) | no disponible | no disponible | patos | no disponible en la informacion | mismo pipeline `duck-detect` |

La comparativa se limita al propio modelo base y al detector de patos del mismo ecosistema, porque no se han proporcionado datos de otros detectores de personas comparables. Frente a `yolo11n` completo, este modelo gana en simplicidad de salida y en coste de post-proceso al eliminar 79 clases, pero pierde toda capacidad de detectar objetos distintos de personas.

## Limitaciones y advertencias

- Falsos positivos con Microducks lejanos: el autor advierte que el modelo etiqueta como `person` a otros Microducks a distancia, con scores entre 0,35 y 0,66, porque un pato en movimiento resulta suficientemente humanoide para COCO. A corta distancia no ocurre.
- Si un consumidor ejecuta tambien el detector de patos, debe priorizar la deteccion de pato sobre la de persona para evitar confusiones.
- Modelo de una sola clase: no detecta ningun otro objeto, postura, cara ni atributo de la persona.
- Entrada fija de 320x320: personas muy pequenas o lejanas pueden quedar por debajo del umbral de deteccion; no se dispone de curvas de precision por tamano.
- Al derivar de COCO, hereda los sesgos de representacion y las limitaciones de generalizacion de ese dataset, especialmente en condiciones de iluminacion, oclusion o vestimenta poco frecuentes.
- Riesgo de alucinacion en el sentido de detecciones espurias: objetos con silueta humana pueden generar cajas con score medio; conviene aplicar umbrales de confianza y filtros temporales.
- Licencia AGPL-3.0: el uso en productos o servicios en red puede obligar a liberar el codigo fuente bajo la misma licencia; revisar implicaciones antes de un despliegue comercial cerrado.
- No se han publicado metricas de precision/recall ni evaluacion formal fuera del simulador; la validacion en hardware real depende del integrador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pollen-robotics/microduck-person-detector
- Repositorio del detector (script `scripts/person_onnx.py`): https://github.com/pollen-robotics/duck_detector
- Repositorio del robot (componente `duck-detect`): https://github.com/pollen-robotics/microduck
- Ultralytics YOLO11 (modelo base): https://github.com/ultralytics/ultralytics
