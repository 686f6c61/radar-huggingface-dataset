# wrldsuksgo2mars/GLM-5.4-FITQ2-K4

## Resumen

GLM-5.4-FITQ2-K4 es una cuantizacion post-entrenamiento del modelo zai-org/GLM-5.4-BF16, publicada por el usuario wrldsuksgo2mars. Se trata de un modelo de arquitectura Mixture-of-Experts (MoE) con 98.481.863.622 parametros de pesos completos en metadatos del Hub, en el que los expertos enrutados se han codificado con el formato FITQ 2.0 a 4.000000 bits por peso y el nucleo denso con una unica matriz `fq6`. El objetivo es reducir el espacio de almacenamiento y los requisitos de memoria del modelo base manteniendo el acceso intacto a torre de vision, embeddings, routers y normas.

La relevancia de esta ficha es limitada y muy especifica: el repositorio no es cargable con Transformers, vLLM ni ningun otro runtime estandar. Requiere el loader de FITQ 2.0 del proyecto CuteAFD, y el propio autor declara que la fidelidad del motor no se ha medido todavia y que la model card no emite ninguna afirmacion de calidad. Por tanto, debe tratarse como un artefacto de investigacion y no como un modelo listo para produccion.

El repo ocupa 387.3 GB repartidos en 80 ficheros safetensors, con un maximo de 0 descargas y 0 likes en el momento de la consulta, y fue creado el 26 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) de tipo transformer, con 75 capas con expertos enrutados mas una capa MTP, 256 expertos por capa, y torre de vision |
| Parametros totales | 98.481.863.622 (metadatos del Hub, pesos completos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FITQ 2.0: `fq4` en 58.368 matrices de expertos (4.000000 bpw); `fq6` en 474 matrices de capas lineales del nucleo denso y `lm_head`; resto de tensores (1.093) sin cuantizar, igual que en el modelo fuente |
| Idiomas soportados | no disponible |
| Licencia | other (enlace a la licencia del modelo base zai-org/GLM-5.4-BF16) |
| Formato de pesos | safetensors empaquetados en contenedor estándar, descritos por `fitq_manifest.json` y `cuteafd.json`; 80 ficheros, 387.05 GB |
| Modelo base | zai-org/GLM-5.4-BF16 |
| Libreria | cuteafd |
| Pipeline | text-generation |
| Dataset asociado | wrldsuksgo2mars/agentic-quant-panel-v5 |

## Arquitectura y entrenamiento

El modelo deriva directamente de GLM-5.4-BF16 y no se ha reentrenado: es una cuantizacion. La arquitectura conservada es MoE, con 75 capas que contienen expertos enrutados (256 expertos por capa) mas una capa MTP (multi-token prediction), lo que da un total de 58.368 matrices de expertos afectadas por la cuantizacion. Cada matriz de experto (gate/up/down) se almacena con un unico codigo FITQ 2.0 `fq4` a 4.000000 bits por peso. El nucleo denso, compuesto por 474 matrices lineales y el `lm_head`, se codifica en un unico nucleo `fq6`. Se mantienen intactos 1.093 tensores pequenos: torre de vision, embeddings, routers y normas.

La innovacion tecnica propia del formato es que cada matriz cuantizada incorpora signos de entrada (±1), escalas por fila en FP32 y una rotacion de anchura 128. El empaquetado vive dentro de safetensors pero es opaco para los cargadores habituales: hace falta el loader FITQ 2.0 de CuteAFD. La disposicion de los ficheros agrupa capas completas y separa siempre expertos y nucleo (por ejemplo, los ficheros 00001 a 00004 contienen el nucleo `fq6` de distintos rangos de capas, y del 00005 en adelante cada fichero aloja los expertos enrutados de una capa con sus signos de entrada). No hay informacion sobre tokens de entrenamiento, composicion del dataset, RLHF ni DPO, ya que esos datos pertenecen al modelo base y no se reproducen en esta model card.

## Capacidades

- Generacion de texto condicionada por el modelo base GLM-5.4-BF16; la model card no documenta capacidades especificas de esta variante.
- Presencia de torre de vision sin cuantizar en el repositorio, lo que indica posible soporte multimodal heredado del modelo base; no se detalla su funcionamiento en la model card.
- Atencion a capa MTP (multi-token prediction) heredada de la arquitectura del modelo base.
- Etiquetas think: la model card no menciona el modo de razonamiento ni las etiquetas think; no disponible.
- Soporte de tool calling, function calling y agentes: no disponible en la documentacion de esta variante.
- Capacidades multilingues: no disponibles.
- Carga en el ecosistema estandar (Transformers, vLLM, TGI): no soportada; requiere CuteAFD.

## Casos de uso

- Investigacion de metodos de cuantizacion extrema: el artefacto sirve como banco de pruebas para evaluar FITQ 2.0 a 4 bits por peso sobre un MoE de 98.000 millones de parametros, comparando con el repo hermano GLM-5.4-FITQ2-K3 y con el modelo BF16 de origen.
- Desarrollo y depuracion del loader CuteAFD: un repositorio de 80 ficheros con separacion estricta entre nucleo y expertos permite validar la carga de manifiestos (`fitq_manifest.json`, `cuteafd.json`) y la reconstruccion de matrices con signos de entrada y rotaciones de anchura 128.
- Analisis de almacenamiento y ancho de banda: con 387.05 GB en disco y 4.000000 bpw en las 58.368 matrices de expertos, es util para medir costes de I/O y de memoria por capa en entornos con acceso a disco NVMe rapido.
- Evaluacion de fidelidad numerica: aunque el autor aun no aporta mediciones, el modelo permite medir divergencia de logits frente a GLM-5.4-BF16 cuando la infraestructura de CuteAFD este disponible.
- Estudio de modelos MoE con capa MTP: la capa de prediccion multi-token se conserva y puede inspeccionarse por separado de los expertos enrutados.
- Prototipado en entornos con restricciones de memoria muy altas y acceso controlado al motor CuteAFD, por ejemplo servidores aislados sin posibilidad de descargar el BF16 completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica expresamente que la fidelidad del motor no se ha medido y que no se emite ninguna afirmacion de calidad.

## Requisitos de hardware

- Peso en disco del repositorio: 387.3 GB en 80 ficheros safetensors (387.05 GB de pesos segun la model card).
- VRAM estimada para inferencia: no disponible con precision; el autor no publica cifras y la cuantizacion por capas no permite calcularla con los datos dados. Como referencia, los expertos a 4.000000 bpw y el nucleo `fq6` mas tensores sin cuantizar determinan el consumo, pero no se indica el reparto exacto entre expertos activos y enrutados en tiempo de ejecucion.
- GPU recomendadas: no disponible. Por el volumen del repositorio, el despliegue completo exige almacenamiento de multiples centenares de GB y GPUs de gran capacidad de memoria o el reemplazo de parametros desde disco; no se especifica ninguna GPU concreta.
- Cabe en GPU consumer: no disponible; con 387.3 GB de pesos no es esperable que quepa en una sola GPU consumer, pero no hay medicion publicada.
- Opciones de despliegue: unicamente CuteAFD con su loader FITQ 2.0. Transformers, vLLM, llama.cpp, Ollama y TGI no pueden cargar este repositorio segun la propia model card.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.4-FITQ2-K4 (este) | 98.481.863.622 | no disponible | FITQ 2.0 `fq4` en expertos y `fq6` en nucleo, solo CuteAFD | other | Publicado en HF, 0 descargas |
| GLM-5.4-FITQ2-K3 | no disponible | no disponible | FITQ 2.0, variante hermana de la misma codificacion | other | Publicado en HF |
| zai-org/GLM-5.4-BF16 | 98.481.863.622 (heredado, no verificado en esta ficha) | no disponible | BF16 en safetensors, cargable en runtimes estandar | other (licencia referenciada por este repo) | Publicado en HF |

## Limitaciones y advertencias

- No es cargable fuera de CuteAFD: la model card advierte explicitamente de que Transformers, vLLM y otros runtimes no pueden abrir este repositorio.
- Calidad no medida: el autor declara que la fidelidad del motor no se ha medido y que no emite ninguna afirmacion de calidad; cualquier uso que dependa de la precision del BF16 debe validarse antes.
- Sin datos de contexto, parametros activos ni benchmarks, lo que impide estimar rendimiento real en tareas concretas.
- Idiomas soportados no disponibles; no se puede asumir cobertura multilingue ni castellana.
- Licencia "other" con enlace a la licencia del modelo base; no se detallan condiciones de uso comercial en esta ficha, por lo que hay que revisar la licencia enlazada antes de cualquier uso en produccion.
- El repositorio tiene 0 descargas y 0 likes, es reciente (creado el 26 de diciembre de 2026) y no cuenta con validacion comunitaria.
- La cuantizacion a 4.000000 bpw en los expertos puede introducir perdida de precision, especialmente en tareas sensibles a valores numericos (matematicas, codigo) y en las capas de enrutado, aunque los routers se conservan sin cuantizar.
- Riesgo de alucinacion no medido ni documentado para esta variante.

## Enlaces

- Repositorio HF: https://huggingface.co/wrldsuksgo2mars/GLM-5.4-FITQ2-K4
- Modelo base: https://huggingface.co/zai-org/GLM-5.4-BF16
- Licencia del modelo base: https://huggingface.co/zai-org/GLM-5.4-BF16/blob/a546af7b525aac32187222e5fcff6a67ed960a08/LICENSE
- Repo hermano GLM-5.4-FITQ2-K3: https://huggingface.co/wrldsuksgo2mars/GLM-5.4-FITQ2-K3
- Motor CuteAFD: https://github.com/tpurtell/cuteafd
- Dataset asociado: https://huggingface.co/datasets/wrldsuksgo2mars/agentic-quant-panel-v5
