# Shaq2/chashibhai-rice-disease-cls

## Resumen

ChashiBhAI Rice Disease Classifier es un modelo de clasificación de imágenes especializado en la detección de enfermedades de la hoja del arroz, desarrollado por Shakil Ahmed (Shaq2) como parte del proyecto ChashiBhAI, una plataforma de asesoramiento agrícola para agricultores de Bangladés. El modelo parte de una arquitectura YOLO26-cls de Ultralytics y se distribuye como un grafo TFLite en FP16 de aproximadamente 3,12 MB, pensado para inferencia on-device en la aplicación móvil (Expo / React Native) sin conexión a red.

Resuelve un problema concreto: ofrecer un diagnóstico visual inmediato de ocho clases de estado de la hoja del arroz (siete patologías y una clase sana) en dispositivos de gama baja, con una interfaz prioritaria en bengalí. La entrada es un tensor `[1, 640, 640, 3]` en formato NHWC RGB normalizado a `/255.0` y la salida es un vector de `[1, 8]` probabilidades softmax.

Es relevante por su enfoque de privacidad y despliegue: el diagnóstico siempre se ejecuta en el dispositivo y las fotos nunca se envían a servicios externos; los modelos generativos del ecosistema (Gemini, KrishokChat) solo producen texto de asesoramiento. La licencia MIT y la inclusión de las etiquetas canónicas junto al contrato de preprocesado facilitan su reproducción y auditoría.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26-cls (Ultralytics), exportado a TFLite FP16 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada fija 640x640) |
| Tipos de cuantizacion | FP16 (export TFLite); pesos fuente `.pt` en precisión completa |
| Idiomas soportados | bengalí (bn), inglés (en) en etiquetas y documentación |
| Licencia | MIT (Ultralytics mantiene su propia licencia) |
| Formato de pesos | TFLite (`model.tflite`), PyTorch (`best.pt`), JSON de etiquetas (`labels.json`) |

## Arquitectura y entrenamiento

El modelo es un clasificador de imágenes basado en YOLO26-cls, la variante de clasificación de la familia YOLO26 de Ultralytics. La entrada es una imagen RGB de 640x640 en formato NHWC con normalización `/255.0`, y la salida es un vector de 8 logits transformados con softmax. El grafo exportado a TFLite en FP16 ocupa unos 3,12 MB, lo que lo hace apto para empaquetarse dentro de un APK de Android y ejecutarse en el propio dispositivo.

El autor documenta un contrato de preprocesado obligatorio denominado "variant C": redimensionar el lado más corto a 640 manteniendo la relación de aspecto, recortar al centro a 640x640 y convertir a RGB float32 dividido por 255. Se advierte explícitamente de no usar letterbox, porque discrepaba con el modelo `.pt` en fotos no cuadradas. Las comprobaciones de exportación reportadas incluyen una concordancia top-1 del 100 % entre el TFLite y el `.pt` sobre el conjunto de validación de arroz usado para la exportación, una concordancia top-1 de 1,0 entre FP16 y FP32, y una diferencia máxima de softmax de 0,000372171. No se detallan en la información disponible el número de tokens de entrenamiento (no aplica), la composición exacta del dataset ni si se empleó ajuste fino con RLHF o DPO; tampoco se especifican los parámetros totales del backbone.

## Capacidades

- Clasificación de imágenes de hojas de arroz en 8 clases: Bacterial Leaf Blight, Brown Spot, Healthy Leaf, Leaf Blast, Leaf Scald, Narrow Brown Leaf Spot, Rice Hispa y Sheath Blight.
- Inferencia on-device en Android mediante TFLite, sin dependencia de red ni de servicios en la nube.
- Salida de probabilidades softmax por clase, lo que permite aplicar umbrales de confianza y solicitar una nueva foto cuando la confianza es baja.
- Etiquetas bilingües (bengalí e inglés) integradas en `labels.json`, que actúa como fuente de verdad del contrato de preprocesado.
- Integración en una aplicación móvil multiplataforma (Expo / React Native) con UI prioritaria en bengalí.
- No soporta detección de objetos ni cajas delimitadoras; tampoco tool calling, agentes, razonamiento multi-paso ni otras capacidades generativas.

## Casos de uso

