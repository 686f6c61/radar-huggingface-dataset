# radiant-bittensor/rad-testnet-cxr-001-5HafxG1aW8ekBfkqDcEtGKtsCCE39efXNUK1nVAvQaXv9feV-s39-58eb76

## Resumen

RADiant testnet CXR 001 es un modelo de clasificación de radiografías de tórax basado en DenseNet-121, publicado por el usuario radiant-bittensor. No es un modelo de lenguaje: se trata de una conversión a formato safetensors de los pesos de `torchxrayvision/densenet121-res224-all`, la red DenseNet-121 de 121 capas de profundidad del proyecto TorchXRayVision (Cohen et al.), que produce 18 etiquetas diagnósticas por imagen.

La conversión tiene un objetivo de seguridad: los pesos originales se distribuían como módulo pickle de PyTorch, lo que implica ejecución de código arbitrario al cargarlos. Este repositorio los reempaqueta en safetensors (formato sin ejecución de código) y añade un `config.json` con las 18 etiquetas de salida en orden, los umbrales de punto de operación que aplica TorchXRayVision y el sha256 del fichero fuente. No se ha reentrenado nada: las salidas coinciden exactamente con las del cargador original de TorchXRayVision.

Con 7.049.682 parámetros, el modelo es ligero y está pensado para inferencia en CPU o en GPUs de gama media. Su relevancia es acotada: sirve como pieza de referencia en el minero de RADiant (testnet) y como ejemplo de empaquetado seguro de modelos médicos preentrenados, no como un modelo nuevo con capacidades propias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DenseNet-121 (red convolucional densamente conectada, `torchxrayvision.densenet121-res224-all`) |
| Parametros totales | 7.049.682 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (conversion desde modulo pickle de torchxrayvision) |
| Libreria | torchxrayvision |
| Salidas | 18 etiquetas diagnosticas por imagen (orden y umbrales en `config.json`) |
| Tamano del repo | 0.0 GB (segun metadatos del Hub) |

## Arquitectura y entrenamiento

La arquitectura es DenseNet-121, una red convolucional en la que cada capa recibe como entrada las salidas de todas las capas anteriores del mismo bloque denso. En TorchXRayVision, el modelo `densenet121-res224-all` se entrena con supervisión multi-etiqueta sobre 18 hallazgos radiológicos (entre ellos atelectasia, cardiomegalia, efusión, infiltrado, neumotórax, consolidación, edema, enfisema, fibrosis, hernia, masa, nódulo, derrame pleural, neumonía y tuberculosis, segun el conjunto de etiquetas de TorchXRayVision). La resolución de entrada habitual en TorchXRayVision es de 224x224 píxeles en un solo canal (escala de grises).

Los pesos originales fueron entrenados por Cohen et al. en el marco de TorchXRayVision sobre conjuntos públicos como NIH ChestX-ray14, CheXpert, MIMIC-CXR y PadChest, entre otros. Este repositorio concreto no aporta entrenamiento adicional: es una conversión de formato que preserva exactamente el comportamiento del cargador original, y el `config.json` documenta los umbrales de punto de operación que TorchXRayVision aplica por defecto para convertir las probabilidades en etiquetas binarias, además del sha256 del fichero fuente para verificar procedencia.

## Capacidades

