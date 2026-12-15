# Renesas/Qwen3-0.6B-GGUF

## Resumen

Renesas/Qwen3-0.6B-GGUF es una distribucion cuantizada y optimizada del modelo Qwen3-0.6B de Alibaba Qwen, preparada por Renesas para ejecutar inferencia de generacion de texto sobre su plataforma X5H (acelerador NPX6). El modelo subyacente es un transformer autorregresivo causal de 0,6 mil millones de parametros (751.632.384 pesos en el Hub) con atencion de consultas agrupadas (GQA), QK-norm y embeddings de entrada/salida compartidos.

La relevancia de este repositorio no esta en el modelo en si, sino en el empaquetado: incluye binarios de ejecucion en formato W4A16 (pesos de 4 bits, activaciones de 16 bits) junto con el GGUF en precision fp16, pensados para desplegar el modelo en hardware embebido de Renesas con SDK v4.32.0 o v4.38.0. El repositorio ocupa 10,5 GB y esta publicado bajo licencia Apache 2.0.

Con 28 capas, dimension oculta de 1024 y una ventana de contexto maxima de 40.960 posiciones, el modelo esta orientado a escenarios de generacion de texto en el borde (edge) donde el consumo de memoria y la latencia importan mas que la capacidad de razonamiento de modelos de mayor tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autorregresivo causal con GQA, QK-norm y embeddings atados |
| Parametros totales | 751.632.384 (segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 40.960 posiciones (MAX_POSITION_EMBEDDINGS) |
| Tipos de cuantizacion | W4A16 (pesos 4 bits, activaciones 16 bits) y GGUF fp16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fp16) y binarios propietarios de ejecucion W4A16 para X5H |

## Arquitectura y entrenamiento

El modelo base Qwen3-0.6B emplea una arquitectura transformer autorregresiva causal con las siguientes dimensiones: 28 capas, HIDDEN_SIZE 1024, FFN_DIM 3072, 16 cabezas de atencion y 8 cabezas KV (GQA con GROUP_SIZE 2), HEAD_DIM 128, vocabulario de 151.936 tokens, RMS_NORM_EPS 1e-6 y RoPE con theta 1.000.000. Los embeddings de entrada y salida estan atados (TIE_WORD_EMBEDDINGS true). La QK-norm es una innovacion de la familia Qwen3 que estabiliza el entrenamiento y la inferencia en contextos largos.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO, ya que la model card de este repositorio se centra exclusivamente en el despliegue en X5H y remite al modelo fuente Qwen/Qwen3-0.6B para esos detalles. La contribucion especifica de Renesas es la cuantizacion W4A16 y los runners optimizados para el NPU NPX6 de la plataforma X5H, con variantes de runner parametrizadas por tamano de secuencia (s256, s512, s1024, s1536) y una variante con activaciones fin8.

## Capacidades

- Generacion de texto en modo conversacional y completado de prompts.
- Razonamiento y matematicas basicas, acotado por el tamano de 0,6B parametros.
- Generacion de codigo sencillo; no se documentan capacidades avanzadas de tool calling en este repositorio.
- Soporte multilingue: no disponible en la informacion proporcionada.
- Ejecucion en hardware embebido Renesas X5H mediante NPU NPX6.
- Inferencia por lotes (batched runner) con prefill de hasta 480 tokens por lote.

## Casos de uso

- Asistentes de voz o chat en dispositivos embebidos: el modelo cabe en la memoria del NPU NPX6 en cuantizacion W4A16 y permite generar respuestas a 56 tokens/s, adecuado para interacciones en tiempo real en automocion o industrial.
- Clasificacion y enrutado de intenciones en el borde: con 40.960 posiciones de contexto, puede procesar transcripciones largas o historiales de sensores y emitir etiquetas o resumenes sin salir del dispositivo.
- Generacion de resumenes de registros tecnicos en campo: el runner batched permite procesar lotes de documentos cortos en un unico dispositivo X5H.
- Autocompletado en herramientas de desarrollo integradas en sistemas embebidos: el modelo produce sugerencias de codigo cortas con baja latencia en el propio hardware.
- Filtrado y normalizacion de texto en pipelines de telemetria: el modelo puede reformatear o limpiar cadenas antes de enviarlas a un sistema central.
- Prototipado de agentes conversacionales en entornos con conectividad limitada: al ejecutarse localmente, evita la dependencia de la nube y cumple requisitos de privacidad.

## Benchmarks y rendimiento

| Modelo | Precision | Dispositivo | Prefill (tokens/s, batch 480) | Response (tokens/s) |
|---|---|---|---|---|
| Qwen3-0.6B | W4A16 | NPX6 | 2236,6 | 56 |

No se han publicado en la informacion disponible resultados de benchmarks academicos (MMLU, HumanEval, GSM8K u otros) para este repositorio.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; en W4A16 los pesos ocupan aproximadamente 0,4 GB, mas activaciones y cache KV para hasta 40.960 posiciones.
- GPU recomendadas: no aplica; el despliegue documentado es sobre la placa Renesas X5H con NPU NPX6.
- Cabe en GPU de consumo: el GGUF fp16 (aproximadamente 1,5 GB) es ejecutable con llama.cpp en GPUs de consumo, aunque no es el objetivo del repositorio.
- Opciones de despliegue: runner propietario `qwen3-0p6b-w4a16-batched-runner` sobre X5H con SDK v4.32.0 o v4.38.0; el GGUF fp16 puede cargarse con llama.cpp u otros motores compatibles GGUF.
- Latencia y throughput: prefill 2236,6 tokens/s (batch 480) y generacion 56 tokens/s en NPX6 con W4A16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Renesas/Qwen3-0.6B-GGUF | 751.632.384 | 40.960 | Apache 2.0 | GGUF + binarios X5H |
| Qwen/Qwen3-0.6B | 751.632.384 | 40.960 | Apache 2.0 | safetensors |
| Otros modelos de ~0,5-1B | no disponible | no disponible | no disponible | no disponible |

La unica alternativa directamente comparable identificada en la informacion es el modelo fuente Qwen/Qwen3-0.6B, del que este repositorio es una cuantizacion y empaquetado para X5H. No se dispone de datos de rendimiento comparativo frente a otros modelos de tamano similar.

## Limitaciones y advertencias

- El despliegue documentado depende de hardware Renesas X5H y de SDK propietario (v4.32.0 o v4.38.0); no es un paquete generico para cualquier plataforma.
- Al ser un modelo de 0,6B parametros, la capacidad de razonamiento, codigo y conocimiento factual es limitada en comparacion con modelos de mayor tamano; el riesgo de alucinacion es elevado en tareas abiertas.
- No se documentan idiomas soportados ni sesgos conocidos en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero los binarios de ejecucion y el SDK de Renesas pueden tener condiciones adicionales no detalladas en la model card.
- El contexto maximo de 40.960 posiciones es teorico; el rendimiento real y la memoria necesaria para cache KV a esa longitud no estan documentados.
- El repositorio ocupa 10,5 GB por incluir multiples runners y variantes, lo que puede ser excesivo para entornos con almacenamiento limitado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Renesas/Qwen3-0.6B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
