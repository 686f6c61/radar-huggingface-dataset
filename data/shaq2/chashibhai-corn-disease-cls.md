# Shaq2/chashibhai-corn-disease-cls

## Resumen

ChashiBhAI Corn Disease Classifier es un modelo de clasificación de imágenes especializado en la detección de enfermedades foliares del maíz (ভুট্টা). Lo desarrolla Shakil Ahmed (usuario Shaq2 en Hugging Face) como parte de la plataforma de asesoramiento agrícola ChashiBhAI, orientada a agricultores de Bangladés. El modelo resuelve un problema acotado pero crítico: identificar cuatro estados de la hoja de maíz directamente en el dispositivo móvil, sin conexión a red, para que el diagnóstico no dependa de la conectividad rural.

Técnicamente es un clasificador YOLO26-cls exportado a TFLite en precisión FP16, con entrada fija de 640×640×3 en formato NHWC RGB normalizada a /255.0 y salida de 4 logits softmax. El artefacto desplegable ocupa aproximadamente 10,93 MB, lo que lo hace viable en Android de gama media. El repositorio incluye además los pesos fuente `best.pt` de Ultralytics como padre de exportación.

Su relevancia actual reside en el patrón de diseño: inferencia 100 % on-device para la parte sensible (la foto de la planta), con el texto de asesoramiento delegado a un LLM separado que nunca recibe la imagen. Es un ejemplo de arquitectura híbrida edge-cloud para aplicaciones de campo con requisitos de privacidad y latencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26-cls (clasificación), exportada a TFLite FP16 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | FP16 (export TFLite); pesos fuente en `best.pt` |
| Idiomas soportados | bn (bengalí), en (inglés) — etiquetas y UI |
| Licencia | MIT (Ultralytics mantiene su propia licencia) |
| Formato de pesos | TFLite (`model.tflite`), PyTorch (`best.pt`), JSON (`labels.json`) |
| Entrada | `[1, 640, 640, 3]` NHWC RGB, float32 / 255.0 |
| Salida | `[1, 4]` probabilidades softmax (`nms: false`) |
| Clases | 4: Common_Rust, Gray_Leaf_Spot, Healthy, Northern_Leaf_Blight |
| Tamaño del repo | 0,1 GB |
| Descargas | 113 |
| Likes | 1 |

## Arquitectura y entrenamiento

El modelo es un clasificador de imágenes basado en la familia YOLO26 en su variante `-cls`, es decir, una cabeza de clasificación sobre el backbone de detección de Ultralytics, sin rama de regresión de cajas. La exportación a TFLite en FP16 conserva la precisión del modelo original: la model card reporta una concordancia top-1 de 1,0 entre FP16 y FP32 y una diferencia máxima de softmax de 1,19209e-07, lo que indica que la cuantización no degrada la decisión de clase.

El preprocesado es un contrato explícito y obligatorio (variante C): redimensionar el lado más corto a 640 manteniendo la relación de aspecto, recorte central a 640×640, conversión a RGB y normalización a /255.0. La model card advierte explícitamente de no usar letterbox, porque divergía del comportamiento de `best.pt` en fotos no cuadradas. El fichero `labels.json` es la fuente de verdad del contrato y contiene tanto los nombres de clase como los parámetros de preprocesado.

No se especifican en la información disponible el número de imágenes de entrenamiento, la composición del dataset, ni si hubo aumento de datos o ajuste fino adicional. Tampoco se detalla el número de parámetros del backbone. La validación reportada se limita a una prueba independiente en una máquina separada (agosto de 2026) que confirmó que el export TFLite carga y clasifica correctamente con el contrato de la variante C.

## Capacidades

- Clasificación de imágenes de hojas de maíz en cuatro categorías: roya común, mancha gris de la hoja, tizón norteño de la hoja y hoja sana.
- Inferencia on-device en Android mediante TFLite, sin necesidad de conexión de red para el diagnóstico.
- Entrada de imagen a resolución fija 640×640 con contrato de preprocesado determinista.
- Salida de probabilidades softmax que permiten aplicar umbrales de confianza y solicitar recaptura si la confianza es baja.
- Soporte de etiquetas bilingües (bengalí e inglés) en el fichero de clases.
- Integración en aplicación móvil Expo / React Native con descarga bajo demanda del modelo (Model Manager), no empaquetado en el APK.
- No soporta tool calling, agentes, generación de texto, razonamiento multi-paso ni visión general: es exclusivamente un clasificador cerrado de 4 clases.

## Casos de uso

