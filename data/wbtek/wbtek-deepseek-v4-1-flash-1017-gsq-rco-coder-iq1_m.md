# wbtek/WBTek-DeepSeek-V4.1-Flash-1017-GSQ-RCO-Coder-IQ1_M

## Resumen

WBTek-DeepSeek-V4.1-Flash-1017-GSQ-RCO-Coder-IQ1_M es una cuantizacion GGUF de tipo IQ1_M del modelo DeepSeek-V4.1-Flash-1017, un transformer de tipo mixture-of-experts (MoE) desarrollado originalmente por DeepSeek. La particularidad de esta version es que combina la poda selectiva de expertos (expert pruning) realizada por ISTA-DASLab con su tecnica GSQ (Gradient-Scaled Quantization) y RCO, manteniendo solo el 50 % de los expertos del modelo original bajo el criterio "Coder". El resultado es un artefacto que reduce el peso de los pesos principales por debajo de los 64 GB de RAM, permitiendo inferencia en CPU en equipos de 64 GB sin swap.

El modelo esta pensado para entornos con recursos limitados: segun la model card, los pesos principales ocupan aproximadamente 63,4 GB y la tabla "engram" (111 GB) no se carga en RAM sino que permanece en disco y puede compartirse entre distintos modelos del mismo linaje. Esto lo convierte en una opcion practica para ejecutar un modelo de ~476 000 millones de parametros totales en hardware de consumo o estaciones de trabajo modestas, a costa de una velocidad de inferencia reducida.

