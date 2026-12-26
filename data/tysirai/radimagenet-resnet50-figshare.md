# tysirai/RadImageNet-ResNet50-Figshare

## Resumen

tysirai/RadImageNet-ResNet50-Figshare es un clasificador multiclase de imagenes radiologicas publicado por TysirAI en el Hub de Hugging Face. Se trata de un modelo de vision por computador basado en una ResNet-50 preentrenada con el conjunto RadImageNet (Mei et al., 2022) y a la que se ha anadido una cabeza lineal para clasificar tumores cerebrales en tres clases: meningioma, glioma y tumor pituitario. El modelo se distribuye como un pack "hosted" de la libreria `tysirai`, con interfaz de entrada `images` y salidas `cls:logits`, `cls:probs` y `cls:label`.

El encoder procede de los pesos originales de RadImageNet (`ResNet50.pt`, release PyTorch del repositorio BMEII-AI) y permanece congelado. La cabeza es una regresion logistica de scikit-learn ajustada sobre caracteristicas estandarizadas, con C = 0,01 seleccionado por balanced accuracy sobre 269 filas de validacion (10 % de los pacientes de los folds 2 a 5, semilla 0) y reentrenada sobre las 2522 filas restantes. Sobre el fold 1 del protocolo `brain/figshare@v1` obtiene balanced accuracy 0,896 (IC 95 %: 0,869-0,922 por paciente), accuracy 0,897 y macro F1 0,884.

Es relevante como ejemplo de transferencia desde un checkpoint de dominio radiologico publico hacia una tarea clinica concreta, con pesos MIT, interfaz estandarizada y un conjunto de fidelidad documentado. El modelo tiene 23,5 millones de parametros y un tamano de repositorio de 0,1 GB, por lo que cabe en cualquier GPU consumer para inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-50 (CNN convolucional) con cabeza de regresion logistica multiclase |
| Parametros totales | 23.567.299 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, sin ventana de texto) |
| Tipos de cuantizacion | no disponible (checkpoint en safetensors; no se documentan versiones cuantizadas) |
| Idiomas soportados | no disponibles (modelo de imagen) |
| Licencia | MIT (codigo y pesos); datos de entrenamiento: RadImageNet bajo solicitud, Figshare CC-BY-4.0 |
| Formato de pesos | safetensors (libreria `tysirai`) |

## Arquitectura y entrenamiento

El modelo es una red neuronal convolucional ResNet-50 de 23 millones de parametros, inicializada con los pesos de RadImageNet publicados por Mei et al. en el repositorio BMEII-AI/RadImageNet. El encoder se mantiene congelado y se emplea como extractor de caracteristicas. Sobre esas caracteristicas se ajusta una cabeza lineal implementada como regresion logistica de scikit-learn, en la que la estandarizacion de caracteristicas va plegada dentro de la propia cabeza. El hiperparametro de regularizacion C = 0,01 se eligio por balanced accuracy sobre 269 filas (10 % de los pacientes de los folds 2 a 5, semilla 0) y la cabeza definitiva se reentreno con las 2522 filas de los cuatro folds.

Los datos de entrenamiento de la cabeza son `tysirai/Figshare-Brain-Tumor-Cls@v1`, con etiquetas de tipo de tumor (meningioma, glioma, tumor pituitario). El pretraining del encoder utiliza RadImageNet, un conjunto radiologico abierto distribuido bajo solicitud y con terminos no detallados en el repositorio. No se documenta entrenamiento con RLHF, DPO ni tecnicas de alineacion, algo esperable en un clasificador de imagen. El protocolo de evaluacion establecido es `brain/figshare@v1` y el conjunto de fidelidad reportado (`fidelity`) fija tolerancias de 0,0001 para `cls:probs` y 0,001 para `cls:logits`.

## Capacidades

