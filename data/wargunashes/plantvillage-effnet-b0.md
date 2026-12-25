# wargunashes/plantvillage-effnet-b0

## Resumen

PlantVillage EfficientNet-B0 (ONNX) es un clasificador de imágenes de hojas de cultivo entrenado por el usuario wargunashes para identificar 38 etiquetas de cultivo y enfermedad. Se basa en EfficientNet-B0 preentrenado en ImageNet y ajustado sobre el conjunto de datos PlantVillage (Mohanty, Hughes y Salathé, 2016), que contiene fotografías de hojas individuales sobre fondos uniformes.

El modelo se distribuye en formato ONNX, lo que permite su despliegue con ONNXRuntime en CPU o GPU sin dependencias de frameworks de deep learning pesados, y cuenta con una demo en Hugging Face Spaces para inferencia en navegador. Declara un 98,5 % de accuracy y un macro-F1 de 0,979 sobre 10 709 imágenes de test del split del autor del dataset, que agrupa por hoja para evitar fuga de datos.

Es relevante como referencia sencilla y reproducible para clasificación fitosanitaria offline, aunque sus límites son explícitos: solo está validado en condiciones controladas de laboratorio y el autor advierte de que no sirve para decisiones de tratamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientNet-B0 (CNN, escalado compuesto de profundidad, anchura y resolucion) |
| Parametros totales | no disponible (EfficientNet-B0 estandar: aproximadamente 5,3 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada fija de 224 x 224 px) |
| Tipos de cuantizacion | no disponible (se distribuye un artefacto ONNX en float32) |
| Idiomas soportados | no disponible |
| Licencia | no disponible en la informacion proporcionada |
| Formato de pesos | ONNX (`plantvillage_effnet_b0.onnx`) acompanado de `class_names.json` |

## Arquitectura y entrenamiento

EfficientNet-B0 es una red convolucional cuya peculiaridad es el escalado compuesto: equilibra profundidad, anchura y resolución de imagen mediante un coeficiente único, y emplea bloques MBConv con squeeze-and-excitation. En esta ficha, el autor parte de pesos preentrenados en ImageNet y realiza fine-tuning en dos fases: 3 épocas entrenando solo la cabeza clasificadora y otras 2 épocas sobre toda la red.

El conjunto de entrenamiento es PlantVillage (Mohanty, Hughes y Salathé, 2016), publicado bajo CC BY-SA 3.0, con 38 clases de cultivo y enfermedad. El split de evaluación es el del autor original del dataset, que mantiene juntas las fotografías de una misma hoja y evita fuga entre train y test. El resultado informado es de una única ejecución con una sola semilla: 98,5 % de accuracy y 0,979 de macro-F1 sobre 10 709 imágenes de test. No se informan detalles sobre aumentos de datos, optimizador, tasa de aprendizaje ni técnicas de regularización.

## Capacidades

- Clasificación de imagen en 38 etiquetas de cultivo y enfermedad a partir de una fotografía de hoja en formato RGB.
- Preprocesado definido y reproducible: redimensionado del lado corto a 256 px, recorte central a 224 x 224, escala a rango 0-1 y normalización con media [0.485, 0.456, 0.406] y desviación [0.229, 0.224, 0.225].
- Inferencia en ONNX Runtime con entrada `input` float32 de forma [batch, 3, 224, 224] y salida `logits` [batch, 38].
- Ejecución en CPU y, previsiblemente, en GPU mediante ONNXRuntime (el autor no detalla proveedores de ejecución probados).
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto: es un clasificador puro.
- Capacidad multilingüe: no aplica; las etiquetas son nombres de clase en `class_names.json`.

## Casos de uso

