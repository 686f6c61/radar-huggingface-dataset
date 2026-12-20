# zxAi/GAPrompt

## Resumen

GAPrompt (Geometry-Aware Point Cloud Prompt) es un metodo de ajuste fino eficiente en parametros (parameter-efficient fine-tuning) para clasificacion de nubes de puntos 3D, propuesto por Zixiang Ai, Zichen Liu, Yuanhang Lei, Zhenyu Cui, Xu Zou y Jiahuan Zhou (Laboratorio OV3 de la Universidad de Pekin) y publicado en ICML 2025. No es un modelo generativo de lenguaje, sino un mecanismo de prompting visual que se acopla a backbones 3D preentrenados congelados (Point-MAE, ReCon y Point-FEMAE) para adaptarlos a tareas de clasificacion de objetos.

La idea central es intervenir en la geometria en la etapa temprana de agrupacion de puntos: un conjunto compartido de puntos aprendibles aumenta cada forma, un desplazamiento condicionado por instancia ajusta los puntos observados y un mecanismo llamado Prompt Propagation transporta esa geometria hacia la red congelada. Con solo entre el 2,19 % y el 2,71 % de parametros entrenables, GAPrompt supera al ajuste fino completo en los benchmarks evaluados.

Es relevante ahora porque demuestra que el prompting visual, habitual en vision 2D y en modelos de lenguaje, es trasladable a vision 3D con una ganancia de precision y un coste de entrenamiento muy reducido. El repositorio de Hugging Face es documental: no aloja binarios de pesos, que se distribuyen a traves del repositorio de GitHub del proyecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Prompting geometrico sobre backbones 3D preentrenados (Point-MAE, ReCon, Point-FEMAE) |
| Parametros totales | No disponible (depende del backbone; GAPrompt anade un 2,19 %-2,71 % de parametros entrenables respecto al backbone completo) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; opera sobre nubes de puntos) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (etiqueta de idioma de la model card; la tarea es de vision 3D, no linguistica) |
| Licencia | No disponible |
| Formato de pesos | No disponible en el repositorio de Hugging Face; los checkpoints se publican en el repositorio de GitHub del proyecto |

## Arquitectura y entrenamiento

GAPrompt es un metodo de adaptacion, no un backbone. Se construye sobre tres arquitecturas de vision 3D basadas en transformers de nubes de puntos (Point-MAE, ReCon y Point-FEMAE), que permanecen congeladas durante el ajuste. El metodo introduce tres componentes: un conjunto compartido de puntos aprendibles que se anade a cada nube de puntos de entrada, un desplazamiento condicionado por instancia que modifica los puntos observados, y Prompt Propagation, que propaga la geometria modificada a traves de la red congelada. El resultado es que la representacion geometrica se altera antes de la fase de agrupacion de puntos, en lugar de limitarse a anadir tokens en capas profundas.

El entrenamiento se realiza en tareas de clasificacion de objetos 3D. La model card indica que los autores publican 12 checkpoints ajustados por tarea, cuatro configuraciones de clasificacion por cada uno de los tres backbones. Los ficheros de preentrenamiento originales se usan para inicializar el entrenamiento y son independientes de estos modelos. No se detallan en la informacion disponible el numero de tokens ni la composicion del dataset de entrenamiento, ni si se emplearon tecnicas de RLHF o DPO (no aplicables a esta tarea). La model card menciona que la evaluacion del articulo de ICML cubre clasificacion de objetos, mientras que GSModel60, uCO3D80, el Keypoint Prompter especifico de instancia y los experimentos de segmentacion pertenecen a una extension de revista.

## Capacidades

- Clasificacion de objetos 3D a partir de nubes de puntos (Point Cloud Classification).
- Ajuste fino eficiente en parametros: solo se entrenan entre el 2,19 % y el 2,71 % de los parametros del backbone.
- Adaptacion de backbones 3D preentrenados congelados (Point-MAE, ReCon, Point-FEMAE) sin reentrenarlos.
- Prompting visual geometrico: puntos aprendibles compartidos, desplazamiento condicionado por instancia y Prompt Propagation.
- Evaluacion en los benchmarks PB_T50_RS y ModelNet40.
- No dispone de generacion de texto, razonamiento linguistico, codigo, matematicas, vision 2D, tool calling, soporte de agentes ni capacidades multilingues.

## Casos de uso

