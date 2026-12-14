# x6nux/laya-ad

## Resumen

laya-ad v2.3 es un clasificador de texto especializado en la deteccion de publicidad no deseada (spam, promociones, esquemas de fraude, contenido para adultos y flood) en chino. Lo desarrolla el usuario x6nux y se construye sobre el encoder compartido del modelo `convaiinnovations/laya-multilingual`, una arquitectura ModernBERT de aproximadamente 309,3 millones de parametros. El modelo resuelve un problema concreto de moderacion: no solo decide si un mensaje es publicidad, sino que ademas clasifica su naturaleza, su alcance y su gravedad mediante cuatro cabezas de clasificacion independientes.

La relevancia de esta version radica en su enfoque de ingenieria: publica seis formatos de precision (FP32, FP16, BF16, FP8, INT8, INT4) derivados de los mismos pesos, con una validacion cruzada que mide la consistencia de cada uno frente a FP32 sobre un conjunto de regresion comun. Esto permite a los equipos de produccion elegir el equilibrio entre latencia, memoria y fidelidad de clasificacion con datos medidos, no estimados.

El modelo esta pensado para pipelines de moderacion en tiempo real en plataformas de mensajeria o foros en chino, con una ventana de entrada de 384 tokens y una licencia Apache-2.0 que permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) con cuatro cabezas de clasificacion |
| Parametros totales | ~309,3 M (encoder compartido) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 384 tokens (maximo de entrada) |
| Tipos de cuantizacion | FP32, FP16, BF16, FP8, INT8, INT4 |
| Idiomas soportados | chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (por directorio de precision: fp32, fp16, bf16, fp8, int8, int4) |

## Arquitectura y entrenamiento

El modelo parte de un encoder ModernBERT compartido de unos 309,3 M de parametros, sobre el que se anaden cuatro cabezas de clasificacion que comparten la representacion del encoder. Las cabezas son: `binary` (0=ad, 1=normal), `kind` (crypto, gambling, porn, porn_bait, promo, scam, spam_flood), `scope` (account, message) y `severity` (0=harmless, 1=mild promotion, 2=clear traffic-driving, 3=scam/explicit porn/mass flooding). La version v2.3 corresponde al checkpoint local v25 y es compatible en estructura de cabezas, orden de etiquetas y tokenizer con v2.2.

No se detalla en la informacion disponible el volumen de tokens de entrenamiento ni la composicion exacta del dataset. La model card indica que las etiquetas provienen principalmente de modelos historicos o de un teacher, y que los conjuntos de regresion son historicos, no pruebas ciegas anotadas manualmente. Se aplico un filtrado por clave (texto sin espacios y en minusculas) para excluir de la evaluacion los textos de entrenamiento candidatos y los de versiones v2.2, v23 y v25, con el objetivo de reducir la contaminacion entre entrenamiento y evaluacion. El umbral de decision recomendado es 0,5 y la longitud maxima de entrada es de 384 tokens.

## Capacidades

- Clasificacion binaria de publicidad: distingue entre mensaje publicitario y mensaje normal con un umbral recomendado de 0,5.
- Clasificacion de tipo de anuncio en siete categorias: crypto, gambling, porn, porn_bait, promo, scam y spam_flood.
- Clasificacion de alcance (scope): determina si el anuncio opera a nivel de cuenta o de mensaje.
- Puntuacion de gravedad (severity): cuatro niveles, con un score de esperanza calculado sobre las probabilidades de las cuatro clases.
- Inferencia multi-tarea en una sola pasada mediante `forward_all`, que devuelve las cuatro salidas simultaneamente.
- Procesamiento de texto en chino, incluyendo mensajes cortos (la model card reporta metricas especificas para anuncios de menos de 20 caracteres).
- No soporta tool calling, agentes, vision ni audio: es un clasificador de texto, no un modelo generativo.

## Casos de uso