- Diagnóstico agrícola en campo sin conectividad: el agricultor fotografía una hoja y el modelo clasifica la enfermedad directamente en el móvil, lo que resulta adecuado porque el grafo TFLite de ~3,12 MB se ejecuta localmente sin coste de red ni latencia de servidor.
- Aplicación de asesoramiento con privacidad por diseño: la foto se procesa en el dispositivo y nunca se envía a servicios generativos; el texto de recomendación lo produce un stack separado (Gemini / KrishokChat), lo que encaja en despliegues con requisitos de privacidad o conectividad intermitente.
- Triaje y priorización de visitas técnicas: un técnico agrícola puede clasificar rápidamente muestras en campo y derivar los casos de Leaf Blast o Sheath Blight a un especialista, usando la probabilidad softmax como indicador de confianza.
- Investigación y reproducción del pipeline de exportación móvil: el paquete incluye `best.pt`, `model.tflite` y `labels.json`, lo que permite reproducir la exportación FP16 y verificar el contrato de preprocesado variant C en otras máquinas.
- Formación y extensión agrícola: la app puede mostrar el nombre de la enfermedad en bengalí e inglés, útil en programas de capacitación con agricultores y en la documentación de campo.
- Base para modelos derivados en otras regiones: al ser un clasificador pequeño con licencia MIT, sirve como punto de partida para ajustar un clasificador de enfermedades del arroz con imágenes locales, siempre que se respete la licencia de Ultralytics en los pesos fuente.
- Control de calidad en la captura: la salida probabilística permite rechazar fotos mal encuadradas o con baja confianza y pedir al usuario una nueva captura con la hoja centrada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor solo reporta comprobaciones internas de exportación:

| Comprobación | Resultado |
|---|---|
| Preprocesado verificado frente a `.pt` | sí (variant C, 100 % top-1 frente a `.pt` en el hold-out de arroz usado para exportar) |
| Concordancia top-1 FP16 vs FP32 | 1,0 |
| Diferencia máxima de softmax FP16 vs FP32 | 0,000372171 |
| Test independiente en máquina separada | superado (agosto de 2026) |
| Incluido en APK | sí (arroz) |

No se proporcionan métricas de precisión, recall, F1 ni mAP sobre un conjunto de test público, por lo que no es posible comparar su calidad predictiva con otros clasificadores.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el caso principal, ya que el modelo se ejecuta en CPU o acelerador móvil mediante TFLite; el grafo FP16 ocupa ~3,12 MB.
- GPU recomendadas: no se especifican; para ejecución en servidor con TensorFlow Lite se puede usar cualquier GPU compatible con los delegados de TFLite, pero no hay datos de rendimiento publicados.
- Cabe en GPU de consumo: sí, con enorme margen; el tamaño del modelo es inferior a 4 MB y puede ejecutarse incluso en dispositivos móviles de gama baja.
- Opciones de despliegue: TensorFlow Lite (intérprete de Python o Android), con posibilidad de usar delegados de GPU/NNAPI en Android; los pesos fuente `.pt` se pueden ejecutar con Ultralytics para reexportar o validar.
- Latencia y throughput estimados: no disponibles; el autor no publica tiempos de inferencia por dispositivo.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada. Como referencia cualitativa, el propio autor publica clasificadores hermanos con el mismo pipeline:

| Modelo | Cultivo | Clases | Formato | Licencia |
|---|---|---|---|---|
| chashibhai-rice-disease-cls | Arroz | 8 | TFLite FP16 + `.pt` | MIT |
| chashibhai-brassica-disease-cls | Brassica | no disponible | TFLite FP16 + `.pt` | MIT |
| chashibhai-corn-disease-cls | Maíz | no disponible | TFLite FP16 + `.pt` | MIT |

No se han encontrado en la información disponible comparaciones con otros clasificadores de enfermedades del arroz (por ejemplo, variantes de ResNet, EfficientNet o MobileNet entrenadas sobre datasets públicos), por lo que la comparativa de rendimiento con alternativas queda como no disponible.

## Limitaciones y advertencias

- Clasificador de grado demostración: el propio autor lo describe como "demo-grade" y advierte de que no sustituye a un fitopatólogo.
- Requiere que la hoja esté centrada y bien encuadrada; si la confianza es baja o la hoja no está centrada, hay que repetir la captura.
- El contrato de preprocesado es estricto: usar letterbox en lugar de center-crop produce discrepancias frente al modelo `.pt` en fotos no cuadradas.
- Fuera de alcance: detección de objetos o cajas delimitadoras, enrutamiento automático de cultivos y dosificación de productos químicos (gestionada por un stack de asesoramiento separado con puerta de rechazo).
- Sesgos potenciales: el modelo se ha desarrollado en el contexto de Bangladés y su dataset no está documentado en la información disponible; puede tener un rendimiento inferior en variedades de arroz, condiciones de iluminación o enfermedades no representadas en el entrenamiento.
- Riesgo de falsos negativos y confusiones entre clases visualmente similares (por ejemplo, distintas manchas foliares); no se publican métricas de precisión por clase.
- La licencia del paquete es MIT, pero Ultralytics mantiene su propia licencia sobre los pesos fuente; conviene revisar las condiciones de Ultralytics antes de un uso comercial de `best.pt`. El paquete redistribuye pesos, no imágenes de entrenamiento.
- No es un modelo de lenguaje: no genera texto de asesoramiento ni admite tool calling; el texto lo produce un sistema separado (KrishokChat / Gemini).
