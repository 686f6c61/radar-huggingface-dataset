# wefaber/cortex-124m

## Resumen
Cortex 124M es un transformer decoder-only de 124 millones de parametros publicado por el usuario wefaber en Hugging Face, afinado especificamente como "action router". Su tarea es decidir el primer token de su respuesta entre cuatro acciones: `answer` (responder desde sus propios pesos), `search` (consultar un grafo externo), `execute` (ejecutar un script JS corto) o `abstain` (abstenerse).

El modelo parte de un checkpoint base denominado base-125m-v2 y se entrena mediante un modo de SFT "router" con una ponderacion de la accion de 5.0, lo que sugiere que el autor prioriza el enrutamiento correcto frente a la generacion de texto libre. Con una ventana de 512 tokens y un vocabulario de 50.304 tokens, esta pensado como pieza de un sistema mayor (el repositorio Cortex) y no como un asistente autonomo.

Es relevante como ejemplo de un paradigma emergente: modelos pequenos especializados en decidir que herramienta o estrategia usar, en lugar de intentar resolver todo con generacion autoregresiva. La informacion publica es muy escasa (0 descargas, 0 likes, sin licencia ni benchmark declarados) y el propio autor indica que la carga requiere el codigo del repositorio Cortex, no solo el checkpoint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only |
| Parametros totales | 124 millones (aproximadamente; config: 12 capas, 12 cabezas, 768 de embedding) |
| Parametros activos | No aplica (denso) |
| Longitud de contexto | 512 tokens (block_size) |
| Tipos de cuantizacion | No disponible (checkpoint en bfloat16 entrenado; cuantizacion posterior no documentada) |
| Idiomas soportados | No disponible (mix de entrenamiento SFT/corpus/stories sin detallar idiomas) |
| Licencia | No disponible |
| Formato de pesos | Checkpoint PyTorch `torch.load` (`best.pt`) con `{model, config, step, best_val, opt}` |

## Arquitectura y entrenamiento
El modelo es un transformer decoder-only estilo GPT con 12 capas, 12 cabezas de atencion, dimension de embedding 768, `block_size` 512, vocabulario de 50.304 tokens y dropout 0.0. Se inicializa desde un checkpoint previo (`base-125m-v2/ckpt/best.pt`) y se afina en modo "router" con un mix de datos compuesto por SFT (0.6), corpus (0.25) y stories (0.15). El entrenamiento usa 40.000 historias de 256 tokens, 4.000 muestras de SFT, 520 de corpus, `action_weight` 5.0, `max_len` 512 y 3.000 pasos maximos con batch efectivo 32 (micro_batch 16 x grad_accum 2), learning rate 1e-4 con warmup de 50 pasos, weight decay 0.01, gradient clipping 1.0 y dtype bfloat16.

La innovacion principal es el propio esquema de SFT orientado a enrutamiento: el modelo aprende a emitir como primer token una de cuatro acciones (`answer`, `search`, `execute`, `abstain`), y el resto de la generacion queda condicionada por esa eleccion. No se documenta uso de RLHF, DPO ni decodificacion especulativa. La carga debe hacerse con la definicion de modelo de `train/model.py` y `train/actions.py` del repositorio Cortex, ya que el checkpoint incluye configuracion y estado del optimizador pero no una clase `AutoModel`.

## Capacidades
- Generacion de texto basica condicionada por la accion seleccionada.
- Enrutamiento de acciones en el primer token: `answer`, `search`, `execute`, `abstain`.
- Produccion de scripts JS cortos cuando se selecciona `execute` (segun la model card).
- Abstraccion explicita (`abstain`) cuando el modelo decide no responder.
- Ventana de contexto de 512 tokens, suficiente para instrucciones cortas y consultas de una sola interaccion.
- No se documentan capacidades de tool calling estandar, agentes multi-paso, vision, audio, modo thinking ni multilingues.

## Casos de uso
- Enrutamiento en un sistema RAG hibrido: el modelo decide en un token si responder directamente (`answer`), consultar el grafo (`search`) o calcular con JS (`execute`), lo que reduce latencia frente a un LLM grande que haga la misma clasificacion.
- Clasificador de intencion de bajo coste: con 124M y contexto de 512, puede desplegarse por delante de un modelo grande para decidir si escalar la peticion o resolverla internamente.
- Motor de abstencion en dominios sensibles: la accion `abstain` permite derivar consultas fuera de alcance sin que el usuario reciba una respuesta inventada.
- Calculo ligero mediante generacion de scripts JS: para operaciones aritmeticas, transformaciones de datos cortas o validaciones, `execute` evita que un modelo grande compute mal.
- Orquestador de herramientas en pipelines internos: integrado en el repositorio Cortex, el modelo elige entre nodos de un grafo externo y reduce el numero de llamadas a APIs.
- Prototipos academicos de routing: con un entrenamiento reproducible (semilla 1337, 3.000 pasos, config completa publicada), sirve como baseline para investigar enrutamiento de acciones en modelos pequenos.
- Evaluacion de agentes con presupuesto reducido: puede incorporarse como cabecera de decision en pipelines donde un LLM grande es demasiado caro por consulta.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en bfloat16/fp16: aproximadamente 250-300 MB para los pesos (124M) mas el coste de activaciones y KV cache para 512 tokens, en torno a 1 GB total como orden de magnitud.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) o incluso CPU; para entrenamiento se recomienda una GPU con al menos 8-16 GB.
- Cabe sobradamente en GPU consumer.
- Opciones de despliegue: al ser un checkpoint PyTorch propio, requiere cargar `best.pt` con el codigo del repositorio Cortex (`train/model.py` y `train/actions.py`); no se documenta conversion a GGUF, safetensors ni soporte directo en vLLM, Ollama o TGI.
- Latencia y throughput: no disponibles; por el tamano, la latencia sera muy baja, pero no hay medidas publicadas.

## Comparativa con modelos similares
No disponible. No se han identificado en la informacion proporcionada modelos comparables de routing por accion de tamano similar; los modelos de routing clasico (por ejemplo, clasificadores de intencion basados en BERT) no se pueden contrastar sin datos de rendimiento del modelo.

## Limitaciones y advertencias
- La informacion publica es minima: sin licencia declarada, sin idiomas, sin benchmarks y con 0 descargas y 0 likes; el estado de mantenimiento es incierto.
- El modelo no es autonomo: la carga depende de clases del repositorio Cortex, lo que limita su portabilidad y cualquier uso en produccion.
- Ventana de contexto de solo 512 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Riesgo de alucinacion en la accion `answer`, ya que responde desde sus propios pesos con solo 124M de parametros; no hay evaluacion publica de fidelidad.
- La generacion de scripts JS (`execute`) implica riesgo de seguridad si se ejecuta sin sandbox; no se documenta ningun mecanismo de aislamiento.
- No hay informacion sobre sesgos, composicion linguistica ni calidad de los datos de entrenamiento (SFT, corpus, stories), por lo que no se puede evaluar su comportamiento fuera del ingles o de dominios no cubiertos.
- Al no existir licencia explicita, no queda claro si se permite uso comercial; debe consultarse con el autor antes de utilizarlo en entornos productivos.
- El checkpoint incluye estado del optimizador (`opt`), lo que aumenta el tamano del repositorio (1.5 GB) sin aportar valor en inferencia.

## Enlaces
- Hugging Face: https://huggingface.co/wefaber/cortex-124m
- Repositorio Cortex (referenciado en la model card, sin URL publica): codigo en `train/model.py` y `train/actions.py`
- No se han encontrado paper, blog, repositorio publico ni demo adicionales en la informacion disponible.
