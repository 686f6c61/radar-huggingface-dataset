# tysirai/RadImageNet-ResNet50-Figshare-fold5

## Resumen

`tysirai/RadImageNet-ResNet50-Figshare-fold5` es un clasificador de imagenes medicas de tipo multiclase desarrollado por TysirAI, consistente en una sonda lineal (regresion logistica) entrenada sobre las caracteristicas congeladas de un encoder ResNet50 preentrenado en RadImageNet. Clasifica imagenes de resonancia magnetica cerebral en tres clases de tumor: meningioma, glioma y tumor pituitario. Forma parte de una validacion cruzada de cinco particiones: este checkpoint corresponde al fold 5 y se entreno excluyendo precisamente esa particion (fold1, fold2, fold3 y fold4), por lo que es el unico de la serie evaluable sobre el fold 5.

El modelo no redistribuye los pesos del encoder: en la primera carga descarga `tysirai/RadImageNet-ResNet50@v1` desde Hugging Face con un commit fijado, verifica su SHA-256 y reconstruye `model.safetensors`, mientras que `head.safetensors` contiene la cabeza lineal. El repositorio ocupa 0.0 GB porque solo almacena la cabeza.

Su relevancia es metodologica: ejemplifica un flujo de transfer learning reproducible (encoder congelado + sonda lineal) con metricas reportadas en el fold no visto, lo que permite auditar el rendimiento real de una adaptacion ligera de un modelo medico de dominio especifico sin reentrenar la red completa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN ResNet50 (encoder congelado) + cabeza lineal de regresion logistica scikit-learn |
| Parametros totales | No disponible (el encoder ResNet50 ronda los 25,6 M; no consta en la informacion proporcionada) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (tarea de clasificacion de imagenes) |
| Licencia | MIT (codigo y pesos); datos: RadImageNet bajo solicitud, Figshare CC-BY-4.0 |
| Formato de pesos | `model.safetensors` (encoder, descargado en la primera carga) y `head.safetensors` (cabeza lineal) |

## Arquitectura y entrenamiento

La arquitectura es una ResNet50 tomada del paquete PyTorch de RadImageNet, usada como extractor de caracteristicas congeladas (`enc:features`). Sobre esas caracteristicas se ajusta una regresion logistica multiclase implementada con scikit-learn sobre caracteristicas estandarizadas, con la estandarizacion integrada en la cabeza. El hiperparametro de regularizacion explora C en {1e-05, 0,0001, 0,001, 0,01, 0,1, 1, 10} y se selecciona C = 1 obteniendo un balanced accuracy de 0,9022 sobre 256 filas (10 % de las filas de entrenamiento, agrupadas por paciente). La semilla es 0.

El entrenamiento se realizo con la receta `probe/1` del archivo `src/tysirai/packs/brain/recipes/radimagenet-resnet50-figshare-v1.yaml`, sobre el dataset `tysirai/Figshare-Brain-Tumor-Cls@v1` en sus particiones fold1, fold2, fold3 y fold4, con un total de 2.421 filas. El ajuste se ejecuto en una GPU NVIDIA L4 con CUDA 13.0, PyTorch 2.14.1+cu130 y Python 3.12.16. El encoder procede de un preentrenamiento en RadImageNet (Mei et al., Radiology: Artificial Intelligence 2022). No se emplearon tecnicas de RLHF, DPO ni ajuste del encoder.

## Capacidades

- Clasificacion de imagenes medicas multiclase en tres categorias de tumor cerebral: meningioma, glioma y tumor pituitario.
- Extraccion de caracteristicas de imagen por el encoder ResNet50 subyacente (`enc:features`).
- Devuelve logits (`cls:logits`, tensor `(B, C)`), probabilidades (`cls:probs`, opcional) y etiqueta predicha (`cls:label`, int64, opcional).
- Procesamiento por lotes (`B`) de imagenes RGB.
- Integracion en el ecosistema TysirAI mediante `tysirai.load("hf://...@v1")`; requiere TysirAI v0.1.7 o superior.
- Fidelidad numerica documentada frente a la referencia: `cls:probs` con atol 0,0001, `cls:logits` con atol 0,001 y `cls:label` exacto.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un clasificador puro.

## Casos de uso

- Investigacion academica en clasificacion de tumores cerebrales: permite reutilizar el preentrenamiento de RadImageNet y reproducir una linea base de sonda lineal con resultados por particion, util para comparar con modelos entrenados de extremo a extremo.
- Validacion de metodologias de transfer learning: al existir cinco checkpoint (uno por fold), se puede auditar el sesgo de particion y comprobar que la metrica del fold 5 se obtuvo sin ver esa particion.
- Prototipado rapido de sistemas de triage en entornos de investigacion: la cabeza lineal y el encoder pueden ejecutarse sobre un L4 o GPUs de gama similar, con coste de despliegue bajo comparado con entrenar una CNN medica completa.
- Filtrado preliminar de conjuntos de datos: clasificar automaticamente imagenes de RadImageNet o de estudios propios para detectar etiquetas incoherentes antes de un estudio a mayor escala.
- Ensenanza y demostracion de pipelines de vision medica: el ejemplo incluido (imagen `brain/meningioma.jpg` del repositorio de ejemplos) sirve como caso de referencia reproducible en notebooks, con aviso explicito de que la salida no es diagnostico.
- Benchmark interno de encoders: sirve como vara de medir frente a otros backbones (ViT, ConvNeXt, DenseNet) evaluados con la misma receta y protocolo de fold 5.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre el fold 5 (protocolo `brain/figshare-fold5@v1`):

