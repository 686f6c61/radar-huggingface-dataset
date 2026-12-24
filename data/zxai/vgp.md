# zxAi/VGP

## Resumen
VGP (Vision Graph Prompting via Semantic Low-Rank Decomposition) es un metodo de ajuste fino eficiente en parametros para redes neuronales de grafos de vision (GNN de vision) congeladas. Lo desarrollan Zixiang Ai, Zichen Liu y Jiahuan Zhou (grupo PKU-OV3-LAB, Universidad de Pekin) y se publico en ICML 2025 (PMLR vol. 267, paginas 809-821). El problema que aborda es la adaptacion de un backbone de grafos de vision cuando tanto la topologia del grafo como las caracteristicas de los parches (patch features) tienen contenido semantico, algo que los enfoques de prompting visual convencionales no modelan de forma conjunta.

Tecnicamente propone tres familias de prompts: SeLo-Graph, SeLo-Edge y SeLo-Node. Los nodos virtuales capturan interacciones de mayor alcance, mientras que componentes de bajo rango modulan los mensajes y las caracteristicas sobre el grafo existente, sin actualizar los pesos del backbone congelado. El backbone evaluado principalmente es Pyramid ViG-M, inicializado desde pesos preentrenados en ImageNet-21k.

Es relevante porque extiende el paradigma de parameter-efficient fine-tuning (PEFT) al dominio de grafos visuales, con mejoras en el promedio de diez datasets (89,6 % frente a 89,0 % de full fine-tuning en Pyramid ViG-M), pese a entrenar solo los prompts. La card advierte explicitamente de que no se aloja ningun binario de modelo en el repositorio de Hugging Face y que no hay checkpoint ajustado a tareas publicado.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | GNN de vision (backbone de ejemplo: Pyramid ViG-M) con prompting de grafos por descomposicion semantica de bajo rango; no es un transformer de lenguaje |
| Parametros totales | no disponible (depende del backbone; para Pyramid ViG-M no se especifica en la informacion proporcionada) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (no aplica: modelo de vision sobre grafos, no de secuencias de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (campo `language` de la card; aplica al etiquetado documental, no a procesamiento de lenguaje natural) |
| Licencia | no disponible |
| Formato de pesos | no disponible (la card indica que no se aloja ningun modelo en el repositorio; se citan enlaces a `.pth` de terceros como inicializacion) |

## Arquitectura y entrenamiento
VGP parte de una red neuronal de grafos de vision congelada (ejemplo: Pyramid ViG-M, preentrenada en ImageNet-21k). En lugar de ajustar los pesos del backbone, inserta prompts estructurados sobre el grafo: SeLo-Graph actua sobre el grafo completo introduciendo nodos virtuales que amplian el alcance de las interacciones; SeLo-Edge modula los mensajes que fluyen por las aristas; y SeLo-Node modula las caracteristicas de los nodos. La descomposicion de bajo rango de estos prompts reduce el numero de parametros entrenables y alinea la modulacion con la semantica del grafo.

El entrenamiento consiste en optimizar unicamente estos modulos de prompting (parameter-efficient fine-tuning), manteniendo el backbone congelado, para lo que se evalua la clasificacion de imagenes en diez datasets y tareas de grafos no visuales sobre un backbone GIN. No se detallan en la informacion disponible el numero de tokens, la composicion del dataset ni el uso de RLHF o DPO, que no aplican a este tipo de modelo. La innovacion tecnica destacable es precisamente esa combinacion de prompts de grafo, arista y nodo con descomposicion de bajo rango, orientada a escenarios donde topologia y caracteristicas de los parches son semanticas.

## Capacidades
- Clasificacion de imagenes sobre backbones de grafos de vision (evaluada en diez datasets; con Pyramid ViG-M alcanza 89,6 % de accuracy top-1 de media).
- Adaptacion parameter-efficient de backbones GNN congelados mediante prompts de grafo, arista y nodo.
- Modelado de interacciones de largo alcance gracias a nodos virtuales.
- Aplicacion a tareas de grafos no visuales cuando el backbone es un GIN, segun la evaluacion reportada.
- No dispone de generacion de texto, razonamiento simbolico, codigo, matematicas ni vision generativa: es un clasificador de grafos de vision.
- Soporte de tool calling, function calling y flujos de agente: no aplicable.
- Capacidades especiales: no aplicable (no hay modo de razonamiento, ni audio, ni multimodalidad generativa).

## Casos de uso
- Ajuste fino de clasificadores de grafos de vision sobre backbones congelados: el esquema permite adaptar un Pyramid ViG-M preentrenado a un dataset de imagenes nuevo entrenando solo prompts de bajo rango, lo que reduce coste de entrenamiento y memoria frente a full fine-tuning.
- Despliegue multiuso conservando el backbone base: dado que no se modifica el backbone, un mismo peso de Vision GNN puede servir de base a varias tareas manteniendo los prompts como adaptadores pequenos y conmutables, verificado en la evaluacion de diez datasets.
- Escenarios donde la topologia del grafo es informativa: SeLo-Edge y SeLo-Graph modulan mensajes y estructura, por lo que VGP es adecuado para datos en los que la relacion entre parches y regiones tiene semantica (segmentacion visual basada en grafos, analisis de escenas y grafos de regiones).
- Investigacion en PEFT para dominios al margen de texto: sirve como referencia metodologica para trasladar prompting a GNN y grafos de imagenes, dado el codigo publico en el repositorio de ICML2025-VGP.
- Tareas de grafos no visuales: con un backbone GIN y los archives de preentrenamiento publicados por el autor se puede reproducir la evaluacion en tareas de grafos generales.
- Experimentos de ablation y reproduccion: la disponibilidad de `results.json` y las instrucciones de quick start permiten reproducir la tabla 1 y comparar con full fine-tuning.

## Benchmarks y rendimiento
Table 1 de la card, Pyramid ViG-M, accuracy top-1 (%):

| Metodo | CUB-200 | CIFAR-100 | SVHN | Media en diez datasets |
|---|---|---|---|---|
| Full fine-tuning | 89,0 | 89,2 | 91,7 | 89,0 |
| VGP (propuesto) | 87,4 | 89,7 | 96,9 | 89,6 |

Nota de la card: la media de diez datasets no es la media de las columnas mostradas. Las filas de ViT-B son resultados de referencia de un backbone distinto. En la informacion disponible no se publican resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc. no aplican).

