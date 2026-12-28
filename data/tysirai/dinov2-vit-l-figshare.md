# tysirai/DINOv2-ViT-L-Figshare

## Resumen

tysirai/DINOv2-ViT-L-Figshare v2 es un modelo de clasificación multiclase de imagenes medicas publicado por TysirAI sobre un encoder DINOv2 ViT-L/14 congelado y una cabeza lineal de regresion logistica entrenada para distinguir tres tipos de tumor cerebral: meningioma, glioma y tumor pituitario. No es un modelo fundacional nuevo: es un pack de inferencia que combina un backbone de vision auto-supervisado preentrenado con pesos de terceros (timm/vit_large_patch14_dinov2.lvd142m, cargados desde su propio repositorio en un commit fijado) y una cabeza de 3 clases alojada en el repositorio del autor.

La relevancia practica del modelo radica en su simplicidad operativa: expone una interfaz tipada (entrada `images`, salidas `cls:logits`, `cls:probs` y `cls:label`) mediante la libreria propietaria `tysirai` y documenta una linea de evaluacion reproducible con balanced accuracy de 0,891 en el fold 1 del protocolo brain/figshare@v1. El modelo se publica con licencia Apache-2.0 para codigo y pesos, aunque los datos de entrenamiento no son publicos y el autor lo restringe explicitamente a investigacion, no a diagnostico.

La ficha se basa unicamente en la informacion disponible en Hugging Face: el repositorio figura con 0,0 GB, 194 descargas y ningun "like", y no se publican datos sobre arquitectura completa, parametros desglosados ni benchmarks comparativos con otros modelos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-L/14, DINOv2) congelado + cabeza lineal (regresion logistica multiclase) |
| Parametros totales | no disponible (el encoder externo ViT-L tiene ~304M segun timm, no confirmado en la info aportada) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; no aplica contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (codigo y pesos); datos de entrenamiento no publicos, CC-BY-4.0 (Figshare) |
| Formato de pesos | safetensors (encoder externo cargado desde timm; cabeza lineal en el repositorio) |

## Arquitectura y entrenamiento

El encoder es `vit_large_patch14_dinov2.lvd142m` de timm, un ViT-L con parches de 14x14 preentrenado de forma auto-supervisada por Meta AI (DINOv2, Oquab et al., TMLR 2024) sobre el dataset LVD-142M de imagenes naturales. Ese encoder no se reentrena ni se afina: se congela y se usa como extractor de caracteristicas; las pesos se descargan en tiempo de ejecucion desde el repositorio de timm en el commit `4741e1cafbf45415e77074bb0cb42dba76c8684a` con verificacion de SHA-256.

Sobre las features congeladas se ajusta una cabeza de regresion logistica de scikit-learn con estandarizacion de features plegada dentro de la cabeza, C = 1 elegido por balanced accuracy sobre 269 filas correspondientes al 10% de los pacientes de los folds 2 a 5 (semilla 0), y despues reajustada sobre las 2522 filas de los cuatro folds. El entrenamiento usa `tysirai/Figshare-Brain-Tumor-Cls@v1` como conjunto de datos supervisado. La evaluacion se hace sobre el fold 1 del protocolo brain/figshare@v1.

No hay informacion sobre entrenamiento con RLHF, DPO, aumentos de datos, normalizacion de imagenes ni resolucion de entrada exacta (el nombre del backbone, lvd142m, sugiere entrenamiento a 142 millones de imagenes y probablemente resolucion 14, pero no se confirma en la documentacion).

## Capacidades

- Clasificacion multiclase de imagenes medicas en tres categorias: meningioma, glioma y tumor pituitario.
- Extraccion de logits (Tensor B x C) y probabilidades normalizadas por lote de imagenes.
- Prediccion de etiqueta entera (int64) por muestra, cuando el runtime la habilita.
- Inferencia por lotes (dimensión B) sobre imagenes.
- Encoder de vision utilizable como extractor de features para tareas downstream distintas de la clasificacion entrenada.
- No soporta generacion de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo de vision puro.
- No se documenta modo "thinking", vision de video, audio ni OCR.

## Casos de uso

- Investigacion academica en clasificacion de tumores cerebrales: usar el pack como linea base reproducible en experimentos con el dataset Figshare-Brain-Tumor-Cls, comparando nuevas cabezas o encoders frente al score de balanced accuracy documentado (0,891 en fold 1).
- Prototipado rapido de pipelines de triaje radiologico en entornos de investigacion, donde el investigador necesita una salida etiquetada (meningioma/glioma/pituitario) sobre imagenes ya segmentadas o recortadas.
- Evaluacion de la calidad de un backbone congelado: al mantener el encoder fijo y solo entrenar una cabeza logistica, es util para medir cuanto de la senal discriminativa aporta DINOv2 ViT-L frente a alternativas (ResNet, CLIP, etc.).
- Generacion de features para clasificadores secundarios: como el encoder es DINOv2 ViT-L, se pueden reutilizar las activaciones para entrenar clasificadores de otras patologias sin tocar los pesos.
- Benchmarking de runtimes de inferencia (ONNX, TensorRT, vLLM para vision, llama.cpp para vision si soporta ViT) usando la interfaz `tysirai` y las tolerancias numericas de fidelidad publicadas (atol 0,0001 en probabilidades, 0,001 en logits).
- Educacion y docencia en Machine Learning aplicado a imagen medica: el modelo ilustra el patron de "encoder auto-supervisado congelado + sonda lineal" con un flujo de evaluacion trazable y metadatos de licencia.
- Validacion de pipelines de MLOps/registro de modelos: su model card tipada y su sistema de versiones (`@v2`, commit fijado del encoder) sirven como caso de estudio de trazabilidad y reproducibilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Unico dato de rendimiento documentado (evaluacion interna del autor, no benchmark publico):