| Metrica | Valor |
|---|---|
| Balanced accuracy | 0,828 (intervalo del 95 %: 0,800 a 0,857) |
| Accuracy | 0,844 |
| Macro F1 | 0,824 |

El intervalo se obtiene remuestreando cortes individuales; el propio autor advierte de que un remuestreo por pacientes completos daria un intervalo mas ancho. No se han publicado resultados comparativos frente a otros modelos en la informacion disponible.

## Requisitos de hardware

- Inferencia dominada por el encoder ResNet50, que ronda los 25,6 M de parametros; con pesos en float32 ocuparia del orden de 100 MB, aunque el tamano exacto no consta en la informacion proporcionada.
- GPU recomendada: NVIDIA L4, que es la utilizada durante el ajuste de la cabeza; tambien es viable en GPUs de consumo como RTX 3090 o RTX 4090, y cabe sin problemas en GPUs con 8 GB o mas.
- Tareas de ajuste del probe: al estar la cabeza en scikit-learn sobre caracteristicas extraidas, el cuello de botella es la extraccion de caracteristicas, no el entrenamiento.
- Opciones de despliegue: el modelo se carga con la libreria `tysirai` (v0.1.7 o superior); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo generativo.
- Latencia y throughput: no disponibles; no se han publicado mediciones.
- La primera carga requiere acceso a red para descargar el encoder desde Hugging Face y verificar su SHA-256.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/RadImageNet-ResNet50-Figshare-fold5 | No disponible | No aplica | Balanced accuracy 0,828 en fold 5 | MIT (pesos y codigo) | Publico con descarga del encoder en la primera carga |
| tysirai/RadImageNet-ResNet50-Figshare | No disponible | No aplica | No disponible (corresponde al fold 1) | MIT | Publico |
| tysirai/RadImageNet-ResNet50 | No disponible | No aplica | No disponible (encoder base, sin cabeza) | No disponible | Publico |

No se conocen en la informacion proporcionada otros modelos comparables en la misma categoria de clasificacion de tumores cerebrales sobre RadImageNet/Figshare.

## Limitaciones y advertencias

- Uso exclusivamente de investigacion; la propia model card advierte de que no es para diagnostico, y el ejemplo de software aclara que la salida no constituye un diagnostico.
- Este checkpoint se entreno con fold1 a fold4: puntuarlo sobre cualquier fold distinto del 5 produce fuga de datos y metricas infladas.
- El intervalo de confianza del balanced accuracy (0,800-0,857) se calcula remuestreando cortes; la variabilidad por paciente es mayor.
- El encoder esta congelado: la capacidad de adaptacion a dominios distintos del de RadImageNet y Figshare es limitada.
- El encoder no se distribuye en el repositorio: la carga depende de la disponibilidad de `tysirai/RadImageNet-ResNet50` en Hugging Face en el commit fijado y de la verificacion SHA-256.
- Los terminos de uso de RadImageNet no estan especificados en el repositorio (datos disponibles bajo solicitud); el dataset de Figshare es CC-BY-4.0.
- El autor indica que el ajuste no registro un commit que contenga su codigo y que el encoder se leyo de una copia local, por lo que la reproduccion exacta del artefacto tiene una salvedad documentada.
- No se reportan sesgos por subgrupo de pacientes (edad, sexo, equipo) ni evaluacion de calibracion; riesgo de alucinacion no aplicable por ser un clasificador, pero si de falsos positivos y negativos con implicaciones si se usa fuera de investigacion.

## Enlaces

- Hugging Face: https://huggingface.co/tysirai/RadImageNet-ResNet50-Figshare-fold5
- Encoder base: https://huggingface.co/tysirai/RadImageNet-ResNet50
- Otro fold de la serie: https://huggingface.co/tysirai/RadImageNet-ResNet50-Figshare
- Dataset de entrenamiento: https://huggingface.co/datasets/tysirai/Figshare-Brain-Tumor-Cls
- Repositorio de la libreria y receta: https://github.com/tysirai/tysirai/blob/20add00e96d2bb6aa59a0245eaa68650f29c4f85/src/tysirai/packs/brain/recipes/radimagenet-resnet50-figshare-v1.yaml
- Ejemplos de uso: https://github.com/tysirai/examples/blob/samples-v1/samples/README.md
- Paper RadImageNet: https://doi.org/10.1148/ryai.210315
- Codigo y pesos originales de RadImageNet: https://github.com/BMEII-AI/RadImageNet
