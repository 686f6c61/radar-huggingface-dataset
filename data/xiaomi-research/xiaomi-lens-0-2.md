# xiaomi-research/xiaomi-lens-0

## Resumen

Xiaomi-Lens-0 es un modelo multimodal de lenguaje de 4.620 millones de parametros desarrollado por Xiaomi Research, construido mediante fine-tuning sobre Qwen3.5-4B. Su particularidad es que anade un decodificador ligero de mascaras de pixeles y se entrena con supervision conjunta de lenguaje y segmentacion: cada token `<|mask|>` que genera el modelo identifica una region de la imagen que el decodificador convierte en una mascara de segmentacion. Esto lo situa en la interseccion entre los modelos de vision-lenguaje conversacionales y los modelos de segmentacion guiada por lenguaje.

El modelo cubre tareas de comprension y segmentacion de expresiones referenciales (REC y RES), grounding multi-instancia, segmentacion con razonamiento, referring embodied y percepcion visual de grano fino. Puede emitir mascaras tanto en la respuesta final como durante el propio razonamiento, lo que permite encadenar pasos intermedios de localizacion antes de dar una respuesta.

Es relevante porque demuestra que un modelo de solo 4B de parametros puede unificar generacion de texto y segmentacion de imagen con una licencia permisiva (Apache 2.0), lo que facilita su integracion en productos y su despliegue en hardware modesto. La model card indica que el repositorio contiene pesos, configuracion, tokenizer, processor y chat template, y que la inferencia requiere la clase `XiaomiLensQwen3_5ForConditionalGeneration` del repositorio de codigo asociado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen3.5-4B) con decodificador ligero de mascaras de pixeles |
| Parametros totales | 4.622.144.192 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

Xiaomi-Lens-0 parte de Qwen3.5-4B y le incorpora un decodificador ligero de mascaras de pixeles. El entrenamiento combina supervision de lenguaje y de mascaras: el modelo aprende a emitir tokens especiales `<|mask|>` que actuan como referencias a regiones de la imagen, y el decodificador transforma esas referencias en mascaras de segmentacion binarias. La model card describe este esquema como "joint language and mask supervision", sin detallar el numero de tokens de entrenamiento ni la composicion del dataset.

La innovacion principal es la interleaving de mascaras dentro del flujo generativo: el modelo puede producir mascaras en su respuesta final o durante el razonamiento, lo que habilita la segmentacion con razonamiento y el grounding multi-paso. No se dispone de informacion sobre el uso de RLHF, DPO ni sobre tecnicas como decodificacion especulativa o atencion lineal; la model card no las menciona.

## Capacidades

- Generacion de texto y dialogo multimodal (pipeline `image-text-to-text`).
- Comprension de expresiones referenciales (REC): localizar el objeto descrito por una frase.
- Segmentacion de expresiones referenciales (RES): devolver la mascara del objeto descrito.
- Grounding multi-instancia: identificar y segmentar varias instancias en una misma imagen.
- Segmentacion con razonamiento: emitir mascaras intermedias durante la cadena de razonamiento.
- Referring embodied: referencias a objetos orientadas a entornos embodied.
- Percepcion visual de grano fino: descripciones y localizaciones de detalle.
- Salida de mascaras tanto en la respuesta final como en pasos intermedios del razonamiento.
- Soporte de plantilla de chat (chat template incluida en el repositorio).
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Anotacion automatica de datasets de segmentacion: dado un conjunto de imagenes y descripciones en lenguaje natural, el modelo genera mascaras para preetiquetar y reducir el coste de anotacion manual en pipelines de vision por computador.
- Edicion de imagen asistida por lenguaje: el usuario describe la region a modificar ("el portatil con el cartel blanco") y el modelo devuelve la mascara que un pipeline posterior usa para aplicar el cambio.
- Robotica y sistemas embodied: el referring embodied permite que un agente movil localice objetos descritos por un operador humano y obtenga su mascara para planificar la manipulacion.
- Analisis de imagenes medicas o industriales: la segmentacion de grano fino con razonamiento intermedio permite localizar y aislar estructuras concretas descritas por el especialista, con trazabilidad de los pasos.
- Busqueda visual y recuperacion: indexar objetos por descripcion y devolver sus regiones exactas, util en catalogos de producto o archivos fotograficos.
- Asistentes de accesibilidad: describir y delimitar objetos de una escena para usuarios con discapacidad visual, combinando texto y mascaras.
- Control de calidad en retail o logistica: verificar la presencia y posicion de articulos descritos en lenguaje natural dentro de imagenes de estanterias o paquetes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 9,3 GB solo para los pesos (4.622 millones de parametros), mas el coste del decodificador de mascaras y de las activaciones; en la practica se recomienda reservar 12-16 GB.
- Cuantizacion: la model card no documenta formatos GGUF ni cuantizaciones oficiales; al ser un fine-tune de Qwen3.5-4B, es previsible que herramientas de cuantizacion estandar puedan aplicarse, pero no esta confirmado en la informacion disponible.
- GPU recomendadas: A100, H100 o L40S para despliegue en produccion con batching; RTX 4090 (24 GB) para desarrollo e inferencia individual.
- GPU de consumo: cabe en GPUs con 16 GB o mas en bf16; en GPUs de 8-12 GB requeriria cuantizacion, no documentada oficialmente.
- Opciones de despliegue: la model card indica el uso de `transformers` con la clase `XiaomiLensQwen3_5ForConditionalGeneration` del repositorio de codigo asociado. No se mencionan vLLM, TGI, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tareas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xiaomi-Lens-0 | 4,62B | no disponible | Texto + segmentacion por lenguaje | Apache 2.0 | Hugging Face, demo en Spaces |
| Qwen3.5-4B (modelo base) | ~4B | no disponible | Texto (y vision segun variante) | no disponible | Hugging Face |
| Modelos de segmentacion referencial especializados | no disponible | no disponible | Segmentacion | variable | variable |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos comparables en la informacion proporcionada, por lo que la comparacion cuantitativa de rendimiento no esta disponible.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos; al derivar de Qwen3.5-4B, hereda los sesgos del modelo base, no evaluados en la informacion disponible.
- Riesgo de alucinacion en la localizacion: el modelo puede generar mascaras para objetos inexistentes o mal delimitadas, especialmente en escenas densas o con descripciones ambiguas.
- Idiomas soportados no documentados; no se puede garantizar un rendimiento multilingue homogeneo.
- Longitud de contexto no especificada, lo que impide planificar casos de uso con muchas imagenes o dialogos largos.
- La inferencia depende de un paquete de codigo externo (`XiaomiLensQwen3_5ForConditionalGeneration`); no es un modelo cargable con `AutoModel` estandar sin ese codigo.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.5-4B, cuya licencia no se detalla en la informacion proporcionada.
- No hay informacion sobre cuantizaciones oficiales ni sobre soporte en motores de inferencia de alto rendimiento, lo que puede limitar el despliegue en produccion a gran escala.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xiaomi-research/xiaomi-lens-0
- Pagina del proyecto: https://xiaomi-research.github.io/xiaomi-lens-0/
- Repositorio de codigo: https://github.com/xiaomi-research/xiaomi-lens-0
- Informe tecnico (arXiv): https://arxiv.org/abs/2610.23279
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/SeerRay-Lab/xiaomi-lens-0
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
