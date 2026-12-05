# suato/resnet18-oxford-flowers

## Resumen

resnet18-oxford-flowers es un modelo de clasificación de imágenes resultado del ajuste fino (fine-tuning) de microsoft/resnet-18 sobre el conjunto de datos Oxford Flowers, que contiene 102 clases de flores. Lo publica el usuario suato en Hugging Face bajo licencia Apache 2.0. El modelo resuelve una tarea acotada y bien definida: asignar a una imagen de flor una de las 102 categorías del dataset, devolviendo la etiqueta como número de clase (1-102).

Se trata de una ResNet-18, una red neuronal convolucional residual de 18 capas (17 convolucionales más una capa fully connected), con 11.238.438 parámetros totales según los pesos en safetensors. Es, por tanto, un modelo pequeño y ligero, pensado para inferencia rápida incluso en CPU o GPU de gama baja, no para generación de texto ni tareas multimodales.

Su relevancia es limitada al ámbito de la clasificación de flores: sirve como ejemplo de fine-tuning sencillo, como componente en pipelines de visión por computador o como base para demos educativas. La model card reporta una precisión de 0,9725 sobre el conjunto de test (1020 imágenes), un dato notable para un modelo de este tamaño. No hay información sobre idiomas ni sobre usos más allá de la clasificación de imágenes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-18 (red neuronal convolucional residual) |
| Parametros totales | 11.238.438 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF u otras) |
| Idiomas soportados | no disponible (no aplica: clasificación de imágenes) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la ResNet-18 original de Microsoft (microsoft/resnet-18), una CNN residual con bloques de dos capas convolucionales y conexiones de identidad, que mitiga el problema del desvanecimiento del gradiente en redes profundas. El modelo parte de los pesos preentrenados en ImageNet y se ajusta fino sobre el dataset nelorth/oxford-flowers, compuesto por imágenes de flores etiquetadas en 102 clases.

La model card no detalla el número de épocas, la tasa de aprendizaje, el tamaño de lote ni si se congelaron capas durante el fine-tuning. Tampoco se documenta el uso de aumento de datos, regularización o técnicas de calibración. La única métrica reportada es la precisión sobre el conjunto de test de 1020 imágenes: 0,9725. No se menciona ninguna innovación técnica adicional (decodificación especulativa, atención lineal, etc.), ya que no aplica a este tipo de modelo.

## Capacidades

- Clasificación de imágenes de flores en 102 clases, devolviendo la etiqueta como número de clase (1-102).
- Inferencia sobre imágenes individuales mediante el pipeline de image-classification de transformers.
- Compatible con endpoints de Hugging Face (tag endpoints_compatible).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües (no procesa texto).
- No dispone de modo thinking, visión generativa, audio ni otras capacidades especiales.
- No genera texto ni código; su salida es una distribución de probabilidad sobre las 102 clases.

## Casos de uso

- Clasificación automática de flores en aplicaciones de jardinería: el modelo puede etiquetar fotografías de flores subidas por el usuario y devolver la clase correspondiente, integrándose en una app móvil o web mediante el pipeline de transformers.
- Catalogación de herbarios digitales: permite etiquetar automáticamente imágenes de colecciones botánicas, acelerando la revisión manual de grandes volúmenes de fotografías.
- Filtrado y organización de datasets de imágenes: se puede usar para preetiquetar imágenes de flores en un pipeline de anotación, reduciendo el coste de etiquetado manual.
- Componente en sistemas de recomendación botánica: a partir de la clase detectada, el sistema puede sugerir cuidados, hábitats o información de la especie.
- Docencia y demostraciones de fine-tuning: al ser un modelo pequeño con una precisión alta reportada, sirve como ejemplo práctico en cursos de visión por computador y transfer learning.
- Prototipado rápido en entornos con recursos limitados: su tamaño reducido permite desplegarlo en CPU o en GPUs de gama baja para pruebas de concepto sin infraestructura costosa.
- Verificación de calidad en invernaderos o viveros: clasificación de imágenes capturadas por cámaras para detectar la especie de flor presente en un lote.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| Precisión en test (Oxford Flowers, 1020 imágenes) | 0,9725 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que no aplican a un modelo de clasificación de imágenes.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa (11,2 M de parámetros, ~45 MB en fp32); en la práctica cabe en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; funciona también en CPU sin problema.
- Cabe en GPU consumer: sí, en cualquier modelo (GTX 1050, RTX 3060, RTX 4090, etc.).
- Opciones de despliegue: pipeline de transformers, Hugging Face Inference Endpoints, ONNX Runtime, TorchScript; no se documentan despliegues con vLLM, llama.cpp ni Ollama (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo, se espera latencia de milisegundos en GPU y de decenas de milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión reportada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| suato/resnet18-oxford-flowers | 11,2 M | no aplica | 0,9725 (test Oxford Flowers) | Apache 2.0 | Hugging Face |
| microsoft/resnet-18 | 11,7 M | no aplica | no disponible (ImageNet) | Apache 2.0 | Hugging Face |
| Otros fine-tunes de ResNet-18 sobre Oxford Flowers | no disponible | no aplica | no disponible | variable | Hugging Face |

No se dispone de datos de benchmarks comparativos con alternativas en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo clasifica flores de las 102 clases del dataset Oxford Flowers; cualquier imagen fuera de ese dominio producirá una etiqueta incorrecta con alta confianza.
- Riesgo de alucinación en el sentido de asignar una clase a imágenes que no son flores o que pertenecen a especies no incluidas.
- No se documentan sesgos conocidos, pero al entrenarse sobre un dataset específico puede tener sesgos de representación (por ejemplo, predominio de ciertas especies o condiciones de iluminación).
- No soporta texto ni otros idiomas; su uso está restringido a imágenes.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en dominios distintos al de test.
- La model card está redactada en indonesio y no detalla el proceso de entrenamiento, lo que dificulta la reproducibilidad.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/suato/resnet18-oxford-flowers
- Modelo base: https://huggingface.co/microsoft/resnet-18
- Dataset: https://huggingface.co/datasets/nelorth/oxford-flowers
