# quoocnhaan/UAVSegFormer

## Resumen

UAVSegFormer es un modelo de segmentacion semantica de imagenes aereas tomadas por dron desde 5 a 30 metros de altura. Lo desarrolla el usuario quoocnhaan y esta publicado en Hugging Face como `quoocnhaan/UAVSegFormer`. Clasifica cada pixel de una foto cenital en una de 22 clases (area pavimentada, cesped, tejado, arbol, agua, persona, coche, bicicleta, valla, etc.). Resuelve el problema de interpretar escenas urbanas de baja altitud para aplicaciones de analisis aereo, cartografia ligera o investigacion con vehiculos no tripulados.

Tecnicamente es un SegFormer-B4, un transformer jerarquico sin decoder convolucional, obtenido por fine-tuning de `nvidia/segformer-b4-finetuned-ade-512-512`. La longitud de contexto no aplica: el modelo procesa imagenes con prediccion por teselas de 1024 px, y el repositorio ocupa 0,3 GB con un unico checkpoint `best.pt` de 256 MB. Su relevancia actual es limitada pero concreta: es un ejemplo reproducible de fine-tuning sobre el Semantic Drone Dataset (336 fotos de train y validacion) con particion de test por localizacion, y alcanza un mIoU de 0,652 y una precision por pixel del 91,2% sobre 64 fotos de prueba.

Los pesos son derivados de NVIDIA y estan restringidos a uso no comercial, lo que condiciona fuertemente cualquier despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SegFormer-B4 (transformer jerarquico, sin decoder convolucional) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (vision); inferencia por teselas de 1024 px sobre imagenes de hasta 3000x2000 |
| Tipos de cuantizacion | no disponible (solo checkpoint PyTorch en punto flotante) |
| Idiomas soportados | no disponible (modelo de vision, no linguo) |
| Licencia | NVIDIA Source Code License for SegFormer (solo uso no comercial: investigacion o evaluacion) |
| Formato de pesos | PyTorch (`best.pt`, 256 MB, `weights_only=True`), sin estado de optimizador |

## Arquitectura y entrenamiento

SegFormer-B4 es un transformer jerarquico con un encoder de cuatro etapas y un MLP ligero como decoder, disenado para segmentacion semantica a partir de imagenes RGB. En este caso se parte de `nvidia/segformer-b4-finetuned-ade-512-512`, ya preentrenado y ajustado en ADE20K, y se reentrena la cabeza para 22 clases mas las etiquetas ignoradas (0 `unlabeled` y 23 `conflicting`, excluidas del calculo de perdida). La normalizacion usada en la inferencia es la media y desviacion estandar exportadas en `train_seg.py` (MEAN/STD), y la prediccion se hace por teselas de 1024 px para cubrir imagenes grandes de 3000x2000.

El fine-tuning se realizo sobre 336 fotos (train + validacion) del Semantic Drone Dataset del Institute of Computer Graphics and Vision de la Universidad Tecnica de Graz. La particion se hizo por localizacion, de modo que los lugares del conjunto de test (64 fotos) no aparecen en entrenamiento. No se documentan el numero de pasos, la tasa de aprendizaje, el tamaño de lote ni si hubo tecnicas de aumento de datos o regularizacion especificas. Tampoco hay constancia de entrenamiento con RLHF o DPO, algo esperable en un modelo de vision supervisado.

## Capacidades

- Segmentacion semantica por pixel de imagenes aereas cenitales capturadas entre 5 y 30 metros de altura.
- Clasificacion en 22 clases: area pavimentada, cesped, tejado, arbol, agua, persona, coche, bicicleta, valla, piscina, ventana, puerta, arbol, poste de valla, marcador AR, entre otras.
- Prediccion teselada de alta resolucion (`tile=1024`) para fotos de hasta 3000x2000 px sin reescalado de la mascara resultante.
- Integracion via `transformers` (`SegformerForSemanticSegmentation`) y `huggingface_hub`.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo puramente de vision.
- No hay capacidades multilingues, ni modo thinking, ni audio.

## Casos de uso

