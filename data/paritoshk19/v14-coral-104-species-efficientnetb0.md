# Paritoshk19/V14-Coral-104-Species-EfficientNetB0

## Resumen

V14-Coral-104-Species-EfficientNetB0 es un modelo de clasificación de imágenes desarrollado por Paritoshk19 para la identificación automática de 104 especies de coral. Se trata de un clasificador de visión por computador basado en la arquitectura EfficientNet-B0, entrenado sobre un conjunto de 5.172 imágenes y orientado a aplicaciones de biología marina, en particular al ecosistema del mar Rojo. El modelo resuelve el problema de la identificación taxonómica automatizada de corales a partir de fotografías RGB de 224 × 224 píxeles.

El modelo destaca por su reducido tamaño (4.182.788 parámetros, aproximadamente 0,1 GB de repositorio) y por unos resultados de precisión elevados sobre un conjunto de test independiente: 97,93 % de accuracy sobre 726 imágenes, con un intervalo de confianza bootstrap del 95 % de 96,83–98,90 %. A nivel de género taxonómico alcanza un 99,17 % de accuracy y un Macro F1 de 99,24 %. Es relevante ahora porque demuestra que una arquitectura CNN compacta y eficiente puede alcanzar un rendimiento muy alto en una tarea de clasificación fina de especies, lo que facilita su despliegue en entornos con recursos limitados.

La ficha se basa exclusivamente en la información disponible en la model card y en los metadatos de Hugging Face; no se han publicado detalles sobre composición del dataset de entrenamiento más allá del número de imágenes, ni resultados de benchmarks frente a otros modelos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientNet-B0 (CNN) |
| Parametros totales | 4.182.788 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen 224 × 224 RGB) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (clasificación de imágenes; etiquetas de especies en inglés) |
| Licencia | MIT |
| Formato de pesos | safetensors, ONNX, PyTorch |
| Numero de clases | 104 especies de coral |
| Tamano de entrada | 224 × 224 píxeles RGB |
| Framework | PyTorch |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El modelo emplea EfficientNet-B0, una red neuronal convolucional que utiliza escalado compuesto de profundidad, anchura y resolución, con bloques MBConv y conexiones residuales. La entrada es una imagen RGB de 224 × 224 píxeles y la salida es una distribución sobre 104 clases correspondientes a especies de coral. El entrenamiento se realizó en PyTorch con semilla aleatoria 42 y la mejor época fue la 30.

El conjunto de entrenamiento consta de 5.172 imágenes repartidas entre las 104 especies. La model card no detalla la composición del dataset, el número de tokens (no aplica), ni si se emplearon técnicas de aumento de datos, regularización, RLHF o DPO (no aplica a un clasificador). Sí se documenta un proceso de calibración mediante temperature scaling, con una temperatura óptima de 1,002572, optimizada exclusivamente sobre el conjunto de validación. El conjunto de test independiente (726 imágenes) no se utilizó ni para entrenamiento ni para selección del modelo. El paquete incluye pesos, mapeos de clases, especificación de preprocesado, información de calibración, código de inferencia y metadatos de configuración.

## Capacidades

- Clasificación de imágenes de coral en 104 especies distintas.
- Salida de probabilidades por clase, calibrada mediante temperature scaling.
- Clasificación a nivel de género taxonómico (accuracy del 99,17 %).
- Inferencia sobre imágenes RGB de 224 × 224 píxeles.
- Exportación a ONNX y pesos en safetensors para despliegue en distintos entornos.
- No soporta tool calling, function calling ni razonamiento multi-paso (es un clasificador de imágenes, no un modelo generativo).
- No dispone de capacidades multilingües ni de generación de texto.
- No incorpora modo thinking, visión generativa, audio ni otras capacidades especiales más allá de la clasificación.

## Casos de uso

