# wasd12345/esmm-kd-ali-ccp-retraining

## Resumen

`wasd12345/esmm-kd-ali-ccp-retraining` es un repositorio de checkpoints no oficiales que reproduce el articulo KD-ESMM (arXiv 2611.15137) sobre el conjunto de datos Ali-CCP de Alibaba. Contiene 42 checkpoints PyTorch resultado de reentrenar, de forma independiente, los modelos ESMM (Entire Space Multi-Task Model) y KD-ESMM (destilacion de conocimiento sobre ESMM) mediante el codigo publico de los autores (repositorio `izuminka/esmm_kd_pctr`, commit 4c920d0). El problema que aborda es la prediccion conjunta de CTR (click-through rate) y CVR (conversion rate) en sistemas de recomendacion, donde las conversiones observadas son muy escasas y sesgadas respecto a la muestra completa.

Los modelos son redes DCN-V2 (click model, 32,2 M de parametros, 31,2 M en embeddings) y torres de dos ramas para ESMM y KD-ESMM (31,7 M de parametros cada una, embeddings de 20 dimensiones, torres 360-200-80 configuradas en dos torres). El repositorio ocupa 6,6 GB e incluye vocabularios, configuraciones e historiales de entrenamiento. Es relevante para equipos que trabajan en publicidad o recomendacion porque permite evaluar la reproducibilidad del metodo y la ganancia real de la destilacion frente a ESMM puro, aunque los resultados propios del autor reconocen que no alcanzan las cifras del paper.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DCN-V2 (click model) y ESMM / KD-ESMM con dos torres MLP (360-200-80), embeddings de 20 dimensiones |
| Parametros totales | 32,2 M en el click model (31,2 M en embeddings); 31,7 M en ESMM y KD-ESMM (31,2 M en embeddings) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo tabular, no secuencial) |
| Tipos de cuantizacion | no disponible (checkpoints PyTorch en precision de entrenamiento) |
| Idiomas soportados | no disponible (modelo tabular con vocabularios de ids) |
| Licencia | no disponible |
| Formato de pesos | PyTorch `best.pt` (pickle con pesos y vocabularios), mas `config.yaml` y `history.csv` por checkpoint |

## Arquitectura y entrenamiento

El click model es una DCN-V2 que predice la probabilidad de clic y se emplea adicionalmente como teacher en KD-ESMM. ESMM y KD-ESMM comparten la formulacion de Entire Space Multi-Task Model, en la que la probabilidad de conversion se estima sobre todo el espacio de impresiones (pCTCVR) mediante dos torres con embeddings de dimension 20 y capas ocultas 360, 200 y 80. La variante KD-ESMM incorpora destilacion de conocimiento del click model hacia las torres de ESMM.

El entrenamiento parte del codigo publico de los autores (commit 4c920d0) con un preprocesado propio de Ali-CCP que conserva un unico id por campo de historial, en lugar de las historias completas del dataset original. El repositorio incluye dos recetas de entrenamiento: `public_code` (codigo publico sin cambios) y `paper_recipe` (anade minilotes estratificados y sesgos de salida inicializados al log-odds de la tasa de positivos, segun la descripcion del paper). Se entrenaron diez semillas (42-51) por variante y modelo, con seleccion del mejor epoch de validacion; no se documentan datos de RLHF ni DPO por tratarse de un modelo de prediccion tabular. La media de AUC de compra con KD-ESMM mejora en 10 de 10 semillas en `paper_recipe`, frente a 7 de 10 en `public_code`.

## Capacidades

- Prediccion de CTR (probabilidad de clic) por impresion mediante el click model DCN-V2.
- Prediccion de CVR en espacio completo (pCTCVR) mediante ESMM y KD-ESMM, con la probabilidad de conversion derivada del producto de clic y conversion.
- Destilacion de conocimiento opcional desde el click model hacia las torres de ESMM.
- Reproducibilidad parcial del conjunto de resultados del paper over 10 semillas por configuracion.
- Evaluacion reproducible: se incluyen `encode.py` (conversion de CSV preprocesados a arrays) y `score.py` (calcula AUC sobre el test).
- No soporta generacion de texto, tool calling, agentes, vision ni audio: es un modelo tabular de ranking/recomendacion.
- No dispone de capacidad multilingue ni de contexto secuencial: trabaja por filas de impresiones con campos de id.

## Casos de uso

- Prediccion de CTR en subastas publicitarias: el click model DCN-V2 estima la probabilidad de clic por impresion a partir de los ids de usuario, item y contexto, util para ordenar candidatos en un ranking de subasta.
- Estimacion de CVR en espacio completo: ESMM permite entrenar con clics y conversiones observados y estimar pCTCVR sobre todas las impresiones, corrigiendo el sesgo de seleccion del muestreo de conversion.
- Evaluacion de tecnicas de destilacion: comparar KD-ESMM con ESMM puro usando los checkpoints de 10 semillas y el script `score.py`, util para investigacion de metodologia.
- Reproducibilidad de papers en entornos academicos: el repositorio documenta dos recetas (`public_code` y `paper_recipe`) con resultados por semilla y desviaciones estandar, lo que permite estudiar la variabilidad del entrenamiento.
- Prototipado de sistemas recomendadores en investigacion: los embeddings y torres se pueden integrar en un pipeline de ranking offline para analizar curvas ROC y calibracion sobre Ali-CCP.
- Auditoria de sobreajuste y varianza: con 10 semillas y AUC por semilla se puede cuantificar la estabilidad de los resultados y la influencia de detalles de entrenamiento como el minibatch estratificado o la inicializacion de sesgos.
- Referencia de preprocesado tabular: los scripts `encode.py` y `score.py` sirven como base para adaptar el flujo a otros datasets de CTR/CVR con el mismo esquema de campos.

