# spaceHugg/mosquito-yolo11m

## Resumen

`spaceHugg/mosquito-yolo11m` es un modelo de deteccion de objetos basado en la arquitectura YOLO11m (variante mediana de Ultralytics) afinado para la identificacion de mosquitos en imagenes de baja luminosidad. El modelo clasifica y localiza seis categorias taxonomicas: `aegypti`, `albopictus`, `anopheles`, `culex`, `culiseta` y `japonicus/koreicus`. Lo publica el usuario `spaceHugg` en Hugging Face y esta pensado para tareas de vigilancia entomologica y salud publica.

Se trata de un modelo de vision por computador puro, no de un modelo de lenguaje: no genera texto ni procesa lenguaje natural. Su relevancia practica esta en la deteccion automatizada de vectores de enfermedades (dengue, malaria, zika, fiebre del Nilo Occidental) a partir de imagenes capturadas en condiciones de iluminacion adversas, un escenario tipico de trampas de mosquitos con camaras de bajo coste.

La informacion publicada es muy escasa: el repositorio aparece con 0 GB de tamano, sin licencia declarada, sin idiomas y sin pipeline especificado en la ficha de Hugging Face. La model card unicamente indica el procedimiento de carga mediante `ultralytics.YOLO` y la lista de clases.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11m (Ultralytics), detector de objetos de una etapa |
| Parametros totales | no disponible (la variante YOLO11m de Ultralytics ronda los 20 M, pero no confirmado para este checkpoint) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible (checkpoint distribuido en `best.pt`, formato PyTorch nativo) |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | no disponible |
| Formato de pesos | `best.pt` (PyTorch, pesos de Ultralytics) |

## Arquitectura y entrenamiento

La arquitectura corresponde a YOLO11m, la variante de tamano medio de la familia YOLO11 de Ultralytics. Se trata de un detector de una etapa con backbone convolucional, cuello de agregacion de caracteristicas multipatron y cabezales de prediccion densa (cajas delimitadoras y clases por celda). Es una arquitectura puramente convolucional, sin componentes de atencion transformer en el sentido de los modelos generativos.

El modelo esta afinado sobre imagenes de mosquitos en condiciones de baja luminosidad, segun indica la model card. No se especifica el numero de imagenes de entrenamiento, la composicion del dataset, la resolucion de entrada, las epocas, el regimen de aumento de datos ni si se aplicaron tecnicas de destilacion o ajuste fino desde pesos preentrenados de YOLO11m. No hay informacion sobre innovaciones tecnicas adicionales.

## Capacidades

- Deteccion de objetos en imagenes: localiza y clasifica mosquitos en seis categorias taxonomicas (`aegypti`, `albopictus`, `anopheles`, `culex`, `culiseta`, `japonicus/koreicus`).
- Funcionamiento en condiciones de baja luminosidad, segun declara el autor.
- Inferencia sobre imagenes individuales o lotes mediante la API de Ultralytics.
- Integracion en pipelines de vision clasicos (OpenCV, deteccion en video, procesamiento por lotes).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un detector de objetos, no un modelo generativo.
- No dispone de modo de razonamiento ni de procesamiento de audio o texto.

## Casos de uso

- Vigilancia entomologica automatizada: procesar imagenes de trampas de mosquitos con camaras de baja luminosidad para identificar especies presentes y estimar su abundancia relativa, reduciendo el trabajo manual de clasificacion taxonomica.
- Monitorizacion de vectores de enfermedades: detectar `aegypti` y `albopictus` (vectores de dengue, zika y chikungunya) o `anopheles` (vector de malaria) en programas de salud publica, activando alertas cuando se superan umbrales.
- Sistemas de alerta temprana en municipios: desplegar el modelo sobre imagenes de trampas con captura nocturna para generar mapas de riesgo por especie y barrio.
- Investigacion ecologica: analisis masivo de muestras fotograficas recogidas en campo para estudios de distribucion de especies de culicidos.
- Control de calidad en laboratorios de entomologia: preclasificar muestras capturadas antes de la revision por un especialista, acelerando el flujo de trabajo.
- Integracion en dispositivos de borde: al ser una variante media de YOLO, puede ejecutarse en mini-PC o GPUs de consumo junto a la camara de la trampa, permitiendo inferencia local sin enviar imagenes a la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No se proporcionan valores de mAP, precision, recall ni curvas de confusion por clase. Tampoco se especifica el conjunto de validacion empleado ni el desglose de rendimiento por especie.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con exactitud; una variante YOLO11m tipica requiere del orden de 1-2 GB en FP32 y menos de 1 GB en FP16, pero no se confirma para este checkpoint.
- GPU recomendadas: cualquier GPU con soporte CUDA (RTX 3060, RTX 4090, A100, H100) acelera la inferencia; tambien funciona en CPU.
- Cabe en GPU de consumo: si, previsiblemente en practicamente cualquier GPU consumer moderna, aunque el dato no esta confirmado.
- Opciones de despliegue: Ultralytics (Python), exportacion a ONNX, TensorRT, OpenVINO o TFLite mediante las herramientas de Ultralytics; tambien es posible ejecutarlo en CPU con PyTorch.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tarea | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `spaceHugg/mosquito-yolo11m` | Deteccion de mosquitos (6 clases) | no disponible | no aplica | no disponible | Hugging Face |
| YOLO11m (Ultralytics, base) | Deteccion de objetos generica | ~20 M (referencia) | no aplica | AGPL-3.0 / comercial | GitHub, docs |
| YOLOv8m (Ultralytics) | Deteccion de objetos generica | ~25 M (referencia) | no aplica | AGPL-3.0 / comercial | GitHub, docs |
| YOLOv5m (Ultralytics) | Deteccion de objetos generica | ~21 M (referencia) | no aplica | AGPL-3.0 | GitHub |

No se dispone de otros detectores especificos de mosquitos publicados en la informacion proporcionada para una comparacion directa de rendimiento.

## Limitaciones y advertencias

- No se declara licencia: el uso comercial queda en un limbo legal hasta que el autor la especifique. La licencia base de Ultralytics YOLO11 es AGPL-3.0, lo que impone obligaciones de copyleft si se distribuye el modelo o un servicio derivado.
- El repositorio muestra 0 GB de tamano y 0 descargas, lo que sugiere que los pesos podrian no estar efectivamente subidos o que el modelo es de creacion muy reciente. Conviene verificar la disponibilidad de `best.pt` antes de integrarlo.
- No hay informacion sobre el dataset de entrenamiento: se desconoce el numero de imagenes, la procedencia geografica, el balance entre clases y la calidad de las anotaciones. Esto impide evaluar el riesgo de sesgo por especie o por region.
- Riesgo de falsos positivos y negativos en imagenes con mosquitos parcialmente ocluidos, en movimiento o con fondos complejos; no hay metricas publicadas que lo cuantifiquen.
- La especializacion en baja luminosidad puede degradar el rendimiento en imagenes con iluminacion diurna o con fuentes de luz artificial intensa.
- No se especifica la resolucion de entrada ni el umbral de confianza recomendado; habra que ajustarlos empiricamente.
- Al ser un modelo de vision, no debe interpretarse como una herramienta de diagnostico medico ni como sustituto de la identificacion taxonomica por un entomologo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/spaceHugg/mosquito-yolo11m
- Ultralytics YOLO11 (documentacion y pesos base): https://docs.ultralytics.com/models/yolo11/
- Repositorio Ultralytics: https://github.com/ultralytics/ultralytics
