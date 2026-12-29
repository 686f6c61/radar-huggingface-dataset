# shadow-cann/hispark-modelzoo-bge-small-zh-v15

## Resumen

El repositorio `shadow-cann/hispark-modelzoo-bge-small-zh-v15` es un espejo del modelo de codificacion de texto en chino bge-small-zh-v1.5, desarrollado originalmente por BAAI (Instituto de Inteligencia Artificial de Pekin), empaquetado por shadow-cann para su uso en el ecosistema HiSilicon HiSpark (NPUs SoC Hi3516CV610 sobre OpenHarmony). El modelo convierte frases o parrafos en chino en vectores semanticos de 512 dimensiones que permiten medir similitud entre textos.

Se trata de un modelo BERT pequeno de 23,95 millones de parametros, con una longitud maxima de 512 tokens y 15,997 GFLOPs de computo por inferencia. El repositorio incluye un artefacto compilado `.om` en precision A8W8 pensado para desplegarse en el chip Hi3516CV610 (familia HiSpark, NPU de bajo consumo), lo que lo hace relevante para sistemas de recuperacion y clasificacion de texto en placa con recursos muy limitados.

La model card indica que el modelo es solo para fines de aprendizaje ("仅供学习") y no detalla la licencia en la plataforma; en la referencia del repositorio upstream se apunta a la licencia de FlagEmbedding.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo BERT (modelo de embeddings de texto) |
| Parametros totales | 23,953,920 (23,95 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | A8W8 (activaciones y pesos a 8 bits) en el artefacto `.om` compilado |
| Idiomas soportados | chino (zh) |
| Licencia | no disponible en la plataforma; referencia upstream: FlagEmbedding LICENSE (https://github.com/FlagOpen/FlagEmbedding/blob/master/LICENSE) |
| Formato de pesos | `.om` compilado para HiSilicon Hi3516CV610 (A8W8); pesos PyTorch en el origen BAAI |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura BERT y genera un vector de 512 dimensiones por texto de entrada, con una ventana de 512 tokens. Segun la model card, se entrega compilado para el NPU Hi3516CV610 con cuantizacion A8W8 y un coste de computo de 15,997 GFLOPs, con entrada de forma 1x512.

La model card no detalla los datos de entrenamiento del modelo original (tokens, composicion del corpus, fases de preentrenamiento o ajuste fino como RLHF/DPO). El trabajo de shadow-cann consiste en el empaquetado y la portabilidad al runtime HiSpark sobre OpenHarmony, no en el entrenamiento del modelo base.

## Capacidades

- Codificacion de frases y parrafos en chino a vectores densos de 512 dimensiones.
- Medida de similitud semantica entre textos mediante producto escalar o distancia coseno.
- Recuperacion semantica y busqueda de parrafos similares.
- Base para sistemas de recuperacion aumentada por generacion (RAG) en chino.
- Clasificacion de textos cortos y deteccion de duplicados o parafrasis.
- Ejecucion en NPU Hi3516CV610 mediante el grafo `.om` provisto.
- No soporta vision, audio ni generacion de texto; no consta soporte de tool calling ni modo de razonamiento.

## Casos de uso

- Recuperacion semantica en dispositivos embebidos: indexar el corpus en chino y recuperar pasajes relevantes ejecutando el `.om` en el NPU Hi3516CV610 con un presupuesto muy reducido de memoria y 15,997 GFLOPs por consulta.
- RAG en asistentes locales en chino: codificar preguntas y documentos de hasta 512 tokens para recuperar los fragmentos mas cercanos antes de pasarle el contexto a un generador.
- Deteccion de duplicados y casi duplicados: comparar vectores de 512 dimensiones para agrupar incidencias, noticias o tickets repetidos en aplicaciones locales de OpenHarmony.
- Clasificacion por similitud (few-shot): etiquetar resenas o consultas chinas comparando el embedding de la entrada con prototipos de cada clase.
- Busqueda de parafrasis y coincidencias aproximadas en bases de texto: localizar variantes semanticas de una frase sin depender de coincidencia exacta de caracteres.
- Indexacion de notificaciones o registros de dispositivo: agrupar y filtrar mensajes de texto breves generados por un dispositivo IoT en chino por relevancia semantica.
- Cribado previo de contenido: descartar mensajes off-topic antes de invocar un modelo mayor, ahorrando computo en el nodo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta los datos de coste computacional: 15,997 GFLOPs, entrada 1x512 y 23.953920 M de parametros.

## Requisitos de hardware

- Hardware objetivo declarado: HiSilicon Hi3516CV610 (familia HiSpark), con artefacto `.om` cuantizado A8W8.
- NPU/SoC embebido de bajo consumo: la ejecucion en el chip objetivo no requiere GPU dedicada.
- GPU de escritorio: no disponible informacion de VRAM; por tamano (23,95 M de parametros, ~96 MB en FP32) cabria en cualquier GPU consumer moderna y podria ejecutarse en CPU.
- Plataformas de despliegue: runtime HiSpark/OpenHarmony con el `.om`; en origen BAAI puede ejecutarse en PyTorch.
- Frameworks como vLLM, llama.cpp, Ollama o TGI no aplican directamente al artefacto `.om`; el modelo original es un encoder, no un generador autoregresivo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension vectorial | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bge-small-zh-v1.5 (este espejo) | 23,95 M | 512 tokens | 512 | no disponible en la plataforma; referencia FlagEmbedding | Repo HF espejo HiSpark + upstream gitcode |
| bge-base-zh-v1.5 (BAAI) | no disponible en la fuente | no disponible en la fuente | no disponible en la fuente | FlagEmbedding | Upstream BAAI |
| bge-large-zh-v1.5 (BAAI) | no disponible en la fuente | no disponible en la fuente | no disponible en la fuente | FlagEmbedding | Upstream BAAI |

Solo el modelo de este repositorio esta detallado en la informacion disponible; los datos de las variantes base y large no figuran en la fuente y quedan como no disponibles.

## Limitaciones y advertencias

- Solo soporta chino (`zh`); no esta previsto para otros idiomas.
- Longitud maxima de 512 tokens: los textos mas largos deben truncarse o dividirse en segmentos.
- La model card indica explicitamente que el modelo es solo para aprendizaje ("该模型仅供学习"), lo que puede restringir su uso en produccion.
- La licencia no consta en la plataforma; la referencia apunta a FlagEmbedding, por lo que conviene revisar sus terminos antes de un uso comercial.
- El artefacto `.om` esta compilado especificamente para Hi3516CV610; no es portable a otras NPUs o SoCs sin recompilacion.
- Es un modelo de embeddings: no genera texto ni responde preguntas; no tiene tool calling ni modo de razonamiento.
- No hay benchmarks publicados en la fuente que verifiquen la calidad de recuperacion en este empaquetado cuantizado A8W8, y la cuantizacion puede degradar ligeramente la similitud respecto al modelo en FP.
- El repositorio tiene 0 descargas y 0 likes, lo que indica nulo uso verificado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/shadow-cann/hispark-modelzoo-bge-small-zh-v15
- Portal card: https://gitbubble.github.io/hisilicon-developer-portal-mirror/model-detail.html?id=loa26gv12000
- Upstream repository: https://gitcode.com/HiSpark/modelzoo/tree/master/samples/built-in/nlp/bge-small-zh-v1.5
- Licencia de referencia: https://github.com/FlagOpen/FlagEmbedding/blob/master/LICENSE
