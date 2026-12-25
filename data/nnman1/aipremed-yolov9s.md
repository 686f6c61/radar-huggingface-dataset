# nnMan1/aipremed-yolov9s

## Resumen

AiPremed YOLOv9-s es un detector de objetos basado en YOLOv9 en su variante small, desarrollado por el usuario nnMan1 y publicado en Hugging Face. Su tarea es localizar celulas anormales en imagenes de citologia cervical (frotis de Papanicolaou), con una unica clase denominada `abnormal`. El modelo se distribuye en dos formatos: pesos PyTorch (`.pt`) para el codigo de entrenamiento e inferencia de YOLOv9, y un export ONNX pensado para la aplicacion web del proyecto AiPremed.

La relevancia del modelo es acotada pero concreta: ofrece un detector especializado en un dominio medico muy especifico, con pesos de aproximadamente 0,1 GB, y una integracion directa mediante una unica descarga de fichero ONNX. No es un modelo de proposito general ni un LLM: es una red convolucional de deteccion de objetos optimizada para una tarea de cribado citologico.

El autor declara explicitamente que el modelo es solo para investigacion y que no constituye un dispositivo medico ni debe usarse para diagnostico. Esa advertencia es central para cualquier evaluacion tecnica del mismo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv9-s (red convolucional de deteccion de objetos en una etapa, con programable gradient information) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (se distribuyen pesos PyTorch `.pt` y ONNX `.onnx` sin cuantizar) |
| Idiomas soportados | no disponible (modelo de vision; no procesa texto) |
| Licencia | GPL-3.0 |
| Formato de pesos | PyTorch (`.pt`) y ONNX (`.onnx`) |

Otros datos del repositorio: tamano aproximado de 0,1 GB, pipeline `object-detection`, una unica clase (`abnormal`), inferencia recomendada sobre imagenes al tamano original sin redimensionar y tamano de imagen de inferencia `imgsz 2176` en el script de deteccion.

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLOv9 small, implementada en el repositorio WongKinYiu/yolov9, sobre la que se construye el codigo del proyecto AiPremed (`train_dual.py`, `val_dual.py`, `detect_dual.py`). Se trata de un detector de una etapa con una sola cabeza de clase, entrenado para localizar celulas anormales en imagenes de citologia cervical. No se han publicado en la informacion disponible datos sobre numero de parametros exactos, FLOPs, composicion detallada del dataset ni tecnicas de aumento de datos.

El entrenamiento se realizo en tres fases secuenciales, cada una partiendo de los pesos de la anterior: HMCHH, despues APC y finalmente Doc. El conjunto Doc es privado e incluye imagenes a 40x, 100x y 200x de aumento, lo que explica la recomendacion de inferir con `imgsz 2176` y sin reescalado. Los datasets de entrenamiento no se publican junto con el modelo. No se menciona el uso de tecnicas de RLHF, DPO ni supervision humana en el proceso, algo por otra parte esperable en un modelo de vision por deteccion.

## Capacidades

- Deteccion de objetos en imagenes de citologia cervical (frotis de Papanicolaou) con una unica clase: `abnormal`.
- Localizacion mediante cajas delimitadoras con puntuacion de confianza; el criterio declarado es que una imagen se considera anormal si al menos una caja tiene confianza igual o superior a 0,2.
- Funcionamiento a tres aumentos distintos (40x, 100x y 200x) segun los datos de entrenamiento empleados en la fase Doc.
- Exportacion a ONNX para integracion en aplicaciones web (la aplicacion AiPremed carga el fichero `aipremed_yolov9s_abnormal_cells.onnx` desde `backend/weights/` mediante la variable `PAP_MODEL_FILE`).
- No soporta generacion de texto, razonamiento, codigo, tool calling, agentes, modo pensamiento ni capacidades multilingues: es exclusivamente un modelo de vision.

## Casos de uso