- Clasificación offline en aplicaciones agrícolas móviles: el modelo ONNX se puede empaquetar en una app para inferencia local a 224 x 224 sin conexión, siempre que las fotos se tomen como en PlantVillage (hoja recortada sobre fondo uniforme).
- Filtrado previo en pipelines de fotografía de campo: usar la clasificación como etapa de etiquetado asistido para triaje rápido de lotes de imágenes, revisando manualmente los casos de baja confianza.
- Prototipado y docencia en visión por computador: el modelo es un ejemplo reproducible y ligero de transfer learning con EfficientNet-B0 y exportación a ONNX, útil en tutoriales y asignaturas.
- Automatización de etiquetado en agricultura de precisión controlada: en invernaderos o cámaras de escaneo con fondo neutro, integrar el modelo en un servicio ONNXRuntime para clasificar hojas en cinta transportadora.
- Verificación de calidad de datasets: usar el clasificador para detectar imágenes mal etiquetadas o anómalas en conjuntos propios de hojas cuando se sospecha ruido de etiqueta.
- Benchmark base para mejoras: este modelo sirve como línea base para comparar fine-tunings posteriores, cambios de resolución o modelos más grandes en la misma tarea.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| Accuracy | 98,5 % | 10.709 imágenes de test (split del autor de PlantVillage) |
| Macro-F1 | 0,979 | 10.709 imágenes de test (split del autor de PlantVillage) |
| Recall de la peor clase (patata sana) | 84 % | 32 imágenes de test de esa clase |

No se han publicado resultados de benchmarks en la información disponible. No se aportan comparaciones frente a otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: el número de parámetros no se publica, pero un EfficientNet-B0 estándar ronda los 5,3 millones, lo que en float32 ocupa aproximadamente 20-25 MB de pesos; en la práctica cabe sobradamente en cualquier GPU.
- GPU recomendadas: no se especifican. Por tamaño del modelo, cualquier GPU con unos pocos cientos de MB libres es suficiente; no requiere A100, H100 ni similares.
- Compatibilidad con GPU de consumo: sí, cabe en cualquier GPU de consumo, incluso en tarjetas muy antiguas o integradas; también se ejecuta en CPU sin problema.
- Opciones de despliegue: ONNXRuntime (CPU, CUDA, etc.) es la vía directa. Al ser un modelo puro de visión, no aplican opciones tipo vLLM o llama.cpp; el autor no menciona exportación a otros formatos ni despliegues con TGI.
- Latencia y throughput estimados: no disponibles. En CPU el modelo podría procesar varias decenas de imágenes por segundo, pero el autor no aporta mediciones.

## Comparativa con modelos similares

No hay datos comparativos publicados en la información proporcionada. Como referencia de contexto, el trabajo original de PlantVillage (Mohanty et al., 2016) reporta resultados de varias arquitecturas como AlexNet o GoogLeNet, pero no corresponde a esta ficha. Otros clasificadores ligeros de EfficientNet-B0 en familia ONNX existirían, pero no se dispone de resultados verificables en la información disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| wargunashes/plantvillage-effnet-b0 | aproximadamente 5,3 M (EfficientNet-B0 estándar; no confirmado por el autor) | no aplica (entrada fija 224 x 224) | no disponible | ONNX y demo en HF Spaces |
| Alternativas de la misma tarea | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos y dominio restringido: entrenado con hojas individuales sobre fondos uniformes; el propio autor indica que las fotos de campo no han sido probadas y que la precisión esperada será inferior.
- Clasificación forzada: el modelo siempre devuelve una de las 38 etiquetas, incluso si la imagen no contiene una hoja; no existe clase "desconocido" ni umbral de rechazo integrado.
- Clase débil: la mejor precisión declarada es "healthy potato" con un 84 % de recall sobre solo 32 imágenes de test, lo que sugiere inestabilidad estadística en clases pequeñas.
- Riesgo de sobreajuste al split: los resultados de 98,5 % y 0,979 proceden de una sola ejecución con una sola semilla; no hay intervalos de confianza ni validaciones cruzadas publicadas.
- Licencia no disponible: la licencia del modelo no se especifica en la ficha; hay que consultarla antes de un uso comercial. El dataset de entrenamiento está bajo CC BY-SA 3.0, que puede imponer condiciones sobre datos derivados.
- Uso médico o agronómico: el autor declara explícitamente que no está destinado a decisiones de tratamiento.
- Idiomas soportados: no se documentan; las etiquetas y el código de ejemplo están en inglés.
- Repo con tamaño 0,0 GB y 0 descargas en el momento consultado: no hay evidencia de uso en producción ni de mantenimiento continuado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wargunashes/plantvillage-effnet-b0
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/wargunashes/leaf-disease-classifier
- Código y entrenamiento en GitHub: https://github.com/Ganesh75-web/vision-ml
- Dataset PlantVillage en Hugging Face: https://huggingface.co/datasets/mohanty/PlantVillage
- Referencia original de PlantVillage (Mohanty, Hughes y Salathé, 2016): no se ha incluido un enlace directo en la model card.
