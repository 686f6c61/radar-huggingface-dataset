# zdh2026/TALA-NonLoop-450M-20B

## Resumen

TALA (non-loop) es un modelo de lenguaje base de 455,2 millones de parametros desarrollado por Dehong Zheng y colaboradores, publicado en el articulo arXiv:2611.39694 ("Breaking the KV Cache Bottleneck in Looped Transformers with Shared Token Latents"). El checkpoint corresponde a la variante no-loop del modelo descrito en el paper, exportado con los 256 tensores FP32 intactos. Resuelve el problema del coste de la cache KV en transformers con recursion: en lugar de almacenar claves y valores por capa, comparte un unico "Base" derivado del token entre toda la profundidad computacional y construye latentes "Stage" compactos a partir del estado oculto actual.

El modelo tiene 18 capas fisicas, contexto de 4.096 tokens, vocabulario GPT-2 de 50.257 tokens y fue entrenado sobre FineWeb-Edu con 20.000.014.336 posiciones procesadas en 38.147 actualizaciones. Es relevante porque demuestra una alternativa arquitectonica que reduce el almacenamiento KV logico a 10.656 bytes por token en BF16 a 4K de contexto, con una puntuacion CS9 del 48,19 % y NIAH6 del 75,81 % segun el paper. Los pesos se publican bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con latentes compartidos (Base + Stage), 18 capas fisicas, 1 recursion |
| Parametros totales | 455.245.200 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | no disponible (checkpoint en FP32; el paper reporta cache KV en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`, 1.821.008.288 bytes) |

Datos adicionales de configuracion: Base rank 864, Stage rank 216 por capa, 32 dimensiones posicionales, vocabulario GPT-2 de 50.257 tokens con ID de fin de texto 50.256.

## Arquitectura y entrenamiento

TALA comparte un unico Base derivado del token a traves de toda la profundidad computacional y genera latentes Stage compactos a partir del estado oculto actual. Cada capa suma las claves y valores de contenido del Base y del Stage antes de aplicar un unico softmax causal. El Base reutiliza la tabla de embeddings de tokens existente. El paper evalua un modelo de lenguaje de prediccion del siguiente token con 18 capas fisicas y 1 recursion, usando historial completo.

El entrenamiento parte de FineWeb-Edu con atencion causal empaquetada por documentos y reinicios de posicion, procesando 20.000.014.336 posiciones en 38.147 actualizaciones con decaimiento WSD final. El entrenamiento se reanudo desde la fase estable de la ejecucion anterior, antes de su decaimiento de learning rate. No se menciona RLHF ni DPO; es un modelo base de completado. La innovacion principal es la reduccion del almacenamiento KV logico (10.656 bytes por token en BF16 a 4K de contexto) frente a transformers con cache por capa.

## Capacidades

- Generacion de texto por completado del siguiente token (modelo base, sin ajuste instructivo).
- Razonamiento y conocimiento general evaluados mediante CS9 (media de nueve tareas zero-shot, incluidas ambas variantes de LAMBADA y MMLU en formato continuacion).
- Recuperacion de informacion en contexto largo: NIAH6 (media de seis tareas RULER de needle retrieval a 4K).
- Procesamiento de contexto de hasta 4.096 tokens con historial completo.
- No dispone de modo de razonamiento explicito, tool calling, capacidades de vision ni audio segun la informacion disponible.
- Soporte multilingue: no disponible (el vocabulario es GPT-2, pero no se documentan idiomas evaluados).

## Casos de uso

- Completado de texto en local: el modelo es un base LM de 455M de parametros que puede ejecutarse en CPU con el comando de referencia (`tala-complete`), adecuado para prototipos de generacion de texto sin GPU.
- Investigacion sobre eficiencia de cache KV: sirve como implementacion de referencia para estudiar arquitecturas con latentes compartidos frente a transformers convencionales, comparando el almacenamiento de 10.656 bytes por token en BF16 a 4K.
- Evaluacion de recuperacion en contexto: con 4.096 tokens de ventana y NIAH6 del 75,81 %, es util como banco de pruebas para tareas de needle retrieval y RULER.
- Experimentos de preentrenamiento a escala pequena: la configuracion resuelta y la receta de 20.000 millones de posiciones sobre FineWeb-Edu permiten reproducir o extender el entrenamiento.
- Benchmarking de arquitecturas: sus resultados CS9 (48,19 %) y NLL de validacion (2,582) sirven de linea base para comparar variantes loop y non-loop del mismo diseno.
- Fine-tuning posterior para tareas especificas: al ser un modelo base Apache 2.0 con pesos safetensors y configuracion resuelta, puede adaptarse a tareas de clasificacion o generacion acotadas.

## Benchmarks y rendimiento

Resultados publicados en las tablas 15 a 17 del paper (CS9: media de nueve tareas zero-shot; NIAH6: media de seis tareas RULER a 4K):

| Modelo | BF16 KV B/token | EFLOPs de entrenamiento | NLL de validacion | CS9 % | NIAH6 % |
|---|---:|---:|---:|---:|---:|
| TALA non-loop | 10.656 | 60 | 2,582 | 48,19 | 75,81 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval o GSM8K desglosados ni comparativas numericas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint FP32 ocupa 1,82 GB en disco; en FP32 requiere aproximadamente 1,8 GB de memoria de pesos, mas el estado de la cache KV (10.656 bytes por token en BF16 a 4K segun el paper).
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, cabe en cualquier GPU consumer con al menos 4 GB de VRAM.
- Cabe en GPU consumer: si, por el tamano de 455M de parametros.
- Opciones de despliegue: el bundle oficial incluye `tala-complete` (referencia en CPU con Python 3.12.14, PyTorch 2.10.0, safetensors 0.8.0 y tiktoken 0.14.0). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible. La referencia en CPU recalcula el prefijo completo en cada paso, lo que implica un coste de generacion proporcional al prefijo.

## Comparativa con modelos similares

No se han publicado comparativas con modelos de la misma categoria en la informacion disponible. El unico punto de comparacion documentado es la variante loop del propio TALA frente a la non-loop, sin cifras de la variante loop en el material proporcionado.

| Modelo | Parametros | Contexto | CS9 % | NIAH6 % | Licencia |
|---|---:|---:|---:|---:|---|
| TALA non-loop | 455.245.200 | 4.096 | 48,19 | 75,81 | Apache 2.0 |
| Alternativas de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un modelo base de completado de texto, no un modelo instructivo: no sigue instrucciones ni mantiene dialogos sin ajuste adicional.
- Riesgo de alucinacion: como cualquier LM de 455M entrenado en un unico dataset (FineWeb-Edu), puede generar contenido factualmente incorrecto; no hay datos de mitigacion.
- Contexto limitado a 4.096 tokens; no hay soporte documentado para contextos mayores.
- Idiomas soportados no documentados; el vocabulario GPT-2 sugiere cobertura principalmente en ingles, pero no se confirma.
- Sin capacidades de tool calling, agentes, vision ni modo de razonamiento explicito.
- La referencia de generacion en CPU recalcula el prefijo completo en cada paso, con coste cuadratico en la longitud generada.
- Licencia Apache 2.0: permite uso comercial, pero el modelo se distribuye sin garantias y como material de investigacion.
- El checkpoint tiene 0 descargas y 0 likes en el Hub en el momento de la consulta; no hay evidencia de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/zdh2026/TALA-NonLoop-450M-20B
- Paper: https://arxiv.org/abs/2611.39694
- Pagina del proyecto: https://ddshif.github.io/TALA/
- Codigo: https://github.com/ddshif/TALA
- Coleccion de modelos: https://huggingface.co/collections/zdh2026/tala-research-models
- Resultados v1: https://github.com/ddshif/TALA/tree/main/reproducibility/v1
- Guia de E/S del modelo: https://github.com/ddshif/TALA/blob/main/docs/model_io.md
- Guia de evaluacion: https://github.com/ddshif/TALA/blob/main/docs/evaluation.md
- Configuracion resuelta: https://github.com/ddshif/TALA/blob/main/configs/paper/nonloop/continuations/resolved/01_tala_20b.json
