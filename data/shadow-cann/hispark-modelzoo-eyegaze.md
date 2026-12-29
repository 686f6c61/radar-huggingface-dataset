# shadow-cann/hispark-modelzoo-eyegaze

## Resumen

EyeGaze es un modelo ligero de estimación de la mirada (eye gaze estimation) basado en la columna vertebral MobileOne S0 y entrenado con el conjunto de datos Gaze360. A partir de una imagen facial preprocesada, el modelo predice el ángulo horizontal (yaw), el ángulo de elevación (pitch) y un vector de dirección tridimensional de la mirada. Su propósito es servir como componente de visión por computador en aplicaciones de interacción persona-máquina y análisis de atención.

El modelo se publica como parte del catálogo de modelos HiSpark de HiSilicon, orientado a despliegue en NPU del chip Hi3516CV610 bajo OpenHarmony y Linux. Con 1,238 M de parámetros y 2,254 GFLOPs de carga computacional por inferencia sobre una entrada de 1×3×448×448, su interés radica en la eficiencia: es un modelo de tamaño muy reducido pensado para ejecutarse en hardware embebido de bajo consumo, no en GPUs de servidor.

El repositorio, alojado en `shadow-cann/hispark-modelzoo-eyegaze`, no contiene pesos en formato PyTorch ni safetensors: incluye únicamente un modelo compilado `.om` en precisión A8W8 cuantizada. La model card indica explícitamente que el modelo es solo para fines de aprendizaje (仅供学习), lo que condiciona su uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MobileOne S0 (CNN ligera de visión), con cabeza de regresión para yaw, pitch y vector 3D |
| Parametros totales | 1,238 M (1,238 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión; entrada 1×3×448×448) |
| Tipos de cuantizacion | A8W8 (entrada y pesos en int8); modelo compilado `.om` |
| Idiomas soportados | No aplica (visión); la documentación está en chino (zh) |
| Licencia | No disponible en la ficha del repositorio; referencia upstream: licencia del repositorio `yakhyo/gaze-estimation` |
| Formato de pesos | Modelo compilado `.om` (Ascend/HiSilicon NPU); no hay safetensors ni GGUF |
| Framework | PyTorch (fuente); despliegue mediante SVPNN `.om` |
| Entrada | 1×3×448×448 RGB |
| Carga computacional | 2,254 GFLOPs |
| Hardware objetivo | Hi3516CV610 (NPU HiSilicon) |
| Sistema operativo soportado | Linux (OpenHarmony en la etiqueta del repositorio) |
| Salidas | Yaw, pitch y vector de dirección 3D |

## Arquitectura y entrenamiento

EyeGaze emplea MobileOne S0, una red convolucional diseñada para inferencia de baja latencia en dispositivos móviles y embebidos mediante bloques reparametrizables (structural re-parameterization): en entrenamiento se usan ramas paralelas que se fusionan en una sola convolución en inferencia, reduciendo el coste computacional sin pérdida de precisión. Sobre esa columna vertebral se añade una cabeza de regresión que estima la orientación de la mirada en forma de ángulos yaw y pitch, además de un vector unitario 3D.

El entrenamiento se realizó sobre el conjunto de datos Gaze360, un benchmark de estimación de mirada en exteriores con anotaciones de dirección y ángulo. La model card no detalla el número de tokens (no aplica), el número de imágenes, la composición exacta del dataset ni si se aplicaron etapas de ajuste fino con RLHF o DPO. Tampoco se documentan innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Estimación de orientación de la mirada: predicción de yaw (ángulo horizontal), pitch (ángulo vertical) y vector de dirección 3D a partir de una imagen facial preprocesada.
- Procesamiento de imagen fija RGB de 448×448 píxeles, con recorte/alineación facial previa.
- Inferencia sobre NPU HiSilicon Hi3516CV610 mediante modelo compilado en int8 (A8W8).
- Integración en aplicaciones de visión por computador bajo Linux/OpenHarmony.
- No soporta generación de texto, razonamiento, código, matemáticas, tool calling, uso de agentes ni capacidades multilingües: es un modelo de regresión visual puro.

## Casos de uso

- Interacción persona-máquina en dispositivos embebidos: el modelo puede seguir la mirada del usuario en un panel o interfaz para activar controles sin contacto, aprovechando su tamaño (1,238 M) y su coste de 2,254 GFLOPs, compatible con NPU de bajo consumo.
- Análisis de atención en estudios de experiencia de usuario: registrar la dirección de la mirada en grabaciones para medir zonas de interés, ya que la salida yaw/pitch permite agregar métricas de fijación por fotograma.
- Sistemas de asistencia para personas con movilidad reducida: control de cursor o selección de opciones mediante la mirada en un dispositivo con NPU Hi3516CV610 y sistema OpenHarmony.
- Detección de distracción del conductor o del operario: computar yaw y pitch en tiempo real sobre imágenes de cámara para alertar cuando la mirada se aparta de la tarea, usando el modelo en el propio dispositivo sin enviar vídeo a la nube.
- Publicidad y analítica de audiencias: clasificar la atención hacia pantallas o carteles en instalaciones físicas con hardware barato, agregando las direcciones de mirada para estimar mapas de interés.
- Investigación sobre estimación de mirada: servir como referencia ligera y reproducible en experimentos de comparación frente a modelos más pesados, dado que su huella de 1,238 M permite experimentar en hardware modesto.
- Prototipado de robots sociales o kioscos interactivos: integrar la mirada detectada en el bucle de control de un agente conversacional o animatrónico para orientar la atención del sistema hacia el usuario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente aporta las métricas estructurales del modelo (1,238 M de parámetros, 2,254 GFLOPs, entrada 1×3×448×448 y cuantización A8W8) y no reporta errores angulares (por ejemplo, error medio en grados) ni comparativas con otros modelos sobre Gaze360.

