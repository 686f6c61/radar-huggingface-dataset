# tysirai/RadImageNet-ResNet50

## Resumen
RadImageNet-ResNet50 es un encoder de imagenes medicas publicado por TysirAI en el Hub de Hugging Face, derivado del modelo ResNet-50 preentrenado sobre el dataset RadImageNet (Mei et al., 2022) y reempaquetado como grafo de inferencia con la libreria `tysirai`. Recibe una imagen y devuelve un vector de caracteristicas de 2048 dimensiones obtenido tras el global average pooling del backbone ResNet-50, pensado como base para tareas de embedding medico (la etiqueta declarada es `medical/brain/embedding`).

El valor practico del modelo reside en su preentrenamiento: RadImageNet agrega 1,35 millones de imagenes anotadas de CT, MRI y ecografia (3 modalidades, 11 anatomias y 165 etiquetas patologicas, incluidas patologias neurologicas), lo que lo convierte en un backbone de transferencia para radiologia mucho mas especifico que un ResNet-50 preentrenado en ImageNet. El modelo no incluye cabecera de clasificacion: la tarea de clasificacion se resuelve con una sonda lineal adicional (receta `probe/1`).

Con 23.561.152 parametros y un repositorio de solo 0,1 GB en formato safetensors, es ligero y facil de desplegar, pero su alcance es de investigacion: la propia model card indica "research use only; not for diagnosis". El modelo esta recien publicado (25 de diciembre de 2026) con 0 descargas y 0 likes, y la ficha tecnica no aporta resultados de benchmarks propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-50 (CNN residual, backbone de torchvision con pesos RadImageNet); grafo de extraccion de caracteristicas sin cabecera de clasificacion |
| Parametros totales | 23.561.152 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen 224 x 224 RGB) |
| Tipos de cuantizacion | no disponible (repositorio en safetensors; no se documentan variantes GGUF, int8 ni fp16) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT (codigo y pesos); los terminos del dataset RadImageNet no se indican en el repositorio y el acceso es bajo peticion |
| Formato de pesos | safetensors |

Datos adicionales del repositorio: identificador `tysirai/RadImageNet-ResNet50`, version v1, tipo `hosted`, tarea `medical/brain/embedding`, tamano del repositorio 0,1 GB. Preprocesado documentado: redimensionado bilineal a 224 x 224 y escalado `(x - 127.5) / 127.5` (el de `pytorch_example.ipynb` de los autores); la implementacion del repositorio recibe RGB y redimensiona con Pillow, mientras que el codigo original usa OpenCV (BGR). Hash SHA-256 del peso original `ResNet50.pt` declarado: `08629f7e7bd3e29b8ee9522ca3f65ce4d010a7ddf74f0ea3c7e3f3d0bbab0734`.

## Arquitectura y entrenamiento
La arquitectura es una ResNet-50 estandar de torchvision, con las claves `backbone.0` a `backbone.7` renombradas a las de un `resnet50` de torchvision. La salida `features` es el resultado del global average pooling, un tensor de forma `(B, 2048)`: 2048 valores por imagen. No hay capa densa de clasificacion en el grafo publicado; para clasificar se anade una sonda lineal entrenada aparte (receta `probe/1`).

El preentrenamiento se realizo sobre RadImageNet, con 1,35 millones de imagenes radiologicas anotadas (CT, MRI y ecografia; 11 anatomias; 165 etiquetas patologicas, con patologia neurologica entre ellas). La model card no detalla el numero de tokens ni un procedimiento de ajuste fino con RLHF/DPO (no aplica a un encoder visual) ni hiperparametros de entrenamiento. Como control de fidelidad, el autor declara que sobre 8 imagenes sinteticas las caracteristicas coinciden con las del `Backbone` de `pytorch_example.ipynb` (los 9 primeros hijos de un resnet50 de torchvision) con los mismos pesos, con tolerancias `atol = 0.0001` y `rtol = 0` en el conjunto `fidelity`.