- Cribado preliminar en investigacion citologica: el detector se aplica sobre imagenes de frotis a 40x, 100x o 200x para obtener cajas de regiones sospechosas y priorizar la revision manual por un citotecnologo o patologo.
- Preprocesado de pipelines de analisis de imagen medica: las cajas de confianza superior a 0,2 permiten recortar regiones de interes para alimentar un segundo modelo de clasificacion o un paso de segmentacion.
- Evaluacion academica de detectores en dominio medico: sirve como punto de partida o linea base para comparar tecnicas de deteccion en citologia cervical con una clase unica.
- Integracion en aplicaciones web de investigacion: el fichero ONNX se carga en el backend del proyecto AiPremed y se invoca por HTTP, sin necesidad de entorno PyTorch completo.
- Automatizacion de anotacion asistida: las detecciones del modelo pueden preetiquetar un conjunto de imagenes para revision y correccion posterior por anotadores, reduciendo el coste de construir datasets propios.
- Monitorizacion de calidad de imagen en laboratorio: ejecutando el modelo sobre lotes de imagenes se puede detectar presencia o ausencia de celulas sospechosas y marcar muestras para revision prioritaria.
- Prototipado de herramientas educativas: el modelo permite ilustrar, en cursos de citologia o ingenieria de IA medica, como un detector YOLOv9 puede localizar hallazgos en imagenes reales de frotis.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor no reporta metricas de precision, recall, mAP, ni comparativas numéricas con otros detectores en la model card.

## Requisitos de hardware

- No se especifican requisitos de VRAM, GPU recomendadas, latencia ni throughput en la informacion disponible.
- Como referencia practica no proporcionada por el autor, un YOLOv9-s en ONNX y a `imgsz 2176` requiere una GPU con memoria suficiente para una imagen de alta resolucion; el dato exacto de VRAM debe medirse en el entorno objetivo.
- Compatible con ejecucion en CPU mediante ONNX Runtime, adecuado para entornos de investigacion sin GPU dedicada, aunque el rendimiento sera menor con imagenes a 2176 px.
- Opciones de despliegue derivadas de los formatos publicados: ONNX Runtime en el backend web de AiPremed y el codigo original WongKinYiu/yolov9 (`detect_dual.py`) con los pesos `.pt`. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de deteccion convolucional.

## Comparativa con modelos similares

No se dispone de comparativas ni de resultados de benchmarks en la informacion proporcionada. La comparacion con otras variantes del proyecto YOLOv9 (s, m, c, e) o con detectores genericamente empleados en citologia como YOLOv8, Faster R-CNN o modelos de segmentacion celular no puede realizarse con datos verificados a partir de la informacion disponible.

## Limitaciones y advertencias

- El propio autor declara que el modelo es solo para investigacion y que no es un dispositivo medico; no debe emplearse para diagnostico.
- Entrenado con un unico conjunto privado (Doc) tras dos fases previas (HMCHH y APC), sin publicacion de los datasets, lo que impide auditar la composicion, los sesgos y la representatividad de las muestras.
- Clase unica (`abnormal`): no distingue subtipos de alteraciones citologicas ni ofrece graduacion de severidad.
- Umbral de decision declarado en 0,2 de confianza, que puede generar falsos positivos en un escenario clinico real; no se reportan curvas precision-recall para elegir un umbral distinto.
- Rendimiento dependiente del aumento de las imagenes: el entrenamiento cubre 40x, 100x y 200x, por lo que imagenes con otras condiciones de captura o tincion pueden degradar la deteccion.
- Requiere inferencia sin redimensionado y con `imgsz 2176`, lo que limita la reutilizacion directa en pipelines que trabajen a resoluciones mucho menores.
- Licencia GPL-3.0: cualquier integracion en producto distribuido arrastra obligaciones de copyleft; para uso comercial conviene revisar la compatibilidad con el resto del stack.
- Sin resultados de benchmarks publicados, no es posible validar externamente la precision del detector.
- Cargar el fichero `.pt` exige el codigo de YOLOv9 por ser un checkpoint serializado con pickle; conviene usar solo pesos de fuente fiable.

## Enlaces

- Hugging Face: https://huggingface.co/nnMan1/aipremed-yolov9s
- Repositorio base YOLOv9: https://github.com/WongKinYiu/yolov9
- No constan otros enlaces (paper, blog, demo o app web) en la informacion proporcionada.
