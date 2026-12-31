# tysirai/RadImageNet-ResNet50-Figshare-fold2

## Resumen

`tysirai/RadImageNet-ResNet50-Figshare-fold2` es un modelo de clasificacion de imagen medica en tres clases (meningioma, glioma y tumor pituitario) desarrollado por TysirAI. Se construye sobre un codificador ResNet-50 preentrenado con RadImageNet, el conjunto de radiologia de acceso abierto publicado por Mei et al. en 2022, y anade una cabeza lineal de regresion logistica entrenada sobre el conjunto Figshare de tumores cerebrales.

El modelo es el segundo de los cinco pliegues (fold 2) de una validacion cruzada de cinco particiones: cada pliegue se entrena con los otros cuatro y se evalua en el restante. En el pliegue 2 se reporta una exactitud balanceada de 0,847 (intervalo del 95 %: 0,816 a 0,875), una exactitud de 0,863 y un macro F1 de 0,850. No es un modelo de proposito general: es una sonda lineal congelada sobre un clasificador de imagenes radiologicas y esta marcado explicitamente como de uso exclusivo en investigacion, no para diagnostico.

El repositorio no contiene los pesos del codificador; la primera carga descarga `tysirai/RadImageNet-ResNet50@v1` desde Hugging Face en un commit fijado, verifica su SHA-256 y construye `model.safetensors` junto con `head.safetensors` para la cabeza. Requiere TysirAI 0.1.7 o superior. Su interes practico es metodologico: documenta un flujo reproducible de transferencia desde un preentrenamiento radiologico a una tarea clinica concreta, con receta, hiperparametros y particiones completas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-50 (CNN convolucional) congelada como extractor de caracteristicas, mas cabeza lineal de regresion logistica multiclase sobre caracteristicas estandarizadas |
| Parametros totales | no disponible (la cabeza se ajusta sobre 2 385 filas y 3 clases; dimensiones exactas no publicadas) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; la entrada es una imagen RGB de tamano H x W) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; sin variantes GGUF ni cuantizadas publicadas) |
| Idiomas soportados | no disponible (tarea de vision; sin componente de texto) |
| Licencia | MIT para codigo y pesos; datos de entrenamiento: RadImageNet (disponible bajo solicitud, terminos no especificados en el repositorio) y CC-BY-4.0 (Figshare) |
| Formato de pesos | safetensors (`model.safetensors` y `head.safetensors`); el codificador se descarga en la primera carga |
| Pipeline | image-classification |
| Clases | 3: meningioma, glioma, tumor pituitario |
| Tamano del repositorio | 0,0 GB (sin copia de los pesos del codificador) |
| Entrada | tensor de imagenes `(1, 3, H, W)` |
| Salidas | `cls:logits` `Tensor(B, C)`, `cls:probs` opcional, `cls:label` int64 opcional |

## Arquitectura y entrenamiento

La arquitectura combina un codificador convolucional ResNet-50, tomado del lanzamiento de RadImageNet en PyTorch (`RadImageNet_pytorch/ResNet50.pt`) y congelado durante todo el ajuste, con una cabeza de regresion logistica de scikit-learn. La estandarizacion de caracteristicas se pliega dentro de la propia cabeza. El codificador se usa en modo inferencia para extraer el slot `enc:features`; el modelo publicado no modifica ninguno de sus pesos.

El entrenamiento de la cabeza es una sonda lineal con receta `probe/1` (`src/tysirai/packs/brain/recipes/radimagenet-resnet50-figshare-v1.yaml`), ajustada sobre 2 385 filas de las particiones fold1, fold3, fold4 y fold5 de `tysirai/Figshare-Brain-Tumor-Cls@v1`. El parametro de regularizacion C se eligio entre 1e-05, 0,0001, 0,001, 0,01, 0,1, 1 y 10 sobre el 10 % de las filas de entrenamiento, agrupando por paciente (247 filas), con semilla 0, obteniendo el mejor valor de exactitud balanceada de 0,8812 con C = 1. El ajuste final se hizo con C = 1 sobre las 2 385 filas. El hardware usado fue una GPU NVIDIA L4 con CUDA 13.0, PyTorch 2.14.1+cu130 y Python 3.12.16.

