# ruotian/SelectGround-8B

## Resumen

SelectGround-8B (publicado por el autor como ConClick-8B) es un adaptador LoRA para Qwen/Qwen3-VL-8B-Instruct orientado a GUI grounding, es decir, a localizar elementos de interfaz (botones, campos, iconos) a partir de una instruccion en lenguaje natural y una captura de pantalla. Lo desarrolla el usuario de Hugging Face ruotian en el marco del trabajo "ConClick: Element-wise Contrastive Learning Improves GUI Grounding", y el repositorio incluye no solo el adaptador LoRA sino tambien una cabeza de seleccion y el estado del visual merger.

El modelo parte de un transformer multimodal de 8.000 millones de parametros (Qwen3-VL-8B-Instruct) y anade un entrenamiento contrastivo a nivel de elemento: se construyen ejemplos objetivo-distorsion con supervision de coordenadas y se optimiza con perdidas de ranking listwise y de margen por pares. El resultado es un modelo que no solo predice un punto, sino que puntua candidatos, lo que permite un modo de inferencia adicional llamado ReClick que refina la prediccion y mejora los resultados de forma notable.

Es relevante ahora porque el grounding preciso en pantallas de alta resolucion es el cuello de botella de los agentes de computer use: un error de unos pocos pixeles invalida la accion. ConClick reporta 66,03 en ScreenSpot-Pro en modo directo y 72,36 con ReClick, cifras competitivas para un modelo de 8B, con licencia Apache 2.0 y un repositorio de solo 0,4 GB al ser un adaptador sobre el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen3-VL-8B-Instruct) con adaptador LoRA, cabeza de seleccion y estado de visual merger |
| Parametros totales | 8B en el modelo base; el adaptador LoRA ocupa 0,4 GB en el repositorio |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3-VL-8B-Instruct; no especificada en la informacion) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del base) |
| Idiomas soportados | no disponible (no declarados en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador PEFT sobre Qwen3-VL-8B-Instruct, un transformer multimodal que procesa imagen y texto. Sobre esa base se anaden tres componentes: el adaptador LoRA, una cabeza de seleccion que puntua candidatos y un estado de visual merger que ajusta la fusion de tokens visuales. La innovacion central es el entrenamiento ConClick: en lugar de entrenar solo con el punto correcto, se generan pares objetivo-distorsion con supervision de coordenadas y se aplican perdidas de ranking listwise y de margen por pares, de modo que el modelo aprende a discriminar entre el elemento correcto y alternativas plausibles de la misma pantalla.

El dataset utilizado es ruotian/ConClick-Data. La model card no detalla el numero de tokens, la composicion exacta del dataset ni si hubo etapas de RLHF o DPO; esa informacion no esta disponible. El flujo de inferencia y entrenamiento se distribuye a traves del repositorio de GitHub del proyecto, que es necesario para instalar dependencias y ejecutar el modelo.

## Capacidades

- GUI grounding: localizacion de elementos de interfaz a partir de instrucciones en lenguaje natural y capturas de pantalla.
- Puntuacion de candidatos: la cabeza de seleccion permite rankear multiples elementos propuestos en lugar de emitir un unico punto.
- Modo ReClick: refinamiento iterativo de la prediccion que mejora las metricas de grounding.
- Comprension de imagen y texto (image-text-to-text) heredada de Qwen3-VL-8B-Instruct.
- Computer use: pensado para pipelines de agentes que deben pulsar, escribir o arrastrar sobre interfaces reales.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling y razonamiento multi-paso: no documentados especificamente para este adaptador.

## Casos de uso

- Agentes de automatizacion de escritorio: el modelo recibe una instruccion como "pulsa el boton de exportar" y devuelve coordenadas sobre la captura; su entrenamiento contrastivo reduce los clics erroneos en interfaces densas.
- Testing de interfaces automatizado: integrado en suites de QA visual, permite localizar elementos por descripcion semantica sin depender de selectores DOM fragiles.
- RPA sobre aplicaciones legacy: en entornos sin API accesible, el grounding por vision permite operar sobre pantallas de aplicaciones de escritorio o Citrix.
- Asistentes de accesibilidad: traducir ordenes en lenguaje natural a acciones concretas sobre la pantalla para usuarios con dificultades motoras.
- Grounding en pantallas de alta resolucion: ScreenSpot-Pro evalua precisamente este escenario, donde los elementos son pequenos y el modelo mantiene 66-72 puntos.
- Refinamiento en dos fases en produccion: usar el modo directo para baja latencia y activar ReClick solo en acciones criticas, ganando unos 6 puntos en ScreenSpot-Pro a cambio de una segunda pasada.
- Investigacion en aprendizaje contrastivo multimodal: el codigo y los datos permiten reproducir y extender el metodo ConClick a otros dominios de grounding.

## Benchmarks y rendimiento

| Inferencia | ScreenSpot-Pro | MMBench-GUI L2 | OSWorld-G |
|---|---:|---:|---:|
| Direct | 66,03 | 86,28 | 70,20 |
| + ReClick | 72,36 | 87,28 | 71,76 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni comparaciones numericas con otros modelos de grounding.

## Requisitos de hardware

- El adaptador pesa 0,4 GB, pero la inferencia requiere cargar Qwen3-VL-8B-Instruct completo: en FP16 son aproximadamente 16 GB de pesos, mas memoria para el procesador visual y el KV cache.
- VRAM estimada: alrededor de 20-24 GB en FP16 para imagen de resolucion alta y contexto moderado; en cuantizacion de 8 bits, unos 10-12 GB; en 4 bits, unos 6-8 GB (estimaciones, no publicadas por el autor).
- GPU recomendadas: A100 40/80 GB o H100 para evaluacion a gran escala y lotes grandes; RTX 4090 (24 GB) para FP16 en inferencia individual; RTX 3090/4080 para cuantizacion de 8 bits.
- Cabe en GPU de consumo: si, con cuantizacion, en tarjetas de 12-24 GB.
- Despliegue: el autor indica usar el repositorio de ConClick para dependencias e inferencia; al ser un adaptador PEFT, es compatible con stacks que soporten LoRA sobre el base (transformers + PEFT, vLLM con adaptadores). No se documenta soporte especifico de llama.cpp u Ollama, y el estado del visual merger puede requerir el codigo del proyecto.
- Latencia y throughput: no disponibles. El modo ReClick implica al menos una pasada adicional, por lo que su coste es mayor que el modo directo.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | ScreenSpot-Pro | Licencia |
|---|---|---|---|---|
| SelectGround-8B (ConClick) | 8B (LoRA) | Grounding contrastivo + ReClick | 66,03 / 72,36 (ReClick) | Apache 2.0 |
| Qwen3-VL-8B-Instruct | 8B | VLM generalista, sin ajuste de grounding | no disponible | no disponible en la informacion |
| Alternativas de grounding GUI de 7-8B | 7-8B | Ajuste supervisado de coordenadas | no disponible | no disponible |

No se dispone de datos numericos de modelos comparables en la informacion proporcionada; la comparativa cuantitativa queda pendiente de verificar contra los papers correspondientes.

## Limitaciones y advertencias

- Dependencia del codigo del repositorio ConClick: el adaptador no es autosuficiente, ya que incluye cabeza de seleccion y estado de visual merger que requieren el pipeline del proyecto.
- El modo ReClick mejora la precision pero anade latencia; no es adecuado para bucles de agente con requisitos estrictos de tiempo real.
- No se documentan sesgos conocidos, idiomas soportados ni evaluaciones fuera de los benchmarks de GUI; el rendimiento en dominios no visuales no esta caracterizado.
- Riesgo de alucinacion de coordenadas en pantallas fuera de distribucion (temas oscuros, interfaces muy densas, resoluciones extremas) no cuantificado.
- Solo 20 descargas y 0 likes en el momento de la consulta: ecosistema pequeño, poca validacion externa.
- Aunque la licencia del adaptador es Apache 2.0, el uso comercial depende tambien de la licencia del modelo base Qwen3-VL-8B-Instruct, que debe verificarse por separado.
- Fechas de creacion y actualizacion del repositorio (2026) no permiten confirmar el estado de mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ruotian/SelectGround-8B
- Repositorio ConClick: https://github.com/zhangruotian/ConClick
- Dataset ConClick-Data: https://huggingface.co/datasets/ruotian/ConClick-Data
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