## Benchmarks y rendimiento

Los resultados que se publican son AUC sobre el test oficial completo de Ali-CCP (43.016.614 impresiones, 9.195 compras). La AUC de compra se calcula sobre todas las impresiones (pCTCVR) y se reporta como media de 10 semillas.

| Carpeta / origen | Click model, AUC de clic | ESMM, AUC de compra | KD-ESMM (alpha 0,3), AUC de compra | Semillas con KD-ESMM mejor |
|---|---|---|---|---|
| `public_code` | 0,6252 | 0,6160 (sd 0,0102) | 0,6208 (sd 0,0118) | 7 de 10 |
| `paper_recipe` | 0,6276 | 0,6218 (sd 0,0033) | 0,6294 (sd 0,0039) | 10 de 10 |
| Paper (sus propios inputs) | 0,6310 | 0,6599 | 0,6736 | no disponible |

Adicionalmente se publica el desglose por semilla. En `public_code`, ESMM oscila entre 0,5999 (semilla 48) y 0,6340 (semilla 43), y KD-ESMM entre 0,6038 (semilla 48) y 0,6389 (semilla 46). En `paper_recipe`, ESMM oscila entre 0,6188 (semilla 42) y 0,6294 (semilla 43), y KD-ESMM entre 0,6221 (semilla 45) y 0,6343 (semilla 46).

## Requisitos de hardware

- VRAM estimada para inferencia: los checkpoints de ~32 M de parametros en float32 ocupan del orden de 128 MB por checkpoint, por lo que la inferencia cabe en cualquier GPU consumer y tambien en CPU para evaluacion por lotes.
- El cuello de botella real no es el modelo sino el dataset: 43.016.614 impresiones en el test y 6,6 GB de repositorio con 42 checkpoints; para entrenamiento de los embeddings se recomienda al menos una GPU con 16-24 GB de VRAM (RTX 4090, A5000 o superior).
- GPU recomendadas para reentrenar las 10 semillas de forma practica: A100 40/80 GB, H100 o L40S; para evaluacion de los checkpoints basta una RTX 3060 de 12 GB o incluso CPU con suficiente memoria de sistema.
- Opciones de despliegue: al ser checkpoints PyTorch con clases definidas en el repositorio de los autores, se cargan con `torch.load(path, map_location="cpu")` y no son directamente compatibles con vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | AUC de compra (test Ali-CCP) | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ESMM (paper_recipe, este repo) | 31,7 M (31,2 M en embeddings) | 0,6218 (sd 0,0033) | ESMM, dos torres 360-200-80 | no disponible | Hugging Face, 10 semillas |
| KD-ESMM (paper_recipe, este repo) | 31,7 M (31,2 M en embeddings) | 0,6294 (sd 0,0039) | ESMM con destilacion DCN-V2 | no disponible | Hugging Face, 10 semillas |
| ESMM (paper original, sus inputs) | no disponible | 0,6599 | ESMM | no disponible | resultados en el paper |
| KD-ESMM (paper original, sus inputs) | no disponible | 0,6736 | ESMM con destilacion | no disponible | resultados en el paper |

No se han facilitado datos de modelos comparables de otros autores en la informacion disponible.

## Limitaciones y advertencias

- Modelo no oficial: los checkpoints se han reentrenado con el codigo publico de los autores y no estan respaldados ni producidos por ellos; su codigo de clases no se incluye en el repositorio.
- Rendimiento inferior al paper: `paper_recipe` alcanza 0,6294 de AUC de compra frente a 0,6736 del paper; `public_code` se queda en 0,6208. La diferencia se atribuye a inputs distintos (un id por campo de historial en lugar de historias completas) y a diferencias de implementacion.
- Alta varianza en `public_code`: la AUC de compra de ESMM tiene sd de 0,0102 y el rango por semilla en `public_code` es de 0,5999 a 0,6340; con diez semillas la comparacion entre variantes sigue siendo ruidosa.
- Riesgo de seguridad en la carga de pesos: `best.pt` es un fichero pickle; se debe cargar solo si se confia en el origen y con `torch.load(path, map_location="cpu")`.
- Licencia no disponible: el repositorio no declara licencia, por lo que el uso comercial es incierto y requiere consultar al autor.
- Condiciones del dataset: Ali-CCP (Alibaba, Tianchi dataset 408) mantiene sus propios terminos de uso; no se incluyen filas de datos en el repositorio.
- Vocabularios fijos: al ser un modelo tabular con embeddings de ids, no generaliza a items o usuarios fuera del vocabulario entrenado y no soporta texto libre ni multimodalidad.
- Sin datos de despliegue en produccion: no se proporcionan latencias, throughput, calibracion ni requisitos de version de PyTorch.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/wasd12345/esmm-kd-ali-ccp-retraining
- Articulo KD-ESMM (referencia citada en la model card): arXiv 2611.15137
- Codigo publico de los autores: https://github.com/izuminka/esmm_kd_pctr (commit 4c920d0)
- Dataset Ali-CCP (Alibaba, Tianchi dataset 408): condiciones de uso del dataset
