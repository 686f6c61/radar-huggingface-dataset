# SergioJr06/safeguard-ia-ppe-detector

## Resumen

SafeGuard IA es un detector de objetos basado en YOLOv8n (la variante nano de Ultralytics) especializado en la deteccion de equipos de proteccion individual (EPI) en entornos industriales. Lo desarrolla Sergio Eduardo Pereira Fonseca Junior como proyecto de ingenieria informatica, posteriormente ampliado en un proyecto academico de integracion con backend en C#/ASP.NET Core, PostgreSQL y un panel Blazor. El checkpoint publicado es `best.pt`, entrenado con Ultralytics 8.4.30 sobre PyTorch.

El modelo resuelve un problema concreto de seguridad laboral: detectar no solo la presencia de casco, botas, guantes, gafas, mascarilla, chaleco y protectores auditivos, sino tambien la ausencia explicita de cinco de esas categorias (sin casco, sin botas, sin guantes, sin gafas y sin protector auditivo). Esta doble formulacion (presencia y ausencia como clases separadas) es relevante porque permite construir alertas directas sin post-procesado complejo.

Su relevancia practica radica en que es un modelo ligero (YOLOv8n, 640x640) desplegable en hardware modesto, con 13 clases y una licencia AGPL-3.0 que condiciona su uso comercial. Los resultados publicados son metricas agregadas del entrenamiento (mAP@0.50 de 63,66%), no una evaluacion independiente sobre el split de test.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8n (Ultralytics, familia YOLOv8) |
| Parametros totales | no disponible (YOLOv8n estandar, no confirmado en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen 640 x 640) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (etiquetas de clase en portugues) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (`best.pt`, checkpoint Ultralytics) |
| Tarea | Object detection |
| Framework | Ultralytics 8.4.30 / PyTorch |
| Checkpoint base | `yolov8n.pt` |
| Numero de clases | 13 |
| Plataforma de entrenamiento | Kaggle |
| Fecha del checkpoint | 28 de marzo de 2026 |

## Arquitectura y entrenamiento

El modelo es un YOLOv8n, detector de una sola etapa de la familia YOLOv8 de Ultralytics, afinado desde el checkpoint `yolov8n.pt`. La entrada se redimensiona por estirado a 640 x 640. Se configuraron 100 epocas con batch size 32, aunque la model card indica que el numero exacto de epocas completadas no queda establecido por el checkpoint suministrado.

El dataset procede de Roboflow Universe: el proyecto "EPI IA" version 1, con 22.134 imagenes versionadas (incluyendo aumentos) repartidas en 20.175 de entrenamiento, 1.349 de validacion y 610 de test. El inventario original antes de la aumentacion era de 8.684 imagenes procedentes de 13 proyectos de terceros y 35 imagenes subidas por el autor. La aumentacion genera tres salidas por ejemplo de entrenamiento con ajustes de brillo de -25% a +25%, desenfoque gaussiano de hasta 2,5 pixeles y ruido sal y pimienta en hasta el 1,49% de los pixeles.

Un punto tecnico destacable es la auditoria de procedencia del dataset: 7.099 imagenes de proyectos que declaran CC BY 4.0, 650 de dominio publico, 900 de dos fuentes con licencia no verificada y 35 aportadas por el autor. La model card advierte explicitamente de que el dataset combinado no debe describirse como enteramente de dominio publico.

## Capacidades

- Deteccion de objetos en imagenes industriales con 13 clases: bota, capacete (casco), colete (chaleco), luvas (guantes), mascara, oculos (gafas), pessoa (persona), protetores auriculares, y cinco clases de ausencia (sem bota, sem capacete, sem luvas, sem oculos, sem protetor auricular).
- Deteccion explicita de ausencia de EPI para cinco categorias, lo que permite generar alertas de incumplimiento directamente desde la salida del modelo.
- Deteccion de personas como clase auxiliar, util para asociar EPI a individuos.
- Inferencia sobre imagenes de 640 x 640 con el pipeline estandar de Ultralytics.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, tool calling, agentes ni procesamiento de audio.
- No se declara soporte multilingue; las etiquetas estan en portugues.
- No se documentan modos especiales (thinking, vision multimodal, etc.).

## Casos de uso

