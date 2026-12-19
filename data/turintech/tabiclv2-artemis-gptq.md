# turintech/TabICLv2-Artemis-GPTQ

## Resumen

TabICLv2-Artemis-GPTQ es una versión comprimida en almacenamiento del modelo TabICLv2, desarrollado originalmente por Inria y publicado como base bajo el identificador jingang/TabICL. La versión que nos ocupa ha sido generada por TurinTech mediante su herramienta de compresión Artemis, que aplica cuantización GPTQ y un formato propietario de archivo (.art) para reducir el tamaño de descarga de 110,4 MB a 14,5 MB, un 87% menos.

El modelo resuelve tareas de clasificación tabular mediante aprendizaje en contexto (in-context learning): recibe un conjunto de entrenamiento y otro de test en la misma llamada y predice las etiquetas sin necesidad de reentrenar pesos. Está pensado para integrarse en pipelines de ciencia de datos donde se comparan muchos modelos tabulares preentrenados.

Su relevancia radica en que reduce drásticamente el coste de almacenamiento y descarga sin degradar de forma significativa el rendimiento predictivo: según la model card, el checkpoint expandido obtiene un Elo de 1551 en TabArena-Lite frente a 1569 del TabICLv2 original, con intervalos solapados. Es importante señalar que la compresión es solo de almacenamiento: el archivo se expande una vez a un checkpoint de tamaño completo (110,3 MB), por lo que no reduce el uso de memoria ni acelera la inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer para clasificación tabular con in-context learning (detalles internos no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GPTQ (formato Artemis .art, expandible a checkpoint fp32) |
| Idiomas soportados | no disponible (modelo tabular, no linguistico) |
| Licencia | BSD-3-Clause |
| Formato de pesos | .art (Artemis, comprimido) y checkpoint TabICL estandar tras expansion |
| Tamano de descarga | 14,5 MB (checkpoint expandido: 110,3 MB) |
| Modelo base | jingang/TabICL |
| Libreria | tabicl (version 2.2.1 recomendada) |
| Pipeline | tabular-classification |

## Arquitectura y entrenamiento

TabICLv2 es un modelo de clasificación tabular basado en in-context learning, una familia de modelos que tratan las tablas como secuencias y realizan predicciones sin actualizar pesos, usando el conjunto de entrenamiento como contexto. La model card no detalla la arquitectura interna (numero de capas, dimensiones, mecanismo de atencion) ni los datos de entrenamiento del modelo base.

La contribucion especifica de esta ficha es el proceso de compresion Artemis con GPTQ: los pesos se cuantizan y empaquetan en un archivo .art de 14,5 MB que, al cargarse mediante `tabicl_artemis_loader.py`, se verifica por SHA-256 y se expande a un checkpoint TabICLv2 estandar de 110,3 MB y 391 tensores. La expansion es una operacion unica que tardo 1,6 s en una CPU en las pruebas del autor. No hay innovaciones de inferencia asociadas: el modelo expandido se ejecuta con el paquete `tabicl` sin modificaciones.

## Capacidades

- Clasificacion tabular mediante in-context learning: el modelo recibe ejemplos etiquetados y predice etiquetas para nuevos registros sin reentrenamiento.
- Prediccion de probabilidades por clase (`predict_proba`), util para umbrales y analisis de incertidumbre.
- Integracion con la API de scikit-learn a traves de `TabICLClassifier`.
- Funcionamiento sin descarga en tiempo de ejecucion (`allow_auto_download=False`) una vez expandido el checkpoint.
- Verificacion de integridad por SHA-256 en el proceso de carga.
- No dispone de capacidades de generacion de texto, codigo, vision, tool calling, agentes ni multilingues: es un modelo especifico para datos tabulares.

## Casos de uso

- Clasificacion de riesgo crediticio en entornos con almacenamiento limitado: el archivo de 14,5 MB cabe en repositorios, contenedores o dispositivos embebidos, y se expande una vez al arrancar el servicio para predecir con la API de scikit-learn.
- Clasificacion medica tabular en pipelines de investigacion: el ejemplo incluido en el repositorio evalua el conjunto breast-cancer de scikit-learn con accuracy 0,9649 y ROC AUC 0,9952 en una particion de test del 30%, lo que ilustra su uso en tareas de diagnostico con variables tabulares.
- Benchmarking de modelos tabulares: al estar evaluado en TabArena-Lite (38 conjuntos de datos), sirve como punto de comparacion reproducible frente a otros modelos preentrenados de la leaderboard.
- Distribucion de modelos en entornos con ancho de banda reducido: la reduccion del 87% en descarga facilita desplegar el modelo en fabricas, sedes remotas o sistemas con conectividad limitada.
- Integracion en pipelines de CI/CD de ciencia de datos: el loader verifica el SHA-256 del archivo, lo que permite comprobar la integridad del modelo en cada despliegue antes de expandirlo.
- Prototipado rapido de clasificadores sin entrenamiento: al funcionar por in-context learning, un analista puede obtener predicciones con `fit` y `predict_proba` sobre un conjunto de entrenamiento pequeno sin ajustar hiperparametros ni reentrenar.
- Evaluacion de impacto de la cuantizacion: el repositorio documenta comparativas frente a fp32 (AUC agrupada -0,0003, log-loss +0,34%), util para equipos que necesitan justificar el uso de pesos comprimidos en produccion.

## Benchmarks y rendimiento

| Metrica | TabICLv2-Artemis-GPTQ | TabICLv2 (Inria) | Notas |
|---|---|---|---|
| TabArena-Lite Elo (38 datasets, split 0) | 1551 (+71/-58) | 1558 (+77/-68) en rerun propio; 1569 (+74/-66) resultado almacenado | Intervalos solapados; misma escala de un unico ajuste Elo |
| AUC agrupada vs fp32 (folds 1-2, 19 datasets) | -0,0003 | referencia fp32 | Barra competitiva superada |
| Log-loss agrupado vs fp32 | +0,34% | referencia fp32 | Limite de la barra: 5% en peor tarea; peor tarea +3,6% |
| Breast-cancer (ejemplo incluido) | accuracy 0,9649, ROC AUC 0,9952 | no disponible | Particion de test del 30% |
| Tamano de descarga | 14,5 MB | 110,4 MB | 87% menor |

La model card advierte que la barra de competicion se fijo antes de evaluar candidatos y que su suelo de log-loss (0,05 nats) se anadio despues de puntuar los brazos de control; sin ese suelo, el archivo no supera la barra (log-loss agrupado +1,15%, anneal +16,6%). El archivo queda fuera del ruido de reseed en ambos terminos agrupados y cumple las condiciones puntuales de la barra en el 84% de los muestreos bootstrap.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el checkpoint expandido ocupa 110,3 MB en disco y se ejecuta en CPU o GPU con torch >= 2.6.
- GPU recomendadas: la evaluacion de TabArena-Lite se realizo en una RTX 3090; no se especifican otras GPU.
- Cabe en GPU consumer: si, dado el tamano del checkpoint expandido (110,3 MB), es compatible con cualquier GPU consumer con memoria suficiente para torch.
- Opciones de despliegue: paquete `tabicl` (version 2.2.1) con `TabICLClassifier`; el loader `tabicl_artemis_loader.py` expande el archivo .art antes de cargar. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la unica medida publicada es el tiempo de expansion del archivo (1,6 s en un nucleo de CPU con torch 2.9.1).

## Comparativa con modelos similares

| Modelo | Tamano de descarga | Elo TabArena-Lite | Licencia | Disponibilidad |
|---|---|---|---|---|
| TabICLv2-Artemis-GPTQ (TurinTech) | 14,5 MB | 1551 | BSD-3-Clause | Hugging Face |
| TabICLv2 (Inria) | 110,4 MB | 1569 (almacenado) / 1558 (rerun) | no disponible en la informacion | Hugging Face |
| Lattice-tiny | no disponible | no disponible (aparece en la frontera Pareto de la model card) | no disponible | Hugging Face |
| Seldon-Mini | no disponible | no disponible (aparece en la frontera Pareto) | no disponible | Hugging Face |
| Kumo-Tabular-Medium | no disponible | no disponible (aparece en la frontera Pareto) | no disponible | Hugging Face |

La model card situa a TabICLv2-Artemis-GPTQ como el modelo mas pequeno de los 33 modelos tabulares preentrenados comparados en el grafico Pareto de TabArena-Lite, con Elo 1551. No se proporcionan cifras detalladas del resto de modelos en la informacion disponible.

## Limitaciones y advertencias

- La compresion es solo de almacenamiento: el archivo se expande a un checkpoint de 110,3 MB, por lo que no reduce el uso de memoria ni mejora la velocidad de inferencia.
- El rendimiento es ligeramente inferior al TabICLv2 original en la comparativa de la model card (Elo 1551 frente a 1569 almacenado), aunque los intervalos se solapan.
- La superacion de la barra competitiva depende de un suelo de log-loss (0,05 nats) anadido a posteriori; sin el, el archivo falla la barra (log-loss agrupado +1,15%, anneal +16,6%).
- El archivo queda fuera del ruido de reseed en los terminos agrupados y solo cumple las condiciones puntuales en el 84% de los muestreos bootstrap.
- No se dispone de informacion sobre sesgos, alucinacion o limitaciones de idioma; al ser un modelo tabular, estas categorias no aplican del mismo modo que en modelos de lenguaje.
- La licencia BSD-3-Clause permite uso comercial con atribucion, pero se recomienda revisar los terminos del modelo base jingang/TabICL, cuya licencia no se detalla en la informacion proporcionada.
- El proceso de carga requiere el loader especifico y la verificacion SHA-256; usar el archivo sin expandir no es compatible con el paquete `tabicl` estandar.
- El repositorio indica 0 descargas y 1 me gusta en el momento de la consulta, lo que sugiere una adopcion muy limitada y poca validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/turintech/TabICLv2-Artemis-GPTQ
- Modelo base: https://huggingface.co/jingang/TabICL
- TabArena leaderboard: https://huggingface.co/spaces/TabArena/leaderboard
- TurinTech: https://www.turintech.ai
- Perfil de TurinTech en Hugging Face: https://huggingface.co/turintech
- Discord de TurinTech: https://discord.gg/5mCDSyU9sT
- LinkedIn de TurinTech: https://www.linkedin.com/company/turintechai
- Articulos referenciados en los tags: arxiv:2502.05564 y arxiv:2602.11139 (no se incluyen URLs completas en la informacion disponible)
- Documentacion del loader y resultados: archivos LOADER.md y RESULTS.md dentro del repositorio de Hugging Face
