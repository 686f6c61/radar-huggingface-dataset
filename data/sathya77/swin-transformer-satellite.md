# Sathya77/swin-transformer-satellite

## Resumen

Swin Transformer — Satellite Image Classification es un modelo de clasificación de imágenes de satélite desarrollado por el usuario Sathya77. Se trata de una implementación en PyTorch del Swin Transformer (Liu et al. 2021) entrenada desde cero sobre el conjunto de datos NWPU-RESISC45, que contiene 45 categorías de uso del suelo. El modelo clasifica imágenes aéreas de 224×224 píxeles en categorías como aeropuerto, bosque, zona residencial, campo de golf o central térmica.

El modelo emplea una arquitectura Swin Transformer de cuatro etapas con dimensión de embedding de 96, y fue entrenado íntegramente desde cero (sin preentrenamiento) en una GPU RTX 4050 de 6 GB. Alcanza una precisión de test del 81,2 % sobre 6.300 imágenes reservadas. Su relevancia radica en ser un ejemplo ligero y reproducible de aplicación de visión por computador a teledetección, con licencia MIT y código abierto tanto en pesos como en implementación.

El repositorio ocupa 0,2 GB y se distribuye con un checkpoint en formato `.pth` de PyTorch. No es un modelo de lenguaje: no genera texto ni soporta tool calling, sino que devuelve una etiqueta de clase entre 45 posibles para una imagen de entrada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Swin Transformer (4 etapas) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch en fp32/fp16 según carga) |
| Idiomas soportados | no aplica (clasificación de imágenes); etiqueta de idioma "en" en metadatos |
| Licencia | MIT |
| Formato de pesos | PyTorch `.pth` (checkpoint con `model_state_dict`) |
| Tamano de entrada | 224×224 píxeles |
| Dimension de embedding | 96 |
| Numero de clases | 45 |
| Tamano del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Swin Transformer propuesta por Liu et al. (2021), un transformer jerárquico con atención por ventanas desplazadas (*shifted window attention*) que reduce el coste computacional frente a un ViT estándar y produce representaciones multiescala. La implementación consta de cuatro etapas con dimensión de embedding inicial de 96.

El entrenamiento se realizó desde cero sobre el dataset NWPU-RESISC45, sin preentrenamiento en ImageNet ni en otros corpus. El autor indica que el entrenamiento se llevó a cabo en una RTX 4050 de 6 GB, lo que condiciona el tamaño del modelo y el régimen de entrenamiento. No se especifican en la información disponible el número de épocas, el optimizador, la composición exacta del dataset (número de imágenes por clase) ni si se aplicaron técnicas de aumento de datos o regularización. Tampoco se indica el uso de RLHF, DPO ni técnicas de ajuste por preferencias, que no aplican a un modelo de clasificación de imágenes.

## Capacidades

- Clasificación de imágenes de satélite en 45 categorías de uso del suelo (aeropuerto, bosque, zona residencial densa, campo de golf, central térmica, etc.).
- Procesamiento de imágenes RGB de 224×224 píxeles como entrada.
- Salida de una etiqueta de clase por imagen (clasificación multiclase, no multietiqueta según la información disponible).
- No soporta generación de texto, razonamiento, código, matemáticas ni visión generativa.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües: la salida son etiquetas de clase en inglés.
- No dispone de modo de razonamiento (*thinking*) ni de procesamiento de audio o vídeo.

## Casos de uso

