# seesaw112233/PrimateFlow-face

## Resumen

PrimateFlow-face es un modelo de deteccion de puntos clave (keypoint detection) para rostros de primates, desarrollado por el usuario seesaw112233 y publicado en Hugging Face el 26 de diciembre de 2026. Deriva del modelo base Ultralytics/YOLO26, una arquitectura YOLO de ultima generacion especializada en deteccion de objetos y puntos clave, y ha sido convertido a formato Core ML para su despliegue en el ecosistema Apple.

El modelo resuelve la estimacion de pose facial en primates, en concreto macacos, un problema relevante para estudios de comportamiento animal, biometria de fauna salvaje y vision por computador aplicada a primatologia. Es relevante ahora porque combina la eficiencia de la familia YOLO26 con un formato optimizado para dispositivos Apple (Core ML), lo que facilita la inferencia en el borde sin depender de GPUs dedicadas.

El repositorio tiene un tamano de 0.1 GB, con 43 descargas y 0 likes en el momento de la consulta. El acceso esta restringido (gated): es necesario aceptar las condiciones en Hugging Face para descargar los pesos. La licencia es AGPL-3.0, lo que impone obligaciones de copyleft sobre el software derivado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26 (Ultralytics), deteccion de puntos clave; pesos convertidos a Core ML |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | cuantizacion para Core ML (precision exacta no disponible) |
| Idiomas soportados | no aplica (modelo de vision; idiomas no disponibles) |
| Licencia | AGPL-3.0 |
| Formato de pesos | Core ML (derivado de Ultralytics/YOLO26) |

## Arquitectura y entrenamiento

El modelo se basa en Ultralytics/YOLO26, la arquitectura YOLO de Ultralytics orientada a deteccion de objetos y puntos clave, y se especializa en la tarea de keypoint detection sobre rostros de primates (macaque) mediante la libreria Ultralytics. Los pesos se exportan a Core ML, lo que indica un objetivo de despliegue en hardware Apple (CPU, GPU o Neural Engine).

No se dispone de informacion sobre el numero de parametros, la composicion del dataset de entrenamiento, el numero de tokens o imagenes de entrenamiento, ni sobre el uso de tecnicas de refinamiento como RLHF o DPO (no aplicables a un detector de vision en ese sentido). Tampoco se documentan innovaciones tecnicas adicionales mas alla de la base YOLO26 y la conversion a Core ML.

## Capacidades

- Deteccion de puntos clave (landmarks) faciales en rostros de primates, en concreto macacos.
- Deteccion de pose facial, apta para estimar orientacion y expresion a partir de los keypoints.
- Inferencia en el borde mediante Core ML, optimizada para dispositivos Apple.
- Entrada de imagenes y salida de coordenadas de puntos clave (pipeline: keypoint-detection).
- No se documentan capacidades de generacion de texto, codigo, matematicas, vision general, tool calling ni agentes.

## Casos de uso

- Investigacion en primatologia: extraer landmarks faciales de fotografias o videos de macacos para analizar expresiones y posturas en estudios de comportamiento, usando la salida de keypoints como datos cuantitativos.
- Biometria de fauna salvaje: identificar y seguir individuos de primates a partir de la geometria facial detectada en camaras trampa, desplegando el modelo en dispositivos Apple en campo.
- Seguimiento de comportamiento en vivo: procesar flujos de video con Core ML en un Mac o iPad para monitorizar orientacion y movimientos faciales de primates en recintos controlados.
- Aplicaciones moviles de observacion: integrar el modelo en una app iOS que detecte y anote rostros de primates en tiempo real sin conexion a la nube, gracias al formato Core ML.
- Etiquetado asistido de datasets: usar el modelo para pre-anotar keypoints faciales en grandes colecciones de imagenes de primates y acelerar la creacion de datasets de entrenamiento.
- Analisis de bienestar animal: detectar cambios en la pose facial de primates como indicador de estres o malestar en entornos de zoologico o laboratorio.
- Vision por computador en el borde: servir como componente de un pipeline de analisis de fauna en dispositivos Apple con requisitos de privacidad y baja latencia, evitando el envio de imagenes a servidores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un modelo YOLO26 convertido a Core ML, el consumo depende de la precision y el tamano del modelo, no documentados.
- GPU recomendadas: no disponible; al estar en formato Core ML, el despliegue natural es en hardware Apple (Apple Silicon, Neural Engine) en lugar de GPUs NVIDIA.
- Cabe en consumer GPU: no disponible; el modelo esta orientado a Core ML, por lo que su ejecucion en GPU NVIDIA requeriria los pesos originales de Ultralytics/YOLO26, no incluidos en esta ficha.
- Opciones de despliegue: Core ML en macOS/iOS (formato publicado); para otros entornos habria que exportar desde el modelo base Ultralytics/YOLO26 con Ultralytics, vLLM no aplica, llama.cpp no aplica, Ollama no aplica, TGI no aplica.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrimateFlow-face | no disponible | no aplica | Keypoint detection en rostros de primates | AGPL-3.0 | Gated en Hugging Face |
| Ultralytics/YOLO26 (base) | no disponible | no aplica | Deteccion de objetos y keypoints general | AGPL-3.0 (segun Ultralytics) | Publico en Ultralytics |
| Otros modelos de keypoint detection para primates | no disponible | no aplica | Keypoint detection | no disponible | no disponible |

No se dispone de datos suficientes para comparar el rendimiento numerico con alternativas concretas.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en rostros de primates (macaque); no es un modelo de proposito general y su rendimiento fuera de ese dominio no esta documentado.
- Riesgo de alucinacion en el sentido de detecciones erroneas (falsos positivos de keypoints) no cuantificado; no hay benchmarks publicados.
- El acceso esta restringido (gated): es obligatorio aceptar las condiciones en Hugging Face antes de descargar los pesos.
- Licencia AGPL-3.0: el uso en produccion o en servicios de red puede obligar a liberar el codigo fuente derivado; revisar las implicaciones antes de uso comercial.
- El formato Core ML limita el despliegue fuera del ecosistema Apple; para otras plataformas habria que partir del modelo base Ultralytics/YOLO26.
- No se documentan sesgos conocidos, limitaciones de idioma (no aplica) ni datos de entrenamiento, lo que dificulta evaluar su robustez.
- Repositorio con muy pocas descargas (43) y 0 likes; madurez y soporte de la comunidad no verificables.

## Enlaces

- Hugging Face: https://huggingface.co/seesaw112233/PrimateFlow-face
- Modelo base: https://huggingface.co/Ultralytics/YOLO26