- Clasificación multi-etiqueta de radiografías de tórax en 18 hallazgos diagnósticos.
- Salida de probabilidades por etiqueta y aplicación de umbrales de punto de operación predefinidos.
- Inferencia sobre imágenes en escala de grises a 224x224 píxeles (preprocesado a cargo de torchxrayvision).
- Carga segura de pesos en safetensors, sin ejecución de código arbitrario (a diferencia del módulo pickle original).
- Verificación de integridad mediante sha256 del fichero fuente en `config.json`.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Clasificación de radiografías en pipelines de investigación: cargar los pesos con safetensors y aplicar el preprocesado estándar de torchxrayvision para obtener las 18 probabilidades por imagen en estudios retrospectivos sobre NIH, CheXpert o MIMIC-CXR.
- Entorno de evaluación seguro en producción: al no ejecutar código al cargar los pesos, el modelo puede desplegarse en infraestructura con controles estrictos de cadena de suministro donde un pickle de PyTorch sería inaceptable.
- Minero de referencia de RADiant en testnet: el repositorio sirve como pesos de referencia del minero RADiant, útil para validar que las implementaciones de los participantes producen las mismas salidas que el modelo canónico.
- Etiquetado débil de grandes volúmenes de radiografías: con 7 millones de parámetros, el modelo puede procesar lotes amplios en CPU o en una única GPU de gama media para preetiquetar datasets antes de una revisión humana.
- Filtrado y triaje preliminar en investigación: usar los umbrales de punto de operación del `config.json` para separar estudios con hallazgos de interés en cohortes de estudio, siempre con supervisión clínica.
- Docencia y reproducción de resultados: al coincidir las salidas con el cargador oficial de torchxrayvision, sirve para reproducir experimentos publicados sobre DenseNet-121 en radiografía de tórax sin depender de ficheros pickle.
- Base para fine-tuning: los pesos en safetensors pueden cargarse en PyTorch y ajustarse sobre un conjunto local con etiquetas propias, partiendo de un backbone ya entrenado en patología torácica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que las salidas coinciden exactamente con las del cargador oficial de torchxrayvision, pero no incluye métricas (AUC, sensibilidad, especificidad) en el repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 28 MB solo para los pesos (7.049.682 parámetros x 4 bytes), más activaciones; en la práctica cabe holgadamente en cualquier GPU.
- Cabe en GPU de consumo: cualquier GPU con al menos 1-2 GB de VRAM (GTX 1050, RTX 3050, RTX 4090, etc.), y también en CPU.
- GPU recomendadas para lotes grandes: A100, H100 o RTX 4090 para maximizar throughput en procesamiento masivo de estudios; para inferencia puntual, CPU es suficiente.
- Opciones de despliegue: carga directa con PyTorch y la librería torchxrayvision (el modelo se distribuye como safetensors, no como GGUF); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de visión de este tipo.
- Latencia y throughput estimados: no disponibles en la información proporcionada; con 7 millones de parámetros y entrada de 224x224, se espera una latencia de milisegundos por imagen en GPU y de decenas de milisegundos en CPU, pero no hay cifras publicadas en el repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Salidas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RADiant testnet CXR 001 (este) | 7.049.682 | 224x224, 1 canal | 18 etiquetas | Apache-2.0 | Hugging Face, safetensors |
| torchxrayvision/densenet121-res224-all | 7.049.682 (mismos pesos) | 224x224, 1 canal | 18 etiquetas | Apache-2.0 | Hugging Face, modulo pickle |
| DenseNet-121 ImageNet (torchvision) | ~7,98 M | 224x224, 3 canales | 1000 clases | BSD-3-Clause | torchvision |
| Otros modelos de torchxrayvision (p. ej. resnet50-res224-all) | no disponible en esta busqueda | 224x224, 1 canal | 18 etiquetas | Apache-2.0 | Hugging Face |

La comparativa más directa es con el repositorio original `torchxrayvision/densenet121-res224-all`: mismos pesos y mismas salidas, con la diferencia de que este usa safetensors en lugar de pickle. Frente a DenseNet-121 de ImageNet, el modelo está especializado en patología torácica y produce etiquetas clínicas en lugar de clases de objetos naturales.

## Limitaciones y advertencias

- No es un dispositivo médico ni un modelo validado clínicamente: no debe usarse para diagnóstico ni para decisiones de tratamiento sin validación regulatoria y supervisión profesional.
- Los datos de entrenamiento originales (NIH, CheXpert, MIMIC-CXR, PadChest y otros) incluyen conjuntos con licencia solo para investigación; la licencia Apache-2.0 del repositorio no elimina esas restricciones sobre los datos de origen ni garantiza su uso comercial.
- Sesgos conocidos: los conjuntos de radiografía pública tienen sesgos de población, equipo y centro hospitalario; el rendimiento puede degradarse en dominios distintos a los de entrenamiento.
- Riesgo de falsos positivos y negativos: los umbrales de punto de operación del `config.json` son los de TorchXRayVision y pueden no ser adecuados para una población o un caso de uso concreto.
- Dependencia de preprocesado: el modelo espera imágenes en escala de grises a 224x224 con la normalización de torchxrayvision; un preprocesado distinto invalida la equivalencia con el cargador oficial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y fue creado el 16 de diciembre de 2026; es un artefacto de testnet sin adopción documentada.
- Al ser una conversión y no un entrenamiento, no corrige ninguna limitación del modelo original de TorchXRayVision.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/radiant-bittensor/rad-testnet-cxr-001-5HafxG1aW8ekBfkqDcEtGKtsCCE39efXNUK1nVAvQaXv9feV-s39-58eb76
- Modelo original: https://huggingface.co/torchxrayvision/densenet121-res224-all
- Proyecto TorchXRayVision: https://github.com/mlmed/torchxrayvision
- Paper de TorchXRayVision (Cohen et al.): https://arxiv.org/abs/2111.00595