## Requisitos de hardware

- Inferencia en NPU HiSilicon Hi3516CV610, el hardware objetivo declarado por la ficha; el modelo se distribuye ya compilado en formato `.om`, por lo que no requiere compilación adicional para ese chip.
- VRAM estimada en GPU: no disponible. No se publican pesos en safetensors ni GGUF, y el modelo está pensado para NPU; para ejecutarlo en GPU sería necesario recompilar o volver a exportar desde el código fuente PyTorch del repositorio upstream.
- GPU recomendadas: no se especifican; por el tamaño (1,238 M de parámetros) cualquier GPU de consumo podría ejecutar el modelo en teoría, pero no existe un artefacto listo para ese camino.
- Modelo de consumo: no hay información que confirme ejecución en GPU de consumo; la vía soportada es la NPU Hi3516CV610.
- Opciones de despliegue: SVPNN/`.om` sobre HiSilicon Hi3516CV610; vLLM, llama.cpp, Ollama o TGI no aplican (no es un modelo de lenguaje ni se ofrece en GGUF).
- Latencia y throughput: no disponibles. Solo se conoce la carga computacional de 2,254 GFLOPs por inferencia, que orienta sobre el coste pero no equivale a una medición de tiempo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EyeGaze (este modelo) | 1,238 M | No aplica / 1×3×448×448 | Yaw, pitch y vector 3D de mirada | No disponible en el repo; referencia a la licencia de `yakhyo/gaze-estimation` | Hugging Face (solo `.om`) y HiSpark modelzoo |
| `yakhyo/gaze-estimation` | No disponible | No aplica / imagen facial | Estimación de mirada (referencia upstream) | Ver LICENSE del repositorio | GitHub |
| Modelos de estimación de mirada basados en ResNet o ViT | No disponible | No aplica | Estimación de mirada | No disponible | No disponible |

No se dispone de datos de rendimiento (errores angulares) de ninguno de los modelos para establecer una comparación cuantitativa fiable; la única comparación posible se limita al tamaño, la tarea y la disponibilidad de artefactos. Los modelos alternativos habituales en Gaze360 son de mayor tamaño y no están cuantizados para NPU embebida, pero no figura información suficiente en la documentación proporcionada para tabularlos.

## Limitaciones y advertencias

- Uso declarado solo para aprendizaje: la model card indica que el modelo es únicamente para fines de aprendizaje, lo que desaconseja su empleo en producción sin revisar la licencia.
- Licencia no disponible: la ficha no publica un identificador de licencia; solo enlaza a la licencia del repositorio upstream `yakhyo/gaze-estimation`. El uso comercial queda sujeto a verificar ese archivo.
- Formato de artefacto cerrado: el único archivo es un `.om` compilado para NPU HiSilicon Hi3516CV610 en int8 (A8W8). No existen pesos en PyTorch, safetensors ni GGUF, lo que bloquea su uso fuera de esa plataforma sin trabajo adicional de exportación.
- Precisión de cuantización: la inferencia en int8 puede introducir errores angulares adicionales frente al modelo original en punto flotante; no se publican métricas que lo cuantifiquen.
- Alucinación y sesgos: al ser un modelo de regresión visual no genera texto, pero puede fallar en condiciones de iluminación adversa, oclusiones, uso de gafas, ángulos extremos o rostros alejados de la distribución de Gaze360 (mayoritariamente escenas exteriores).
- Dependencia del preprocesado: la precisión depende de una detección y alineación facial previa; los errores en ese paso degradan la salida yaw/pitch de forma directa.
- Idioma: la documentación está en chino (zh) y algunas etiquetas están en ese idioma, lo que puede dificultar el mantenimiento por parte de equipos que no lo hablen.
- Repositorio sin popularidad ni descargas: 0 descargas y 0 likes en el momento de la consulta, sin pipeline declarado; no hay evidencia de uso comunitario ni soporte continuado.
- Actualización del repositorio: el modelo fue creado en diciembre de 2026 y se actualizó el 29 de diciembre de 2026, por lo que puede estar sujeto a cambios en la estructura de archivos.

## Enlaces

- Hugging Face: https://huggingface.co/shadow-cann/hispark-modelzoo-eyegaze
- Portal card (espejo): https://gitbubble.github.io/hisilicon-developer-portal-mirror/model-detail.html?id=lo9s8ehkv000
- Repositorio upstream (HiSpark modelzoo): https://gitcode.com/HiSpark/modelzoo/tree/master/samples/built-in/recognition/EyeGaze
- Licencia de referencia del proyecto upstream: https://github.com/yakhyo/gaze-estimation/blob/27efe989fc45e1e2f28e1ed5f20cedfeb75a272c/LICENSE
