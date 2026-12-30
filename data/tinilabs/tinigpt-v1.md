# TiniLabs/TiniGPT-v1

## Resumen

TiniGPT-v1 es un modelo de lenguaje causal minimo desarrollado por TiniLabs, un pequeno laboratorio centrado en modelos de lenguaje de escala reducida. Se trata de un modelo de 12,18 millones de parametros con arquitectura estilo GPT-2 (pre-LN, atencion causal multi-cabeza, MLP con GELU) entrenado desde cero sobre 1.000 millones de tokens de un shard de EleutherAI/the_pile_deduplicated.

Su relevancia radica en la metodologia: fue entrenado integramente en una CPU de escritorio (Intel Core i7-9700, 8 hilos con AVX2) en 73,9 minutos, sin GPU, alcanzando unas 225.000 tokens por segundo. Para hacer viable esa ejecucion, el modelo concentra casi todos sus parametros en las tablas de embedding sin atar (151.936 filas de vocabulario) y reduce el tronco transformer a un unico bloque de anchura 40 y 4 cabezas, con una ventana de contexto de 128 tokens.

Se publica bajo licencia Apache 2.0 en formato safetensors compatible con transformers, con un checkpoint calibrado a posteriori (temperatura T=2 y sesgo de log-prior unigrama alpha=0,75). El propio autor lo describe como un artefacto reproducible de escala CPU y una linea base honesta para TiniGPT-v2, no como un modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-2 (pre-LN, atencion causal multi-cabeza, MLP GELU), embeddings sin atar, 1 bloque |
| Parametros totales | 12.179.800 (12,18 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens |
| Tipos de cuantizacion | no disponible (el repo solo incluye safetensors en el checkpoint original) |
| Idiomas soportados | en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); capas / cabezas / anchura: 1 / 4 / 40 |

Datos adicionales del checkpoint:

| Parametro | Valor |
|---|---|
| Reparto de parametros | 12,15 M en embeddings (2 x 151.936 x 40) + 24,9 K en tronco / posicion / LayerNorm |
| Vocabulario | 151.936 (tokenizador BPE byte-level de Qwen2.5, id de fin de texto 151643; 151.665 tokens reales y filas de relleno) |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El modelo sigue el diseno GPT-2 clasico con normalizacion previa (pre-LN), atencion causal multi-cabeza y MLP con activacion GELU. La peculiaridad del diseno es la asimetria entre parametros y computo por token: las tablas de embedding de entrada y de salida (sin atar) aportan 12,15 millones de parametros, mientras que el tronco transformer apenas suma 24,9 mil parametros. Con anchura 40 y un solo bloque, el coste de computo por token es minimo, lo que permite una tasa de 225.000 tokens por segundo en 8 hilos de CPU. De ahi la eleccion de un vocabulario de 151.936 entradas: consultar filas es barato, pero calcular la softmax completa sobre ese vocabulario no lo es.

Para evitar el coste de la softmax completa durante el entrenamiento se emplea softmax muestreada: cada lote de 262.144 tokens puntua el token objetivo real mas 128 negativos extraidos de una propuesta unigrama elevada a 0,75, con correccion de importancia (- log q(v) - log K) y enmascarado de colisiones entre positivos y negativos. La validacion y la generacion usan en cambio la softmax completa exacta sobre las 151.936 filas. El entrenamiento se realizo en 3.815 pasos de 262.144 tokens (2048 x 128), totalizando 1.000.079.360 tokens sobre un unico shard de train-00000-of-01650 de EleutherAI/the_pile_deduplicated (81.405 documentos, 451,9 MB de texto, 105,36 M tokens unicos de entrenamiento y 2,16 M de validacion reservados). Al disponer solo de un shard, la ejecucion supone aproximadamente 9,5 pasadas sobre el mismo material.

La softmax muestreada tiene un problema conocido de calibracion: el objetivo de entrenamiento descendia mientras la perdida de validacion con softmax completa empeoraba por sobreconfianza (8,37 con 131 M tokens frente a 9,01 con 262 M). Por ello se ajusto una calibracion post hoc con temperatura T = 2 y sesgo de log-prior unigrama alpha = 0,75, ajustados sobre 8 secuencias de validacion. El factor 1/T queda incorporado en lm_head.weight y el sesgo se distribuye como lm_head_bias.pt, aplicado por modeling_tinigpt.TiniGPTForCausalLM. El checkpoint original sin calibracion sigue siendo cargable como GPT2LMHeadModel estandar de transformers. El autor no reporta uso de RLHF ni DPO.

## Capacidades

- Generacion de texto causal en ingles a partir de indicaciones cortas, limitada a 128 tokens de contexto.
- Modelo de linea base para experimentos de escala reducida, entrenamiento en CPU y estudios de calibracion de softmax muestreada.
- Inferencia con softmax completa exacta sobre 151.936 filas, con temperatura y sesgo de unigramas aplicados de serie.
- Compatibilidad con transformers y text-generation-inference segun las etiquetas del Hub.
- No dispone de tool calling, function calling, razonamiento multi-paso, agentes, vision, audio, modo de pensamiento ni capacidades multilingues (solo ingles).
- No se documenta ningun conjunto de datos de instrucciones ni ajuste por instrucciones: es un modelo preentrenado, no un asistente.

## Casos de uso

