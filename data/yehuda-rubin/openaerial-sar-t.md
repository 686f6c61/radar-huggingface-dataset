# Yehuda-Rubin/OpenAerial-SAR-T

## Resumen

OpenAerial-SAR-T es un codificador de imágenes pequeno (4,83 millones de parametros) disenado para convertir parches de radar de apertura sintetica (SAR) de Sentinel-1 en vectores de 576 dimensiones que alimentan clasificadores lineales o busquedas por vecino mas cercano. Lo desarrolla Yehuda-Rubin y se distribuye bajo licencia CC BY 4.0 con arquitectura `convnext_femto` de timm, una version ultraligera de ConvNeXt con atencion y convoluciones separables.

El modelo resuelve un problema concreto de teledeteccion: obtener un encoder de caracteristicas para radar lo bastante pequeno como para ejecutarse en GPU de consumo, manteniendo una precision competitiva en la tarea de clasificacion de cobertura terrestre sobre imagenes SAR. Se obtiene por destilacion de conocimiento desde el ViT-B/14 Sentinel-1 de SoftCon (un encoder de aproximadamente 86 millones de parametros) sobre unos 24.600 emplazamientos no etiquetados del dataset SSL4EO-S12 v1.1, sin utilizar imagenes ni etiquetas de EuroSAT-SAR durante el entrenamiento. Esa eleccion implica una ganancia de eficiencia de alrededor de 18 veces en parametros. Con 165 descargas y solo dos likes en el Hub, es un modelo reciente (creado el 27 de diciembre de 2026) y muy de nicho, orientado a investigacion en Earth Observation.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt femto (`convnext_femto`, timm), pooling de las dos ultimas etapas |
| Parametros totales | 4.832.404 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (encoder de imagenes, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, FP32/FP16/BF16 segun la carga) |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (`model.safetensors`), con `model.py` y `config.json` en el repo |

## Arquitectura y entrenamiento

El modelo es un ConvNeXt femto de timm que procesa parches de 224x224 con dos canales (VV y VH) y produce una representacion global de 576 dimensiones concatenando las caracteristicas pooled de las dos ultimas etapas. El coste computacional es de 1,55 GFLOPs a 224x224 (contando una multiplicacion-suma como dos operaciones), lo que refleja una arquitectura orientada a latencia y despliegue en hardware modesto.

El entrenamiento parte de inicializacion aleatoria y aplica destilacion desde el profesor SoftCon ViT-B/14 Sentinel-1 sobre aproximadamente 24.600 ubicaciones no etiquetadas de SSL4EO-S12 v1.1, generando unas 4 millones de recortes aumentados. No se emplearon imagenes ni etiquetas de EuroSAT-SAR en el entrenamiento, algo relevante para evaluar la generalizacion. El checkpoint final se selecciono entre tres instantaneas de entrenamiento usando imagenes de validacion que no pertenecen a ninguno de los conjuntos de test evaluados. No se indica el uso de RLHF ni de objetivas de refuerzo: es un entrenamiento de auto-supervision por destilacion, con estadisticas de normalizacion almacenadas dentro de los pesos.

## Capacidades

- Extraccion de caracteristicas globales (embedding de 576 dimensiones) a partir de parches SAR Sentinel-1 en doble polarizacion VV/VH expresados en dB.
- Clasificacion de uso y cobertura del suelo mediante una sonda lineal sobre el encoder congelado (10 clases en EuroSAT-SAR).
- Clasificacion multietiqueta de especies arboreas (TreeSatAI, Sentinel-1 VV/VH) mediante sonda lineal.
- Busqueda por similitud y recuperacion de parches mediante vecinos mas cercanos sobre el embedding de 576 dimensiones.
- Aprendizaje auto-supervisado sobre datos sin etiquetar: funciona como backbone preentrenado para transferencia a otras tareas de teledeteccion.
- No soporta tool calling, agentes, razonamiento multi-paso, generacion de texto, vision en color, audio ni modo de pensamiento.

