# niels-c/vith14_supervised_linhead

## Resumen

El modelo `niels-c/vith14_supervised_linhead` es un clasificador de imagenes basado en un Vision Transformer ViT-H/14 entrenado de forma supervisada sobre ImageNet-1k con el procedimiento DeiT III. El backbone procede de `timm/deit3_huge_patch14_224.fb_in1k`, desarrollado originalmente por Meta AI (Touvron et al., 2022), y se mantiene congelado; sobre el se ha entrenado una nueva cabeza lineal para las 1000 clases de ImageNet-1k mediante un linear probe. El empaquetado y la cabeza son obra de Niels Thiemann.

Su proposito principal no es la clasificacion de imagenes en produccion, sino servir como control supervisado del modelo I-JEPA ViT-H/14 dentro del proyecto neuro-jepas y de la plataforma Brain-Score. En ese contexto se evalua su similitud con datos neuronales y conductuales del sistema visual de primates (benchmarks V1, V2, V4, IT). Es relevante porque DeiT III es el unico ViT-H/14 entrenado de forma supervisada exclusivamente sobre ImageNet-1k, el mismo conjunto de datos que usa I-JEPA, lo que permite una comparacion controlada entre arquitecturas auto-supervisadas y supervisadas.

El modelo cuenta con 632 millones de parametros y un checkpoint de aproximadamente 2,5 GB (5,1 GB de repositorio). Trabaja con imagenes RGB de 224 x 224 pixeles, patch de 14, 32 bloques transformer y una dimension de embedding de 1280.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-H/14) con class token y LayerScale, estilo DeiT III |
| Parametros totales | 632 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada 224 x 224 px, 256 patch tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | MIT (los pesos del backbone estan sujetos tambien a la licencia de su repositorio de origen) |
| Formato de pesos | safetensors (`vith14_supervised_linhead.safetensors`) |

## Arquitectura y entrenamiento

El backbone es un Vision Transformer ViT-H/14 con patch de 14 x 14, imagen de entrada de 224 x 224, 32 bloques transformer, 16 cabezas de atencion y dimension de embedding de 1280. A diferencia del ViT-H/14 de I-JEPA, incorpora un class token y LayerScale, con `init_values=1e-6`. El backbone se entreno de forma supervisada sobre ImageNet-1k con el procedimiento DeiT III de Meta AI y se mantiene congelado en este empaquetado.

La cabeza original, que lee el class token, se descarto y se sustituyo por una cabeza lineal entrenada sobre el promedio de los 256 patch tokens finales (1280 dimensiones), sin incluir el class token. Esta cabeza se entreno con la misma receta que las cabezas de las otras submissions ViT-H/14 del proyecto neuro-jepas. Ademas, para Brain-Score se exponen los patch tokens de cada bloque transformer como una rejilla de 1280 x 16 x 16, de modo que las activaciones se puedan tratar como un mapa de caracteristicas convolucional. No se dispone de informacion sobre el numero de tokens de entrenamiento de la cabeza, la composicion exacta del dataset mas alla de ImageNet-1k, ni sobre el uso de RLHF o DPO (no aplicables en un clasificador de vision).

## Capacidades

- Clasificacion de imagenes en las 1000 clases de ImageNet-1k.
- Extraccion de activaciones de capas como referencia supervisada para comparacion con datos neuronales y conductuales.
- Exposicion de los patch tokens de cada bloque como rejilla 1280 x 16 x 16 para su uso como mapa de caracteristicas.
- Evaluacion en benchmarks neuronales (V1, V2, V4, IT) y conductuales de Brain-Score.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No dispone de modo thinking, vision generativa, audio ni generacion de texto.

## Casos de uso

