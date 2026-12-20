# zxAi/VGP

## Resumen

VGP (Vision Graph Prompting) es un metodo de ajuste fino eficiente en parametros para redes neuronales de grafos de vision (vision GNN) congeladas, presentado en ICML 2025 por Zixiang Ai, Zichen Liu y Jiahuan Zhou (PKU-OV3-LAB). El problema que aborda es como adaptar un backbone de grafos de vision cuando tanto la topologia del grafo como las caracteristicas de los parches llevan semantica, algo que los metodos de prompting visual existentes (disenados para ViT) no resuelven bien.

La propuesta introduce tres componentes de prompting: SeLo-Graph (nodos virtuales que capturan interacciones de mayor alcance), SeLo-Edge (modulacion de mensajes en las aristas existentes) y SeLo-Node (modulacion de caracteristicas de nodo), todos basados en descomposicion semantica de bajo rango. El backbone evaluado principal es Pyramid ViG-M, y el metodo tambien se evalua en tareas de grafos no visuales sobre un GIN.

Es relevante ahora porque propone una alternativa al ajuste fino completo para backbones GNN en vision, con mejoras notables en algunos datasets (por ejemplo SVHN pasa de 91,7 a 96,9 de top-1) manteniendo el backbone congelado. Conviene senalar que el repositorio de Hugging Face no aloja ningun checkpoint ajustado ni binario del modelo: es una tarjeta documental del metodo y su estado de publicacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision GNN (Pyramid ViG-M como backbone principal) con prompts de grafo de bajo rango (SeLo-Graph, SeLo-Edge, SeLo-Node) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (segun metadatos de la model card) |
| Licencia | no disponible |
| Formato de pesos | no disponible (no se aloja binario en el repositorio; se referencia un checkpoint upstream Pyramid ViG-M en formato .pth) |

## Arquitectura y entrenamiento

VGP opera sobre un backbone de vision GNN congelado. En lugar de ajustar todos los pesos, inserta tres tipos de prompts: nodos virtuales (SeLo-Graph) que amplian el alcance de las interacciones mas alla de la vecindad local del grafo, y modulaciones de bajo rango sobre aristas (SeLo-Edge) y sobre caracteristicas de nodo (SeLo-Node). La descomposicion semantica de bajo rango es el mecanismo central que permite que estos prompts capturen informacion semantica de la topologia y de los parches sin reentrenar el backbone.

La evaluacion se divide en dos escenarios: clasificacion de imagenes sobre Pyramid ViG-M (con resultados reportados como media de diez datasets) y tareas de grafos no visuales sobre un GIN, con pesos de preentrenamiento publicados por separado. La model card no detalla el numero de tokens, la composicion del dataset de entrenamiento ni si se emplearon tecnicas de RLHF/DPO (no aplicables a este tipo de modelo). Tampoco se especifica el coste computacional de entrenamiento ni el numero de parametros entrenables de los prompts.

## Capacidades

- Clasificacion de imagenes mediante backbones de grafos de vision (Pyramid ViG-M) con el backbone congelado.
- Ajuste fino eficiente en parametros (PEFT) especifico para vision GNN, con prompts de grafo, arista y nodo.
- Captura de interacciones de largo alcance mediante nodos virtuales en el grafo.
- Modulacion semantica de mensajes y caracteristicas mediante descomposicion de bajo rango.
- Evaluacion en tareas de grafos no visuales sobre GIN (clasificacion de grafos).
- No es un modelo de lenguaje: no soporta generacion de texto, tool calling, agentes ni razonamiento multi-paso.
- No dispone de capacidades multilingues ni de vision-lenguaje; el tag de idioma "en" es meramente administrativo.

## Casos de uso