- Clasificacion de objetos 3D en pipelines de vision por computador: integrar GAPrompt sobre un backbone preentrenado congelado para clasificar nubes de puntos de escaneos LiDAR o reconstrucciones RGB-D, reduciendo el coste de entrenamiento al 2-3 % de parametros ajustables.
- Adaptacion rapida a nuevos dominios de nubes de puntos: cuando se dispone de un backbone 3D ya preentrenado y un conjunto etiquetado pequeno de una nueva categoria de objetos, GAPrompt permite adaptarlo sin reentrenar la red completa.
- Investigacion en prompting visual 3D: servir como linea base reproducible para comparar tecnicas de parameter-efficient fine-tuning en vision 3D, con resultados publicados en PB_T50_RS y ModelNet40.
- Prototipado en robotica y conduccion autonoma: clasificar objetos segmentados de escenas 3D con un modelo ajustado a bajo coste, siempre que la tarea se limite a clasificacion de formas.
- Evaluacion comparativa de backbones 3D: los 12 checkpoints publicados permiten comparar Point-MAE, ReCon y Point-FEMAE bajo el mismo metodo de prompting en cuatro configuraciones de clasificacion.
- Docencia y reproduccion cientifica: el repositorio de GitHub incluye configuraciones, logs y resultados en formato JSON legible por maquina para reproducir las cifras del articulo de ICML 2025.

## Benchmarks y rendimiento

Resultados de precision global (%) sin test-time voting, segun la Tabla 1 de la model card. Las comparaciones deben hacerse dentro de cada backbone; el porcentaje de parametros entrenables usa el backbone completo como denominador.

| Backbone | Metodo | Entrenables (%) | PB_T50_RS | ModelNet40 |
|---|---|---|---|---|
| Point-MAE | Ajuste fino completo | 100 | 85,18 | 93,2 |
| Point-MAE | GAPrompt | 2,71 | 85,57 | 94,2 |
| Point-FEMAE | Ajuste fino completo | 100 | 90,22 | 94,0 |
| Point-FEMAE | GAPrompt | 2,19 | 90,67 | 94,5 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Depende del backbone 3D subyacente (Point-MAE, ReCon o Point-FEMAE), cuyo tamano no se detalla.
- GPU recomendadas: no disponible. Al tratarse de un metodo de ajuste fino sobre backbones 3D, se espera que el entrenamiento requiera GPUs con memoria suficiente para el backbone congelado y los gradientes de los prompts, pero no se especifican modelos concretos.
- Cabe en GPU de consumo: no disponible; no se indica.
- Opciones de despliegue: no disponible. El proyecto se distribuye como codigo PyTorch en GitHub; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

La informacion disponible solo permite comparar GAPrompt con el ajuste fino completo del mismo backbone. No se proporcionan datos de otros metodos de prompting 3D ni de modelos comparables externos.

| Metodo | Backbone | Entrenables (%) | PB_T50_RS | ModelNet40 |
|---|---|---|---|---|
| Ajuste fino completo | Point-MAE | 100 | 85,18 | 93,2 |
| GAPrompt | Point-MAE | 2,71 | 85,57 | 94,2 |
| Ajuste fino completo | Point-FEMAE | 100 | 90,22 | 94,0 |
| GAPrompt | Point-FEMAE | 2,19 | 90,67 | 94,5 |

## Limitaciones y advertencias

- El repositorio de Hugging Face no aloja binarios de pesos; solo documenta la implementacion. Los checkpoints deben descargarse del repositorio de GitHub del proyecto.
- La licencia no esta disponible en la informacion proporcionada, por lo que no puede confirmarse si el uso comercial esta permitido.
- La evaluacion del articulo de ICML se limita a clasificacion de objetos; GSModel60, uCO3D80, el Keypoint Prompter especifico de instancia y los experimentos de segmentacion pertenecen a una extension de revista y no estan cubiertos por los resultados publicados aqui.
- Los resultados se reportan sin test-time voting y solo son comparables dentro de cada backbone; no deben compararse entre backbones distintos.
- No se detallan sesgos conocidos, riesgo de alucinacion (no aplica a una tarea de clasificacion), limitaciones de contexto ni caveats de produccion mas alla de los indicados.
- El modelo esta etiquetado con idioma ingles, aunque la tarea es de vision 3D y no linguistica.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que sugiere una adopcion muy limitada en Hugging Face.

## Enlaces

- Hugging Face: https://huggingface.co/zxAi/GAPrompt
- Articulo ICML 2025 (PMLR): https://proceedings.mlr.press/v267/ai25a.html
- arXiv: https://arxiv.org/abs/2505.04119
- Pagina del proyecto: https://pku-ov3-lab.github.io/ICML2025-GAPrompt/
- Codigo y checkpoints: https://github.com/PKU-OV3-LAB/ICML2025-GAPrompt
- Resultados en JSON: https://github.com/PKU-OV3-LAB/ICML2025-GAPrompt/blob/main/docs/data/results.json
- PDF del articulo: https://raw.githubusercontent.com/mlresearch/v267/main/assets/ai25a/ai25a.pdf