- Control supervisado en neurociencia computacional: se usa como referencia supervisada frente al modelo I-JEPA ViT-H/14 para aislar el efecto del paradigma de entrenamiento (supervisado frente a auto-supervisado) al comparar ambos con datos del sistema visual de primates.
- Evaluacion en Brain-Score: se integra como plugin `vith14_supervised_linhead` para obtener puntuaciones en benchmarks neuronales y conductuales, aprovechando que expone las activaciones por bloque.
- Extraccion de caracteristicas visuales: el promedio de los 256 patch tokens finales (1280 dimensiones) sirve como representacion de imagen para tareas de analisis o como baseline en estudios de representaciones.
- Clasificacion de imagenes dentro de la distribucion ImageNet-1k: util para experimentos controlados de clasificacion donde se requiera un backbone ViT-H/14 supervisado y congelado.
- Analisis de mapas de activacion: la rejilla 1280 x 16 x 16 por bloque permite estudiar la respuesta espacial de la red ante estimulos visuales concretos.
- Baseline en estudios de robustez o calibracion: al ser una cabeza lineal sobre un backbone congelado, sirve como punto de partida para comparar con cabezas o ajustes posteriores.
- Comparacion con el baseline no entrenado: junto con `vith14_untrained_linhead`, permite medir cuanto de la similitud con el cerebro se debe al entrenamiento y cuanto a la arquitectura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye cifras de exactitud en ImageNet-1k ni puntuaciones de Brain-Score, y senala que la exactitud difiere de la publicada para DeiT III porque la cabeza original se sustituyo por el linear probe.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5 GB solo para los pesos en precision completa; con activaciones y batch pequeno se recomienda al menos 4-6 GB de VRAM en GPU.
- GPU recomendadas: cualquier GPU con 6 GB o mas de VRAM; una RTX 3060, RTX 4060 o superior es suficiente para inferencia. Para lotes grandes o extraccion masiva de activaciones, A100 o H100 reducen el tiempo de proceso.
- Cabe en GPU de consumo: si, en la mayoria de GPU consumer modernas con 6 GB o mas.
- Opciones de despliegue: PyTorch con `timm>=1.0`, `torchvision` y `safetensors`; el codigo de la model card carga el checkpoint directamente con `hf_hub_download` y `load_file`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles. La model card advierte que la inferencia en CPU, como se usa en Brain-Score, es lenta y requiere varios GB de memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Entrenamiento | Licencia | Uso principal |
|---|---|---|---|---|---|
| vith14_supervised_linhead | 632 M | 224 x 224 | Supervisado ImageNet-1k (DeiT III) + linear probe | MIT | Control supervisado para Brain-Score |
| I-JEPA ViT-H/14 (neuro-jepas) | no disponible | no disponible | Auto-supervisado (I-JEPA) sobre ImageNet-1k | no disponible | Comparacion en Brain-Score |
| vith14_untrained_linhead | no disponible | no disponible | Sin entrenar (arquitectura I-JEPA) | no disponible | Baseline no entrenado de Brain-Score |
| timm/deit3_huge_patch14_224.fb_in1k | 632 M | 224 x 224 | Supervisado ImageNet-1k (DeiT III) | no disponible | Clasificacion de imagenes |

## Limitaciones y advertencias

- Hereda los sesgos de ImageNet-1k: seleccion de clases, sesgo geografico y demografico de las fotos y ruido en las etiquetas.
- La arquitectura no es identica al ViT-H/14 de I-JEPA con el que se compara: incorpora class token y LayerScale, aunque el class token queda fuera de la cabeza y de las capas de Brain-Score.
- La exactitud difiere de la publicada para DeiT III porque la cabeza original se descarto y se sustituyo por el linear probe sobre el promedio de patch tokens.
- Espera imagenes RGB de 224 x 224. El probe se evaluo con resize a 256 y recorte central a 224, mientras que Brain-Score redimensiona la imagen completa a 224 x 224, lo que altera la relacion de aspecto.
- No apto para clasificacion en produccion ni en sistemas de seguridad critica: la cabeza es un linear probe sobre un backbone congelado y no se ajusto para robustez ni calibracion.
- No apto para imagenes alejadas de la distribucion ImageNet-1k (medicas, satelitales, sinteticas) ni para etiquetas fuera de las 1000 clases.
- No debe usarse para tomar decisiones sobre personas: las clases de ImageNet-1k no estan disenadas para describirlas.
- Inferencia lenta en CPU con varios GB de memoria necesarios.
- La licencia MIT aplica al empaquetado, pero los pesos del backbone estan sujetos tambien a la licencia de su repositorio de origen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/niels-c/vith14_supervised_linhead
- Backbone de origen: https://huggingface.co/timm/deit3_huge_patch14_224.fb_in1k
- Repositorio del plugin Brain-Score: https://github.com/niels-c/neuro-jepas-submissions
- Codigo de entrenamiento: https://github.com/niels-c/neuro-jepas
- Paper: https://arxiv.org/abs/2204.07118
- Brain-Score: https://www.brain-score.org/vision/
- Baseline no entrenado: https://huggingface.co/niels-c/vith14_untrained_linhead