- Moderacion de chats en tiempo real: el modelo clasifica mensajes de hasta 384 tokens en una sola pasada con las cuatro cabezas, lo que permite filtrar spam y publicidad en flujos de mensajeria con latencia baja (segun la model card, unos 8 ms por muestra individual en FP16 sobre una RTX 5060 Ti).
- Deteccion de esquemas de fraude financiero: la cabeza `kind` identifica la categoria `scam` y `crypto`, y la cabeza `severity` asigna nivel 3 a estafas, lo que permite priorizar la revision humana de los casos mas graves.
- Filtrado de contenido para adultos en foros y comunidades: las categorias `porn` y `porn_bait` permiten separar el contenido explicito del senuelo, con distinct tratamiento segun la politica de la plataforma.
- Gestion de flood y spam masivo: la categoria `spam_flood` junto con `scope=account` ayuda a detectar cuentas que inundan canales, lo que habilita acciones a nivel de cuenta en lugar de solo borrar mensajes.
- Clasificacion por gravedad para colas de revision: el score de severidad (esperanza de las cuatro clases) permite ordenar la cola de moderacion y reservar la revision humana para los niveles 2 y 3.
- Despliegue en produccion con restricciones de memoria: las variantes INT8 e INT4 reducen el peso a 295,8 MiB y 156,8 MiB respectivamente con una consistencia frente a FP32 del 99,89 % y 99,30 % en la decision binaria, utiles en entornos con VRAM limitada.
- Integracion en pipelines de clasificacion por lotes: con batch=32 y longitud 384, la model card reporta 203,48 muestras/s en FP16 sobre una RTX 5060 Ti, adecuado para reprocesar historicos o auditar volumenes grandes.

## Benchmarks y rendimiento

Resultados de regresion publicados en la model card. La comparacion v2.2 frente a v2.3 se realiza sobre el mismo conjunto, con FP32 y umbral 0,5:

| Conjunto | Muestras (anuncios) | F1 anuncio v2.2 | F1 anuncio v2.3 | Precision v2.3 | Recall v2.3 |
|---|---:|---:|---:|---:|---:|
| val | 1989 (1866) | 99,08 % | 99,62 % | 99,78 % | 99,46 % |
| holdout827 | 168 (65) | 97,64 % | 96,00 % | 100,00 % | 92,31 % |
| teacher_holdout | 2317 (41) | 73,33 % | 89,16 % | 88,10 % | 90,24 % |
| earlier_val | 2764 (683) | 94,85 % | 96,18 % | 94,62 % | 97,80 % |

Metricas de las cabezas `kind`, `scope` y `severity` en FP32:

| Conjunto | kind macro-F1 (7 clases) | scope accuracy | severity MAE (esperanza) | Anuncios cortos (<20 car.) | Recall cortos |
|---|---:|---:|---:|---:|---:|
| val | 87,57 % | 98,93 % | 0,0655 | 45 | 86,67 % |
| holdout827 | 58,07 % | 100,00 % | 0,0458 | 5 | 40,00 % |
| teacher_holdout | 76,52 % | 92,50 % | 0,3299 | 15 | 86,67 % |
| earlier_val | 81,60 % | 95,44 % | 0,4803 | 29 | 86,21 % |

Consistencia entre precisiones sobre los cuatro conjuntos externos combinados y deduplicados:

| Precision | Peso (MiB) | F1 anuncio | kind macro-F1 | Consistencia binaria vs FP32 | Consistencia kind vs FP32 | Flips binarios |
|---|---:|---:|---:|---:|---:|---:|
| FP32 | 1180,0 | 98,48 % | 86,57 % | 100,00 % | 100,00 % | 0 |
| FP16 | 590,0 | 98,48 % | 86,57 % | 100,00 % | 100,00 % | 0 |
| BF16 | 590,0 | 98,46 % | 86,23 % | 99,99 % | 99,73 % | 1 |
| FP8 | 295,0 | 98,41 % | 86,32 % | 99,75 % | 98,62 % | 18 |
| INT8 | 295,8 | 98,41 % | 86,48 % | 99,89 % | 99,66 % | 8 |
| INT4 | 156,8 | 98,24 % | 81,06 % | 99,30 % | 92,28 % | 51 |

Rendimiento de forward puro en GPU (RTX 5060 Ti, PyTorch 2.11.0+cu128, Transformers 5.20.2):