- **Analisis de escenas urbanas en investigacion aerea**: usando el checkpoint con prediccion por teselas de 1024 px sobre fotos de dron, se obtiene una mascara de 22 clases que permite medir superficies de pavimento, cesped, tejados o agua en un vecindario, siempre dentro del ambito no comercial de la licencia.
- **Evaluacion comparativa de segmentadores aereos**: el mIoU de 0,652 sobre 64 fotos de test y la precision por pixel del 91,2% sirven como referencia para contrastar otras arquitecturas (DeepLabV3+, Mask2Former) en el mismo dataset Semantic Drone.
- **Prototipado de pipelines de cartografia ligera**: con `best.pt` cargado via `SegformerForSemanticSegmentation` y el codigo MIT del repositorio en GitHub, se puede montar un script de posprocesado que convierta las mascaras en poligonos o estadisticas por clase para un cuaderno de investigacion.
- **Deteccion de vehiculos y personas en imagenes cenitales**: las clases `car`, `person` y `bicycle` permiten conteos aproximados sobre teselas, utiles en estudios de movilidad o aforos academicos, no en sistemas de seguridad critica.
- **Etiquetado asistido de nuevos datasets**: la prediccion del modelo puede usarse como preetiquetado para acelerar la anotacion manual en nuevos conjuntos aereos, con revision humana obligatoria dado el bajo rendimiento en clases como `fence` (0,28) o `door` (0,00).
- **Investigacion en segmentacion con parametros reducidos**: SegFormer-B4 con prediccion teselada es una referencia util para comparar coste computacional frente a modelos de vision mas grandes en tareas de segmentacion aerea.

## Benchmarks y rendimiento

| Metrica | Test |
|---|---|
| mIoU (21 clases; `dog` no aparece en test) | 0,652 |
| Precision por pixel | 91,2% |

Clases con IoU superior a 0,85: area pavimentada, coche, piscina, agua, tejado, cesped y marcador AR. Clases con IoU inferior a 0,5: ventana (0,48), valla (0,28), poste de valla (0,13) y puerta (0,00).

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que el modelo es de segmentacion de imagenes.

## Requisitos de hardware

- VRAM estimada: no disponible en la model card; por tamano del checkpoint (256 MB) y arquitectura SegFormer-B4, la inferencia en float32 se situa en el orden de 1 a 2 GB de VRAM para teselas de 1024 px, aunque el autor no publica mediciones.
- GPU recomendadas: no disponibles; el modelo se puede ejecutar en CPU segun el ejemplo del README (`map_location="cpu"`), y en GPU consumer de gama media-alta (RTX 3060 o superior) deberia caber con holgura.
- Cabe en GPU consumer: si, no se documenta ninguna limitacion al respecto.
- Opciones de despliegue: PyTorch + `transformers` (`SegformerForSemanticSegmentation`), `huggingface_hub` para descarga; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de vision de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UAVSegFormer (quoocnhaan) | no disponible (SegFormer-B4) | Imagen 3000x2000, teselas 1024 px | mIoU 0,652 en test propio; pixel acc 91,2% | NVIDIA Source Code License, solo no comercial | Hugging Face + GitHub MIT |
| nvidia/segformer-b4-finetuned-ade-512-512 | no disponible | 512x512 nativo | Benchmarks ADE20K no incluidos aqui | NVIDIA Source Code License | Hugging Face |
| Semantic Drone Dataset baseline | no disponible | Imagenes aereas del dataset | Resultados de referencia en la web del dataset | No redistribuible, solo no comercial | Sitio del TU Graz |

Los modelos comparables en la misma categoria (segmentadores aereos sobre Semantic Drone Dataset) no aparecen referenciados en la model card; los datos de la tabla recogen solo lo disponible en la informacion proporcionada.

## Limitaciones y advertencias

- **Sesgo geografico**: todas las fotos provienen de un mismo vecindario; el comportamiento en otras regiones o estilos de edificacion puede degradarse notablemente.
- **Clases debiles**: `door` obtiene IoU 0,00, `fence-pole` 0,13, `fence` 0,28 y `window` 0,48; no conviene confiar en estas clases en produccion.
- **Riesgo de alucinacion**: como todo modelo de segmentacion, puede asignar clases a pixeles con baja confianza; en particular la clase `dog` no aparece en el conjunto de test, por lo que su rendimiento es desconocido.
- **Licencia no comercial**: los pesos se comparten bajo NVIDIA Source Code License for SegFormer, que define el uso permitido como investigacion o evaluacion. Si se comparte el modelo o derivados, debe incluirse la licencia y aplicar la misma restriccion.
- **Datos de entrenamiento**: el Semantic Drone Dataset no es redistribuible y exige atribucion; el MIT del repositorio GitHub solo cubre el codigo, no los pesos.
- **Seguridad de vuelo**: el autor advierte explicitamente que no se debe usar el modelo en solitario para seguridad de vuelo o aterrizaje.
- **Deteccion de teselas**: la prediccion requiere tessellation (tile 1024) y normalizacion con MEAN/STD especificas; ignorarlo degrada la salida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/quoocnhaan/UAVSegFormer
- Repositorio GitHub del autor: https://github.com/quoocnhaan/UAVSegFormer
- Modelo base: https://huggingface.co/nvidia/segformer-b4-finetuned-ade-512-512
- Dataset Semantic Drone: http://dronedataset.icg.tugraz.at
- Licencia NVIDIA Source Code License for SegFormer: https://huggingface.co/quoocnhaan/UAVSegFormer/blob/main/LICENSE