## Casos de uso

- **Clasificacion de cobertura terrestre en pipelines de teledeteccion**: con una sonda lineal sobre las caracteristicas congeladas se obtienen 85,56 % de acierto en EuroSAT-SAR (split estandar) y 80,93 % en el split espacial, suficiente para etiquetado automatico de tiles a escala regional en entornos de bajo presupuesto de computo.
- **Recuperacion por similitud de parcelas agricolas**: el embedding de 576 dimensiones soporta busquedas de vecinos mas cercanos para encontrar parcelas con firmas de retrodispersion similares, util para auditoria de subsidios o seguimiento de cambios estacionales.
- **Monitorizacion de bosques con carga ligera**: sobre TreeSatAI (especies arboreas, multietiqueta) alcanza 38,76 micro mAP, comparable al profesor y por encima de `thor_tiny`; apto para cribados preliminares en planes de gestion forestal.
- **Preetrenamiento y fine-tuning de bajo coste**: al tener 4,83 M de parametros y 1,55 GFLOPs, se puede entrenar y ajustar en una unica GPU de consumo, sirviendo de backbone para experimentos academicos de destilacion en radar.
- **Procesamiento en el borde o en estaciones remotas**: su tamano permite descargarlo y ejecutarlo en hardware embarcado o portatiles sin GPU dedicada, algo util en campanas de campo o instituciones con recursos limitados.
- **Seleccion de muestras para etiquetado activo**: generar embeddings de grandes mosaicos para agrupar parches por similitud y priorizar que zonas etiquetar manualmente, reduciendo el coste de anotacion.
- **Deteccion de cambios aproximada**: comparando embeddings de la misma zona en dos fechas, los cambios en la distribucion del vector pueden usarse como senal de cribado para vigilancia de inundaciones o cambios de uso del suelo.

## Benchmarks y rendimiento

Resultados declarados por el autor (sonda lineal sobre caracteristicas congeladas, protocolo y codigo de `torchgeo geo-eval-harness`, commit `8eba26a`). Los resultados son ejecuciones propias no verificadas y no pertenecen al leaderboard oficial.

| Dataset | Metrica | OpenAerial-SAR-T | `thor_tiny` (7,61 M) | Profesor SoftCon ViT-B/14 |
|---|---|---|---|---|
| EuroSAT-SAR (test) | Accuracy (%) | 85,56 (IC95 % 84,59-86,41) | 82,26 | 91,11 |
| EuroSAT-SAR, split espacial | Accuracy (%) | 80,93 (IC95 % 79,83-81,95) | 76,87 | 87,09 |
| TreeSatAI, Sentinel-1 VV/VH | Micro mAP (%) | 38,76 | 38,3 | 39,5 |

El autor senala ademas que, frente a los 49 modelos con fila de sonda lineal en EuroSAT-SAR del harness, este modelo tiene la mayor precision en ambos splits entre los encoders de hasta 20 M de parametros, y ocupa el puesto 19 en el split estandar y el 15 en el espacial del ranking global. A partir de 21,6 M de parametros hay modelos mas precisos. Nota del propio autor: `report.json` registra una evaluacion anterior con el mismo protocolo que dio 80,78 en el split espacial.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para un lote de 1 parche de 224x224x2, dado que solo hay 4,83 M de parametros y las activaciones son pequenas; en FP16/BF16 cabe comodamente en 256-512 MB.
- GPU recomendadas: cualquier GPU moderna con al menos 2 GB de VRAM es suficiente; NVIDIA A100, H100 o RTX 4090 no aportan apenas ventaja porque el cuello de botella sera el ancho de banda y la latencia del preprocesado.
- Cabe en GPU de consumo: si, incluidos modelos basicos como GTX 1650, RTX 3050, RTX 4060 o incluso iGPU modernas.
- Opciones de despliegue: carga directa con `safetensors` y PyTorch (`model.py` del repo), exportacion a ONNX o TorchScript, integracion en `timm` mediante `convnext_femto` y soporte de ejecucion en CPU, ya que el autor publica ejecuciones de evaluacion realizadas en CPU.
- Latencia y throughput: no disponible en la informacion proporcionada; el coste de 1,55 GFLOPs por parche situa la inferencia en el rango de milisegundos en GPU y decenas de milisegundos por lote en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | EuroSAT-SAR acc. | Split espacial | TreeSatAI mAP | Licencia |
|---|---|---|---|---|---|---|
| OpenAerial-SAR-T | 4,83 M | Embedding SAR | 85,56 | 80,93 | 38,76 | CC BY 4.0 |
| THOR tiny (`thor_tiny`) | 7,61 M | Embedding SAR | 82,26 | 76,87 | 38,3 | no disponible en la informacion |
| OlmoEarth v1.2 nano | 1,70 M | Embedding EO | no disponible | no disponible | no disponible | no disponible en la informacion |
| OlmoEarth v1.2 tiny | 12,46 M | Embedding EO | no disponible | no disponible | no disponible | no disponible en la informacion |
| SoftCon ViT-B/14 (profesor) | ~86 M | Embedding SAR | 91,11 | 87,09 | 39,5 | CC BY 4.0 |

