# NikhilPandeyBuilds/dharti-tomato-leaf-classifier

## Resumen

Dharti Tomato Leaf Classifier (Baseline v1) es un modelo de clasificación de imágenes desarrollado por NikhilPandeyBuilds para el proyecto DHARTI / AGRA Identify. Su función es clasificar hojas de tomate en 10 categorías: nueve enfermedades o plagas foliares y una clase de hoja sana. Está construido mediante transfer learning sobre MobileNet, con entrada RGB de 224×224 píxeles, y se exporta a TensorFlow.js para ejecutarse directamente en navegador o en dispositivos con recursos limitados.

El modelo se entrenó sobre el dataset público `kaustubhb999/tomatoleaf` de Kaggle (10.000 imágenes de entrenamiento, 10 clases balanceadas, licencia CC0), derivado del conocido corpus PlantVillage. Es relevante como línea base de bajo coste para aplicaciones agrícolas de diagnóstico foliar en tiempo real, aunque el propio autor advierte que se trata de un prototipo entrenado en laboratorio y no validado en campo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MobileNet (transfer learning, entrada 224×224 RGB) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de clasificación de imágenes, no generativo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | TensorFlow.js (`model.json`, `metadata.json`, `weights.bin`) |

## Arquitectura y entrenamiento

El modelo emplea una red convolucional MobileNet adaptada mediante transfer learning para clasificación de imágenes en 10 clases. La entrada es una imagen RGB de 224×224 píxeles. El entrenamiento se realizó durante 50 épocas sobre el dataset `kaustubhb999/tomatoleaf` de Kaggle, que contiene 10.000 imágenes de entrenamiento distribuidas de forma equilibrada entre las 10 clases (licencia CC0, dominio público). No se documenta en la información disponible si se aplicó data augmentation, congelación de capas, fine-tuning completo, ni detalles sobre hiperparámetros como tasa de aprendizaje o función de pérdida.

El autor etiqueta explícitamente el modelo como "Prototype / Baseline v1" y "Module 1 (Tomato Foliar Disease Baseline)" dentro del sistema DHARTI / AGRA Identify. No se mencionan innovaciones técnicas adicionales como atención lineal, decodificación especulativa ni técnicas de destilación.

## Capacidades

- Clasificación de imágenes de hojas de tomate en 10 clases discretas.
- Detección de 9 condiciones patológicas o de plaga: Bacterial spot, Early blight, Late blight, Leaf Mold, Septoria leaf spot, Spider mites (Two-spotted spider mite), Target Spot, Tomato Yellow Leaf Curl Virus y Tomato mosaic virus.
- Identificación de hojas sanas (`Tomato___healthy`).
- Ejecución en navegador mediante TensorFlow.js (formato de pesos compatible con entornos web).
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No detecta fruto-borador (*Helicoverpa armigera*) ni cuantifica severidad de la enfermedad.

## Casos de uso

- Aplicación móvil o web de diagnóstico foliar en campo: el modelo puede cargarse vía TensorFlow.js en un navegador o en una app híbrida, permitiendo a agricultores subir una foto de hoja y obtener una de las 10 clases en dispositivo sin conexión a servidor.
- Filtro de primera línea en sistemas de asistencia agronómica: como clasificador rápido de bajo coste, puede descartar hojas sanas o señalar posibles enfermedades antes de derivar a un modelo más complejo o a un agrónomo humano.
- Monitorización en invernadero con cámaras fijas: en entornos controlados con fondo uniforme (condiciones similares a las de entrenamiento), puede integrarse en un pipeline de captura periódica para detectar cambios en el estado foliar.
- Educación y demostración técnica: por su tamaño reducido y formato TensorFlow.js, sirve como ejemplo reproducible de transfer learning con MobileNet para talleres de visión por computador aplicada a agricultura.
- Sistema de alerta temprana en aplicaciones de gestión de cultivos: combinado con reglas de negocio, puede generar avisos cuando la proporción de hojas clasificadas como enfermas supera un umbral configurable.
- Etiquetado asistido de datasets agrícolas: puede pre-anotar imágenes de hojas de tomate en procesos de curación de datos, reduciendo el coste de anotación manual antes de la revisión humana.
- Integración en el sistema DHARTI / AGRA Identify como módulo base: el autor lo define como "Module 1", por lo que su uso previsto es como componente inicial de una arquitectura mayor de identificación agronómica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de accuracy, precision, recall, F1 ni matrices de confusión, ni comparaciones cuantitativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el tamaño del repo es 0.0 GB en la información proporcionada; MobileNet en formato TensorFlow.js es típicamente de pocos MB, pero no se confirma).
- GPU recomendadas: no disponible. Al ser un modelo MobileNet exportado a TensorFlow.js, está pensado para ejecutarse en CPU o en GPUs integradas de navegador y dispositivos móviles.
- Cabe en consumer GPU: sí, previsiblemente en cualquier GPU consumer e incluso en CPU, dado el formato TensorFlow.js y la arquitectura MobileNet, aunque no se aportan cifras concretas.
- Opciones de despliegue: TensorFlow.js (navegador, Node.js); no se documentan opciones como vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Clases | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dharti Tomato Leaf Classifier | MobileNet (transfer learning) | 10 | Imagen 224×224 RGB | Apache 2.0 | Hugging Face (TF.js) |
| Modelos PlantVillage típicos (p. ej. ResNet50, EfficientNet) | CNN variada | 38 (multi-cultivo) | Imagen 224×224 o similar | Variable | Repositorios académicos y Kaggle |
| Clasificadores MobileNetV2 de enfermedades de tomate | MobileNetV2 | 10 | Imagen 224×224 | Variable | Hugging Face / Kaggle |

No se dispone de datos de rendimiento comparativo en la información proporcionada. La comparativa se limita a características estructurales; no se han publicado métricas que permitan comparar accuracy ni latencia frente a alternativas.

## Limitaciones y advertencias

- Dominio de laboratorio: entrenado con imágenes de hojas separadas sobre fondo uniforme (derivadas de PlantVillage). La precisión caerá probablemente en fotos de campo con fondos de suelo complejos, iluminación variable, oclusiones o doseles con múltiples hojas.
- Solo clasificación de enfermedades foliares: no detecta fruto-borador (*Helicoverpa armigera*) ni cuantifica la severidad de la enfermedad.
- Estado de validación: prototipo / línea base v1. No validado en campo con telemetría de granjas indias ni calibrado para decisiones operativas de fumigación agronómica.
- Riesgo de alucinación de clase: como todo clasificador cerrado de 10 clases, forzará una etiqueta incluso ante imágenes fuera de distribución (otras plantas, hojas no de tomate, imágenes borrosas), sin mecanismo de rechazo documentado.
- Sesgos conocidos: no se documentan análisis de sesgo por variedad de tomate, condiciones de iluminación ni geografía.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin garantías; el dataset subyacente es CC0 (dominio público), por lo que no hay restricciones adicionales conocidas.
- Caveat para producción: el autor recomienda explícitamente no usar el modelo para decisiones de fumigación sin validación previa en campo.

## Enlaces

- Hugging Face: https://huggingface.co/NikhilPandeyBuilds/dharti-tomato-leaf-classifier
- Dataset de entrenamiento: `kaustubhb999/tomatoleaf` en Kaggle (CC0: Public Domain)
- No se han encontrado en la información disponible enlaces adicionales a papers, blogs, repositorios de código ni demos.