- Monitorización de uso del suelo: el modelo permite clasificar teselas de imágenes satelitales en categorías como zona residencial, industrial o agrícola, lo que facilita estudios de cambio de uso del suelo a partir de ortoimágenes de 224×224 píxeles.
- Detección de infraestructuras críticas: clasificación de imágenes en clases como aeropuerto, puente, presa o central térmica para inventarios cartográficos y planificación logística.
- Análisis de cobertura vegetal: distinción entre bosque, pradera, matorral y humedal en imágenes de teledetección, útil para seguimiento medioambiental y estimación de superficie forestal.
- Clasificación de zonas costeras: identificación de playa, puerto, isla, hielo marino y marismas en imágenes de litoral para estudios de dinámica costera.
- Etiquetado asistido de datasets: uso del modelo como preetiquetador en pipelines de anotación de imágenes satelitales, reduciendo el coste manual antes de una revisión humana.
- Prototipado en investigación: al ser una implementación desde cero y con licencia MIT, sirve como línea base reproducible para comparar arquitecturas de visión en teledetección o para experimentos académicos de bajo presupuesto (entrenado en una GPU de 6 GB).
- Demostración interactiva: el autor publica un Space de Hugging Face para probar la clasificación de imágenes de satélite directamente desde el navegador.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| Test accuracy | 81,2 % | 6.300 imágenes reservadas de NWPU-RESISC45 |

No se han publicado resultados de benchmarks adicionales (por ejemplo, comparativas con otros modelos o métricas por clase) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el checkpoint ocupa 0,2 GB y el modelo tiene dimensión de embedding 96, por lo que la inferencia en fp32 debería caber holgadamente en una GPU de 4-6 GB. El entrenamiento se realizó en una RTX 4050 de 6 GB.
- GPU recomendadas: cualquier GPU consumer con al menos 6 GB de VRAM es suficiente para entrenamiento; para inferencia basta con una GPU de gama media o incluso CPU.
- Cabe en GPU consumer: sí, el propio autor entrenó el modelo en una RTX 4050 de 6 GB.
- Opciones de despliegue: al ser un checkpoint PyTorch `.pth` con `model_state_dict`, se carga con `torch.load` y la clase `SwinTransformer` del repositorio. No se documentan exportaciones a ONNX, TorchScript ni integraciones con vLLM, llama.cpp, Ollama o TGI (no aplican a un modelo de visión de este tipo).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la información proporcionada. Como referencia cualitativa, el modelo se sitúa en la categoría de clasificadores de imágenes de satélite basados en transformers jerárquicos (Swin, ViT) entrenados sobre NWPU-RESISC45, pero no se han encontrado en la información disponible métricas de otros modelos para establecer una comparación rigurosa.

| Modelo | Parametros | Contexto/Entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sathya77/swin-transformer-satellite | no disponible | 224×224 px | 81,2 % test acc (NWPU-RESISC45) | MIT | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Entrenado desde cero sobre NWPU-RESISC45, sin preentrenamiento; esto limita la precisión frente a modelos preentrenados en ImageNet u otros corpus de mayor escala.
- Confusiones frecuentes entre clases visualmente similares, como *dense residential* frente a *medium residential*, según indica el propio autor.
- Los objetos pequeños (barcos, depósitos de almacenamiento) pierden detalle a la resolución de entrada de 224×224 píxeles.
- La precisión del 81,2 % se reporta sobre un conjunto de test reservado; el rendimiento en imágenes de otras fuentes, sensores o resoluciones puede degradarse.
- El modelo no es multilingüe ni generativo: solo devuelve etiquetas de clase en inglés.
- Licencia MIT: permite uso comercial con atribución, pero el autor no ofrece garantías sobre el rendimiento en producción.
- No se documentan sesgos específicos ni evaluación por clase; el desequilibrio del dataset NWPU-RESISC45 puede afectar a clases con menos muestras.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de clasificación errónea en imágenes fuera de dominio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sathya77/swin-transformer-satellite
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/Sathya77/swin-transformer-satellite
- Código en GitHub: https://github.com/SathyaSantosh77/swin-transformer-satellite
- Paper Swin Transformer (Liu et al. 2021): https://arxiv.org/abs/2103.14030
- Dataset NWPU-RESISC45: http://www.escience.cn/people/JunweiHan/NWPU-RESISC45.html