OpenAerial-SAR-T supera a `thor_tiny` en EuroSAT-SAR (ambos splits) con menos parametros, empata en TreeSatAI y queda por debajo del profesor ViT-B/14, lo que es esperable por la brecha de capacidad de casi 18 veces. En la franja de menos de 20 M de parametros es, segun el autor, el mejor encoder SAR en EuroSAT-SAR.

## Limitaciones y advertencias

- Entrenado exclusivamente con Sentinel-1 GRD a 10 m; otros sensores SAR, resoluciones o niveles de procesado no estan probados.
- El embedding es global: no se ha evaluado prediccion densa (segmentacion o deteccion de objetos), por lo que usarlo en esas tareas requeriria validacion adicional.
- La entrada debe ser retrodispersion calibrada en dB (canales VV y VH), no potencia lineal; las estadisticas de normalizacion estan en los pesos y no deben reaplicarse, un error frecuente al integrar el modelo.
- Los parches pequenos deben redimensionarse a 224x224, lo que puede degradar la informacion de textura fina.
- Riesgo de alucinacion no aplica (no genera texto), pero las predicciones de clasificacion pueden fallar en clases raras o poco representadas en SSL4EO-S12.
- Los resultados de benchmark son ejecuciones propias del autor en CPU con el harness de torchgeo (commit `8eba26a`), no verificadas ni revisadas por terceros, y no forman parte del leaderboard oficial.
- La ventaja frente a `thor_tiny` solo se afirma para dos splits de un benchmark de 10 clases; en TreeSatAI las diferencias son de ruido (38,76 frente a 38,3).
- Distribuido bajo CC BY 4.0: permite uso comercial con atribucion; el archivo `ATTRIBUTION.md` del repo recoge las obligaciones respecto a Copernicus Sentinel-1, SoftCon y timm ConvNeXt.
- Modelo muy reciente y poco validado por la comunidad (165 descargas, 2 likes); antes de usarlo en produccion conviene reproducir las evaluaciones en el propio pipeline.

## Enlaces

- Hugging Face: https://huggingface.co/Yehuda-Rubin/OpenAerial-SAR-T
- Harness de evaluacion utilizado: https://github.com/torchgeo/geo-eval-harness
- Dataset de preentrenamiento (SSL4EO-S12 v1.1): https://huggingface.co/datasets/embed2scale/SSL4EO-S12-v1.1
- Benchmark EuroSAT-SAR: https://huggingface.co/datasets/wangyi111/EuroSAT-SAR
- Benchmark TreeSatAI: https://huggingface.co/datasets/aialliance/treesatai
- Modelo base (SoftCon): https://huggingface.co/wangyi111/softcon
- Paper SSL4EO-S12 v1.1: https://arxiv.org/abs/2503.00168