- Clasificacion de imagenes con recursos limitados de entrenamiento: congelar un Pyramid ViG-M preentrenado e insertar prompts VGP permite adaptarlo a nuevos datasets de clasificacion (por ejemplo CUB-200 o CIFAR-100) entrenando solo los prompts, reduciendo el coste frente al ajuste fino completo.
- Investigacion en PEFT para grafos: VGP sirve como referencia metodologica para desarrollar tecnicas de prompting en arquitecturas GNN, donde los metodos de prompting visual para ViT no trasladan directamente.
- Experimentos de ablacion sobre topologia de grafo: los tres componentes (SeLo-Graph, SeLo-Edge, SeLo-Node) permiten estudiar por separado el efecto de modular aristas, nodos o anadir nodos virtuales en un grafo de vision.
- Clasificacion de grafos no visuales: la variante sobre GIN puede aplicarse a tareas de clasificacion de grafos donde se quiera adaptar un modelo preentrenado con bajo coste de parametros.
- Reproduccion de resultados academicos: el repositorio incluye resultados en formato JSON y scripts de configuracion, util para replicar las cifras del paper en un entorno de investigacion.
- Prototipado de pipelines de vision basados en grafos: como punto de partida para equipos que quieran evaluar backbones ViG con adaptacion ligera antes de comprometerse a un ajuste fino completo.

## Benchmarks y rendimiento

Resultados de clasificacion de imagenes sobre Pyramid ViG-M (top-1 accuracy en %, media reportada sobre diez datasets; la media no es la media de las columnas mostradas):

| Metodo | CUB-200 | CIFAR-100 | SVHN | Media diez datasets |
|---|---|---|---|---|
| Ajuste fino completo | 89,0 | 89,2 | 91,7 | 89,0 |
| VGP (propuesto) | 87,4 | 89,7 | 96,9 | 89,6 |

VGP supera al ajuste fino completo en la media de diez datasets (89,6 frente a 89,0) y en SVHN (96,9 frente a 91,7), aunque queda por debajo en CUB-200 (87,4 frente a 89,0). La model card indica que las filas de ViT-B son resultados de referencia de otro backbone y que las tareas de grafos no visuales se evaluaron por separado sobre GIN; no se proporcionan esas cifras en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se especifica el tamano del checkpoint ni el numero de parametros del backbone).
- GPU recomendadas: no disponible en la informacion proporcionada; el backbone Pyramid ViG-M es un modelo de vision de escala media, pero no hay datos de requisitos publicados en la tarjeta.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el codigo de referencia esta en PyTorch (repositorio de GitHub del proyecto); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se han publicado comparativas con modelos comparables en la informacion disponible. La model card solo compara VGP con el ajuste fino completo del mismo backbone (Pyramid ViG-M) y menciona filas de referencia de ViT-B sin detallar los metodos de prompting visual alternativos.

## Limitaciones y advertencias

- El repositorio de Hugging Face no contiene ningun checkpoint ajustado ni binario del modelo; solo documenta el metodo y su estado de publicacion. Para usarlo hay que acudir al codigo del proyecto y al checkpoint upstream de Pyramid ViG-M.
- No hay licencia declarada en la informacion disponible, por lo que el uso comercial queda sin regular de forma explicita y requiere consultar el repositorio del proyecto.
- No es un modelo de lenguaje: no debe evaluarse ni desplegarse como tal.
- Los resultados reportados son una media de diez datasets; en datasets concretos como CUB-200 VGP queda por debajo del ajuste fino completo, por lo que la eleccion depende de la tarea.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion (no aplica en el sentido de LLM) ni limitaciones de contexto.
- Las cifras de la tabla de benchmarks provienen de la model card y no se ha verificado su reproduccion de forma independiente en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/zxAi/VGP
- Paper ICML 2025 (PMLR): https://proceedings.mlr.press/v267/ai25b.html
- arXiv: https://arxiv.org/abs/2505.04121
- Proyecto: https://pku-ov3-lab.github.io/ICML2025-VGP/
- Codigo: https://github.com/PKU-OV3-LAB/ICML2025-VGP
- Quick start y configuracion: https://github.com/PKU-OV3-LAB/ICML2025-VGP#quick-start
- Resultados en JSON: https://github.com/PKU-OV3-LAB/ICML2025-VGP/blob/main/docs/data/results.json
- Checkpoint upstream Pyramid ViG-M: https://github.com/huawei-noah/Efficient-AI-Backbones/releases/download/pyramid-vig/pvig_m_im21k_90e.pth
- Pesos preentrenados GIN: https://github.com/zhoujiahuan1991/ICML2025-VGP/releases/tag/pre-trained-weights