Nota metodologica relevante: es uno de los cinco pliegues de una validacion cruzada, entrenado sin la particion sobre la que se evalua. La model card advierte explicitamente de que no debe evaluarse sobre otro pliegue, porque se entreno con ellos.

## Capacidades

- Clasificacion de imagenes radiologicas de cerebro en tres categorias: meningioma, glioma y tumor pituitario.
- Salida de logits y probabilidades por clase, por lo que permite umbrales de confianza personalizados o calibracion posterior.
- Reutilizacion de caracteristicas: el codificador ResNet-50 expone `enc:features`, aprovechable para tareas derivadas o clustering.
- Inferencia por lotes (`B` en el primer eje de la salida).
- No soporta tool calling ni function calling.
- No soporta razonamiento en varios pasos ni modo de pensamiento (no hay model card que mencione etiquetas think).
- No tiene capacidades multilingues ni de generacion de texto.
- No tiene capacidad de vision general: solo preprocesa imagenes medicas de ultrasonido, TAC o resonancia del ambito de entrenamiento.

## Casos de uso

- Investigacion en transferencia de aprendizaje radiologica: el modelo sirve como referencia reproducible para medir cuanto aporta un preentrenamiento con RadImageNet frente a uno con ImageNet en una tarea medica pequeña.
- Validacion de tuberias de clasificacion medica: al publicar receta, particiones y umbrales de fidelidad, permite comprobar la reproducibilidad de un pipeline de sonda lineal con un punto de comparacion conocido.
- Construccion de conjuntos de datos etiquetados asistidos: con exactitud balanceada de 0,847 en el pliegue 2, puede usarse para preseleccionar o priorizar imagenes en un estudio antes de la revision por un radiologo.
- Ejemplo educativo de despliegue de modelos medicos: el ejemplo de la model card muestra carga con `tysirai.load(...)` y clasificacion de una imagen de meningioma descargada de un repositorio de muestras, util en cursos de IA en imagen medica.
- Extraccion de caracteristicas congeladas: `enc:features` permite entrenar otras cabezas ligeras (por ejemplo, regresion o clasificacion binaria) sin volver a entrenar la CNN.
- Evaluacion de protocolos de validacion agrupados: al no haber agrupado por paciente en la resampling del intervalo, es un caso de estudio practico de como cambian los intervalos de confianza cuando se remuestrean slices frente a pacientes.
- Baselines en competiciones academicas: con licencia MIT y pesos redistribuibles, se puede incrustar como referencia de partida en tareas de clasificacion de tumores cerebrales.

## Benchmarks y rendimiento

Resultados reportados en la model card para el pliegue 2 (protocolo `brain/figshare-fold2@v1`), con entrenamiento en los pliegues 1, 3, 4 y 5:

| Metrica | Valor |
|---|---|
| Exactitud balanceada | 0,847 (intervalo del 95 %: 0,816 a 0,875, remuestreando slices) |
| Exactitud | 0,863 |
| Macro F1 | 0,850 |
| Exactitud balanceada en validacion (C seleccionado) | 0,8812 (247 filas, grupos enteros, semilla 0) |
| Tolerancias de fidelidad `cls:probs` | atol 0,0001, rtol 0 |
| Tolerancias de fidelidad `cls:logits` | atol 0,001, rtol 0 |
| Tolerancias de fidelidad `cls:label` | atol 0, rtol 0 |

