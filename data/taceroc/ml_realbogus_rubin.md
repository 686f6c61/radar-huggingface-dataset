# taceroc/ML_RealBogus_Rubin

## Resumen

`taceroc/ML_RealBogus_Rubin` es una red neuronal convolucional (CNN) de muy pequeno tamano publicada en Hugging Face por el usuario taceroc. A pesar del nombre del repositorio, no se trata de un modelo de lenguaje: es un clasificador binario de imagenes que recibe tensores de forma (3, 51, 51) y devuelve una probabilidad escalar mediante una sigmoide. El modelo esta empaquetado con `PyTorchModelHubMixin`, lo que permite cargarlo directamente desde el Hub con `from_pretrained` y seleccionar la revision (v0.1, v0.2, v0.3).

El modelo cuenta con 73.569 parametros totales, lo que lo situa en el rango de los clasificadores ligeros aptos para inferencia en CPU o en GPU de gama baja. La model card no documenta el dominio de aplicacion, el dataset de entrenamiento ni los resultados obtenidos, y solo incluye el codigo de definicion de la arquitectura y las instrucciones de carga. El nombre "RealBogus" sugiere una tarea de clasificacion binaria del tipo real/falso, aunque no se confirma en la informacion disponible.

La relevancia de esta ficha es limitada para el publico habitual de un blog de IA generativa: no es un modelo de lenguaje, no tiene ventana de contexto ni capacidades de generacion de texto. Se documenta aqui con rigor para evitar confusiones, ya que su nombre y su presencia en el Hub podrian llevar a error.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (3 capas convolucionales + 2 capas fully connected) |
| Parametros totales | 73.569 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada fija de 3x51x51) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | no aplica |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (via `PyTorchModelHubMixin`) |

## Arquitectura y entrenamiento

La arquitectura, segun el codigo incluido en la model card, es una CNN secuencial con tres bloques convolucionales. El primer bloque aplica una convolucion de 16 filtros con kernel 5x5 y stride 1, seguida de ReLU y max pooling 2x2. El segundo bloque usa 32 filtros con kernel 5x5, y el tercero 64 filtros con kernel 5x5, ambos con la misma pauta de activacion y pooling. Tras el aplanado, dos capas fully connected (32 y 1 neuronas) producen la salida, que pasa por una sigmoide y se comprime a un vector de probabilidades. Durante el entrenamiento se aplican tres capas de dropout con tasa 0.4; en inferencia se desactivan.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de ejemplos, la composicion de las clases, el regimen de aumento de datos ni si se aplicaron tecnicas de regularizacion adicionales. Tampoco se documenta el procedimiento de validacion ni el criterio de seleccion entre las versiones v0.1, v0.2 y v0.3, que la model card vincula al esquema de versionado DMTN-337 del proyecto LSST. No hay indicios de RLHF, DPO ni ajuste por preferencias, algo por otra parte esperable en un clasificador de este tamano.

## Capacidades

- Clasificacion binaria de imagenes de entrada con forma (3, 51, 51) y salida de probabilidad en el rango [0, 1].
- Inferencia en CPU y GPU de gama baja gracias a sus 73.569 parametros.
- Carga directa desde el Hub con `PyTorchModelHubMixin` y seleccion de revision (`v0.1`, `v0.2`, `v0.3`).
- No soporta generacion de texto, razonamiento, codigo ni matematicas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues (no procesa lenguaje).
- No dispone de modo thinking, vision general, audio ni ninguna capacidad multimodal mas alla de la clasificacion de la imagen de entrada.

## Casos de uso

- Filtrado binario de imagenes astronomicas: dado el vinculo de la model card con el esquema DMTN-337 del proyecto LSST, el modelo podria emplearse como clasificador preliminar de recortes de 51x51 pixeles para separar candidatos reales de artefactos, aunque no hay documentacion que confirme esta aplicacion.
- Prototipado rapido de pipelines de vision: por su tamano minimo, sirve para validar el flujo de carga, preprocesado y postprocesado antes de sustituir el modelo por uno mayor.
- Inferencia en dispositivos con recursos muy limitados: al ocupar menos de 1 MB en pesos, puede ejecutarse en Raspberry Pi, moviles o navegadores mediante exportacion a ONNX.
- Clasificacion de recortes en lotes grandes: el bajo coste computacional permite procesar millones de parches en CPU en tiempos razonables.
- Educacion y docencia: ejemplo minimo de CNN empaquetada con `PyTorchModelHubMixin` para ensenar el ciclo completo de publicacion y carga de modelos en el Hub.
- Baseline en experimentos de comparacion: sirve como referencia inferior de rendimiento frente a arquitecturas mas profundas en tareas de clasificacion binaria de imagenes pequenas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB; los pesos ocupan aproximadamente 0,3 MB en float32.
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria; el modelo no aprovecha GPUs de gama alta por su tamano.
- Cabe en cualquier GPU de consumo (GTX 1050, RTX 3060, RTX 4090) y en CPU sin problema.
- Opciones de despliegue: PyTorch nativo, exportacion a ONNX Runtime, TorchScript o conversion a TensorFlow Lite; no se han publicado pesos GGUF ni integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a un clasificador de vision).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria ni datos de rendimiento que permitan establecer una comparacion fundamentada.

## Limitaciones y advertencias

- La model card no documenta el dominio de aplicacion, el dataset ni el significado de las etiquetas; usar el modelo sin esa informacion puede producir predicciones sin sentido.
- No hay informacion sobre sesgos, pero al desconocerse los datos de entrenamiento no puede descartarse un sesgo de seleccion o de clase.
- Riesgo de alucinacion no aplicable (no genera texto), pero si riesgo de sobreajuste y de calibracion deficiente de la probabilidad de salida al no publicarse metricas.
- Entrada fija de 3x51x51: cualquier imagen de otro tamano o numero de canales requerira redimensionado y conversion previa.
- Licencia CC-BY-4.0: permite uso comercial con atribucion, pero conviene revisar las condiciones del proyecto LSST si se reutiliza en ese contexto.
- El repositorio tiene 26 descargas y 0 likes, sin issues ni documentacion adicional; el soporte del autor es practicamente inexistente.
- El nombre del repositorio puede inducir a confundirlo con un modelo de lenguaje; no lo es.

## Enlaces

- Hugging Face: https://huggingface.co/taceroc/ML_RealBogus_Rubin
- Esquema de versionado DMTN-337: https://dmtn-337.lsst.io
- Documentacion de `PyTorchModelHubMixin`: https://huggingface.co/docs/huggingface_hub/package_reference/mixins#huggingface_hub.PyTorchModelHubMixin
- Paper: no disponible
- Documentacion adicional: no disponible
- Demo: no disponible