La relevancia actual del artefacto es doble: por un lado demuestra que las tecnicas de poda de expertos combinadas con cuantizacion agresiva permiten llevar modelos MoE de gran tamano a hardware asequible; por otro, su licencia MIT y su compatibilidad con llama.cpp facilitan su integracion en pipelines de codigo y vision sin restricciones comerciales. No obstante, se trata de una cuantizacion de muy baja precision (IQ1_M) sobre un modelo ya podado, por lo que la perdida de calidad respecto al original debe considerarse significativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts) con poda selectiva de expertos y vision projector |
| Parametros totales | 476 664 407 664 (~476,7 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_M (pesos principales) + tabla engram IQ4_NL (segun hash indicado) + vision projector BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (6 shards; shard 6 es la tabla engram) |

## Arquitectura y entrenamiento

El modelo base DeepSeek-V4.1-Flash-1017 es un transformer de tipo mixture-of-experts. Sobre el se aplico un proceso en dos fases: primero, ISTA-DASLab realizo un analisis GSQ y RCO para seleccionar que expertos conservar, dando lugar a una poda del 50 % bajo el criterio "Coder"; despues, esos expertos se cuantizaron a IQ1_M. Esta ficha describe una reconstruccion de WBTek que copia bit a bit los expertos conservados desde la cuantizacion IQ1_M sin podar de DASLab, de modo que no hay perdida adicional por recuantizacion (segun la model card: "No requant loss as no requant was done").

La innovacion principal del artefacto es la separacion de la tabla "engram" en un shard independiente (shard 6 de 6) que no se carga en RAM y puede compartirse entre modelos del mismo linaje o sustituirse por una cuantizacion superior (por ejemplo IQ4_NL de Unsloth). Ademas, el modelo incorpora un vision projector que debe enlazarse simbolicamente como `mmproj-bf16.gguf` para habilitar la entrada de imagenes. Los detalles sobre datos de entrenamiento (numero de tokens, composicion del dataset, RLHF/DPO) no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional y multirrol (pipeline `image-text-to-text`, tag `conversational`).
- Procesamiento de vision: soporta entrada de imagenes mediante el vision projector BF16 asociado.
- Especializacion en codigo: la poda se realizo bajo el criterio "Coder", conservando los expertos mas relevantes para tareas de programacion.
- Compatibilidad con llama.cpp, lo que habilita tool calling y function calling segun el soporte del runtime.
- Inferencia en CPU pura en 64 GB de RAM (pesos principales), sin swap segun la model card.
- Intercambio de la tabla engram entre modelos del mismo linaje, permitiendo reutilizar el shard de 111 GB.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Asistencia de codigo en estaciones de trabajo sin GPU: gracias a que los pesos principales caben en 64 GB de RAM, se puede ejecutar un modelo de ~476 000 millones de parametros en CPU para autocompletado, refactorizacion y explicacion de codigo, aunque con latencia alta.
- Despliegue en entornos con presupuesto de memoria ajustado: al mantener la tabla engram en disco y permitir compartirla entre modelos, se puede servir el modelo en un servidor con 64 GB de RAM y almacenamiento rapido, reduciendo el coste de infraestructura.
- Prototipado de pipelines multimodales: con el vision projector enlazado, el modelo puede procesar capturas de pantalla o diagramas junto a texto para tareas de documentacion tecnica o analisis de interfaces.
- Evaluacion comparativa de tecnicas de cuantizacion: el artefacto sirve como referencia para estudiar el impacto de IQ1_M frente a IQ2_XXS (que segun la model card hace thrashing en 64 GB) en calidad y velocidad.
- Sustitucion de la tabla engram por una cuantizacion superior: en escenarios donde se prioriza calidad, se puede reemplazar el shard 6 por una version IQ4_NL o similar, manteniendo el resto del modelo.
- Investigacion sobre poda de expertos: util para reproducir y analizar los criterios GSQ/RCO de ISTA-DASLab en un entorno de recursos limitados, comparando el rendimiento del modelo podado frente al original.
- Educacion y experimentacion local: permite a desarrolladores sin acceso a clusters de GPU experimentar con un MoE de gran escala en hardware de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: los pesos principales ocupan aproximadamente 63,4 GB; la tabla engram (111 GB) permanece en disco y no se carga en RAM.
- Inferencia en CPU: viable en equipos con 64 GB de RAM sin swap, segun la model card; la velocidad es reducida ("not blindingly fast").
- GPU: no se especifican modelos recomendados en la informacion proporcionada; al tratarse de GGUF, se puede descargar a GPU con llama.cpp si hay VRAM suficiente para los shards.
- Cabe en GPU de consumo: no disponible; con 63,4 GB de pesos principales, no cabe en GPUs de 24 GB ni 48 GB sin offloading parcial.
- Opciones de despliegue: llama.cpp (incluida la opcion `--ple` mencionada en la model card para sobrescribir metadatos de shard), y cualquier runtime compatible con GGUF.
- Latencia y throughput: no disponibles; la model card solo indica que la ejecucion en CPU es funcional pero no rapida.
- Almacenamiento: se requiere espacio para los 175 GB del repo (incluida la tabla engram de 111 GB) o la posibilidad de enlazar una tabla existente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WBTek-DeepSeek-V4.1-Flash-1017-GSQ-RCO-Coder-IQ1_M | ~476,7 mil millones (MoE, 50 % expertos podados) | no disponible | IQ1_M + engram IQ4_NL | MIT | Hugging Face (este repo) |
| ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-Coder-GGUF | ~476,7 mil millones (MoE, 50 % podados) | no disponible | GSQ/RCO (sin poda adicional) | no disponible | Hugging Face |
| ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-GGUF | ~476,7 mil millones (MoE, sin poda "Coder") | no disponible | GSQ/RCO | no disponible | Hugging Face |
| unsloth/DeepSeek-V4.1-Flash-1017-GGUF | ~476,7 mil millones (MoE completo) | no disponible | multiples (incluye engram IQ4_NL) | no disponible | Hugging Face |

## Limitaciones y advertencias

- La cuantizacion IQ1_M es extremadamente agresiva; la calidad del texto generado puede degradarse de forma notable respecto al modelo original, especialmente en tareas de razonamiento complejo.
- La poda del 50 % de expertos bajo el criterio "Coder" puede penalizar el rendimiento en dominios distintos al codigo, aunque no hay datos que lo cuantifiquen.
- La model card advierte que IQ2_XXS hace thrashing en 64 GB de RAM, por lo que IQ1_M es la unica opcion practica en ese limite de memoria; no se ofrecen alternativas de mayor calidad en el mismo presupuesto.
- La tabla engram debe estar en el mismo directorio que los shards y su nombre debe coincidir con el shard 6 de 6; un desajuste de metadatos impide la carga.
- El vision projector debe enlazarse manualmente como `mmproj-bf16.gguf`; sin el, las capacidades de vision no estan disponibles.
- El autor declara no estar asociado con ISTA-DASLab ni con DeepSeek; el soporte y la trazabilidad del artefacto dependen de WBTek.
- No hay informacion sobre sesgos, idiomas soportados ni resultados de benchmarks, lo que dificulta evaluar su idoneidad en produccion.
- Aunque la licencia es MIT, conviene verificar las condiciones del modelo base DeepSeek-V4.1-Flash-1017, ya que la licencia del derivado no necesariamente cubre todos los derechos del original.
- Riesgo de alucinacion inherente a los modelos de lenguaje; en un modelo cuantizado a IQ1_M este riesgo puede aumentar.

## Enlaces

- Hugging Face: https://huggingface.co/wbtek/WBTek-DeepSeek-V4.1-Flash-1017-GSQ-RCO-Coder-IQ1_M
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- ISTA-DASLab GSQ-RCO GGUF: https://hf.co/ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-GGUF
- ISTA-DASLab GSQ-RCO Coder GGUF: https://hf.co/ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-Coder-GGUF
- Unsloth DeepSeek-V4.1-Flash-1017 GGUF (tabla engram y script de parcheo): https://hf.co/unsloth/DeepSeek-V4.1-Flash-1017-GGUF/tree/main/engram