## Requisitos de hardware
- No se publican requisitos de hardware en la informacion disponible.
- El coste de inferencia depende del backbone: para Pyramid ViG-M no se indica VRAM concreta en la card.
- No se dispone de recomendaciones de GPU (A100, H100, RTX 4090, etc.) ni de confirmacion de que quepa en GPU de consumo.
- Opciones de despliegue: no se documentan; la unica via publicada es ejecutar el codigo de PyTorch del repositorio ICML2025-VGP.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares
| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| VGP (este) | Prompting de grafos de vision (PEFT) | no disponible (backbone Pyramid ViG-M) | no disponible | 89,6 % top-1 de media en diez datasets (Pyramid ViG-M) | no disponible | Codigo publico; sin checkpoint ajustado alojado |
| Full fine-tuning (baseline) | Ajuste completo del backbone | Arrastra todos los pesos del backbone | no disponible | 89,0 % top-1 de media | no disponible | Depende del backbone |
| ViT-B (referencia de la card) | Transformer de vision | Distinto backbone | no disponible | Resultados de referencia citados, sin valores en la card | no disponible | Backbone alternativo |

No se dispone de datos para comparar con otros metodos de prompting visual sobre GNN en la informacion proporcionada.

## Limitaciones y advertencias
- No hay checkpoint de VGP ajustado a tareas publicado ni binario alojado en el repositorio de Hugging Face; la card lo indica explicitamente.
- No se especifica licencia, por lo que no se puede asumir uso comercial sin consultar con los autores o el repositorio de codigo.
- El modelo no es de lenguaje: no genera texto ni soporta tool calling, agentes o capacidades generativas pese a la categorizacion de la ficha.
- Las metricas son de clasificacion de imagenes sobre un backbone concreto; extrapolar a otros backbones o dominios requiere reentrenar los prompts.
- La media reportada (89,6) se calcula sobre diez datasets cuyo desglose completo no figura en la informacion disponible; no debe interpretarse como la media de las columnas mostradas.
- No se documentan sesgos, riesgos de alucinacion ni limites de idioma mas alla de que los datos de evaluacion son en ingles.
- La disponibilidad de pesos de inicializacion depende de repositorios de terceros (Pyramid ViG de Huawei Noah, archivos de GIN), no del propio repositorio.

## Enlaces
- Hugging Face: https://huggingface.co/zxAi/VGP
- Paper ICML 2025 (PMLR): https://proceedings.mlr.press/v267/ai25b.html
- PDF: https://raw.githubusercontent.com/mlresearch/v267/main/assets/ai25b/ai25b.pdf
- arXiv: https://arxiv.org/abs/2505.04121
- Proyecto: https://azx030512.github.io/papers/vgp/
- Codigo: https://github.com/PKU-OV3-LAB/ICML2025-VGP
- Resultados en JSON: https://github.com/PKU-OV3-LAB/ICML2025-VGP/blob/main/docs/data/results.json
- Inicializacion Pyramid ViG-M: https://github.com/huawei-noah/Efficient-AI-Backbones/releases/download/pyramid-vig/pvig_m_im21k_90e.pth
- Archives de preentrenamiento GIN: https://github.com/zhoujiahuan1991/ICML2025-VGP/releases/tag/pre-trained-weights
