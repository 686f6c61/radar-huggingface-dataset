# spectral-ai-lab/arbiter-272m-litert

## Resumen

ARBITER-272M (LiteRT) es la conversión oficial al formato LiteRT (`.tflite`) del modelo ARBITER-272M, un encoder relacional compacto de 272 millones de parámetros desarrollado por Spectral AI Lab. A diferencia de los modelos generativos al uso, ARBITER no decodifica texto de forma autorregresiva: está diseñado para tomar decisiones estructuradas en una sola pasada, eligiendo entre opciones (`choice`), verificando afirmaciones booleanas (`noul`) o asignando una puntuación ordinal (`score`). Esta variante empaqueta el modelo base en flatbuffers multi-firma optimizados para inferencia en dispositivo (CPU con XNNPACK), sin dependencias de PyTorch ni de Transformers.

El modelo se apoya en un backbone EmbeddingGemma-2 al que se añaden un mecanismo de Set-Attention y una cabeza de decisión Dynamic HyperFiLM. El resultado es un sistema de clasificación estructurada que recibe un contexto, una instrucción y un conjunto de hasta 16 criterios candidatos, y devuelve una distribución de probabilidad sobre ellos. Es relevante para escenarios de borde donde no se puede asumir acceso a GPU ni a APIs en la nube, y donde la latencia y el tamaño del artefacto son críticos: los ficheros cuantizados ocupan entre 169 MiB (INT4) y 298 MiB (INT8).

La conversión incluye dos artefactos cuantizados (INT8 dinámico por canal e INT4 dinámico por bloques de 32), un tokenizer autocontenido y configuración de firmas con longitudes de secuencia de 256, 512 y 1024 tokens. La licencia de los pesos deriva del acuerdo de uso de Gemma, mientras que el código y la arquitectura se publican bajo Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder relacional bidireccional basado en EmbeddingGemma-2 + Set-Attention + cabeza Dynamic HyperFiLM |
| Parametros totales | 272 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256, 512 y 1024 tokens (firmas `seq256`, `seq512`, `seq1024`) |
| Tipos de cuantizacion | Dinámica INT8 (channelwise) y dinámica INT4 (blockwise-32); referencia FP32/BF16 en el modelo base |
| Idiomas soportados | no disponible |
| Licencia | Gemma Terms of Use (pesos); Apache 2.0 (código y arquitectura) |
| Formato de pesos | `.tflite` (LiteRT flatbuffer multi-firma) + `tokenizer.json` |

## Arquitectura y entrenamiento

ARBITER es un encoder bidireccional, no un decoder causal. El backbone procede de EmbeddingGemma-2 y se complementa con dos componentes propietarios: un módulo de Set-Attention que agrega la información de los criterios candidatos como un conjunto no ordenado, y una cabeza de decisión Dynamic HyperFiLM que genera los parámetros de modulación (FiLM) condicionados por el tipo de pregunta (`choice`, `noul`, `score`). La salida es un softmax enmascarado sobre un máximo de 16 opciones (`K_max = 16`), con logits de relleno fijados a `-1e4`.

El modelo opera con batch estático de 1 y sin decodificación autorregresiva, lo que reduce la latencia a una única pasada forward. La conversión a LiteRT se realizó con `litert-torch==0.10.0` y `ai-edge-quantizer==0.10.1`, exportando tres firmas de longitud de secuencia y aplicando cuantización dinámica. No se detallan en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Toma de decisiones estructurada en una sola pasada entre hasta 16 opciones (`choice`).
- Verificación booleana de afirmaciones (`noul`).
- Puntuación ordinal de respuestas o elementos (`score`).
- Salida calibrada con probabilidades y logits enmascarados por opción válida.
- Inferencia en dispositivo sin PyTorch ni Transformers (solo `ai-edge-litert`, `tokenizers` y `numpy`).
- Soporte de contexto de hasta 1024 tokens según la firma seleccionada.
- No soporta tool calling, agentes multi-paso, visión, audio ni generación de texto libre.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Enrutado de tickets de soporte: el modelo recibe el texto del cliente y un mapa de equipos (`delivery`, `billing`, `technical`) y devuelve la opción con mayor probabilidad, con latencia de ~177 ms en CPU con INT8, adecuado para triaje en el propio dispositivo del agente.
- Clasificación de intenciones en asistentes de voz embebidos: con INT4 (169 MiB) cabe en smartphones de gama media y permite decidir la intención del usuario entre un conjunto fijo de comandos sin enviar audio a la nube.
- Verificación de afirmaciones en pipelines de moderación: la tarea `noul` permite comprobar si una frase cumple una política concreta, devolviendo una probabilidad calibrada que se puede umbralizar.
- Gradación ordinal de respuestas en sistemas de evaluación automática: la tarea `score` asigna una puntuación ordinal a respuestas candidatas, útil para ranking de FAQs o selección de respuestas en atención al cliente.
- Selección de herramienta en agentes ligeros: dado un contexto y hasta 16 herramientas descritas como criterios, el modelo elige la más adecuada en una pasada, sirviendo como router previo a un LLM mayor.
- Filtrado previo en dispositivos IoT o wearables: al no requerir GPU ni runtime de PyTorch, se puede integrar en firmware con LiteRT y ejecutar decisiones de clasificación localmente con consumo mínimo.
- Deduplicación y etiquetado semántico de registros: usando la cabeza de decisión sobre pares contexto-criterio se pueden asignar etiquetas canónicas a entradas de un catálogo sin generación de texto.

