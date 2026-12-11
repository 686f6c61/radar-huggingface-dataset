# visresearch/APS

## Resumen

APS (Asymmetric Patch Sampling) es una estrategia de muestreo asimetrico de parches para aprendizaje contrastivo, presentada en el articulo "Asymmetric Patch Sampling for Contrastive Learning" y publicada en la revista Pattern Recognition en 2025. No se trata de un modelo de lenguaje generativo, sino de un metodo de preentrenamiento autosupervisado para vision por computador que produce codificadores ViT (Vision Transformer) preentrenados. El repositorio de Hugging Face (visresearch/APS) contiene los pesos y el codigo de referencia en PyTorch para reproducir el preentrenamiento y el ajuste fino.

El problema que aborda es la falta de asimetria en las vistas generadas por los metodos contrastivos habituales, que limita la calidad de las representaciones aprendidas. APS introduce un muestreo de parches asimetrico que fuerza al codificador a aprender representaciones mas discriminativas, con una mejora reportada de hasta un 2,5 % en precision de ajuste fino sobre CIFAR100 respecto a metodos autosupervisados existentes, y con menor coste de memoria y computo durante el entrenamiento.

Es relevante para investigadores que trabajen en aprendizaje autosupervisado y en clasificacion de imagenes con presupuestos de computo ajustados, ya que ofrece una alternativa eficiente a metodos como SimCLR, MoCo o DINO, con pesos preentrenados en tres tamanos de ViT (tiny, small y base) y en dos familias de datasets (CIFAR10/100 e ImageNet-1K).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-Tiny/2, ViT-Small/2, ViT-Base/2) con parche de 2x2 |
| Parametros totales | no disponible (depende del tamano ViT seleccionado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | CC-BY-NC 4.0 |
| Formato de pesos | .pth (checkpoints de PyTorch) |

## Arquitectura y entrenamiento

APS se basa en un codificador Vision Transformer con parches de 2x2 (denotado ViT-*/2), disponible en tres configuraciones: tiny, small y base. El metodo de preentrenamiento es contrastivo autosupervisado y su innovacion central es el muestreo asimetrico de parches: en lugar de generar dos vistas simetricas de la misma imagen, se construyen vistas con distribuciones de parches deliberadamente distintas, lo que incrementa la asimetria de apariencia entre ambas y mejora la calidad de las representaciones aprendidas.

El preentrenamiento se realiza sobre CIFAR10, CIFAR100 e ImageNet-1K, con configuraciones de 1600 y 3200 epocas segun el experimento. El repositorio incluye los scripts `main_pretrain.py` y `main_finetune.py`, con argumentos para seleccionar arquitectura, dataset, ruta de datos y numero de epocas. No se especifican en la informacion disponible el numero exacto de tokens de entrenamiento, la composicion detallada del dataset ni el uso de RLHF/DPO (no aplicable en este contexto). El articulo destaca que APS es mas eficiente en memoria y computo que otros metodos autosupervisados durante el entrenamiento.

## Capacidades

- Extraccion de representaciones visuales autosupervisadas mediante ViT preentrenado.
- Clasificacion de imagenes por ajuste fino sobre CIFAR10 y CIFAR100 (resultados reportados en la model card).
- Aprendizaje contrastivo con muestreo asimetrico de parches como estrategia de preentrenamiento.
- Transferencia a tareas de vision descendentes mediante ajuste fino supervisado.
- Entrenamiento eficiente en memoria y computo en comparacion con otros metodos autosupervisados.
- No soporta generacion de texto, tool calling, agentes, capacidades multilingues ni modos de razonamiento explicitos.

## Casos de uso

- Clasificacion de imagenes de bajo presupuesto: partir de los pesos ViT-Small/2 preentrenados con APS y ajustar sobre un dataset propio de pocas clases, aprovechando la eficiencia de memoria del metodo.
- Investigacion en aprendizaje autosupervisado: usar APS como linea base reproducible para comparar estrategias de muestreo de parches frente a SimCLR, MoCo o DINO en CIFAR e ImageNet.
- Prototipado rapido en vision: emplear los checkpoints ViT-Tiny/2 para experimentos en entornos con GPU de gama media, dado su menor coste computacional.
- Extraccion de caracteristicas para recuperacion de imagenes: utilizar el codificador preentrenado como extractor de embeddings y construir un indice vectorial para busqueda por similitud.
- Ajuste fino en dominios especificos: reentrenar el codificador sobre datasets medicos, satelitales o industriales con pocas muestras etiquetadas, aprovechando las representaciones genericas aprendidas.
- Docencia y reproduccion de articulos: ejecutar los scripts de preentrenamiento y ajuste fino incluidos para validar los resultados publicados en Pattern Recognition.

## Benchmarks y rendimiento

Resultados de precision reportados en la model card (exactitud de ajuste fino):

| Dataset | Epocas | ViT-Tiny/2 | ViT-Small/2 | ViT-Base/2 |
|---|---|---|---|---|
| CIFAR10 | 1600 | 97,2 % | 98,1 % | 98,2 % |
| CIFAR10 | 3200 | 97,5 % | 98,2 % | 98,3 % |
| CIFAR100 | 1600 | 83,4 % | 84,9 % | 85,9 % |
| CIFAR100 | 3200 | 83,4 % | 85,3 % | 86,0 % |

La model card indica una mejora de 2,5 % en precision de ajuste fino sobre CIFAR100 respecto a metodos autosupervisados existentes. No se han publicado en la informacion disponible resultados de benchmarks en ImageNet-1K ni comparaciones numericas detalladas con SimCLR, MoCo o DINO.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el tamano del repositorio es de 8,9 GB, lo que sugiere checkpoints de varios tamanos ViT.
- GPU recomendadas: no especificadas en la informacion disponible; por el tamano de los modelos ViT-Tiny/Small/Base, caben en GPU consumer como RTX 3060, RTX 4090 o superiores, aunque el preentrenamiento completo a 1600-3200 epocas requiere mayor capacidad.
- Cabe en GPU consumer: previsiblemente si para ajuste fino e inferencia de ViT-Tiny y ViT-Small; el preentrenamiento completo puede requerir varias GPU o mayor VRAM.
- Opciones de despliegue: el repositorio proporciona codigo PyTorch (`main_pretrain.py`, `main_finetune.py`); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a un modelo de vision de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Arquitectura | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| APS (visresearch) | Autosupervisado vision | ViT-Tiny/Small/Base | Imagenes (parches 2x2) | CC-BY-NC 4.0 | Hugging Face |
| SimCLR | Autosupervisado vision | ResNet / ViT | Imagenes | Codigo abierto (varia) | Repositorios publicos |
| MoCo v3 | Autosupervisado vision | ViT | Imagenes | Codigo abierto (varia) | Repositorios publicos |
| DINO | Autosupervisado vision | ViT | Imagenes | Codigo abierto (varia) | Repositorios publicos |

No se dispone en la informacion proporcionada de datos numericos comparativos directos con estos metodos; la model card solo afirma una mejora de 2,5 % en CIFAR100 frente a metodos autosupervisados existentes.

## Limitaciones y advertencias

- Licencia CC-BY-NC 4.0: prohibido el uso comercial sin autorizacion expresa.
- Modelo de vision, no de lenguaje: no admite generacion de texto, tool calling ni agentes.
- Los resultados publicados se limitan a CIFAR10, CIFAR100 e ImageNet-1K; no hay evidencia de rendimiento en otros dominios.
- No se documentan sesgos especificos, pero al ser un modelo entrenado sobre datasets de imagenes genericos puede heredar sesgos de representacion de esos datasets.
- Riesgo de sobreajuste en ajuste fino con pocos datos, comun en ViT de pequeno tamano.
- No se especifican requisitos de hardware ni latencias, lo que dificulta la planificacion de produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que limita la validacion comunitaria.
- No se proporcionan pesos en formato GGUF ni cuantizaciones listas para despliegue ligero.

## Enlaces

- Hugging Face: https://huggingface.co/visresearch/APS
- Repositorio de pesos: https://huggingface.co/visresearch/aps/tree/main
- Articulo en arXiv: https://arxiv.org/abs/2306.02854
- Articulo en Pattern Recognition (ScienceDirect): https://www.sciencedirect.com/science/article/pii/S0031320324007635
