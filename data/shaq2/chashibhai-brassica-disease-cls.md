# Shaq2/chashibhai-brassica-disease-cls

## Resumen

ChashiBhAI Brassica Disease Classifier es un modelo de clasificación de imágenes especializado en la detección de enfermedades foliares en cultivos de brassica (col y coliflor), desarrollado por Shakil Ahmed (Shaq2) en el marco de la plataforma ChashiBhAI, una aplicación de asesoramiento agrícola para Bangladesh. El modelo resuelve un problema concreto: permitir que agricultores con conectividad limitada obtengan un diagnóstico de enfermedad en el dispositivo, sin enviar fotografías a servidores externos.

Técnicamente se trata de un clasificador YOLO26-cls exportado a TFLite en FP16, con una entrada de `[1, 640, 640, 3]` en formato NHWC y una salida de `[1, 11]` probabilidades softmax sobre 11 clases que cubren enfermedades y estados sanos de col y coliflor. El grafo TFLite ocupa aproximadamente 10,95 MB, lo que lo hace adecuado para inferencia on-device en Android.

Su relevancia actual reside en el enfoque de privacidad por diseño: el diagnóstico siempre se ejecuta localmente y los modelos generativos de asesoramiento textual nunca reciben la imagen. El modelo se distribuye bajo licencia MIT y está etiquetado para los idiomas bengalí e inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26-cls (clasificación de imágenes), exportado a TFLite FP16 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen 640x640) |
| Tipos de cuantizacion | FP16 (export TFLite); pesos fuente en `.pt` |
| Idiomas soportados | bn (bengalí), en (inglés) |
| Licencia | MIT (Ultralytics mantiene su propia licencia) |
| Formato de pesos | TFLite (`model.tflite`), PyTorch (`best.pt`), JSON de etiquetas (`labels.json`) |

## Arquitectura y entrenamiento

El modelo es un clasificador de imágenes basado en la arquitectura YOLO26-cls de Ultralytics, convertido a un grafo TFLite con precisión FP16 para despliegue móvil. La entrada es una imagen RGB de 640x640 en formato NHWC normalizada a `/255.0`, y la salida es un vector de 11 probabilidades softmax sin NMS (`nms: false`). El contrato de preprocesado es explícito y obligatorio: redimensionar el lado más corto a 640 manteniendo la relación de aspecto, recorte central a 640x640, conversión a RGB y normalización. El autor advierte explícitamente de no usar letterbox, ya que discrepaba con el modelo `.pt` original en fotografías no cuadradas.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO, dado que se trata de un modelo de visión supervisado. La model card documenta verificaciones de exportación: la concordancia top-1 entre FP16 y FP32 es de 1,0, con una diferencia máxima de softmax de 0,00210267, y una prueba independiente en una máquina separada en agosto de 2026 confirmó que el export TFLite carga y clasifica correctamente con el contrato de preprocesado variante C.

## Capacidades

- Clasificación de imágenes de hojas de brassica en 11 clases: 4 de col (Alternaria Spot, Black Rot, Downy Mildew, Healthy Leaf) y 7 de coliflor (Alternaria Disease, Bacterial Soft Rot, Bacterial Spot, Black Spot, Downy Mildew, Healthy, Nutrient Deficiency).
- Inferencia on-device en Android mediante TFLite, con un grafo de aproximadamente 10,95 MB.
- Diagnóstico con privacidad por diseño: la imagen nunca abandona el dispositivo; los modelos generativos de asesoramiento solo producen texto.
- Soporte de etiquetas bilingües bengalí-inglés en el archivo `labels.json`.
- No soporta detección ni bounding boxes, enrutamiento automático de cultivos ni cálculo de dosis químicas (fuera de alcance declarado).
- No dispone de tool calling, capacidades de agente ni razonamiento multi-paso; es un clasificador puro.

## Casos de uso