- Clasificacion multiclase de imagenes radiologicas en tres categorias de tumor cerebral: meningioma, glioma y tumor pituitario.
- Salida de logits (`cls:logits`), probabilidades (`cls:probs`) y etiqueta predicha (`cls:label`) en un tensor de formas (B, C) y (B) respectivamente.
- Uso como extractor de caracteristicas fijo, ya que el encoder congelado se puede reutilizar para otras tareas de imagen medica.
- Interfaz unificada mediante la libreria `tysirai` (`tysirai.load("hf://tysirai/RadImageNet-ResNet50-Figshare@v1")`) y pack hosted estandarizado.
- No soporta tool calling, agentes, razonamiento multi-paso, generacion de texto ni capacidades multilingues; es un modelo exclusivamente de vision.
- No dispone de modo de pensamiento ni etiquetas think ni capacidades de audio.

## Casos de uso

- Triaje preliminar en investigacion de neuroimagen: permitir que un pipeline de investigacion etiquete imagenes de resonancia magnetica cerebral en las tres clases del modelo antes de una revision manual.
- Extraccion de caracteristicas para tareas derivadas: usar el encoder congelado como backbone en clasificadores de otras patologias o modalidades, dado que proviene de un pretraining radiologico especifico.
- Generacion de conjuntos etiquetados para experimentos controlados: aplicar el modelo a lotes de imagenes para construir particiones iniciales que luego se validan con un especialista.
- Comparacion de tecnicas de transfer learning: el modelo actua como referencia de baseline lineal sobre RadImageNet frente a metodos de ajuste fino completo o de adaptacion como LoRA o cabezas mas profundas.
- Docencia y demostracion de pipelines de IA medica: la interfaz simple (entrada `images`, salida `cls:probs`) y los 0,1 GB del repo lo hacen adecuado para laboratorios practicos sobre clasificacion de imagen medica.
- Monitorizacion de deriva en entornos de investigacion: ejecutar el modelo periodicamente sobre lotes anonimizados y medir la distribucion de predicciones para detectar cambios en la poblacion de datos de estudio.
- Evaluacion comparativa reproducible: el protocolo `brain/figshare@v1` y el conjunto de fidelidad permiten reproducir las metricas (balanced accuracy 0,896 en fold 1) y comparar nuevas cabezas frente a esta linea base.

## Benchmarks y rendimiento

Los unicos resultados publicados figuran en la model card y corresponden a la evaluacion interna del protocolo `brain/figshare@v1`, sin comparativa frente a otros modelos.

| Metrica | Valor (fold 1) | Detalle |
|---|---|---|
| Balanced accuracy | 0,896 | IC 95 %: 0,869-0,922 (por paciente) |
| Accuracy | 0,897 | — |
| Macro F1 | 0,884 | — |
| Fidelidad `cls:probs` | atol 0,0001; rtol 0 | conjunto de fidelidad `fidelity` |
| Fidelidad `cls:logits` | atol 0,001; rtol 0 | conjunto de fidelidad `fidelity` |
| Fidelidad `cls:label` | atol 0; rtol 0 | conjunto de fidelidad `fidelity` |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, AUC, sensibilidad y especificidad por clase) en la informacion disponible. Tampoco hay comparativa con modelos como ViT-B/16, EfficientNet o Swin, ni datos por clase o curvas ROC.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,2-0,5 GB en FP32 para lotes pequenos, al tratarse de un modelo de 23,5 millones de parametros y 0,1 GB de pesos. En FP16 el peso del checkpoint se reduce a unos 50 MB y el uso de memoria puede bajar de 0,2 GB para lotes de una a cuatro imagenes.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; modelos como NVIDIA T4, RTX 3060, RTX 4090, A100 o H100 funcionan sin problema, aunque la capacidad queda muy por encima de las necesidades del modelo.
- Cabe en GPU consumer sin restricciones: si, desde iGPU modestas y GPUs de portatil hasta RTX 4090, al no superar los 0,5 GB de VRAM en configuracion tipica.
- Opciones de despliegue: la libreria `tysirai` (referencia en la model card), PyTorch por conversion del checkpoint safetensors y servidores estandar de inferencia de vision como ONNX Runtime o TorchServe tras exportar; vLLM, llama.cpp y TGI no son aplicables porque el modelo es exclusivamente de imagen.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; con 23,5 millones de parametros una ResNet-50 suele procesar decenas a cientos de imagenes por segundo en GPUs consumer, pero no hay mediciones publicadas para este pack.

