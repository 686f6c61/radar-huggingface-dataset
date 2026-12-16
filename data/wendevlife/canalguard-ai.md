# WenDEVLIFE/canalguard-ai

## Resumen

CanalGuard AI es un paquete de dos detectores de objetos YOLO11n desarrollados por WenDEVLIFE para la inspeccion visual preliminar de canales de drenaje de hormigon abiertos. El primero detecta danos estructurales (grietas y desprendimientos) y el segundo detecta residuos flotantes. El modelo esta pensado para ejecutarse en el dispositivo (Android, via LiteRT/TFLite), de modo que ninguna imagen abandona el telefono.

Se distribuye en formatos TFLite (float32, float16 y dynamic INT8) y ONNX, con un tamano de repositorio de 0,1 GB. La arquitectura base es YOLO11n con entrada de 640x640. Incluye tambien un clasificador de basura experimental (paper_bag, tetra_pak, other) que el propio autor advierte que no es apto para despliegue por sobreajuste a productos concretos.

Su relevancia radica en ser un ejemplo transparente de deteccion en el borde con evaluacion honesta: el autor publica metricas de test, un recuento de falsos positivos en 18 fotos de campo y documenta explicitamente que el detector de danos falla en planos amplios. La licencia AGPL-3.0 condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11n (Ultralytics), deteccion de objetos |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | dynamic INT8, float16, float32 |
| Idiomas soportados | no disponible (modelo de vision) |
| Licencia | AGPL-3.0 |
| Formato de pesos | TFLite, ONNX (opset 17), PyTorch (clasificador) |

## Arquitectura y entrenamiento

Ambos detectores emplean YOLO11n de Ultralytics con resolucion de entrada 640x640. El detector de danos se entreno sobre recortes cerrados de hormigon (clases `damage_0` grieta y `damage_1` desprendimiento), sin negativos a nivel de escena, lo que explica su comportamiento en planos amplios. El detector de residuos se entreno para una unica clase `floater`. No se especifican en la informacion disponible el numero de imagenes, la composicion del dataset ni si se aplico aumento de datos o tecnicas de reentrenamiento especificas.

Las metricas se obtuvieron en particiones de test reservadas con `rect=False`, `conf=0.001` e `iou=0.7`. El autor documenta que la brecha de rendimiento entre ambos modelos (residuos mucho mas fuerte que danos) es una propiedad de las tareas: las grietas son de bajo contraste y con bordes ambiguos, mientras que los residuos flotantes destacan claramente sobre el agua.

## Capacidades

- Deteccion de grietas y desprendimientos en superficies de hormigon (`damage_0`, `damage_1`).
- Deteccion de residuos flotantes en agua (`floater`).
- Inferencia en el dispositivo en Android mediante LiteRT/TFLite, sin envio de imagenes a servidores.
- Exportacion a ONNX (FP32, opset 17) para integracion en pipelines de servidor o escritorio.
- Clasificador de etapa 2 experimental (paper_bag, tetra_pak, other) para recortes devueltos por el detector de residuos, no apto para produccion.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingues, al tratarse de un modelo de vision.

## Casos de uso

- Inspeccion ciudadana de canales en Android: la aplicacion captura una foto del canal y ejecuta el detector TFLite en el dispositivo, mostrando cajas sobre residuos o danos sin conexion a red, gracias a los 2,77 MiB del modelo INT8.
- Triaje preliminar de residuos flotantes: el detector de residuos (mAP50 0,9133 en test) sirve para marcar acumulaciones de basura en canales urbanos antes de enviar a un operario, siempre que la foto encuadre la superficie del agua.
- Monitorizacion de infraestructura con dron o camara fija: el ONNX FP32 puede integrarse en un pipeline de servidor que procese lotes de imagenes de canales y genere alertas cuando aparezcan detecciones por encima de un umbral de confianza.
- Aplicacion movil de bajo consumo: el modelo float16 (5,10 MiB) o INT8 (2,77 MiB) permite inferencia en telefonos de gama media sin GPU dedicada, con latencias de decenas de milisegundos por imagen segun el dispositivo.
- Investigacion en deteccion de danos estructurales: el repositorio sirve como caso de estudio de generalizacion fallida en planos amplios, util para disenar protocolos de captura (el autor enlaza `docs/PHOTO_CAPTURE.md` y `docs/CLASS_CAPTURE.md`).
- Clasificacion auxiliar de residuos en recortes: el clasificador experimental puede usarse en entornos controlados para etiquetar recortes de paper_bag, tetra_pak u other, siempre que se conozcan sus limitaciones de sobreajuste.
- Validacion de pipelines de exportacion: los archivos ONNX y las tres variantes TFLite permiten verificar la paridad de predicciones entre formatos (el autor reporto coincidencia en 24 recortes de paridad).