## Capacidades
- Extraccion de embeddings de imagenes medicas: devuelve un vector de 2048 dimensiones por imagen, utilizable como representacion para clasificacion, recuperacion o clustering.
- Transferencia en radiologia: el backbone esta preentrenado en CT, MRI y ecografia, por lo que las representaciones estan sesgadas hacia ese dominio y no hacia imagenes naturales.
- Clasificacion por sonda lineal: el propio repositorio indica que una sonda lineal (receta `probe/1`) anade el clasificador sobre las caracteristicas extraidas.
- Procesamiento por lotes: la interfaz `images`/`features` con salida `Tensor(B, F)` admite lotes de imagenes.
- No soporta generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni capacidades multilingues: es exclusivamente un encoder visual.
- No dispone de modo de vision con salida textual ni de cabecera de deteccion o segmentacion incluida.

## Casos de uso
- Extraccion de caracteristicas para clasificacion de patologia en investigacion: se ejecuta el modelo sobre un lote de imagenes (CT, MRI o ecografia) y se entrenan clasificadores lineales o regresion logistica sobre los vectores de 2048 dimensiones, aprovechando que el backbone ya fue preentrenado en el dominio radiologico.
- Recuperacion de casos similares (image retrieval): indexar los embeddings de un archivo de estudios y buscar vecinos mas cercanos para localizar estudios con apariencia parecida, con el matiz de que la validacion clinica queda fuera del alcance del modelo.
- Agrupamiento no supervisado de estudios: aplicar k-means o UMAP sobre los embeddings para explorar subpoblaciones de un conjunto de imagenes antes de etiquetarlas manualmente.
- Baseline para comparativas de transferencia: servir como punto de partida reproducible frente a backbones preentrenados en ImageNet, usando el conjunto de fidelidad y las tolerancias declaradas (`atol = 0.0001`, `rtol = 0`) como comprobacion de que la reproducion coincide con el codigo de los autores.
- Control de calidad y deteccion de duplicados: comparar embeddings entre imagenes para detectar estudios casi identicos en un pipeline de investigacion o de curacion de datos.
- Prototipado de pipelines de imagen medica: integrar el modelo mediante `tysirai.load("hf://tysirai/RadImageNet-ResNet50@v1")` y alimentar un modulo de clasificacion o de extraccion de caracteristicas en un entorno de experimentacion, dada la ligereza del repositorio (0,1 GB) y los 23,5 millones de parametros.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La unica medida de rendimiento declarada es la fidelidad numerica frente al backbone de `pytorch_example.ipynb` sobre 8 imagenes sinteticas (`atol = 0.0001`, `rtol = 0` en la salida `features`). No hay datos de AUC, exactitud, recall ni mAP sobre conjuntos radiologicos publicos.

## Requisitos de hardware
- VRAM estimada para inferencia: el repositorio ocupa 0,1 GB en safetensors, por lo que los pesos en precision de 32 bits rondan los 94 MB (23,5 M de parametros); la memoria total depende del tamano del lote y de las activaciones intermedias de una ResNet-50 a 224 x 224, con cifras de orden de centenares de MB en GPU.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente por margen amplio para inferencia por lotes moderados; modelos como A100, H100, RTX 4090 o RTX 3090 estan sobradamente dimensionados y permiten lotes grandes y procesado masivo de estudios.
- Cabe en GPU de consumo: si, funciona en cualquier GPU consumer moderna (por ejemplo RTX 3060, RTX 4060 o superiores) y tambien en CPU para lotes pequenos.
- Opciones de despliegue: la via documentada es la libreria `tysirai` (`tysirai.load("hf://tysirai/RadImageNet-ResNet50@v1")`). Al tratarse de un ResNet-50 en safetensors, tambien es exportable en principio a formatos de inferencia estandar, aunque no se documentan integraciones concretas con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un encoder visual) ni pipelines de TysirAI de otros formatos.
- Latencia y throughput estimados: no disponibles. No se publican mediciones de latencia ni de imagenes por segundo en GPU o CPU.
- Preprocesado obligatorio: redimensionado bilineal a 224 x 224, conversion a RGB y normalizacion `(x - 127.5) / 127.5`; usar la media y desviacion de ImageNet, como hace la model card de Lab-Rasool/RadImageNet, se desvia del codigo de los autores.

