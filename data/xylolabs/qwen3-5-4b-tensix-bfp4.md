# Xylolabs/Qwen3.5-4B-Tensix-BFP4

## Resumen

Xylolabs/Qwen3.5-4B-Tensix-BFP4 es una cuantizacion del modelo Qwen/Qwen3.5-4B de Alibaba Qwen Team, adaptada especificamente para NPUs Tenstorrent Tensix (arquitecturas Wormhole y Blackhole). El trabajo lo firma Xylolabs y publica los pesos en formato block-floating-point (bfloat4_b y bfloat8_b) empaquetados como tiles Tensix, listos para cargarse con la herramienta tensix-runner sobre el stack tt-metal/ttnn. El objetivo es claro: llevar un modelo multimodal de 4B parametros al hardware de inferencia de Tenstorrent con una perdida de calidad controlada y medible.

La relevancia de esta ficha radica en que no es un checkpoint convencional de Transformers, sino un artefacto de despliegue para un acelerador concreto. Los pesos se almacenan como bytes de tile TT-NN y requieren el runner especifico del autor para ejecutarse en dispositivo; para usarlos en Transformers hay que desempaquetarlos a bf16 mediante la libreria tensix-bfp-gptq. El modelo base es multimodal (pipeline image-text-to-text) e incluye una torre de vision que, segun la model card, todavia no se ejecuta en el dispositivo.

El repositorio ocupa 9,3 GB e incluye dos variantes: BFP4 (5,474 GB empaquetado, KL medio 0,04447 frente a BF16) y BFP8 (7,258 GB, KL medio 0,00084). La licencia es Apache 2.0, heredada del modelo base. La cuantizacion se valido sobre 16.312 posiciones de texto en ingles y coreano, con un limite de KL medio de 1,5 veces la referencia Q4_K_M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (hereda la del Qwen3.5-4B; incluye atencion, DeltaNet y MLP) |
| Parametros totales | 4B (segun el nombre del modelo base; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat4_b y bfloat8_b (block-floating-point), con el resto de capas en bf16/float32 |
| Idiomas soportados | no disponible (la validacion de KL cubre ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | Tiles Tensix empaquetados (tensix_pack.json, quant4.json); desempaquetables a bf16 para Transformers |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento del Qwen3.5-4B. La model card menciona explicitamente capas de atencion, DeltaNet y MLP como las sometidas a cuantizacion bfloat4_b o bfloat8_b, mientras que el resto de componentes se mantienen en bf16 o float32. El esquema es block-floating-point: los pesos se agrupan en bloques con un exponente compartido, lo que encaja con la representacion nativa de tiles del hardware Tensix.

No se detalla en la informacion disponible el proceso de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO). La innovacion tecnica de esta publicacion es el pipeline de cuantizacion y empaquetado para TT-NN: los pesos se almacenan como bytes de tile que cargan directamente en la NPU, y se ofrece una ruta de desempaquetado a bf16 para reproducir el checkpoint en Transformers. La validacion de calidad se hace con divergencia KL frente a BF16 sobre WikiText-2 y Wikipedia en coreano, en texto plano y con plantilla de chat.

## Capacidades

- Generacion de texto y conversacion multi-turno, heredadas del modelo base Qwen3.5-4B.
- Procesamiento de imagen y texto (pipeline image-text-to-text), aunque la torre de vision no se ejecuta aun en el dispositivo Tensix segun la model card.
- Razonamiento y matematicas: capacidades del modelo base, no verificadas de forma independiente en esta cuantizacion.
- Generacion de codigo: capacidad esperada del modelo base, sin benchmarks especificos publicados para esta variante.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; la validacion de calidad cubre ingles y coreano.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en NPUs Tenstorrent Wormhole y Blackhole: el caso principal. Los pesos empaquetados cargan con tensix-runner y ejecutan inferencia de texto directamente sobre el silicio, sin GPU.
- Inferencia de bajo consumo en borde: en Blackhole (TT-QuietBox 2) la variante BFP8 decodifica a 30,6 tok/s con 51,6 W de consumo, lo que la hace adecuada para entornos con restricciones energeticas.
- Servicio de chat con prompts de 512 tokens: el prefill de 4.393 tok/s y el primer token en 116,5 ms permiten respuestas interactivas en un solo chip con batch 1.
- Evaluacion de tecnicas de cuantizacion BFP: el repositorio publica KL medio frente a BF16 (0,04447 en BFP4, 0,00084 en BFP8), util para investigadores que comparan esquemas de cuantizacion en hardware especifico.
- Prototipado de pipelines multimodales: al ser un modelo image-text-to-text, sirve para experimentar con entrada de imagen y texto, con la salvedad de que la torre de vision debe ejecutarse fuera del dispositivo Tensix.
- Reproduccion en GPU o CPU: desempaquetando a bf16 con tensix-bfp-gptq se obtiene un checkpoint compatible con Transformers para validar resultados o integrarlo en entornos convencionales.
- Fine-tuning o evaluacion comparativa: el checkpoint bf16 desempaquetado permite comparar la salida del dispositivo con la referencia en Transformers; la model card indica que 32 tokens greedy coinciden y que las capas 0, 16 y 31 alcanzan PCC de al menos 0,99998.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2), variante BFP8, batch 1, decodificacion trazada sin MTP, relojes de fabrica, media de 3 ejecuciones:

| Metrica | Valor |
|---|---|
| Prefill pp512 (tok/s) | 4.393 |
| Primer token con prompt de 512 tokens (ms) | 116,5 |
| Decode tg128 (tok/s) | 30,6 |
| Decode a profundidad 4096 (tok/s) | 29,0 |
| Consumo en decodificacion (W) | 51,6 |

Calidad de cuantizacion (KL medio frente a BF16 sobre 16.312 posiciones de ingles y coreano):

| Variante | Tamano empaquetado (GB) | KL medio a BF16 |
|---|---|---|
| BFP4 | 5,474 | 0,04447 |
| BFP8 | 7,258 | 0,00084 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Tensix, familias Wormhole y Blackhole. La model card cita una placa p300c con un chip Blackhole para las mediciones.
- VRAM: no aplica en el sentido convencional; los pesos residen en la memoria de la NPU. Los tamanos empaquetados son 5,474 GB (BFP4) y 7,258 GB (BFP8).
- GPU consumer: no es el destino de estos pesos. Para ejecutar en GPU hay que desempaquetar a bf16, lo que requiere memoria suficiente para un modelo de 4B en bf16 (no cuantificada en la informacion disponible).
- Software de despliegue: tensix-runner (version e4361257 o posterior) sobre TT-NN 0.83.0, KMD 2.12.0 y firmware 19.15.0. Para desempaquetar, tensix-bfp-gptq.
- vLLM, llama.cpp, Ollama o TGI: no disponibles para estos pesos empaquetados; solo serian aplicables tras el desempaquetado a bf16.
- Latencia y throughput: ver tabla de benchmarks (prefill 4.393 tok/s, decode 30,6 tok/s en Blackhole BFP8).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-4B-Tensix-BFP4 | 4B | no disponible | BFP4 / BFP8 | Apache 2.0 | Tenstorrent Tensix |
| Qwen/Qwen3.5-4B (base) | 4B | no disponible | bf16 nativo | Apache 2.0 | GPU/CPU genericas |
| Variantes GGUF Q4_K_M del mismo base | 4B | no disponible | Q4_K_M | Apache 2.0 | CPU/GPU consumer |

La comparacion con otras cuantizaciones del mismo modelo base (por ejemplo, formatos GGUF) es pertinente porque la propia model card usa Q4_K_M como referencia de calidad para fijar el limite de KL. No se dispone de datos de rendimiento de esos rivales en la informacion proporcionada.

## Limitaciones y advertencias

- Los pesos no son un checkpoint estandar de Transformers: requieren tensix-runner o el desempaquetado previo con tensix-bfp-gptq.
- La torre de vision no se ejecuta en el dispositivo Tensix; solo se validan prompts de texto en hardware.
- La validacion de calidad cubre unicamente ingles y coreano; el comportamiento en otros idiomas no esta verificado.
- La cuantizacion BFP4 introduce una divergencia KL media de 0,04447 frente a BF16, superior a la de BFP8 (0,00084); para tareas sensibles a la precision conviene usar BFP8.
- Las mediciones de rendimiento corresponden a un solo chip Blackhole con batch 1; no hay datos de escalado multi-chip ni de batch mayor.
- No se publican benchmarks de tareas (razonamiento, codigo, matematicas), por lo que el rendimiento real en esas areas no esta cuantificado para esta variante.
- El recuento de parametros no esta verificado y no debe usarse para inferir el tamano de los pesos ni los requisitos de memoria.
- La licencia Apache 2.0 permite uso comercial, pero se heredan las condiciones y avisos del modelo base; consultar NOTICE y LICENSE del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-4B-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: https://huggingface.co/Xylolabs/Qwen3.5-4B-Tensix-BFP4/blob/main/BENCHMARKS.md
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
