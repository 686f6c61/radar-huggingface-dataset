# radiant-bittensor/rad-testnet-cxr-001-5FRUjvY1AxpK6YxYxTLHjHcEwwYfb4Ah29LFQ7vGbLqFmJLo-s31-6014a2

## Resumen

RADiant reference miner es un modelo de clasificacion de radiografias de torax basado en DenseNet-121, publicado por radiant-bittensor como parte de su minero de referencia en la testnet de Bittensor. No es un modelo de lenguaje: es una red convolucional de vision entrenada para detectar 18 patologias toracicas a partir de imagenes de rayos X. El repositorio contiene una conversion a safetensors de los pesos de torchxrayvision (`densenet121-res224-all`), realizada para evitar la ejecucion de codigo arbitrario al cargar un modulo pickleado de PyTorch.

El modelo cuenta con 7.049.682 parametros y no fue reentrenado: sus salidas coinciden exactamente con las del loader original de torchxrayvision. La relevancia practica reside en su formato seguro (safetensors), su licencia Apache-2.0 y su integracion en el ecosistema torchxrayvision, lo que facilita su despliegue en pipelines de analisis de imagen medica sin dependencias de serializacion insegura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DenseNet-121 (CNN convolucional) |
| Parametros totales | 7.049.682 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Libreria | torchxrayvision |
| Salidas | 18 etiquetas de patologia toracica con umbrales operativos incluidos en config.json |
| Tamano del repositorio | 0.0 GB (según metadatos del Hub) |

## Arquitectura y entrenamiento

DenseNet-121 es una red neuronal convolucional con conexiones densas entre capas, en la que cada capa recibe como entrada las caracteristicas de todas las capas anteriores. El modelo original de torchxrayvision (`densenet121-res224-all`) fue entrenado por Cohen et al. sobre un conjunto de datasets publicos de radiografia de torax, entre ellos NIH, CheXpert, MIMIC-CXR y PadChest. La salida es un vector de 18 probabilidades correspondientes a distintas patologias toracicas.

La version publicada por radiant-bittensor no modifica los pesos: es una conversion del modulo pickleado original a safetensors, con el objetivo de que la carga no ejecute codigo. El archivo `config.json` del repositorio incluye las 18 etiquetas en orden, los umbrales operativos que aplica torchxrayvision y el sha256 del archivo fuente. No se dispone de informacion sobre el numero de tokens, composicion exacta del dataset ni procesos de RLHF/DPO (no aplicables a un modelo de vision de este tipo).

## Capacidades

- Clasificacion multi-etiqueta de radiografias de torax en 18 patologias.
- Deteccion de hallazgos como neumonia, derrame pleural, cardiomegalia, neumotorax, consolidation, atelectasis, edema, fibrosis, hernia, masa, nodulo, entre otras etiquetas del conjunto de torchxrayvision.
- Inferencia sobre imagenes en escala de grises procesadas mediante el pipeline de torchxrayvision.
- No dispone de generacion de texto, razonamiento, codigo, matematicas ni capacidades multilingues.
- No soporta tool calling, function calling ni comportamiento de agente.
- No dispone de modo de razonamiento (thinking mode), vision general, audio ni video.

## Casos de uso

- Triaje automatizado en servicios de radiologia: el modelo clasifica radiografias de torax en 18 patologias con umbrales operativos predefinidos, lo que permite priorizar estudios con hallazgos criticos como neumotorax o derrame pleural antes de la revision del radiologo.
- Pre-etiquetado en proyectos de investigacion: al coincidir exactamente con el loader de torchxrayvision, puede usarse para generar etiquetas consistentes en estudios retrospectivos sobre datasets como NIH o CheXpert sin depender de serializacion pickle.
- Pipeline de mineria en la testnet de Bittensor: es el modelo de referencia del minero de radiant-bittensor, empleado para evaluar y comparar las predicciones de otros mineros en tareas de clasificacion de rayos X.
- Integracion en sistemas de soporte a la decision: al cargarse como safetensors en un entorno torchxrayvision, puede incrustarse en aplicaciones de vision medica que requieran un modelo ligero (7M de parametros) y de baja latencia en GPU consumer.
- Filtrado de datasets: permite descartar o etiquetar automaticamente imagenes de torax en grandes repositorios antes de entrenar otros modelos, reduciendo el coste de anotacion manual.
- Validacion de modelos propios: sirve como baseline reproducible para comparar el rendimiento de clasificadores de patologia toracica entrenados internamente, dado que sus salidas son deterministas respecto al modelo original.
- Educacion y demostraciones: su tamano reducido y su formato seguro lo hacen adecuado para talleres y demos sobre clasificacion de imagen medica sin riesgo de ejecucion de codigo al cargar pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision FP32 para un modelo de 7M de parametros, mas el espacio de activaciones de las imagenes de entrada.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; el modelo es ejecutable en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna (GTX 1050, RTX 3060, RTX 4090, etc.).
- Opciones de despliegue: libreria torchxrayvision (carga directa de safetensors), PyTorch estandar, ONNX si se exporta manualmente. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Arquitectura | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| radiant-bittensor/rad-testnet-cxr-001 (este) | 7.049.682 | DenseNet-121 | Clasificacion de 18 patologias toracicas | Apache-2.0 | Hugging Face, safetensors |
| torchxrayvision/densenet121-res224-all | ~7M | DenseNet-121 | Misma tarea y mismas salidas | Apache-2.0 | Hugging Face, modulo pickleado |
| DenseNet-121 (torchvision, ImageNet) | ~7M | DenseNet-121 | Clasificacion generica de imagenes | BSD-3-Clause | torchvision |

El modelo de este repositorio y el original de torchxrayvision producen salidas identicas; la diferencia es el formato de serializacion (safetensors frente a pickle) y la inclusion de metadatos en `config.json`. No se dispone de informacion sobre otros modelos comparables especificos de clasificacion toracica en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo de vision medica, no un modelo de lenguaje: no genera texto, no razona y no soporta conversacion.
- Los pesos originales fueron entrenados sobre datasets publicos (NIH, CheXpert, MIMIC-CXR, PadChest y otros), algunos con licencia solo para uso de investigacion. Aunque la licencia del repositorio es Apache-2.0, el uso comercial de las predicciones puede estar sujeto a las condiciones de los datasets de origen.
- Riesgo de sesgo por dominio: el rendimiento puede degradarse en poblaciones, equipos o protocolos de adquisicion distintos a los de los datasets de entrenamiento.
- Riesgo de alucinacion en el sentido de falsos positivos y falsos negativos en la clasificacion; los umbrales operativos incluidos en `config.json` deben revisarse antes de uso clinico.
- No apto para diagnostico clinico autonomo sin supervision de un profesional sanitario.
- El repositorio tiene 0 descargas y 0 likes y fue creado en 2026-12-15; no hay evidencia publica de validacion externa.
- No se dispone de informacion sobre cuantizacion, latencia ni throughput medidos.
- El tamano del repositorio figura como 0.0 GB en los metadatos del Hub, lo que puede indicar que los pesos aun no se han subido o que el dato es incorrecto; conviene verificar la integridad de los archivos antes de su uso.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/radiant-bittensor/rad-testnet-cxr-001-5FRUjvY1AxpK6YxYxTLHjHcEwwYfb4Ah29LFQ7vGbLqFmJLo-s31-6014a2
- Modelo original torchxrayvision: https://huggingface.co/torchxrayvision/densenet121-res224-all
- Proyecto TorchXRayVision (Cohen et al.): https://github.com/mlmed/torchxrayvision