- Monitorización de arrecifes de coral: el modelo puede procesar imágenes submarinas capturadas por cámaras o vehículos autónomos y clasificar automáticamente las especies presentes, permitiendo hacer seguimiento de la biodiversidad a lo largo del tiempo con un coste computacional bajo.
- Ciencia ciudadana y aplicaciones de campo: integración en aplicaciones móviles o web para que buceadores y voluntarios identifiquen corales a partir de fotografías, gracias al reducido tamaño del modelo (4,18 M de parámetros) y su compatibilidad con ONNX.
- Investigación en biología marina: apoyo a taxónomos en la clasificación preliminar de grandes volúmenes de imágenes, reduciendo el tiempo de revisión manual y actuando como herramienta de decisión.
- Educación y divulgación: herramienta interactiva para enseñar identificación de especies de coral en cursos y talleres, con salida de probabilidades calibradas que reflejan la confianza del modelo.
- Análisis de salud de arrecifes: clasificación de colonias sanas frente a dañadas o blanqueadas dentro de las especies conocidas, siempre que las imágenes se ajusten a la distribución de entrenamiento.
- Despliegue en dispositivos de borde: al ser un modelo compacto, puede ejecutarse en GPUs de consumo o incluso en CPU para procesamiento por lotes de imágenes en estaciones de campo.
- Control de calidad en pipelines de datos: filtrado y etiquetado automático de imágenes de coral en bases de datos de biodiversidad, con umbrales de confianza basados en la calibración del modelo.

## Benchmarks y rendimiento

Resultados sobre el conjunto de test independiente (726 imágenes) según la model card:

| Metrica | Valor |
|---|---|
| Accuracy | 97,93 % |
| IC bootstrap 95 % | 96,83–98,90 % |
| Macro Precision | 98,26 % |
| Macro Recall | 97,93 % |
| Macro F1 | 97,71 % |
| Top-3 accuracy | 98,21 % |
| Top-5 accuracy | 98,35 % |
| Accuracy a nivel de genero | 99,17 % |
| Macro F1 a nivel de genero | 99,24 % |
| Imagenes correctas / incorrectas | 711 / 15 |

No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, inferior a 1 GB en FP32 dado el tamaño del modelo (4,18 M de parámetros); en la práctica, unos pocos cientos de MB incluyendo buffers de activación para lotes pequeños.
- GPU recomendadas: cualquier GPU moderna es suficiente; no se requiere A100 ni H100. Funciona correctamente en RTX 4090, RTX 3060, GTX 1650 o incluso en CPU para inferencia por lotes.
- Cabe en cualquier GPU de consumo e integrada; también es viable en dispositivos de borde y Raspberry Pi para lotes pequeños.
- Opciones de despliegue: PyTorch nativo, ONNX Runtime, TorchScript y cualquier servidor de inferencia compatible con ONNX. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo se espera un throughput alto en GPU y aceptable en CPU, pero no se aportan cifras.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia arquitectónica, EfficientNet-B0 es una CNN de 5,3 M de parámetros en su configuración original de ImageNet; este modelo ajustado contiene 4,18 M de parámetros y está especializado en 104 clases de coral. No se han publicado comparaciones con otros clasificadores de corales ni con alternativas como ResNet, ViT o ConvNeXt en la información disponible.

| Modelo | Parametros | Clases | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| V14-Coral-104-EfficientNetB0 | 4,18 M | 104 especies de coral | Imagen 224 × 224 | MIT | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El rendimiento puede degradarse en imágenes que difieran sustancialmente de la distribución de entrenamiento: otras regiones geográficas, condiciones de iluminación submarina distintas, cámaras diferentes, formas de crecimiento no vistas, colonias parciales, especímenes dañados o taxones no incluidos en las 104 clases.
- No debe considerarse un sustituto de la identificación taxonómica por expertos; la model card lo describe como herramienta de investigación, educación y apoyo a la decisión.
- Riesgo de alucinación en sentido estricto no aplica (es un clasificador), pero sí existe riesgo de clasificación errónea con alta confianza en imágenes fuera de distribución; la calibración por temperature scaling mitiga parcialmente este problema, pero no lo elimina.
- No se documentan sesgos específicos ni la composición demográfica o geográfica detallada del dataset de entrenamiento, lo que limita la evaluación de sesgos.
- El modelo está entrenado para el ecosistema del mar Rojo (según las etiquetas); su generalización a otros arrecifes no está validada.
- Licencia MIT: permite uso comercial y modificación, pero se recomienda citar la publicación asociada cuando esté disponible.
- No se especifican requisitos de preprocesado más allá de la especificación incluida en el paquete; es imprescindible respetar el pipeline de normalización documentado para reproducir los resultados.
- No hay información sobre el número de imágenes por clase, lo que impide evaluar el desbalanceo del dataset y su impacto en clases minoritarias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Paritoshk19/V14-Coral-104-Species-EfficientNetB0
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