La model card advierte de que el intervalo del 95 % se obtiene remuestreando slices; un panel que remuestree pacientes enteros dara un intervalo mas ancho. No se han publicado comparativas frente a otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Para un ResNet-50 en precision de 32 bits, la inferencia por lotes pequenos suele requerir entre 2 y 4 GB; el entrenamiento de la cabeza logistica se hizo sobre una NVIDIA L4.
- GPU recomendadas: NVIDIA L4 (utilizada en el ajuste, con CUDA 13.0 y PyTorch 2.14.1+cu130). Una RTX 4090, A100 o H100 es sobredimensionada para una sonda congelada.
- Cabe en GPU de consumo: si, en cualquier GPU reciente con 4 GB o mas de VRAM; tambien es viable en CPU para lotes pequenos.
- Opciones de despliegue: la libreria `tysirai` (>= 0.1.7) es la via documentada; no hay instrucciones publicadas para vLLM, llama.cpp, Ollama ni TGI, que ademas no aplican a un clasificador de imagen.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- La primera carga descarga el codificador y verifica su SHA-256, por lo que requiere acceso a red en el primer arranque.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/RadImageNet-ResNet50-Figshare-fold2 | ResNet-50 + cabeza logistica | no aplica (vision) | Exactitud balanceada 0,847 (pliegue 2) | MIT (pesos y codigo) | Hugging Face, pesos derivados en la primera carga |
| tysirai/RadImageNet-ResNet50-Figshare | ResNet-50 + cabeza logistica | no aplica (vision) | Exactitud balanceada reportada para el pliegue 1 en su model card | MIT | Hugging Face |
| tysirai/RadImageNet-ResNet50 | ResNet-50 | no aplica (vision) | no disponible (codificador base) | MIT | Hugging Face |
| RadImageNet original (BMEII-AI) | ResNet-50 y otros backbones | no aplica (vision) | no disponible en esta ficha | no disponible | GitHub del proyecto |

El resto de pliegues de la misma validacion cruzada (fold 1, 3, 4, 5) se mencionan en la model card pero no se detallan sus resultados.

## Limitaciones y advertencias

- Uso exclusivamente en investigacion: la model card indica "Research use only; not for diagnosis" y subraya que el ejemplo de software no constituye un diagnostico.
- Riesgo de evaluacion incorrecta: el pliegue 2 se entreno con las particiones 1, 3, 4 y 5, de modo que evaluarlo sobre otro pliegue produce fuga de datos.
- Intervalos de confianza optimistas si se remuestrean slices en lugar de pacientes, tal como advierte la model card.
- Cabeza lineal: no se ha reentrenado el codificador; la capacidad de adaptacion a dominios distintos de Figshare es limitada.
- Licencia de datos: RadImageNet se distribuye bajo solicitud y sus terminos no estan especificados en el repositorio, lo que condiciona su uso comercial aunque los pesos sean MIT.
- Idiomas no aplicables; no hay componente textual.
- Sesgos conocidos por subpoblacion, sexo o tipo de equipo no documentados en la informacion disponible.
- No se han publicado analisis de calibracion, curvas ROC ni matrices de confusion en la informacion proporcionada.
- Tamano del conjunto de entrenamiento reducido (2 385 filas), con el consiguiente riesgo de sobreajuste en la cabeza y de generalizacion limitada.
- El repositorio pesa 0,0 GB porque no incluye los pesos del codificador; cualquier despliegue sin red requiere precargar manualmente las dos piezas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/RadImageNet-ResNet50-Figshare-fold2
- Codificador base: https://huggingface.co/tysirai/RadImageNet-ResNet50
- Pliegue 1 de la validacion cruzada: https://huggingface.co/tysirai/RadImageNet-ResNet50-Figshare
- Articulo de RadImageNet (Mei et al., 2022): https://doi.org/10.1148/ryai.210315
- Codigo original de RadImageNet: https://github.com/BMEII-AI/RadImageNet
- Receta de entrenamiento: https://github.com/tysirai/tysirai/blob/20add00e96d2bb6aa59a0245eaa68650f29c4f85/src/tysirai/packs/brain/recipes/radimagenet-resnet50-figshare-v1.yaml
- Repositorio de ejemplos y muestra de imagen: https://github.com/tysirai/examples/blob/samples-v1/samples/README.md
- Muestra de ejemplo (meningioma): https://raw.githubusercontent.com/tysirai/examples/samples-v1/samples/brain/meningioma.jpg
