# shadow-cann/hispark-modelzoo-yolov8s-world

## Resumen

Yolov8s-World es un modelo de deteccion de objetos de vocabulario abierto (open-vocabulary) desarrollado por Ultralytics sobre la arquitectura YOLO-World. Permite detectar categorias arbitrarias descritas en texto sin reentrenamiento especifico, combinando preentrenamiento vision-lenguaje con un detector YOLOv8 pequeño (variante "s"). El repositorio analizado, `shadow-cann/hispark-modelzoo-yolov8s-world`, es un espejo del portal de desarrolladores de HiSilicon con artefactos compilados (formato `.om`) listos para ejecutarse en aceleradores NPU de HiSilicon bajo OpenHarmony y Linux.

El modelo resuelve el problema de la deteccion de clases no vistas durante el entrenamiento, algo relevante en entornos embebidos donde no es viable reentrenar por cada caso de uso. Con 12,746 millones de parametros (12,746 M), una resolucion de entrada de 640x640 y 34,636 GFLOPs de coste computacional, esta pensado para despliegue en placas Hi3403V100 (SVP_NNN y NNN) y Hi3516CV610. Su relevancia ahora radica en que ofrece inferencia de deteccion abierta en hardware NPU de bajo consumo, aunque los artefactos publicados tienen restricciones de uso claras: solo para evaluacion y aprendizaje, requiriendo licencia comercial del autor original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector de objetos YOLO-World (YOLOv8s-World) con preentrenamiento vision-lenguaje para vocabulario abierto |
| Parametros totales | 12,746 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision; entrada 640x640) |
| Tipos de cuantizacion | A8W8 y FP16 en los artefactos compilados `.om` |
| Idiomas soportados | zh (segun la model card); las consultas de vocabulario abierto dependen del codificador de texto |
| Licencia | No disponible en la ficha; la model card indica uso solo educativo y requiere contactar al autor para uso comercial (referencia: licencia de Ultralytics) |
| Formato de pesos | Compilado `.om` para NPU HiSilicon (no se distribuyen pesos PyTorch en este repo); framework de origen PyTorch |
| Entrada | 640x640 |
| Calculo (FLOPs) | 34,636 GFLOPs |
| Sistemas operativos soportados | OpenHarmony, Linux |
| Hardware objetivo | Hi3403V100 SVP_NNN, Hi3403V100 NNN, Hi3516CV610 |
| Tamano del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

YOLOv8s-World se basa en la arquitectura YOLO-World de Ultralytics, que extiende el detector YOLOv8 con capacidades de vocabulario abierto mediante preentrenamiento vision-lenguaje. En lugar de clasificar solo contra un conjunto fijo de clases, el modelo alinea regiones de imagen con representaciones textuales, permitiendo consultar categorias definidas en tiempo de inferencia. La variante "s" (small) reduce parametros y coste computacional para escenarios embebidos: 12,746 M de parametros y 34,636 GFLOPs a 640x640.

No se dispone de informacion detallada sobre el dataset de entrenamiento, numero de tokens de texto, composicion de datos, ni si se aplicaron tecnicas de RLHF o DPO (no aplicables a un detector de vision). Los artefactos disponibles en este repositorio han sido compilados para NPU HiSilicon en precisiones A8W8 (Hi3403V100 SVP_NNN y Hi3516CV610 SVPNN) y FP16 (Hi3403V100 NNN), lo que implica cuantizacion y optimizacion especifica para el acelerador, no una innovacion de arquitectura sobre el modelo original de Ultralytics.

## Capacidades

- Deteccion de objetos de vocabulario abierto: identifica categorias arbitrarias definidas mediante texto sin reentrenar.
- Deteccion en tiempo real: orientada a inferencia de baja latencia en NPU HiSilicon.
- Entrada de imagen fija 640x640.
- Ejecucion en aceleradores NPU de HiSilicon (Hi3403V100 y Hi3516CV610) bajo OpenHarmony y Linux.
- No dispone de generacion de texto, razonamiento, codigo ni matematicas (es un modelo de vision puro).
- No dispone de tool calling ni capacidades de agentes.
- No dispone de capacidades de audio.
- Soporte multilingue: no disponible; la model card declara unicamente zh y la comprension de texto descrito dependera del codificador de texto del modelo original.

## Casos de uso