- Diagnóstico de campo para agricultores de Bangladés: la app captura una foto de la hoja, el modelo clasifica la enfermedad en el propio dispositivo y muestra el resultado en bengalí. Es adecuado porque el modelo pesa 10,93 MB y no requiere conectividad, algo crítico en zonas rurales.
- Triaje previo a asesoramiento agronómico: el clasificador determina la enfermedad y un stack separado (KrishokChat) genera el texto de recomendación sin recibir nunca la imagen, lo que preserva la privacidad del agricultor.
- Aplicaciones de extensión agrícola con inventario de modelos: el Model Manager descarga bajo demanda clasificadores de maíz, arroz y brassica según el cultivo del usuario, reduciendo el tamaño base de la app.
- Investigación y reproducción del export móvil: el repositorio incluye `best.pt` y `model.tflite`, lo que permite reproducir la exportación, comparar FP16 frente a FP32 y validar contratos de preprocesado en pipelines propios.
- Filtrado en sistemas de captura masiva de imágenes: con una ventana de inferencia pequeña y salida de 4 clases, puede procesar lotes de fotos de campo para etiquetar automáticamente un corpus antes de revisión por un fitopatólogo.
- Módulo de formación para técnicos agrícolas: la app puede mostrar la predicción con su probabilidad y la etiqueta bilingüe, sirviendo como herramienta de apoyo en talleres de identificación de enfermedades.
- Integración en sistemas de alerta temprana: si se despliega en una flota de dispositivos de campo, los conteos agregados por clase permiten detectar brotes de roya o tizón antes de que se generalicen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta comprobaciones de exportación: concordancia top-1 FP16 frente a FP32 de 1,0, diferencia máxima de softmax de 1,19209e-07 y prueba independiente superada en agosto de 2026. No hay métricas de precisión, recall, F1 ni matrices de confusión por clase.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el caso principal (inferencia en CPU móvil vía TFLite). El artefacto pesa 10,93 MB en FP16.
- GPU recomendadas: no se especifican; para reentrenamiento con Ultralytics se asume una GPU con al menos 8-12 GB de VRAM, pero este dato no está en la información disponible.
- Cabe en GPU de consumo: sí, cualquier GPU moderna puede ejecutar la exportación TFLite o el `best.pt` para inferencia; el modelo es de tamaño reducido.
- Despliegue: TFLite Runtime (Android, Python, C++), Ultralytics para el `.pt`, y TensorFlow Lite Interpreter en servidor si se quiere replicar la inferencia móvil.
- Latencia y throughput: no disponibles en la información proporcionada. El diseño apunta a inferencia en tiempo real en móvil, pero no se publican cifras de milisegundos por imagen.
- Almacenamiento: 0,1 GB de repositorio completo; el modelo desplegable son unos 11 MB.

## Comparativa con modelos similares

| Modelo | Tarea | Clases | Formato | Licencia | Contexto / entrada |
|---|---|---|---|---|---|
| ChashiBhAI Corn Disease Classifier | Clasificación de enfermedades del maíz | 4 | TFLite FP16 + `.pt` | MIT | 640×640×3 |
| ChashiBhAI Rice Disease Classifier (mismo autor) | Clasificación de enfermedades del arroz | no disponible | TFLite | MIT | no disponible |
| ChashiBhAI Brassica Disease Classifier (mismo autor) | Clasificación de enfermedades de brassica | no disponible | TFLite | MIT | no disponible |
| KrishokChat Advisory System (Reza & Shahid) | Asesoramiento agrícola en bengalí (LLM/RAG) | no aplica | no disponible | no disponible | no disponible |

La comparación con modelos genéricos de visión (CLIP, ViT) no es directa: este modelo es un clasificador cerrado de 4 clases, no un extractor de características ni un modelo zero-shot. No se dispone de datos de rendimiento comparativo con alternativas de la misma categoría.

## Limitaciones y advertencias

- Cabeza de solo 4 clases: cualquier enfermedad del maíz fuera de roya común, mancha gris, tizón norteño o hoja sana se clasificará erróneamente en una de esas cuatro categorías.
- No es un sustituto de un fitopatólogo; la model card lo indica explícitamente.
- El contrato de preprocesado es estricto: usar letterbox en lugar de recorte central degrada la concordancia con el modelo fuente.
- Requiere que la hoja esté centrada en la imagen; si no lo está o la confianza es baja, debe repetirse la captura.
- No realiza detección ni bounding boxes; no sirve para localizar lesiones ni para enrutado automático de cultivos.
- No debe usarse para dosificación de productos químicos: esa función queda fuera de alcance y se delega en un stack separado con puerta de rechazo.
- El modelo se descarga bajo demanda en la app, no va empaquetado en el APK, lo que introduce una dependencia de red en la primera ejecución.
- Sesgos conocidos: no se documentan en la información disponible; el entrenamiento parece orientado a condiciones de Bangladés, por lo que la generalización a otras regiones o variedades no está validada.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de falsos positivos con confianza alta en imágenes fuera de distribución.
- Licencia MIT para los pesos, pero Ultralytics mantiene su propia licencia sobre el framework; conviene revisar los términos si se redistribuye o se usa comercialmente el pipeline de entrenamiento.
- El repositorio redistribuye pesos, no imágenes de entrenamiento, lo que limita la auditoría del dataset.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Shaq2/chashibhai-corn-disease-cls
- Colección de clasificadores on-device: https://huggingface.co/collections/Shaq2/chashibhai-on-device-disease-classifiers
- Clasificador de arroz: https://huggingface.co/Shaq2/chashibhai-rice-disease-cls
- Clasificador de brassica: https://huggingface.co/Shaq2/chashibhai-brassica-disease-cls
- Índice de la suite: https://huggingface.co/Shaq2/chashibhai-disease-classifiers
- Código de la plataforma: https://github.com/MRSHAKILS/AI-Powered-Smart-Agriculture-Advisory-Platform-for-Bangladesh
- KrishokChat Advisory System: https://huggingface.co/RaiyanKhaan/KrishokChat-Advisory-System
- Paper de referencia: arXiv:2606.29243 (Reza & Shahid)
- Perfil del autor: https://huggingface.co/Shaq2
