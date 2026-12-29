# tysirai/RadImageNet-ResNet50-Figshare

## Resumen

tysirai/RadImageNet-ResNet50-Figshare es un clasificador de imagenes medicas de tipo tumor cerebral publicado por TysirAI en formato "hosted" (paquete Propio de la libreria `tysirai`) y almacenado en el Hub de Hugging Face. Distingue tres clases: meningioma, glioma y tumor pituitario. Se construye como una sonda lineal (regresion logistica de scikit-learn) sobre las caracteristicas extraidas de un encoder ResNet50 preentrenado en RadImageNet, que se mantiene congelado durante el ajuste.

El modelo no se entrena de cero: reutiliza los pesos de RadImageNet-ResNet50 (Mei et al., Radiology: Artificial Intelligence, 2022), un dataset de pretraining radiologico, y solo ajusta una cabeza lineal sobre el dataset Figshare Brain Tumor. Esta aproximacion reduce mucho el coste computacional y el riesgo de sobreajuste en conjuntos medicos pequenos, cosa que encaja con su uso previsto como herramienta de investigacion y transferencia.

Es relevante ahora por su publicacion reciente (25 de diciembre de 2026) y por servir de ejemplo de receta reproducible con protocolo de validacion por pacientes (folds 2 a 5 para entrenamiento, fold 1 para test). Su licencia MIT y la disponibilidad de pesos en safetensors facilitan la integracion en pipelines de investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet50 (encoder congelado) + cabeza lineal (regresion logistica multiclase) |
| Parametros totales | 23.567.299 (metadatos de Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de vision) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precision no especificada) |
| Idiomas soportados | no disponible (modelo de clasificacion de imagenes) |
| Licencia | MIT (codigo y pesos); datos de entrenamiento: RadImageNet bajo solicitud y Figshare CC-BY-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es una sonda lineal sobre un encoder ResNet50 congelado. El encoder proviene de RadImageNet (Mei et al., 2022), un conjunto de pretraining radiologico, y sus pesos se incluyen en la carpeta del modelo. La cabeza es una regresion logistica multiclase de scikit-learn con estandarizacion de caracteristicas integrada en la propia cabeza, ajustada con `C = 0.01`. No hay fine-tuning del encoder.

El ajuste se realizo con la receta `probe/1` sobre 2.522 filas del dataset `tysirai/Figshare-Brain-Tumor-Cls@v1`, concretamente los folds 2, 3, 4 y 5. La seleccion de hiperparametros (`C` en {1e-05, 1e-4, 1e-3, 0.01, 0.1, 1, 10}) se hizo sobre un 10% de las filas de entrenamiento agrupadas por paciente (269 filas, balanced accuracy 0.8655), con semilla 0 y `max_iter = 1000`. El entrenamiento se ejecuto en una NVIDIA L4 con CUDA 13.0, PyTorch 2.14.1+cu130 y Python 3.12.16.

## Capacidades

- Clasificacion multiclase de imagenes medicas de resonancia magnetica cerebral en tres clases: meningioma, glioma y tumor pituitario.
- Salida de logits (`cls:logits`, tensor `Tensor(B, C)`), probabilidades (`cls:probs`, opcional) y etiqueta predicha (`cls:label`, `Tensor(B)` int64, opcional).
- Inferencia por lotes sobre imagenes de entrada (`images` de tipo `image`).
- No es un modelo generativo: no produce texto, no tiene modo de razonamiento ni tool calling.
- No dispone de capacidades multilingues ni de vision abierta: la imagen de entrada asume el preprocesamiento de radiologia.
- No soporta agentes ni razonamiento multi-paso (es un clasificador discriminativo).

## Casos de uso

- Apoyo a investigacion clinica retrospectiva: clasificar automaticamente resonancias cerebrales de un estudio para agrupar casos por tipo de tumor (meningioma, glioma, pituitario) antes del analisis estadistico.
- Seleccion rapida de cohortes en investigacion: dado un archivador de imagenes sin etiquetar, obtener una preclasificacion que reduce el trabajo manual de cribado.
- Validacion de modelos de clasificacion: usar este probe como baseline sobre el protocolo brain/figshare@v1 para comparar con modelos nuevos en la misma particion.
- Prototipos de triaje en entornos controlados de investigacion: suministrar al sistema una probabilidad por clase (con `cls:probs`) que un medico pueda revisar, nunca como decision automatica.
- Integracion en pipelines MLOps de laboratorio: cargar el modelo con `tysirai.load("hf://tysirai/RadImageNet-ResNet50-Figshare@v2")` y procesar lotes de imagenes en un servicio Python.
- Estudio de transferencia de pretraining radiologico: evaluar hasta que punto un ResNet50 entrenado en RadImageNet transfiere bien a clasificacion de tumores cerebrales con una sonda lineal ligera.
- Docencia y benchmark educativo: demostrar el flujo sonda lineal sobre encoder congelado con metricas publicadas y una receta YAML reproducible.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| Balanced accuracy | 0,896 (IC 95%: 0,869 a 0,922) | Fold 1 (protocolo brain/figshare@v1) |
| Accuracy | 0,897 | Fold 1 |
| Macro F1 | 0,884 | Fold 1 |