- Vigilancia en dispositivos embebidos: desplegar el modelo `.om` en una placa Hi3516CV610 para detectar intrusiones o presencia de objetos definidos por texto (por ejemplo "persona" o "vehiculo") sin reentrenar, gracias al enfoque de vocabulario abierto.
- Inspeccion industrial en el borde: usar Hi3403V100 SVP_NNN con cuantizacion A8W8 para detectar defectos o componentes cuyas categorias se definen dinamicamente, reduciendo el coste de anotacion y reentrenamiento.
- Robots y sistemas de vision en OpenHarmony: integrar el artefacto `.om` en dispositivos OpenHarmony para reconocimiento de objetos en tiempo real con bajo consumo energetico.
- Analisis de imagenes en camaras IP: ejecutar la variante FP16 en Hi3403V100 NNN para tareas de conteo y localizacion de objetos en flujos de video.
- Evaluacion y prototipado academico: el modelo se distribuye explicitamente para uso educativo, adecuado para experimentar con deteccion de vocabulario abierto en hardware NPU.
- Filtrado y seleccion de imagenes en pipelines de datos: consultar categorias personalizadas para etiquetar o filtrar grandes conjuntos de imagenes de forma automatica antes de un entrenamiento supervisado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo declarado: Hi3403V100 (SVP_NNN y NNN) y Hi3516CV610.
- Precision y cuantizacion: A8W8 para Hi3403V100 SVP_NNN y Hi3516CV610 SVPNN; FP16 para Hi3403V100 NNN.
- VRAM/memoria estimada para inferencia: no disponible en la informacion proporcionada (dependera del acelerador NPU y del formato `.om`).
- Compatibilidad con GPU consumer (RTX 4090, etc.): no disponible; los artefactos publicados son compilados para NPU HiSilicon y no se incluyen pesos PyTorch originales en este repositorio.
- Opciones de despliegue: ejecucion de artefactos `.om` sobre NPU HiSilicon bajo OpenHarmony y Linux; no se documentan despliegues con vLLM, llama.cpp, Ollama o TGI (no aplicables a este tipo de modelo de vision).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Tamano del repositorio: 0,2 GB, lo que acota el espacio de almacenamiento necesario para los artefactos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/Entrada | Enfoque | Licencia | Disponibilidad en este repo |
|---|---|---|---|---|---|
| YOLOv8s-World (este) | 12,746 M | 640x640 | Vocabulario abierto, NPU HiSilicon | Restringida (solo evaluacion; comercial requiere contacto) | `.om` para NPU HiSilicon |
| YOLOv8s (Ultralytics) | no disponible | 640x640 | Deteccion supervisada de clases fijas | AGPL/Ultralytics | No disponible |
| YOLO-World (Ultralytics, variantes mayores) | no disponible | no disponible | Vocabulario abierto | Ultralytics | No disponible |
| OWL-ViT | no disponible | no disponible | Deteccion open-vocabulary basada en transformer vision-lenguaje | no disponible | No disponible |

Nota: los datos de los modelos alternativos no estan presentes en la informacion proporcionada y se marcan como no disponibles.

## Limitaciones y advertencias

- Restriccion de licencia: la model card indica que los artefactos son solo para aprendizaje y evaluacion; su integracion en productos comerciales requiere contactar con el autor original para obtener licencia. La licencia no figura explicitamente en los metadatos de la ficha.
- Uso comercial bloqueado por defecto: los nombres de fichero incluyen la advertencia de que el uso comercial requiere autorizacion.
- Idioma: solo se declara zh; el comportamiento con consultas en otros idiomas no esta garantizado en esta distribucion.
- Alcance funcional limitado: es un detector de vision; no genera texto ni razona, por lo que no debe evaluarse como modelo de lenguaje.
- Riesgo de alucinacion en deteccion: los modelos de vocabulario abierto pueden producir detecciones erroneas ante categorias ambiguas o no representadas; no se documenta calibracion de umbrales en la informacion disponible.
- Dependencia de hardware especifico: los artefactos `.om` solo son ejecutables en NPU HiSilicon declaradas; no hay pesos portables a GPU o CPU en este repositorio.
- Espejo no oficial: el repositorio es un espejo del portal de HiSilicon y la propiedad de los ficheros sigue el mapeo del portal, no se garantiza soporte ni mantenimiento activo (0 descargas registradas).
- Sesgos: no disponibles en la informacion proporcionada; al ser un modelo de vision preentrenado con datos no documentados aqui, no es posible evaluar sesgos de dominio o demograficos.

## Enlaces

- Hugging Face: https://huggingface.co/shadow-cann/hispark-modelzoo-yolov8s-world
- Portal card: https://gitbubble.github.io/hisilicon-developer-portal-mirror/model-detail.html?id=lojpi0agv000
- Repositorio upstream (Hispark modelzoo): https://gitcode.com/Hispark/modelzoo/tree/master/samples/samples_GPL/built-in/yolov8s-world
- Referencia de licencia (Ultralytics): https://github.com/ultralytics/ultralytics/blob/master/LICENSE