## Comparativa con modelos similares

| Modelo | Parametros | Dominio y tarea | Contexto o resolucion | Metricas publicadas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| tysirai/RadImageNet-ResNet50-Figshare | 23,5 M | Clasificacion de tumores cerebrales (3 clases) | Imagen radiologica, resolucion no especificada | Balanced accuracy 0,896 en fold 1 | MIT (pesos y codigo) | Hugging Face |
| RadImageNet ResNet-50 (checkpoint original BMEII-AI) | 23,5 M aprox. | Encoder radiologico general (1000+ patologias en pretraining) | Imagen radiologica | Se reporta la transferencia de RadImageNet frente a ImageNet en el paper de Mei et al. | RadImageNet bajo solicitud de uso (terminos no detallados) | Repositorio BMEII-AI |
| Backbone ImageNet ResNet-50 | 25,6 M (cabeza 1000 clases) | Clasificacion de imagenes naturales | 224x224 tipico | Metricas ImageNet-1k disponibles en literatura | Apache 2.0 o MIT segun la implementacion | Amplia |
| Modelos especificos de clasificacion de tumores cerebrales con ResNet/ViT en la literatura | No disponible | Clasificacion de tumores cerebrales | Imagen MRI | No disponible en la informacion suministrada | Variadas | Hub y repositorios academicos |

La informacion proporcionada no permite cuantificar la ventaja de este modelo frente al backbone original de RadImageNet ni frente a alternativas de la misma tarea con resultados publicados. No se dispone de datos de un modelo comparable exacto.

## Limitaciones y advertencias

- Uso unicamente de investigacion: la propia model card advierte "Research use only; not for diagnosis". No debe emplearse en decision clinica ni diagnostica.
- Sesgos y generalizacion desconocidos: no se detalla la composicion demografica del dataset Figshare-Brain-Tumor-Cls, ni la modalidad (T1, T2, FLAIR), ni los escaneres o protocolos empleados. El modelo puede fallar fuera de la distribucion de entrenamiento.
- Riesgo de clasificacion incorrecta: las metricas son agregadas (balanced accuracy 0,896 en un solo fold) y no se publican matrices de confusion, sensibilidad o especificidad por clase, por lo que el rendimiento sobre clases concretas es desconocido.
- Limitaciones de entrada: no se documenta la resolucion esperada, el preprocesamiento obligatorio, la normalizacion ni el manejo de imagenes en distintas orientaciones.
- Licencias de datos de entrenamiento: los pesos son MIT, pero los datos de RadImageNet se distribuyen bajo solicitud y con terminos no detallados en el repositorio, y los datos de Figshare se declaran CC-BY-4.0. El uso comercial puede requerir revisar las condiciones del conjunto RadImageNet.
- Cabeza lineal sencilla: al ser una regresion logistica sobre caracteristicas congeladas, la capacidad de modelar relaciones complejas queda limitada en comparacion con un ajuste fino del backbone.
- Unico fold evaluado: solo hay metricas publicadas del fold 1 del protocolo `brain/figshare@v1`; el resto de folds no se reportan en la informacion disponible.
- No soporta idiomas ni texto: no puede utilizarse como elemento de pipelines de lenguaje; solo consume imagenes y devuelve vectores de clasificacion.
- Repositorio con cero descargas y cero likes en el momento de la consulta: no existe evidencia externa de validacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/tysirai/RadImageNet-ResNet50-Figshare
- Paper RadImageNet (Mei et al., 2022, Radiology: Artificial Intelligence 4(5): e210315): https://doi.org/10.1148/ryai.210315
- Repositorio original de codigo y pesos: https://github.com/BMEII-AI/RadImageNet
- Pesos PyTorch originales (RadImageNet_pytorch/ResNet50.pt): https://github.com/BMEII-AI/RadImageNet
- Dataset de entrenamiento citado: tysirai/Figshare-Brain-Tumor-Cls@v1 (referencia en la model card; sin URL directa en la informacion disponible)
