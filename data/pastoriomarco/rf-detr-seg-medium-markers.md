# pastoriomarco/rf-detr-seg-medium-markers

## Resumen

rf-detr-seg-medium-markers es un modelo de segmentacion de instancias basado en RF-DETR-Seg Medium (Roboflow), afinado por pastoriomarco para detectar y segmentar marcadores de colores en pilas desordenadas. Se distribuye como un unico fichero ONNX (0,1 GB) con tres salidas: cajas, logits de clase y logits de mascara. Su proposito es alimentar un pipeline de bin picking robotico: las mascaras se pasan a FoundationPose para estimar la pose 6D de cada marcador.

El modelo resuelve un problema acotado de vision industrial: localizar piezas pequenas y distinguir entre marcador tapado y destapado, con 25 clases (12 colores en version tapada y destapada, mas la tapa suelta). Se entreno exclusivamente con datos sinteticos renderizados en Isaac Sim, lo que permite generar el dataset sin capturas reales, pero limita la validez fuera de simulacion. Es relevante para quien necesite un detector-segmentador ligero, desplegable en ONNX Runtime, dentro de una celula robotica simulada en Isaac Sim.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR-Seg Medium (detector transformer con cabeza de segmentacion de instancias) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada 1 x 3 x 720 x 720) |
| Tipos de cuantizacion | no disponible (se distribuye en float32) |
| Idiomas soportados | no aplica (modelo de imagen) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`rfdetr-seg-medium.onnx`) |

Entrada: tensor `input` de forma 1 x 3 x 720 x 720, RGB, float32 en rango 0 a 1, normalizado con media (0,485, 0,456, 0,406) y desviacion (0,229, 0,224, 0,225). Salidas: `dets` (1 x 200 x 4, cajas centro-x, centro-y, ancho, alto relativas a la imagen), `labels` (1 x 200 x 26, logits de clase; se ignora el indice 25) y `masks` (1 x 200 x 180 x 180, logits de mascara).

## Arquitectura y entrenamiento

RF-DETR-Seg es un detector basado en transformer (familia DETR) con una cabeza que predice una mascara por instancia. El modelo parte de los pesos de RF-DETR-Seg Medium de Roboflow (Apache 2.0) y se afino con la libreria `rfdetr` version 1.12.1 durante 12 epocas a resolucion 720 x 720.

El entrenamiento uso unicamente imagenes renderizadas en Isaac Sim, sin imagenes de camara real. La receta de generacion de datos y entrenamiento esta publicada en el repositorio `sdg_training_custom` del autor. El propio autor advierte de que el proceso no se ha repetido de principio a fin, por lo que un nuevo entrenamiento produce un fichero distinto. No se documenta el numero de imagenes, la composicion del dataset ni si hubo etapas de ajuste adicionales.

## Capacidades

- Segmentacion de instancias: devuelve una mascara por marcador detectado, ademas de la caja delimitadora.
- Clasificacion en 25 clases: marcadores tapados y destapados en 12 colores (amarillo, naranja, rojo, rosa, azul claro, azul, violeta, verde claro, verde oscuro, marron, gris y negro) mas la tapa suelta.
- Deteccion en pilas desordenadas de marcadores (escenario de bin picking).
- Inferencia en ONNX Runtime, sin dependencias de framework de entrenamiento.
- Procesamiento por teselas: para imagenes de 1280 x 720 se recomiendan dos teselas de 720 x 720 con origen en x = 0 y x = 560, con umbral de score 0,5.
- Metadatos `rfdetr_inference` en el fichero ONNX con la lista completa de clases.
- No soporta tool calling, agentes, texto ni capacidades multimodales fuera de imagen.

## Casos de uso

