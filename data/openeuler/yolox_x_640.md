# openEuler/yolox_x_640

## Resumen

YOLOX-X 640 (IB-Robot) es un paquete de despliegue del detector de objetos YOLOX-X de Megvii, adaptado por el proyecto openEuler para su uso como front-end de deteccion de personas dentro de la cadena de percepcion del framework IB-Robot (Intelligence Boom Robot). No se trata de un modelo reentrenado: los pesos son exactamente el checkpoint COCO original de YOLOX-X, redistribuidos junto con un grafo compilado para el acelerador Ascend 310P1. Su funcion es producir cajas delimitadoras de personas que se pasan al modelo `openEuler/pear_parameter_network` para la regresion de parametros humanos 3D expresivos.

El modelo emplea la arquitectura YOLOX, un detector de una etapa (single-stage) con cabecera desacoplada (decoupled head), anclas libres (anchor-free) y asignacion dinamica de etiquetas tipo SimOTA. La variante X es la de mayor capacidad de la familia, con una entrada de 640x640 pixeles. Sobre COCO alcanza 51,1 mAP en validacion y 51,5 mAP en test, segun los datos del autor original.

La relevancia de este paquete es fundamentalmente de despliegue: incluye un modelo OM (Offline Model) compilado con ATC para Ascend 310P1, un manifiesto de inferencia con enrutado de backend y un contrato de preprocesado documentado (letterbox 640 con relleno 114). El grafo exportado termina en la salida cruda de la cabecera, sin decodificacion de rejilla, lo que obliga al consumidor a aplicar el decode y el NMS en host. La licencia es Apache-2.0 tanto para el codigo como para los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOX (detector single-stage, anchor-free, cabecera desacoplada, asignacion SimOTA) |
| Parametros totales | no disponible (checkpoint de 793.463.373 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada 640x640x3) |
| Tipos de cuantizacion | no disponible (se distribuye checkpoint PyTorch float32 y OM compilado para Ascend 310P1) |
| Idiomas soportados | no aplica (deteccion de objetos; clases COCO en ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch `.pth`, ONNX (referencia), OM (Ascend 310P1) |

## Arquitectura y entrenamiento

YOLOX-X es un detector de una etapa que sustituye el enfoque clasico de YOLO por una cabecera desacoplada que separa la prediccion de clase y la de regresion de caja, y que elimina las anclas para predecir directamente sobre puntos de la rejilla. La asignacion de objetivos se realiza mediante SimOTA, una estrategia dinamica que selecciona las muestras positivas segun el coste de la prediccion. La entrada es de 640x640 y la salida de la cabecera se organiza en tres niveles de stride (8, 16 y 32), con 8400 predicciones totales de 85 canales cada una (4 de caja, 1 de objectness y 80 de clase COCO).

El entrenamiento corresponde al checkpoint upstream de Megvii (release `0.1.1rc0`), sin modificaciones: no hay reentrenamiento ni ajuste fino por parte de openEuler. El paquete incluye el codigo fuente de YOLOX en el commit `6880e3999eb5cf83037e1818ee63d589384587bd` (18 de octubre de 2021), verificado byte a byte contra el arbol upstream. La conversion al formato OM se realizo via ONNX con ATC y `--soc_version=Ascend310P1`. La innovacion tecnica del paquete no esta en el modelo sino en el contrato de integracion: salida cruda sin decode, preprocesado letterbox documentado y validacion numerica contra PyTorch y ONNX Runtime en hardware real.

## Capacidades

- Deteccion de objetos en imagenes RGB con entrada fija de 640x640 en formato NCHW float32.
- Deteccion de personas: el consumidor filtra la clase `person` (class_id=0) tras el decode y el NMS.
- Deteccion de las 80 clases COCO en la salida cruda, aunque el uso previsto es solo la clase persona.
- Salida de cajas en coordenadas de imagen original tras aplicar la inversion del letterbox.
- Inferencia en acelerador Ascend 310P1 mediante runtime ACL.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo puramente perceptivo.
- No incluye seguimiento (tracking), propagacion de cajas, re-identificacion ni re-deteccion por calidad; esas funciones son trabajo del runtime y no forman parte del bundle.

## Casos de uso

- Percepcion de interaccion humano-robot (HRI): el modelo detecta personas en el flujo de camara y entrega las cajas al modelo `pear_parameter_network` para estimar parametros 3D del cuerpo. Es su proposito declarado y el escenario validado en el pipeline de IB-Robot.
- Robotica de servicio en el borde: al ejecutarse en Ascend 310P1 con una latencia de etapa de modelo de ~19 ms, encaja en bucles de control a 30 FPS ejecutando la deteccion cada N frames (en la validacion, cada 5 frames).
- Vigilancia y conteo de personas en dispositivos empotrados: el filtrado de la clase `person` tras el NMS permite contar ocupantes en una escena con un coste computacional bajo y sin depender de la nube.
- Sistemas de seguridad laboral: deteccion de presencia humana en zonas de maquinaria o de acceso restringido, usando el mismo contrato de preprocesado y decode documentado.
- Analitica de aforo en retail o transporte: procesamiento de video en el borde con Ascend para estimar ocupacion por fotograma, manteniendo la ultima caja valida en frames sin deteccion.
- Base para pipelines de percepcion multimodal: al ser un detector generico COCO, puede reutilizarse como etapa de deteccion previa en sistemas que necesiten localizar personas antes de un modelo de pose, re-identificacion o analisis de comportamiento.
- Despliegue en infraestructura Huawei Ascend: sirve como referencia de integracion de un modelo YOLOX en formato OM con manifiesto de inferencia versionado (schema v3).

## Benchmarks y rendimiento

Datos de precision del modelo original (checkpoint upstream Megvii, segun la model card):

| Metrica | Valor |
|---|---|
| mAP COCO val | 51,1 |
| mAP COCO test | 51,5 |

Validacion de equivalencia en Ascend 310P1 (PyTorch vs. ONNX Runtime vs. ACL):

| Metrica | Valor |
|---|---|
| Detecciones finales | 4 personas, identicas en los tres backends |
| IoU minimo frente a referencia | 0,998113 |
| Diferencia maxima de score | 0,001894 |
| Diferencia maxima de bbox | 0,225 px |
| Latencia etapa de modelo (media) | ~19,000 ms |
| Latencia etapa de modelo (P95) | ~19,667 ms |
| Latencia etapa de modelo (max) | ~20,064 ms |

No se han publicado en la informacion disponible resultados comparativos con otros detectores en este paquete.

## Requisitos de hardware

- Acelerador objetivo: Ascend 310P1 (el paquete incluye un OM compilado con `--soc_version=Ascend310P1`; `Ascend310P3` no es un target valido para este dispositivo segun la model card).
- VRAM estimada: no disponible para GPU; el checkpoint PyTorch ocupa 793.463.373 bytes (~757 MiB) en float32.
- GPU recomendadas: no especificadas; el despliegue validado es exclusivamente en Ascend 310P1 mediante ACL.
- Cabe en GPU de consumo: no confirmado en la informacion disponible; el modelo PyTorch de ~757 MiB podria ejecutarse en GPUs consumer, pero no se ha validado en ese hardware.
- Opciones de despliegue: runtime unificado de IB-Robot seleccionando el backend `ascend_310p`; el checkpoint `.pth` puede ejecutarse con PyTorch y el ONNX con ONNX Runtime, aunque el paquete solo valida Ascend.
- Latencia: media ~19,000 ms, P95 ~19,667 ms y maximo ~20,064 ms para la etapa de modelo en Ascend 310P1. El preprocesado letterbox, el decode y el NMS son coste adicional en host y deben presupuestarse aparte.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | mAP COCO | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLOX-X 640 (este paquete) | no disponible (checkpoint ~757 MiB) | 640x640 | 51,1 val / 51,5 test | Apache-2.0 | Hugging Face, formato OM para Ascend 310P1 |
| YOLOX-X upstream (Megvii) | no disponible | 640x640 | 51,1 val / 51,5 test | Apache-2.0 | GitHub, checkpoint PyTorch |
| Otros detectores de la familia YOLO | no disponible | variable | no disponible | variable | no disponible |

La comparativa con alternativas concretas no esta disponible en la informacion proporcionada; la unica diferencia verificable frente al YOLOX-X upstream es el empaquetado (OM, manifiesto y contrato de preprocesado), no la precision.

## Limitaciones y advertencias

- La salida del OM es la cabecera cruda sin decode: si el consumidor aplica decode sobre el resultado del OM y ademas usa la ruta PyTorch (que ya decodifica internamente con `decode_in_inference=True`), se produce una doble decodificacion incorrecta.
- El grafo OM no incluye NMS ni filtrado por clase; el consumidor debe aplicar `cxcywh → xyxy`, score = objectness x class_conf, NMS agnostico de clase (conf_thre=0.01, nms_thre=0.65) y quedarse con la clase `person`.
- El letterbox no tiene offset de centrado: las cajas se remapean dividiendo solo por el ratio y recortando al marco; un preprocesado distinto rompe la correspondencia de coordenadas.
- Riesgo de sesgo y alucinacion propio de los detectores COCO: depende de la distribucion del dataset de entrenamiento y puede fallar en condiciones de oclusion, poca luz o personas parcialmente visibles.
- No incluye seguimiento ni propagacion de cajas; en el pipeline validado se mantiene la caja anterior en los frames sin deteccion, lo que puede producir cajas obsoletas.
- La validacion se limita a un clip de 368 frames a 30 FPS con deteccion cada 5 frames; no hay evidencia publicada de rendimiento en otros dominios.
- El target de hardware esta restringido a Ascend 310P1; no se valida en Ascend 310P3 ni en GPUs.
- Licencia Apache-2.0 permisiva para uso comercial, pero los pesos se redistribuyen bajo la licencia Apache-2.0 de Megvii YOLOX; conviene conservar la atribucion y la cita.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica escasa validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/openEuler/yolox_x_640
- Modelo de regresion de parametros humanos 3D: https://huggingface.co/openEuler/pear_parameter_network
- Framework IB-Robot: https://atomgit.com/openeuler/IB_Robot
- Repositorio YOLOX (Megvii): https://github.com/Megvii-BaseDetection/YOLOX
- Pesos originales `yolox_x.pth`: https://github.com/Megvii-BaseDetection/YOLOX/releases/download/0.1.1rc0/yolox_x.pth
- Paper YOLOX: https://arxiv.org/abs/2107.08430
