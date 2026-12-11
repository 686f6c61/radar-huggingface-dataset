# Torick63/opus-mt-en-zh-onnx-int8

## Resumen

opus-mt-en-zh-onnx-int8 es una exportación a ONNX con cuantización de 8 bits del modelo de traducción automática Helsinki-NLP/opus-mt-en-zh, publicado por el usuario Torick63. El modelo original forma parte de la familia OPUS-MT, desarrollada por el grupo Language Technology de la Universidad de Helsinki (Helsinki-NLP), basada en la arquitectura Marian NMT (transformer encoder-decoder) y entrenada sobre corpus paralelos multilingües de OPUS. Este artefacto concreto resuelve el problema de desplegar traducción inglés-chino en entornos sin GPU y sin conexión, reduciendo el peso a 155 MB.

La relevancia de esta ficha reside en que se trata de una re-cuantización correctiva: según la model card, la versión anterior con int8 por canal producía salidas corruptas en entradas cortas o en minúsculas (por ejemplo, "hello how are you" generaba caracteres de uso privado) tanto en x86 como en ARM. La versión actual usa cuantización por bloques de 8 bits para las multiplicaciones de matrices (MatMulNBits de ONNX Runtime, bloque de 32, simétrica, nivel de precisión 4) y embeddings int8 por canal, manteniendo la calidad del modelo original a la misma velocidad.

El modelo está pensado para traducción offline dentro de aplicaciones de idiomas del autor, con soporte de inglés a chino mandarín en caracteres simplificados mediante el token de prefijo `>>cmn_Hans<<`. No incluye datos publicados de benchmarks ni de rendimiento medido más allá de la afirmación cualitativa de paridad con el modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian NMT (transformer encoder-decoder) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 por bloques (MatMulNBits, bits 8, bloque 32, simetrica, accuracy level 4) en MatMuls; int8 por canal en embeddings |
| Idiomas soportados | ingles (en), chino mandarin simplificado (zh, via prefijo `>>cmn_Hans<<`) |
| Licencia | cc-by-4.0 |
| Formato de pesos | ONNX (`encoder_model.onnx`, `decoder_model_merged.onnx` con y sin past key values) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer encoder-decoder de la familia Marian NMT, el framework de traduccion neuronal desarrollado por Helsinki-NLP y utilizado en toda la serie OPUS-MT. La model card de este artefacto no detalla el numero de tokens de entrenamiento, la composicion del corpus ni si hubo fases de ajuste fino con RLHF o DPO; esa informacion corresponderia al modelo base Helsinki-NLP/opus-mt-en-zh y no se reproduce aqui.

La innovacion tecnica de esta exportacion es la estrategia de cuantizacion. Frente a la cuantizacion int8 por canal aplicada a todos los tensores, que degradaba entradas cortas o en minusculas, se opto por MatMulNBits con cuantizacion por bloques de 32 elementos en las multiplicaciones de matrices, simetrica y con nivel de precision 4 de ONNX Runtime, combinada con embeddings int8 por canal. El decoder se exporta en una version fusionada con y sin past key values para permitir decodificacion autoregresiva con cache de claves y valores. El resultado ocupa 155 MB y requiere ONNX Runtime 1.24 o posterior.

## Capacidades

- Traduccion automatica de ingles a chino mandarin en caracteres simplificados, activada mediante el prefijo `>>cmn_Hans<<` ante el texto de origen.
- Inferencia offline sin dependencia de servicios en la nube, al distribuirse como grafo ONNX autocontenido.
- Decodificacion autoregresiva con cache de past key values, lo que evita recalcular el contexto en cada paso de generacion.
- Ejecucion en CPU sobre x86 y ARM, sin requisito de GPU segun la model card.
- Compatibilidad con el ecosistema ONNX Runtime (version 1.24 o superior).
- No se documentan capacidades de tool calling, razonamiento multi-paso, vision, audio ni modo de pensamiento.

## Casos de uso