| Precision | batch=1, len=128 p50 (ms) | batch=32, len=384 p50 (ms) | samples/s (batch 32) | VRAM pico (MiB) |
|---|---:|---:|---:|---:|
| FP32 | 7,654 | 355,222 | 89,82 | 1609,5 |
| FP16 | 8,478 | 153,567 | 203,48 | 882,8 |
| BF16 | 12,559 | 168,089 | 192,60 | 882,8 |
| FP8 | 8,700 | 154,206 | 207,26 | 882,8 |
| INT8 | 8,339 | 154,876 | 206,42 | 882,8 |
| INT4 | 8,880 | 156,313 | 203,12 | 882,8 |

## Requisitos de hardware

- VRAM estimada para inferencia: entre 882,8 MiB (FP16/BF16/FP8/INT8/INT4, batch 32, longitud 384) y 1609,5 MiB (FP32, mismo lote) segun la medicion de pico asignado por PyTorch en la model card.
- GPU recomendadas: la model card solo documenta pruebas en una NVIDIA GeForce RTX 5060 Ti; no se publican mediciones en A100, H100 ni otras GPU de datacenter.
- Cabe en GPU de consumo: si, con holgura. El pico de 882,8 MiB en FP16 permite ejecutarlo en tarjetas consumer de gama media; la model card no especifica requisitos minimos.
- Opciones de despliegue: la model card documenta carga via `transformers` y `huggingface_hub` con el script `dual_head_model.py` incluido en el repositorio. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: en FP16, 8,478 ms p50 por muestra individual (batch 1, longitud 128) y 153,567 ms p50 para un lote de 32 con longitud 384 (203,48 muestras/s). En FP32 el lote de 32 tarda 355,222 ms. No se midio rendimiento en CPU ni throughput HTTP concurrente.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de benchmarks de modelos alternativos de deteccion de spam o publicidad en chino, ni de comparaciones directas con otros clasificadores ModernBERT. La model card solo compara el modelo consigo mismo (v2.2 frente a v2.3) y entre sus propias precisiones de cuantizacion.

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| laya-ad v2.3 | ~309,3 M | 384 tokens | Clasificacion multi-tarea de publicidad (zh) | Apache-2.0 | Hugging Face |
| convaiinnovations/laya-multilingual | no disponible | no disponible | Modelo base multilingue | no disponible | Hugging Face |
| Alternativas de deteccion de spam en chino | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo solo soporta chino (zh); no se ha validado su comportamiento en otros idiomas.
- Las etiquetas de entrenamiento provienen principalmente de modelos historicos o de un teacher, no de anotacion humana ciega; los conjuntos de regresion son historicos y no deben interpretarse como pruebas ciegas independientes.
- Los resultados de v2.3 no mejoran en todos los conjuntos: en `holdout827` el F1 cae del 97,64 % al 96,00 %, y el recall de anuncios cortos en ese conjunto es solo del 40 % (sobre 5 muestras). La model card advierte explicitamente de esta relacion de compromiso.
- El rendimiento en clases poco frecuentes es inestable: el macro-F1 de `kind` varia entre 58,07 % (holdout827) y 87,57 % (val), y la model card senala que la macro-media oscila cuando hay pocas muestras por clase.
- INT4 degrada la consistencia de la cabeza `kind` hasta el 92,28 % frente a FP32 y reduce el macro-F1 a 81,06 %; no se recomienda en escenarios sensibles a la clasificacion fina.
- Los archivos FP8, INT8 e INT4 son cuantizacion de almacenamiento: se descomprimen o convierten a BF16 antes de la inferencia, por lo que su menor tamano no implica necesariamente menor VRAM de ejecucion ni el uso de operadores de baja precision nativos.
- No se realizaron pruebas de rendimiento en CPU ni de throughput HTTP concurrente; los datos de GPU no sustituyen una medicion en la maquina de destino.
- Riesgo de alucinacion no aplica directamente (es un clasificador, no un generador), pero si existe riesgo de falsos positivos y negativos en los limites de decision, especialmente con el umbral fijo de 0,5.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base `convaiinnovations/laya-multilingual` tiene condiciones propias que no se detallan en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/x6nux/laya-ad
- Modelo base: https://huggingface.co/convaiinnovations/laya-multilingual
- Resultados completos por conjunto y clase: https://huggingface.co/x6nux/laya-ad/blob/main/performance.json
- Manifiesto de release con SHA256: https://huggingface.co/x6nux/laya-ad/blob/main/release_manifest.json