- Bin picking simulado en Isaac Sim: el modelo segmenta los marcadores de una pila y las mascaras se pasan a FoundationPose para estimar la pose 6D de cada pieza antes de planificar la pinza. Es el caso para el que se diseno, documentado en el ejemplo Lite 6 de ManyForge.
- Clasificacion de marcadores por color en linea de montaje simulada: las 25 clases permiten separar marcadores por color y estado (tapado/destapado) en una misma pasada de inferencia.
- Deteccion de tapas sueltas: la clase adicional de tapa permite inventariar elementos residuales en la bandeja junto con los marcadores completos.
- Generacion de datos sinteticos para entrenar otro modelo: el pipeline de Isaac Sim y la receta publicada sirven de plantilla para crear detectores de piezas nuevas con el mismo flujo.
- Validacion de pipelines de percepcion en robotica: al ser un ONNX pequeno y determinista, se puede usar como referencia para comprobar el cableado entre segmentacion, estimacion de pose y control.
- Prototipado de celulas robotica en gemelo digital: integrable en entornos de simulacion donde no hay camara real disponible y se necesita un detector funcional desde el primer dia.
- Benchmark interno de segmentacion de instancias: util como caso de prueba de latencia y precision en ONNX Runtime sobre GPU de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el fichero ONNX ocupa 0,1 GB, por lo que la huella en memoria es pequena y cabe con holgura en cualquier GPU con 4 GB o mas.
- GPU recomendadas: no se especifican; por tamano del modelo es apto para RTX 3060, RTX 4090, A100 o H100, aunque no hay datos de rendimiento por GPU.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU con al menos 4 GB de VRAM.
- Opciones de despliegue: ONNX Runtime (formato nativo del fichero); no se documentan exportaciones a otros runtimes.
- Latencia y throughput estimados: no disponibles.
- Resolucion de entrada: 720 x 720 por tesela; para 1280 x 720 se usan dos teselas con solape (origenes en x = 0 y x = 560) y umbral de score 0,5.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rf-detr-seg-medium-markers | no disponible | 720 x 720 | Segmentacion de instancias (25 clases de marcadores) | Apache 2.0 | Hugging Face (ONNX) |
| RF-DETR-Seg Medium (Roboflow) | no disponible | 720 x 720 | Segmentacion de instancias generica | Apache 2.0 | GitHub de Roboflow |
| Otros detectores-segmentadores DETR | no disponible | variable | Segmentacion de instancias generica | variable | no disponible |

La comparativa se limita al modelo base del que deriva, RF-DETR-Seg Medium de Roboflow, con la misma licencia Apache 2.0; la diferencia es que esta version esta especializada en marcadores mediante fine-tuning y exportada a ONNX. No se dispone de datos de benchmarks para comparar rendimiento con alternativas.

## Limitaciones y advertencias

- Solo probado en simulacion (imagenes de Isaac Sim); no hay validacion sobre imagenes de camara real.
- Puede confundir un marcador tapado con uno destapado y viceversa.
- Conoce unicamente los marcadores de las 25 clases entrenadas; cualquier otra pieza requiere entrenamiento propio.
- El entrenamiento no se ha reproducido de principio a fin, por lo que los resultados no son deterministas entre ejecuciones.
- No se documentan sesgos ni riesgos de alucinacion en el sentido de modelos de lenguaje; el riesgo principal es de falsos positivos o confusiones de clase en condiciones de iluminacion o apilamiento distintas a las de entrenamiento.
- Licencia Apache 2.0, permisiva para uso comercial, tanto en este modelo como en el base de Roboflow.
- Para produccion en robotica real seria necesario validar con datos de camara real y, probablemente, reentrenar con imagenes reales o aumentar la variabilidad sintetica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pastoriomarco/rf-detr-seg-medium-markers
- Ejemplo Lite 6 bin picking (ManyForge): https://github.com/pastoriomarco/manyforge/blob/main/docs/operations/ISAAC_LITE6_PINCOPEN_BIN_PICKING.md
- Receta de datos y entrenamiento: https://github.com/pastoriomarco/sdg_training_custom/tree/main/rf-detr-seg/markers
- Modelo base RF-DETR de Roboflow: https://github.com/roboflow/rf-detr