Notas: el intervalo del balanced accuracy se obtiene remuestreando slices, no pacientes completos; segun la propia model card, un intervalo calculado remuestreando pacientes seria mas ancho. No se han publicado resultados en otros conjuntos ni comparaciones con modelos similares en la informacion disponible.

## Requisitos de hardware

- Inferencia del encoder ResNet50 y de una regresion logistica: el modelo pesa unos 0,1 GB en el repositorio, por lo que cabe en cualquier GPU consumer (p. ej. RTX 3060, RTX 4090) e incluso en CPU para lotes pequenos.
- VRAM estimada: inferior a 2 GB para lotes moderados en `float16` o `float32`; no se proporciona una cifra oficial.
- GPU recomendadas: cualquier NVIDIA con al menos 4 GB de VRAM; el ajuste se realizo en una NVIDIA L4, que es un minimo comodo.
- Despliegue: el modelo se carga con la libreria `tysirai` (`tysirai.load("hf://tysirai/RadImageNet-ResNet50-Figshare@v2")`). No se documentan exportaciones a vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Entorno de referencia del entrenamiento: CUDA 13.0, PyTorch 2.14.1+cu130, Python 3.12.16.

## Comparativa con modelos similares

No se han encontrado en la informacion proporcionada modelos comparables de forma directa. Como referencia estructural se podria comparar con el encoder base RadImageNet-ResNet50 (mismo encoder, sin cabeza de clasificacion) y con la sonda lineal descrita en la receta `probe/1`, pero no se dispone de sus metricas aqui.

| Modelo | Arquitectura | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| tysirai/RadImageNet-ResNet50-Figshare | ResNet50 congelado + cabeza line` | no disponible | MIT | Hugging Face (hosted) |
| RadImageNet-ResNet50 (encoder base) | ResNet50 | no disponible | no disponible en la informacion proporcionada | Hugging Face / GitHub original |
| Otros clasificadores de Figshare Brain Tumor | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Uso exclusivamente de investigacion: la propia model card indica "research use only; not for diagnosis". No debe emplearse en decision clinica.
- El encoder esta congelado y la cabeza es una regresion logistica: capacidad limitada para adaptarse a distribuciones de imagen distintas de las de Figshare.
- El intervalo de confianza publicado (0,869 a 0,922) se calcula remuestreando slices, no pacientes; el intervalo real a nivel de paciente es mas ancho.
- Dataset de test (fold 1) pequeno y con protocolo interno: no hay validacion externa publicada en la informacion disponible.
- No se documentan sesgos por subpoblacion, sexo, edad ni equipo de resonancia.
- Los datos de RadImageNet se distribuyen bajo solicitud y sus terminos no se detallan en el repositorio; la licencia MIT de los pesos no elimina posibles restricciones derivadas del dato de entrenamiento.
- Riesgo de alucinacion no aplica (es un clasificador), pero si de calibracion: las probabilidades deben tratarse como orientativas.
- No se especifica si la salida incluye class names o indices; segun la interfaz, `cls:label` es un `Tensor(B)` int64 y no se documenta el mapeo a nombres de clase.

## Enlaces

- Hugging Face: <https://huggingface.co/tysirai/RadImageNet-ResNet50-Figshare>
- Paper RadImageNet: <https://doi.org/10.1148/ryai.210315>
- Codigo original RadImageNet: <https://github.com/BMEII-AI/RadImageNet>
- Pesos originales: <https://github.com/BMEII-AI/RadImageNet>
- Receta de entrenamiento: <https://github.com/tysirai/tysirai/blob/d19ee87af2abf8545f414125070fe5cd4b8cfd78/src/tysirai/packs/brain/recipes/radimagenet-resnet50-figshare-v1.yaml>
- Dataset de entrenamiento: `tysirai/Figshare-Brain-Tumor-Cls@v1` (referenciado en la model card)