- Monitorizacion de cumplimiento de EPI en planta: el modelo detecta en cada fotograma la presencia de casco, gafas y chaleco, y las clases "sem capacete" o "sem oculos" permiten disparar alertas sin logica adicional de post-procesado.
- Control de acceso a zonas de riesgo: integrado en un pipeline de camaras, se puede usar para impedir o registrar el paso de personas sin botas o sin guantes antes de entrar en un area restringida.
- Auditoria de seguridad retrospectiva: procesar grabaciones o archivos de imagen almacenados para generar informes de incumplimiento por turno o por zona, aprovechando la clase "pessoa" para contabilizar operarios.
- Integracion en el backend SafeGuard IA Plus: el proyecto academico combina este motor de vision con ASP.NET Core, PostgreSQL y un panel Blazor, de modo que el modelo actua como servicio de inferencia que alimenta la base de datos de incidencias.
- Prototipado en hardware modesto: al ser YOLOv8n y trabajar a 640 x 640, es adecuado para pruebas en portatiles o mini-PC con GPU consumer antes de escalar a un modelo mayor.
- Deteccion de proteccion auditiva en entornos ruidosos: la clase "protetores auriculares" y su ausencia asociada permiten verificar el uso de proteccion auditiva en zonas con ruido.
- Formacion y concienciacion: analizar imagenes de ejemplo para mostrar a los operarios que elementos de EPI faltan en cada caso, usando las clases de ausencia como etiquetas explicativas.

## Benchmarks y rendimiento

Metricas agregadas de deteccion de bounding boxes registradas en el checkpoint de entrenamiento:

| Metrica | Valor |
|---|---:|
| Precision | 65,06% |
| Recall | 61,48% |
| mAP@0.50 | 63,66% |
| mAP@0.50:0.95 | 36,59% |

La model card aclara que se trata de metricas de la ejecucion de entrenamiento/validacion, no de resultados de evaluacion sobre el split de test de 610 imagenes, para el que no se han publicado resultados. No se han publicado comparativas con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentacion. Por la arquitectura YOLOv8n y la entrada de 640 x 640, el modelo es de tamano reducido y cabe en GPUs consumer, aunque no se aportan cifras concretas.
- GPU recomendadas: no especificadas por el autor. Cualquier GPU con soporte CUDA es suficiente para un modelo de la familia YOLOv8n.
- Cabe en GPU consumer: si, al tratarse de la variante nano de YOLOv8; no se detallan modelos concretos.
- Opciones de despliegue: Ultralytics (libreria declarada), PyTorch. No se documentan exportaciones a ONNX, TensorRT, OpenVINO ni formatos GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la informacion disponible. Como referencia de categoria, el modelo pertenece a la familia YOLOv8 de Ultralytics, pero no se aportan datos de modelos alternativos de deteccion de EPI para comparar parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Las metricas publicadas (mAP@0.50 de 63,66%, mAP@0.50:0.95 de 36,59%) son de entrenamiento/validacion; no hay evaluacion sobre el split de test.
- El numero exacto de epocas completadas no esta establecido por el checkpoint.
- El dataset tiene procedencia mixta y no verificada: 900 imagenes de dos fuentes con licencia sin confirmar, y la model card advierte de que el conjunto no debe describirse como enteramente de dominio publico.
- La licencia AGPL-3.0 impone obligaciones de copyleft: el uso en produccion o como servicio en red puede exigir la publicacion del codigo derivado. Es un caveat importante para uso comercial.
- El modelo no contiene clases de ausencia dedicadas para mascarilla ni chaleco; la deteccion de presencia por si sola no establece la ausencia del elemento.
- Las etiquetas de clase estan en portugues, lo que puede requerir mapeo en aplicaciones en otros idiomas.
- El modelo se etiqueta como "experimental" y procede de un proyecto academico, sin evidencia de validacion en produccion.
- No se documentan sesgos conocidos ni riesgos de alucinacion especificos (es un modelo discriminativo de deteccion, no generativo), pero la precision del 65,06% y el recall del 61,48% implican falsos positivos y falsos negativos relevantes en un contexto de seguridad.
- No se especifican requisitos de hardware ni rendimiento en inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SergioJr06/safeguard-ia-ppe-detector
- Proyecto original SafeGuard IA: https://github.com/SergioJr06/SafeGuardIA
- Proyecto academico SafeGuard IA Plus: https://github.com/SergioJr06/SafeGuard_IA_Plus
- Dataset EPI IA (Roboflow, version 1): https://universe.roboflow.com/srgios-workspace-shtzf/epi-ia/dataset/1
- Atribucion del dataset: DATASET_ATTRIBUTION.md (referenciado en la model card del repositorio)