- Diagnóstico de enfermedades en campo para agricultores bangladesíes: la aplicación ChashiBhAI descarga el modelo bajo demanda y clasifica una foto de hoja de col o coliflor localmente, devolviendo la clase y la probabilidad sin necesidad de conexión.
- Aplicaciones móviles con requisitos de privacidad: al ejecutarse íntegramente en el dispositivo, cumple con escenarios donde no se permite subir imágenes de cultivos a servidores externos.
- Despliegue en zonas con conectividad limitada: el tamaño reducido del grafo TFLite (unos 11 MB) permite la descarga puntual y el uso posterior sin red.
- Investigación y reproducción del export móvil: el paquete incluye `best.pt`, `labels.json` y `model.tflite`, lo que facilita reproducir el pipeline de exportación y validar el contrato de preprocesado.
- Integración en flujos de asesoramiento agrícola: el clasificador alimenta la capa de recomendaciones textuales, que recibe solo la etiqueta diagnóstica y no la fotografía.
- Extensión a otros cultivos: el mismo autor publica clasificadores equivalentes para arroz y maíz, lo que permite construir una suite de diagnóstico multi-cultivo con el mismo contrato de preprocesado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente documenta comprobaciones de exportación:

| Comprobacion | Resultado |
|---|---|
| Preprocesado verificado frente a `.pt` | sí (variante C, prueba independiente superada) |
| Concordancia top-1 FP16 vs FP32 | 1,0 |
| Diferencia máxima de softmax FP16 vs FP32 | 0,00210267 |
| Prueba independiente en máquina separada | superada (agosto de 2026) |
| Incluido en el APK | no (descarga mediante Model Manager) |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo está pensado para ejecución en CPU móvil mediante TFLite.
- GPU recomendadas: no aplica para el despliegue objetivo; el grafo TFLite está optimizado para Android. Para reentrenamiento o exportación desde `best.pt` se requiere una GPU con Ultralytics (por ejemplo, RTX 4090, A100 o H100), aunque no se especifican requisitos concretos.
- Cabe en GPU de consumo: sí, para el reentrenamiento y la exportación; la inferencia objetivo es on-device.
- Opciones de despliegue: TensorFlow Lite Interpreter (Python y Android), Ultralytics para el modelo `.pt` fuente.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tarea | Clases | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ChashiBhAI Brassica Disease Classifier | Clasificación de enfermedades de brassica | 11 | TFLite FP16, `.pt` | MIT | Hugging Face |
| ChashiBhAI Rice Disease Classifier | Clasificación de enfermedades del arroz | no disponible | TFLite | MIT | Hugging Face |
| ChashiBhAI Corn Disease Classifier | Clasificación de enfermedades del maíz | no disponible | TFLite | MIT | Hugging Face |

No se dispone de datos de parámetros, contexto ni rendimiento de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo cubre únicamente clases de col y coliflor en una sola cabeza; no clasifica otros cultivos ni enfermedades fuera de las 11 etiquetas definidas.
- No realiza detección ni localización de lesiones; solo clasifica la imagen completa.
- El preprocesado es estricto: usar letterbox en lugar del recorte central puede degradar la concordancia con el modelo fuente.
- El modelo se descarga bajo demanda en la aplicación y no está incluido en el APK, lo que requiere conectividad en el primer uso.
- No se han publicado métricas de precisión, recall ni matrices de confusión sobre el conjunto de validación, por lo que el rendimiento real en campo no está cuantificado en la información disponible.
- Riesgo de alucinación no aplica en sentido generativo, pero sí existe riesgo de falsos positivos o negativos en la clasificación; no se documentan umbrales de confianza recomendados.
- La licencia MIT cubre los pesos, pero Ultralytics mantiene su propia licencia sobre el framework; el paquete redistribuye pesos, no imágenes de entrenamiento.
- El modelo no gestiona dosis químicas ni recomendaciones de tratamiento; esa función corresponde a una pila de asesoramiento separada con compuerta de rechazo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Shaq2/chashibhai-brassica-disease-cls
- Repositorio de código: https://github.com/MRSHAKILS/AI-Powered-Smart-Agriculture-Advisory-Platform-for-Bangladesh
- Colección de clasificadores on-device: https://huggingface.co/collections/Shaq2/chashibhai-on-device-disease-classifiers
- Modelo de arroz: https://huggingface.co/Shaq2/chashibhai-rice-disease-cls
- Modelo de maíz: https://huggingface.co/Shaq2/chashibhai-corn-disease-cls
- Índice de la suite: https://huggingface.co/Shaq2/chashibhai-disease-classifiers
- Sistema de asesoramiento KrishokChat: https://huggingface.co/RaiyanKhaan/KrishokChat-Advisory-System
- Paper de referencia: arXiv:2606.29243 (Reza & Shahid)