- Traduccion integrada en aplicaciones moviles de idiomas: el modelo pesa 155 MB y se ejecuta via ONNX Runtime en ARM, por lo que puede empaquetarse dentro de una app Android o iOS para traducir texto en local sin conexion.
- Procesamiento por lotes de documentacion tecnica en ingles: al ser un grafo ONNX ejecutable en CPU, permite traducir grandes volumenes de texto en servidores sin GPU, con el prefijo `>>cmn_Hans<<` fijado en cada lote.
- Traduccion de subtitulos y contenido audiovisual: la ventana de contexto del modelo base Marian es suficiente para frases y parrafos cortos, lo que encaja con la segmentacion tipica de subtitulos.
- Preprocesamiento en pipelines de datos multilingues: traduccion ingles-chino como paso previo a la indexacion o al analisis de sentimiento sobre corpus en chino.
- Traduccion en entornos con requisitos de privacidad: al no enviar texto a APIs externas, es apto para contenidos sensibles que no pueden salir de la infraestructura propia.
- Prototipado rapido de funcionalidades de traduccion: la carga del grafo ONNX con ONNX Runtime 1.24 permite validar un flujo ingles-chino en pocas lineas de codigo antes de invertir en modelos mayores.
- Traduccion de mensajes de interfaz y cadenas de software: el modelo maneja entradas cortas correctamente tras la correccion de cuantizacion, lo que lo hace util para localizar textos breves de UI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente afirma que la version actual traduce entradas cortas o en minusculas como el modelo original (cita el ejemplo "hello how are you" traducido como "你好，你好吗？") y que mantiene la misma velocidad que la version int8 anterior, sin aportar cifras de latencia ni de throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el escenario documentado, ya que el modelo esta pensado para ejecucion en CPU; el artefacto pesa 155 MB.
- GPU recomendadas: no disponibles; la model card no menciona despliegue en GPU.
- Cabe en GPU de consumo: el tamano de 155 MB permitiria cargarlo en cualquier GPU de consumo, pero no se documenta soporte ni rendimiento en ese escenario.
- Opciones de despliegue: ONNX Runtime 1.24 o superior, en x86 y ARM. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; solo se indica que la velocidad es la misma que la de la version int8 anterior.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Torick63/opus-mt-en-zh-onnx-int8 | no disponible | no disponible | en, zh | cc-by-4.0 | ONNX int8 |
| Helsinki-NLP/opus-mt-en-zh (base) | no disponible | no disponible | en, zh | cc-by-4.0 | safetensors/PyTorch |
| Otros modelos OPUS-MT de Helsinki-NLP | no disponible | no disponible | pares de idiomas segun variante | cc-by-4.0 en la mayoria de variantes | safetensors/PyTorch |

La comparativa se limita al modelo base y a otras variantes de la familia OPUS-MT, ya que no se dispone de datos de rendimiento de alternativas en la informacion proporcionada. La diferencia principal frente al modelo base es el formato (ONNX int8 de 155 MB frente a pesos PyTorch) y el requisito de ONNX Runtime 1.24; frente a otras variantes OPUS-MT, el par de idiomas y la cuantizacion son los factores distintivos.

## Limitaciones y advertencias

- Solo cubre la direccion ingles a chino mandarin simplificado; no traduce en sentido inverso ni a otros idiomas.
- Requiere anteponer el prefijo `>>cmn_Hans<<` al texto de origen para obtener mandarin en caracteres simplificados.
- Depende de ONNX Runtime 1.24 o superior; versiones anteriores pueden no soportar la cuantizacion MatMulNBits empleada.
- La model card documenta que la version int8 por canal previa producia salidas corruptas en entradas cortas o en minusculas; conviene verificar la version descargada antes de desplegar.
- No se publican datos de benchmarks, latencia ni throughput, por lo que el rendimiento en produccion debe medirse empiricamente.
- No se detallan sesgos conocidos ni tasas de alucinacion del modelo base; al ser un modelo de traduccion, los errores se manifiestan como traducciones inexactas o fluidez degradada.
- La licencia cc-by-4.0 permite uso comercial con atribucion, pero conviene revisar las condiciones del modelo base Helsinki-NLP/opus-mt-en-zh.
- El modelo tiene 27 descargas y 0 likes en el momento de la consulta, lo que indica una validacion comunitaria muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Torick63/opus-mt-en-zh-onnx-int8
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-en-zh
- Organizacion Helsinki-NLP: https://huggingface.co/Helsinki-NLP
- ONNX Runtime: https://onnxruntime.ai/
