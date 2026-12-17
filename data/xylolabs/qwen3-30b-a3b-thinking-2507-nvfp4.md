# Xylolabs/Qwen3-30B-A3B-Thinking-2507-NVFP4

## Resumen

Xylolabs/Qwen3-30B-A3B-Thinking-2507-NVFP4 es una cuantizacion en formato NVFP4 (W4A16, formato ModelOpt) del modelo Qwen/Qwen3-30B-A3B-Thinking-2507, un modelo MoE de Qwen con modo de razonamiento. La cuantizacion la publica Xylolabs y reduce el peso de 61,07 GB en BF16 a 18,09 GB repartidos en cuatro shards safetensors, lo que permite desplegar un MoE de 30B parametros totales en hardware significativamente mas modesto.

El modelo conserva en BF16 exacto las embeddings, `lm_head`, las capas RMSNorm y las 48 puertas de router MoE, mientras que las 18.624 matrices lineales de atencion y de expertos MoE se cuantizan a 4 bits E2M1 con micro-escalas E4M3 (`group_size=16`). Esta pensado para servirse con vLLM en GPUs NVIDIA Blackwell o Hopper/Ada mediante `--quantization modelopt_fp4`.

Su relevancia radica en que ofrece una version cuantizada de un modelo de razonamiento con arquitectura MoE y licencia Apache 2.0, con evaluaciones publicadas frente al BF16 original en terminos de divergencia KL y coincidencia top-1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen3_moe) basada en transformer, con modo de razonamiento |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado; el nombre indica 30B) |
| Parametros activos | no disponible (el nombre indica A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 W4A16 (4 bits E2M1 con micro-escalas E4M3, group_size=16, formato ModelOpt) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (4 shards, 18,09 GB) |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen3-30B-A3B-Thinking-2507, un modelo de mezcla de expertos (MoE) de la familia Qwen3 con capacidad de razonamiento (modo thinking, con etiquetas think). La version publicada por Xylolabs no reentrena el modelo: aplica una cuantizacion post-entrenamiento en formato NVFP4 W4A16 mediante ModelOpt.

Concretamente, las 18.624 matrices lineales correspondientes a atencion y a expertos MoE se cuantizan a 4 bits E2M1 con micro-escalas E4M3 y `group_size=16`. Se mantienen en BF16 exacto del modelo original las embeddings, `lm_head`, las capas RMSNorm y las 48 puertas de router MoE. No se dispone de informacion sobre el dataset de entrenamiento del modelo base ni sobre procesos de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional en modo de razonamiento (thinking), con etiquetas think.
- Razonamiento multi-paso y cadenas de pensamiento propias de la variante Thinking.
- Arquitectura MoE con activacion dispersa, lo que reduce el coste computacional por token respecto a un modelo denso del mismo tamano.
- Compatible con el parser de razonamiento de Qwen3 en vLLM (`--reasoning-parser qwen3`).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Razonamiento y resolucion de problemas en produccion: el modelo mantiene el modo thinking del Qwen3 original y permite cadenas de razonamiento largas con un coste de memoria reducido (18,09 GB frente a 61,07 GB en BF16).
- Despliegue en GPUs Hopper o Ada: al ser una cuantizacion W4A16 compatible con vLLM via `modelopt_fp4`, se puede servir en GPUs como H100 o A100/L40S con menor huella de VRAM que la version BF16.
- Servicio de chat conversacional: el modelo esta etiquetado como `conversational` y `text-generation`, adecuado para asistentes multi-turno mediante vLLM.
- Evaluacion de tecnicas de cuantizacion: el repo publica metricas de divergencia KL y coincidencia top-1 frente al BF16, lo que lo convierte en una referencia practica para investigar cuantizacion NVFP4 en MoE.
- Prototipado en entornos con VRAM limitada: la reduccion de tamano permite probar un MoE de 30B en configuraciones donde el BF16 no cabria.
- Integracion en pipelines de inferencia con transformers: al usar `library_name: transformers` y safetensors, se puede cargar con la libreria estandar de Hugging Face en flujos existentes.
- Benchmarking de rendimiento en Blackwell: el formato NVFP4 esta orientado a GPUs NVIDIA Blackwell, por lo que sirve para validar aceleracion de inferencia en esa generacion de hardware.

## Benchmarks y rendimiento

Evaluacion publicada por el autor en una GPU NVIDIA H200 SXM frente al modelo BF16 original (`Qwen/Qwen3-30B-A3B-Thinking-2507` @ `144afc2f379b`):

| Precision | Tamano | Wiki KL | Chat KL | Held KL | Mean KL | Mean Top-1 | Greedy Answers |
|---|---:|---:|---:|---:|---:|---:|---:|
| W4A16_NVFP4 | 18,09 GB | 0,0164 | 0,0142 | 0,0186 | 0,0164 | 94,95 % | 32/33 (BF16: 32/33) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan 18,09 GB; con overhead de KV cache y activaciones se requiere mas VRAM, aunque el dato exacto no esta disponible.
- GPUs recomendadas: NVIDIA Blackwell (formato NVFP4 nativo) y Hopper/Ada (H100, H200, L40S, RTX 40/50) segun la model card.
- Cabe en GPU de consumo: no disponible de forma explicita; con 18,09 GB de pesos, tarjetas con 24 GB o mas podrian alojarlos, pero no se confirma en la informacion proporcionada.
- Opciones de despliegue: vLLM con `--quantization modelopt_fp4 --reasoning-parser qwen3`; compatible con transformers y safetensors.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia |
|---|---|---|---|---|
| Xylolabs/Qwen3-30B-A3B-Thinking-2507-NVFP4 | 30B MoE (A3B, segun nombre) | no disponible | NVFP4 W4A16, 18,09 GB | Apache 2.0 |
| Qwen/Qwen3-30B-A3B-Thinking-2507 (BF16) | 30B MoE (A3B, segun nombre) | no disponible | BF16, 61,07 GB | Apache 2.0 |
| Otras cuantizaciones de Qwen3-30B-A3B-Thinking-2507 (GGUF, AWQ, etc.) | 30B MoE | no disponible | no disponible | Apache 2.0 |

La diferencia principal frente al BF16 es el tamano (18,09 GB frente a 61,07 GB) con una divergencia KL media de 0,0164 y un 94,95 % de coincidencia top-1.

## Limitaciones y advertencias

- La cuantizacion introduce divergencia respecto al BF16 original (Mean KL 0,0164; Mean Top-1 94,95 %), por lo que puede degradar tareas sensibles a precision numerica.
- Requiere soporte de `modelopt_fp4` en vLLM; no es un formato universal y puede no funcionar en versiones antiguas o en otros motores de inferencia.
- El formato NVFP4 esta orientado a GPUs NVIDIA Blackwell y, en modo W4A16, a Hopper/Ada; el rendimiento en otras arquitecturas no esta garantizado ni documentado.
- Las embeddings, `lm_head`, RMSNorm y puertas de router permanecen en BF16, por lo que el ahorro no es uniforme en todas las capas.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni contexto maximo en la informacion proporcionada.
- Licencia Apache 2.0, permisiva para uso comercial, siempre que se cumplan las condiciones de atribucion.
- El recuento de parametros del repositorio no esta verificado; el tamano de 30B/A3B procede del nombre del modelo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3-30B-A3B-Thinking-2507-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-30B-A3B-Thinking-2507
- BENCHMARKS.md (referenciado en la model card): https://huggingface.co/Xylolabs/Qwen3-30B-A3B-Thinking-2507-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv (referenciado en la model card): https://huggingface.co/Xylolabs/Qwen3-30B-A3B-Thinking-2507-NVFP4/blob/main/accuracy-by-size.csv
- Repositorio Xylolabs tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Resultado de busqueda web no relacionado con el modelo (agregacion de yield): https://saturation.substack.com/p/rethinking-yield-aggregation
