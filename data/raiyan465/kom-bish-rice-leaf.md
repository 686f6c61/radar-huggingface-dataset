# Raiyan465/kom-bish-rice-leaf

## Resumen

Kom Bish rice-leaf es un clasificador de imágenes ONNX para hojas de arroz, desarrollado por Raiyan465 como componente de visión de la aplicación Kom Bish, un asesor de pulverización agrícola. El modelo distingue cuatro clases: `bacterial_leaf_blight`, `blast`, `healthy` y `other`, y está diseñado con un enfoque de seguridad explícito: cuando la confianza es baja, rechaza la predicción y remite al agricultor al Krishi Call Centre 16123 o a un oficial agrícola en lugar de diagnosticar.

Técnicamente es un fine-tuning de `mobilenetv3_large_100.ra_in1k` (pesos timm con licencia Apache-2.0) a 224 píxeles, exportado a un único archivo ONNX. El repositorio ocupa 0.0 GB según Hugging Face, lo que sugiere que el peso del archivo es inferior al umbral de redondeo de la plataforma. La licencia del modelo es MIT, aunque los datos de entrenamiento tienen licencias CC BY 4.0 que exigen atribución.

Su relevancia es doble: por un lado, es un ejemplo de diseño de clasificadores con umbrales calibrados y abstención explícita para dominios de alto riesgo; por otro, documenta con detalle sus límites de generalización geográfica, ya que rinde bien en datos de Bangladés e India pero casi todas las hojas enfermas del conjunto externo de Filipinas fueron derivadas en lugar de reconocidas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MobileNetV3-Large (fine-tuning de `mobilenetv3_large_100.ra_in1k`, timm) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificación de imágenes) |
| Tipos de cuantización | no disponible (exportación ONNX en float32; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (modelo de visión); etiquetas en inglés |
| Licencia | MIT (pesos del modelo); datos de entrenamiento CC BY 4.0 con atribución obligatoria |
| Formato de pesos | ONNX (archivo único `model.onnx`) |

Otros datos técnicos: entrada `input` de 224x224x3 en NCHW float32, salida `logits` con 4 clases. Resolución de entrenamiento 224 px. Fecha de entrenamiento 2026-10-11, pesos congelados en versión 2.

## Arquitectura y entrenamiento

El modelo es un MobileNetV3-Large preentrenado con recetas de timm (`ra_in1k`, RandAugment sobre ImageNet-1k) y ajustado para clasificación de 4 clases. La elección de MobileNetV3 responde a un requisito de despliegue en el borde: es una CNN ligera con bloques de atención por squeeze-and-excitation y activaciones h-swish, adecuada para inferencia en dispositivos móviles mediante ONNX Runtime. La exportación a ONNX en un único archivo facilita la integración en la app sin dependencias de framework de entrenamiento.

El entrenamiento combina cuatro fuentes de datos: RiceLeafBD (DOI 10.17632/kx9rx8p2mz.1, CC BY 4.0), RiceLeafDisease-BD5 (DOI 10.17632/sjkptpgv79.2, CC BY 4.0), Dhan-Shomadhan (DOI 10.17632/znsxdctwtt.1, CC BY 4.0, vía el espejo de Hugging Face `Project-AgML/Dhan-Shomadhan_rice_leaf_disease_classification`) y Paddy Doctor (CC BY 4.0, arXiv:2205.11108). Las clases de origen se remapean: bacteriosis → `bacterial_leaf_blight`, blast → `blast`, hoja sana → `healthy`, y el resto de enfermedades → `other`. El conjunto de Paddy Doctor aporta 8227 imágenes de entrenamiento y 1452 de validación, con 500 adicionales reservadas y nunca usadas en entrenamiento.

La aumentación es agresiva: zoom-out aleatorio sobre fondos de campo, recortes más amplios, rotación, desenfoque leve, recompresión JPEG y variaciones de brillo y contraste, sin desplazamiento de tono. Esta elección busca robustez ante fotos reales de agricultores tomadas en condiciones variables. El preprocesado en inferencia debe coincidir exactamente: transposición EXIF, RGB, redimensionado del lado corto a 256 con bicúbica, recorte central a 224, escala a 0–1 y normalización con media (0.485, 0.456, 0.406) y desviación (0.229, 0.224, 0.225). Las probabilidades se calibran con `softmax(logits / 0.6396)`.

## Capacidades

- Clasificación de imágenes de hojas de arroz en cuatro clases: `bacterial_leaf_blight`, `blast`, `healthy` y `other`.
- Abstención calibrada: rechaza la predicción si la probabilidad top-1 es inferior a 0.91 o si el margen top-1 − top-2 es inferior a 0.2.
- Umbrales específicos por clase de riesgo: blast se rechaza por debajo de 0.999 y bacteriosis por debajo de 0.955.
- Distinción entre hoja sana y enfermedad: la única respuesta que se da solo con la foto es "no pulverizar ahora" ante una hoja sana confiable.
- Derivación a canales humanos (Krishi Call Centre 16123 o Sub-Assistant Agriculture Officer) cuando no hay confianza.
- No cubre fotos que no sean de arroz: la clase `other` no está pensada para imágenes ajenas al dominio.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto: es exclusivamente un clasificador de imagen.
- No hay capacidades multilingües ni de audio.

## Casos de uso

- Asesoramiento de pulverización en campo: la app captura una foto de una hoja y el clasificador decide si debe mostrarse el consejo "no pulverizar ahora" (solo para hojas sanas con confianza suficiente), evitando pulverizaciones innecesarias.
- Triaje de enfermedades en zonas con poca cobertura agronómica: ante una predicción de blast o bacteriosis con confianza suficiente, la app formula una pregunta de confirmación al agricultor antes de dar consejo, y en caso contrario deriva al Krishi Call Centre 16123.
- Integración en aplicación móvil offline: al ser un ONNX de MobileNetV3, puede ejecutarse en el dispositivo con ONNX Runtime sin conexión, lo que encaja con entornos rurales de conectividad limitada.
- Filtro previo en programas de extensión agrícola: las fotos derivadas pueden enrutarse a un oficial agrícola para revisión manual, reduciendo la carga de revisión de imágenes claramente sanas.
- Investigación sobre abstención en visión aplicada: los umbrales calibrados y las tablas de resultados por conjunto (Bangladés, India, Filipinas) sirven como referencia para estudiar el compromiso entre cobertura y seguridad en clasificadores de dominio específico.
- Monitorización de cultivos con captura periódica: el modelo puede etiquetar lotes de fotos tomadas por agricultores para detectar hojas sanas de forma automática y señalar el resto para inspección.
- Docencia y reproducción de pipelines de fine-tuning: el repositorio documenta preprocesado, aumentación, remapeo de clases y calibración, lo que lo hace útil como ejemplo reproducible de clasificador agrícola con exportación ONNX.

## Benchmarks y rendimiento

Los datos disponibles son métricas de evaluación del autor, no benchmarks estándar de la literatura. No se han publicado resultados de MMLU, HumanEval ni GSM8K, que no aplican a este modelo.

| Conjunto | Métrica | Resultado |
|---|---|---|
| Test split propio (n = 828) | Macro-F1 de la predicción top-1 | 0.8832 |
| Test split propio (n = 828) | Clasificador con confianza suficiente | 515/828 |
| Test split Bangladés (hojas sanas) | Respuesta "no pulverizar ahora" correcta | 139/152 |
| Fotos de campo propias (hojas sanas) | Respuesta "no pulverizar ahora" correcta | 36/37 |
| Paddy Doctor held-out (India, hojas sanas) | Respuesta "no pulverizar ahora" correcta | 112/125 |
| Zambali Rice Dataset V1 (Filipinas, hojas sanas) | Respuesta "no pulverizar ahora" correcta | 27/50 |
| Todos los conjuntos | Consejos incorrectos de "pulverizar correctamente" | 0 |
| Todos los conjuntos | Preguntas de bacteriosis formuladas | 135 (1 sobre foto que no era bacteriosis) |
| Test externo (Filipinas) | Hojas enfermas reconocidas en lugar de derivadas | casi todas derivadas |

Limitación declarada: en el test externo, una hoja de blast recibió la respuesta "no pulverizar ahora". El conjunto de Paddy Doctor comparte fuente con parte del entrenamiento, por lo que sus resultados no son una medida limpia de generalización.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; un MobileNetV3-Large a 224 px en float32 requiere del orden de cientos de MB, aunque el dato exacto no está publicado. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU dedicada; puede ejecutarse en CPU con ONNX Runtime a velocidades interactivas para una sola imagen. En GPU, cualquier modelo desde una GTX 1650 en adelante es más que suficiente.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna e incluso en iGPU y dispositivos móviles.
- Opciones de despliegue: ONNX Runtime (CPU, GPU o mobile), integración directa en aplicación móvil, o conversión a otros runtimes ONNX compatibles. No se documentan despliegues con vLLM, TGI ni llama.cpp, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparables en la información proporcionada para establecer una comparativa cuantitativa con otros clasificadores de enfermedades del arroz. Cualitativamente:

| Modelo | Base | Clases | Formato | Licencia | Datos de entrenamiento |
|---|---|---|---|---|---|
| Kom Bish rice-leaf (este) | MobileNetV3-Large | 4 | ONNX | MIT (datos CC BY 4.0) | Bangladés, India (Paddy Doctor) |
| Clasificadores basados en Paddy Doctor | variable | 10 (enfermedades de Paddy Doctor) | variable | según competición | India |
| Modelos genéricos de clasificación de plantas (p. ej., PlantNet) | variable | cientos de especies y enfermedades | API/servicio | propietaria o restrictiva | global |

La diferencia principal frente a clasificadores de Paddy Doctor es que este modelo agrupa la mayoría de enfermedades en `other` y prioriza la abstención sobre la cobertura, mientras que los modelos de la competición buscan clasificar las 10 clases. Frente a servicios genéricos de identificación de plantas, este modelo está especializado en arroz y en el contexto de Bangladés.

## Limitaciones y advertencias

- No es un sistema de diagnóstico: el autor lo describe explícitamente como un paso de foto dentro de un asesor de pulverización, no como un diagnóstico agronómico.
- La clase `other` no cubre fotos que no sean de arroz; una imagen ajena al dominio puede recibir una etiqueta sin sentido.
- Generalización geográfica limitada: en el test externo de Filipinas casi todas las hojas enfermas fueron derivadas en lugar de reconocidas, y una hoja de blast recibió "no pulverizar ahora", lo que constituye un falso negativo en la dirección más peligrosa.
- Los resultados en Paddy Doctor están contaminados por compartir fuente con datos de entrenamiento; no deben interpretarse como generalización limpia.
- Riesgo de alucinación en sentido amplio: el modelo puede asignar una clase con confianza suficiente a una imagen ambigua; los umbrales mitigan pero no eliminan este riesgo.
- Sesgos de datos: el entrenamiento se concentra en variedades y condiciones de Bangladés e India; el rendimiento en otras regiones no está validado.
- Restricciones de licencia: los pesos son MIT, pero los datos de entrenamiento son CC BY 4.0 y exigen atribución (incluida la cita de arXiv 2501.08912 para RiceLeafBD y de arXiv:2205.11108 para Paddy Doctor). El uso comercial del modelo es posible bajo MIT, pero la atribución de datos sigue siendo obligatoria.
- Dependencia de un preprocesado exacto: cualquier desviación en el redimensionado, recorte o normalización invalida la calibración de los umbrales.
- Cambios de versión documentados: el umbral de bacteriosis se elevó de 0.94 a 0.955 en la revisión v2.1; usar una revisión distinta cambia el comportamiento de abstención.
- No hay métricas de latencia ni de consumo publicadas, lo que dificulta planificar despliegues con requisitos estrictos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Raiyan465/kom-bish-rice-leaf
- Paddy Doctor, página del proyecto: https://paddydoc.github.io/
- Paddy Doctor, paper: https://arxiv.org/abs/2205.11108
- Paddy Doctor, datos en Kaggle: https://www.kaggle.com/competitions/paddy-disease-classification
- RiceLeafBD, DOI: https://doi.org/10.17632/kx9rx8p2mz.1
- RiceLeafDisease-BD5, DOI: https://doi.org/10.17632/sjkptpgv79.2
- Dhan-Shomadhan, DOI: https://doi.org/10.17632/znsxdctwtt.1
- Espejo de Dhan-Shomadhan en Hugging Face: https://huggingface.co/Project-AgML/Dhan-Shomadhan_rice_leaf_disease_classification
- Cita asociada a RiceLeafBD: https://arxiv.org/abs/2501.08912