## Benchmarks y rendimiento

Evaluación sobre 60 preguntas estratificadas (20 `choice`, 20 `noul`, 20 `score`) del conjunto ARBITER benchmark, en CPU con XNNPACK:

| Modelo | Tamano (MiB) | Precision gold | Concordancia vs PyTorch | MAE medio de probabilidad | Latencia mediana (CPU) | Latencia P95 (CPU) |
|---|---|---|---|---|---|---|
| PyTorch FP32 (BF16 en disco) | 518.9 | 68.3% | 100.0% | 0.00000 | 80.8 ms | 86.9 ms |
| LiteRT `dynamic_int8` | 298.6 | 66.7% | 95.0% | 0.00871 | 177.0 ms | 177.6 ms |
| LiteRT `dynamic_int4` | 169.2 | 66.7% | 86.7% | 0.04395 | 229.1 ms | 233.5 ms |

La cuantización INT8 reduce el tamaño un 42% respecto a FP32 con una caída de precisión de 1.6 puntos y una concordancia del 95% con la referencia. INT4 reduce el tamaño un 67% pero baja la concordancia al 86.7% y duplica la latencia frente a FP32.

## Requisitos de hardware

- VRAM estimada: no aplica (inferencia en CPU); el artefacto INT8 ocupa 298.6 MiB y el INT4 169.2 MiB en RAM/disco.
- GPU: no requerida; el runtime LiteRT con XNNPACK está orientado a CPU. No se documenta soporte GPU/NPU en la información disponible.
- Cabe en cualquier dispositivo con al menos ~300 MiB libres para INT8 o ~170 MiB para INT4, incluidos smartphones de gama media y SBCs.
- Despliegue: `ai-edge-litert` (runtime oficial), con el paquete `spectral-arbiter[litert]`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (el modelo no es generativo).
- Latencia: mediana de 177.0 ms (INT8) y 229.1 ms (INT4) en CPU; P95 de 177.6 ms y 233.5 ms respectivamente. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ARBITER-272M (LiteRT) | 272 M | 1024 tokens | Decisión estructurada (choice/noul/score) | Gemma Terms of Use | Hugging Face, `.tflite` |
| ARBITER-272M (base) | 272 M | no disponible | Decisión estructurada | Gemma Terms of Use | Hugging Face, safetensors |
| EmbeddingGemma-2 | no disponible | no disponible | Embeddings | Gemma Terms of Use | Hugging Face |
| Clasificadores tipo MiniLM | ~22-118 M | 512 tokens | Clasificación / embeddings | Apache 2.0 (varía) | Hugging Face |

La comparación con modelos generativos de tamaño similar no es directa: ARBITER no produce texto libre, por lo que su utilidad se limita a tareas de selección y verificación. Frente a clasificadores MiniLM, ofrece mayor tamaño y contexto (1024 tokens) pero con licencia Gemma más restrictiva.

## Limitaciones y advertencias

- No es un modelo generativo: no puede producir texto libre, código ni razonamiento multi-paso.
- Limitado a 16 opciones candidatas por consulta (`K_max = 16`).
- Longitud de contexto máxima de 1024 tokens; entradas más largas deben truncarse.
- Idiomas soportados no documentados; el rendimiento fuera del inglés no está verificado en la información disponible.
- La cuantización INT4 reduce la concordancia con la referencia al 86.7% y presenta un MAE de probabilidad de 0.044, lo que puede afectar a decisiones con umbrales ajustados.
- La licencia de los pesos es Gemma Terms of Use, con posibles restricciones para uso comercial; revisar el acuerdo antes de desplegar en producción.
- Sesgos y riesgo de alucinación no documentados en la información proporcionada; al ser un clasificador, el riesgo se manifiesta como asignaciones erróneas con confianza alta.
- Batch estático de 1: no apto para servir múltiples peticiones en paralelo sin orquestación externa.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; madurez y soporte de la comunidad no verificables.

## Enlaces

- Hugging Face: https://huggingface.co/spectral-ai-lab/arbiter-272m-litert
- Modelo base: https://huggingface.co/spectral-ai-lab/arbiter-272m
- Licencia Gemma: https://ai.google.dev/gemma/terms
- Código y arquitectura (Apache 2.0): https://github.com/spectral-ai-lab/arbiter/blob/main/LICENSE