## Comparativa con modelos similares

| Modelo | Parametros | Dominio de preentrenamiento | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/RadImageNet-ResNet50 | 23,56 M | RadImageNet (1,35 M de imagenes de CT, MRI y ecografia) | Embedding de 2048 dimensiones | MIT (pesos y codigo); datos RadImageNet bajo peticion, terminos no indicados | Hub de Hugging Face, libreria `tysirai` |
| ResNet-50 de torchvision (ImageNet) | 25,56 M (con cabecera de 1000 clases) | ImageNet-1k | Logits de 1000 clases; caracteristicas de 2048 dimensiones si se usa como backbone | BSD-3-Clause | torchvision |
| RadImageNet original (BMEII-AI, ResNet50.pt) | 23,56 M de backbone | RadImageNet | Backbone de caracteristicas | MIT segun el repositorio BMEII-AI/RadImageNet | GitHub, descarga directa del `.pt` |
| Lab-Rasool/RadImageNet | no disponible en la informacion disponible | RadImageNet | no disponible | no disponible en la informacion disponible | Hub de Hugging Face |

No hay datos de rendimiento comparativo (benchmarks) para estos modelos en la informacion disponible, por lo que la comparativa se limita a parametros, dominio de entrenamiento, formato de salida y licencia.

## Limitaciones y advertencias
- Uso de investigacion unicamente: la model card declara explicitamente "Research use only; not for diagnosis"; no debe emplearse en decisiones clinicas.
- Sesgo de dominio: es un backbone radiodiagnostico (CT, MRI y ecografia, 11 anatomias); su comportamiento en imagenes naturales, fotografias o modalidades no representadas en RadImageNet no esta caracterizado.
- Riesgo de alucinacion y falsos positivos: el modelo no emite diagnosticos, pero una sonda lineal entrenada sobre sus caracteristicas puede heredar errores no cuantificados; no hay metricas publicadas de sensibilidad ni especificidad.
- Trazabilidad del conjunto de prueba: el autor indica que no se conoce si alguna imagen del conjunto de prueba de TysirAI estaba incluida en el preentrenamiento de RadImageNet, lo que impide descartar fuga de datos.
- Licencia de los datos: el codigo y los pesos son MIT, pero el acceso al dataset RadImageNet es bajo peticion y sus terminos no aparecen en el repositorio; el uso comercial de los derivados del preentrenamiento no queda aclarado por el autor.
- Preprocesado sensible: los resultados dependen de usar el escalado `(x - 127.5) / 127.5` del codigo de los autores; la model card de Lab-Rasool/RadImageNet propone la media y desviacion de ImageNet, que no es la referencia usada aqui. Ademas, la implementacion recibe RGB y redimensiona con Pillow, mientras que el ejemplo original usa OpenCV (BGR) y `cv2.resize`; para cortes en escala de grises el orden de canales es indiferente, pero no para imagenes en color.
- Sin cabecera de clasificacion: no devuelve etiquetas ni probabilidades; cualquier salida interpretable requiere entrenar una sonda lineal o un clasificador sobre los embeddings.
- Madurez y soporte: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, el pipeline no esta definido y la libreria `tysirai` no tiene documentacion disponible; la fidelidad solo se comprobo sobre 8 imagenes sinteticas.
- Restricciones de idioma: no aplica a un encoder visual; no existe ninguna capacidad de procesamiento de texto.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/tysirai/RadImageNet-ResNet50
- Paper: Mei et al., "RadImageNet: An Open Radiologic Deep Learning Research Dataset for Effective Transfer Learning", Radiology: Artificial Intelligence 4(5): e210315, 2022: https://doi.org/10.1148/ryai.210315
- Codigo original: https://github.com/BMEII-AI/RadImageNet
- Pesos originales (PyTorch, `RadImageNet_pytorch/ResNet50.pt`): https://github.com/BMEII-AI/RadImageNet
- Model card relacionada: Lab-Rasool/RadImageNet (en el Hub de Hugging Face)