| Metrica | Valor (fold 1, protocolo brain/figshare@v1) |
|---|---|
| Balanced accuracy | 0,891 (IC 95%: 0,862 - 0,918, remuestreando slices) |
| Accuracy | 0,895 |
| Macro F1 | 0,881 |

Nota del autor: el intervalo resampleando slices es mas estrecho que el que obtendria un board que resamplee pacientes enteros.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentacion. Como referencia, un ViT-L/14 con backbone de ~304M parametros suele requerir del orden de 2-3 GB en FP16/BF16 para inferencia por lotes pequenos; esta cifra no la aporta el autor y debe considerarse orientativa.
- GPU recomendadas: no disponible. El modelo se describe como hosted en el runtime de TysirAI, por lo que el despliegue tipico es remoto.
- Cabe en GPU consumer: no confirmado por el autor. Si se usa localmente el encoder ViT-L/14, una GPU con 8-12 GB de VRAM suele ser suficiente en FP16 (estimacion orientativa, no aportada).
- Opciones de despliegue: runtime propio `tysirai` (`tysirai.load("hf://tysirai/DINOv2-ViT-L-Figshare@v2")`); al cargar pesos externos desde timm, tambien es viable extraer el encoder con timm y reimplementar la cabeza, siempre que se respeten licencias y atribucion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tarea | Arquitectura | Licencia | Notas |
|---|---|---|---|---|
| tysirai/DINOv2-ViT-L-Figshare v2 | Clasificacion 3 clases de tumor cerebral | ViT-L/14 DINOv2 congelado + sonda lineal | Apache-2.0 (codigo y pesos); datos no publicos | Publicado en HF por TysirAI; balanced accuracy 0,891 en fold 1 |
| timm/vit_large_patch14_dinov2.lvd142m | Features de vision general | ViT-L/14 DINOv2 | Apache-2.0 | Backbone base que usa el modelo; sin cabeza de clasificacion medica |
| DINOv2 original (facebookresearch/dinov2) | Features de vision general | ViT-S/B/L/g | Apache-2.0 (repo y pesos) | Referencia de la arquitectura; no incluye cabeza para tumores |
| Otros packs medicos de TysirAI | Clasificacion medica | no disponible | no disponible | No disponible en la informacion aportada |

No hay datos suficientes para comparar rendimiento con alternativas especificas de clasificacion de tumores cerebrales (v.g. modelos entrenados sobre Figshare por terceros); no disponible.

## Limitaciones y advertencias

- Restriccion de uso: la nota del autor indica "research use only; not for diagnosis". No debe emplearse como dispositivo medico ni en decisiones clinicas.
- Datos de entrenamiento no publicos: el conjunto `tysirai/Figshare-Brain-Tumor-Cls@v1` no esta disponible publicamente; la evaluacion no es reproducible fuera del entorno del autor.
- Evaluacion limitada: los 0,891 de balanced accuracy corresponden a un unico fold del protocolo interno; sin evaluacion multi-fold independiente ni test externo.
- Intervalo de confianza optimista: el autor advierte que resamplear slices (en lugar de pacientes) estrecha el intervalo, y que un comite de evaluacion que resamplee pacientes dara un intervalo mas ancho.
- Numero de clases fijo (3) y sin opcion de "normal" o "desconocido": toda imagen recibira una etiqueta de tumor, aunque no la contenga.
- Sin informacion sobre sesgos del dataset Figshare (distribucion geografica, tipo de equipo, demografia de pacientes).
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si hay riesgo de falsos positivos y negativos en la clasificacion, sin calibracion publicada de probabilidades.
- Dependencia de pesos externos: si timm/vit_large_patch14_dinov2.lvd142m cambia o desaparece en el commit fijado, la inferencia falla.
- Version v2 no cambia el modelo: solo corrige una nota sobre el intervalo del score.
- Tamanos de repo y descargas muy bajos (0,0 GB, 194 descargas, 0 likes): senal de adopcion minima y poca validacion de la comunidad.
- Licencia de los datos de entrenamiento no coincide con la del modelo (CC-BY-4.0 en Figshare frente a Apache-2.0 en codigo/pesos), lo que puede complicar la redistribucion comercial de derivados.

## Enlaces

- Hugging Face: https://huggingface.co/tysirai/DINOv2-ViT-L-Figshare
- Encoder externo (timm): https://huggingface.co/timm/vit_large_patch14_dinov2.lvd142m
- Commit del encoder: https://huggingface.co/timm/vit_large_patch14_dinov2.lvd142m/resolve/4741e1cafbf45415e77074bb0cb42dba76c8684a/model.safetensors
- Codigo original DINOv2: https://github.com/facebookresearch/dinov2
- Paper DINOv2: Oquab et al., "DINOv2: Learning Robust Visual Features without Supervision", TMLR 2024 (no se aporta URL directa)
- Dataset de entrenamiento: tysirai/Figshare-Brain-Tumor-Cls@v1 (referenciado en la model card; no se aporta URL directa)