## Benchmarks y rendimiento

| Modelo | Clases | Test mAP50 | Test mAP50-95 |
|---|---|---|---|
| Damage (`damage-yolo11n-640-20261203`) | `damage_0` (grieta), `damage_1` (desprendimiento) | 0,5432 | 0,3253 |
| Waste (`waste-yolo11n-640-20261207`) | `floater` | 0,9133 | 0,6447 |

AP50 por clase en test del detector de danos: `damage_0` 0,4544; `damage_1` 0,6319.

Comprobacion de campo sobre 18 fotos amplias de Davao City (juicios visuales, no exactitud formal):

| Metrica | Waste | Damage |
|---|---|---|
| Fotos con deteccion | 11 de 18 | 18 de 18 |
| Correctas | 6 | 0 |
| Falsas | 6 | 16 |
| Inciertas | 6 | 2 |

El autor advierte que estas 18 fotos son planos amplios, no el encuadre previsto (llenar el marco con la superficie del canal), y que no hay benchmark anotado en este dominio.

## Requisitos de hardware

- VRAM estimada: no aplica en el dispositivo; los modelos TFLite ocupan entre 2,77 MiB (INT8) y 10,08 MiB (FP32) de almacenamiento, con huella de memoria de inferencia del orden de decenas de MB segun runtime.
- GPU recomendadas: no se especifican; el despliegue previsto es en Android con LiteRT (CPU, GPU o NPU del telefono). En servidor, cualquier GPU o CPU es suficiente para YOLO11n a 640x640.
- Cabe en GPU de consumo: si, con margen amplio (YOLO11n es un modelo de borde); no se publican requisitos concretos.
- Opciones de despliegue: LiteRT/TFLite en Android (recomendado INT8), ONNX Runtime en servidor/escritorio, Ultralytics/PyTorch para el clasificador experimental.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CanalGuard AI (damage) | no disponible (YOLO11n) | no aplica | mAP50 0,5432 en test | AGPL-3.0 | Hugging Face |
| CanalGuard AI (waste) | no disponible (YOLO11n) | no aplica | mAP50 0,9133 en test | AGPL-3.0 | Hugging Face |
| YOLO11n generico (Ultralytics) | no disponible | no aplica | depende del dataset | AGPL-3.0 / comercial | Ultralytics |
| Otros detectores de grietas en hormigon | no disponible | no aplica | no disponible | variable | variable |

No se dispone de datos publicados de modelos comparables especificos de inspeccion de canales en la informacion proporcionada.

## Limitaciones y advertencias

- Herramienta de inspeccion preliminar unicamente: no certifica seguridad estructural, no ve defectos ocultos o sumergidos y no prescribe reparaciones. "Nada detectado" no significa que el canal sea seguro.
- El detector de danos no produjo ninguna deteccion correcta en las 18 fotos amplias de campo; fue entrenado con recortes cerrados y carece de negativos a nivel de escena, por lo que dispara sobre vegetacion, agua y bordes.
- El detector de residuos subcuenta y produce aproximadamente un falso positivo de cada tres detecciones en las fotos de campo revisadas.
- El clasificador de basura es experimental y no debe desplegarse: su exactitud de 1,000 en test refleja reconocimiento de productos concretos, no de clases; con clases no vistas, el 44% se rechazo como `other` a confianza 0,72.
- Licencia AGPL-3.0: cualquier uso comercial o distribucion de derivados exige cumplir las obligaciones de copyleft de la licencia.
- No hay benchmark anotado en el dominio; las cifras de campo son juicios visuales, no anotaciones de un inspector.
- No se documentan sesgos de genero, raza u otros, ni idiomas, por ser un modelo de vision.

## Enlaces

- Hugging Face: https://huggingface.co/WenDEVLIFE/canalguard-ai
- Repositorio del proyecto (referenciado en la model card, ruta `reports/local_canal_generalization.md` y `docs/PHOTO_CAPTURE.md`): no disponible como URL en la informacion proporcionada.
- Ultralytics YOLO11: no disponible como URL en la informacion proporcionada.
- LiteRT / TFLite: no disponible como URL en la informacion proporcionada.