- Linea base de preentrenamiento en CPU: util para validar pipelines completos (tokenizacion, bucle de entrenamiento, exportacion a safetensors y comprobacion de paridad con transformers) en un portatil o estacion sin GPU, en menos de dos horas de ejecucion.
- Estudio de la deriva de calibracion con softmax muestreada: el checkpoint crudo y el calibrado permiten reproducir la degradacion de la perdida de validacion con softmax completa y verificar el efecto de la temperatura y el sesgo de unigramas.
- Comparacion de infraestructuras de inferencia (transformers frente a llama.cpp o vLLM) a escala minima: al caber en decenas de MB, sirve para medir sobrecostes de arranque, latencia por token y comportamiento de batching sin consumir recursos de GPU.
- Docencia sobre arquitecturas transformer: un bloque de anchura 40 con vocabulario grande permite inspeccionar pesos, embeddings, LayerNorm y cabezas de atencion a mano en un cuaderno.
- Pruebas de integracion de endpoints compatibles con text-generation-inference: util como servicio de humo para validar contratos de API y tuberias de despliegue antes de pasar a modelos de mayor tamano.
- Generacion de texto exploratoria en aplicaciones donde solo se necesita continuacion local de secuencias muy cortas y el requisito es ejecutar en CPU con latencia predecible, aceptando la calidad limitada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor si reporta metricas de perdida y perplejidad en la validacion retenida:

| Metrica | Valor |
|---|---|
| Perdida en validacion (calibrada, T = 2, alpha = 0,75) | 6,6005 |
| Perplejidad en validacion (calibrada) | 735,4 |
| Perdida en validacion sin calibrar (temperatura 1) | 9,2430 |
| Perplejidad en validacion sin calibrar | 10332,5 |
| Linea base uniforme | 11,93 |
| Linea base unigrama empirica | 7,94 |
| Paridad con la implementacion original | diferencia maxima 0,0 en logits |
| Velocidad de entrenamiento | 225.000 tokens/s en 8 hilos de CPU, 73,9 minutos totales |

Estas cifras se midieron con softmax completa exacta sobre 256 secuencias de validacion retenidas. La perplejidad calibrada de 735,4 queda solo ligeramente por debajo de la linea base unigrama empirica (7,94 nats), lo que situa al modelo como un sistema debil, tal y como reconoce el autor.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint completo ocupa aproximadamente 49 MB en fp32 (12,18 M de parametros), con un repositorio de 0,1 GB. Cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: cualquiera con mas de 1 GB de memoria; es indistinguible en la practica entre tarjetas como RTX 4090, A100 o H100, pues el cuello de botella es la latencia de arranque y no la memoria.
- Compatibilidad con GPU de consumo: si, incluidas GPU integradas y CPU exclusivamente. De hecho, el modelo se entreno solo en CPU.
- Opciones de despliegue: transformers (GPT2LMHeadModel para el checkpoint crudo o modeling_tinigpt.TiniGPTForCausalLM para el calibrado), text-generation-inference y endpoints compatibles segun las etiquetas del Hub. vLLM, llama.cpp, Ollama o TGI no se documentan como compatibles en la informacion disponible.
- Latencia y throughput: no hay mediciones de inferencia publicadas; el unico dato de rendimiento es el del entrenamiento, 225.000 tokens por segundo en un Intel Core i7-9700 de 8 hilos con AVX2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| TiniGPT-v1 | 12,18 M | 128 | Apache 2.0 | 1 bloque, vocab 151.936, entrenado en CPU sobre 1.000 M tokens |
| EleutherAI/pythia-70m | 70 M | 2048 | Apache 2.0 | Misma familia de datos (Pythia, 300 B tokens sobre el Pile deduplicado), referencia de escala superior |
| GPT-2 small (openai-community/gpt2) | 124 M | 1024 | MIT | Referencia clasica de arquitectura GPT-2 en ingles, entrenada sobre WebText |

No hay datos de benchmarks comparativos en la informacion disponible, por lo que la comparativa se limita a parametros, contexto y licencia. TiniGPT-v1 es dos ordenes de magnitud menor en contexto que pythia-70m y mas de cinco veces menor en parametros, lo que refleja su proposito de viabilidad en CPU.

## Limitaciones y advertencias

- Calidad muy limitada: la perplejidad calibrada (735,4) queda cerca de la linea base unigrama empirica (7,94 nats); el autor la describe explicitamente como un modelo de lenguaje debil.
- Contexto de solo 128 tokens: no admite conversaciones multi-turno, documentos largos ni razonamiento encadenado.
- Solo ingles: el modelo no esta entrenado ni evaluado en castellano ni en otros idiomas.
- Repeticion de datos: el entrenamiento realiza aproximadamente 9,5 pasadas sobre un unico shard de 105,36 M tokens unicos, lo que favorece sobreajuste al corpus y reduce la diversidad efectiva.
- Sobreconfianza en el checkpoint original: sin la calibracion (T = 2, alpha = 0,75) los logits estan severamente sobreconfiados; el sesgo de unigramas vive en lm_head_bias.pt y solo se aplica mediante la implementacion personalizada, por lo que el cargador debe usarse correctamente.
- Inestabilidad observada durante el entrenamiento: se detectaron picos en la perdida muestreada y repeticiones alrededor del paso 2050, resueltos con reinicio y un calendario coseno mas suave (8e-4 a 1e-4).
- No incluye ajuste por instrucciones ni controles de contenido: no es adecuado para asistencia en produccion, atencion al cliente ni generacion orientada a tareas sin una capa adicional.
- Licencia Apache 2.0: permite uso comercial sin restricciones relevantes, siempre que se cumplan las obligaciones de atribucion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia externa de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TiniLabs/TiniGPT-v1
- Organizacion TiniLabs: https://huggingface.co/TiniLabs
- Dataset de entrenamiento (proveedor): https://huggingface.co/datasets/EleutherAI/the_pile_deduplicated
- Pythia-70M (corpus de referencia): https://huggingface.co/EleutherAI/pythia-70m
