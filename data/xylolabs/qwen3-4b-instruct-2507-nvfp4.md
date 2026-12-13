# Xylolabs/Qwen3-4B-Instruct-2507-NVFP4

## Resumen

Xylolabs/Qwen3-4B-Instruct-2507-NVFP4 es una version cuantizada en formato NVFP4 (FP4 de NVIDIA con escalas FP8 E4M3) del modelo Qwen/Qwen3-4B-Instruct-2507, publicado por Xylolabs. El modelo base es un transformer decoder-only de Qwen con 4.022.468.096 parametros, ajustado con instrucciones y con ventana de contexto nativa de 262.144 tokens segun la familia Qwen3-2507. Esta version comprime los pesos a 4 bits (W4A16) manteniendo activaciones en BF16, reduciendo el checkpoint a 2,822 GB en un unico shard.

La relevancia de esta ficha reside en que demuestra que la cuantizacion NVFP4 con tecnicas avanzadas de calibracion (Full-Hessian Block-OBS combinado con GPTQ intra-bloque, refit de escalas E4M3 y descenso por coordenadas) preserva la calidad del modelo original con una divergencia KL muy baja respecto a la referencia BF16. Segun la model card, se consigue un 80,24 % de reduccion de MSE frente a RTN del mismo tamano, con una KL media de 0,034932 en tres conjuntos de texto (WikiText-2, chat y held-out multilingue/codigo/prosa).

El modelo esta pensado para despliegue en GPUs NVIDIA con soporte de FP4 (arquitecturas Hopper SM90 en adelante, y especialmente Blackwell para aceleracion nativa NVFP4), y se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial. Es una opcion atractiva para inferencia de bajo coste en produccion cuando se necesita un modelo de 4B con contexto largo y buen rendimiento conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), 36 capas, proyecciones lineales cuantizadas |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen3-4B-Instruct-2507) |
| Tipos de cuantizacion | NVFP4 (W4A16): pesos FP4 empaquetados en uint8, escalas FP8 E4M3 y weight_scale_2 FP32; activaciones BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato ModelOpt NVFP4, 1 shard, 2,822 GB) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del checkpoint Qwen/Qwen3-4B-Instruct-2507 (revision cdbee75f17), un transformer decoder-only de 36 capas con 4.022 millones de parametros. La cuantizacion afecta a las 252 proyecciones lineales del decoder, incluyendo gate_proj y up_proj con weight_scale_2 unificada. Los embeddings (embed_tokens y lm_head, atados) y las capas de normalizacion se conservan en BF16 bit-exacto, de modo que la perdida de precision se concentra en las matrices de proyeccion.

El proceso de cuantizacion combina Full-Hessian Block-OBS con GPTQ intra-bloque, refit de escalas E4M3 y descenso por coordenadas. Segun la model card, esto produce un 80,24 % de reduccion de MSE frente a cuantizacion RTN del mismo tamano. No se detalla en la informacion disponible el proceso de entrenamiento original del modelo base (numero de tokens, composicion del dataset, RLHF/DPO), por lo que se remite a la model card de Qwen. Tampoco se documentan innovaciones de inferencia como decodificacion especulativa o atencion lineal en esta ficha.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del ajuste de instrucciones de Qwen3-4B-Instruct-2507.
- Razonamiento y matematicas basicas a nivel de modelo de 4B.
- Generacion de codigo, con soporte para lenguajes habituales segun el modelo base.
- Capacidades multilingues heredadas del modelo base (no se detalla la lista de idiomas en la informacion disponible).
- Soporte de tool calling y function calling segun las capacidades del modelo base Qwen3.
- Razonamiento multi-paso y uso en pipelines de agentes, sujeto a las capacidades del modelo base.
- No se documentan capacidades de vision ni audio en la informacion proporcionada.
- No se menciona un modo thinking explicito en esta ficha; el modelo base Qwen3-2507 emplea etiquetas think, pero no se confirma su comportamiento en esta cuantizacion.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo, aprovechando la ventana heredada del modelo base y su bajo coste de inferencia en FP4.
- Generacion de codigo en produccion: al soportar tool calling, puede integrarse en pipelines de CI/CD para autocompletar, revisar o explicar codigo con latencia reducida.
- Asistentes de documentacion tecnica: genera resumenes y respuestas sobre documentacion extensa gracias al contexto largo y al bajo coste por token en GPUs Hopper o Blackwell.
- Prototipado rapido de agentes: su tamano de 4B y su formato NVFP4 permiten desplegar agentes multi-paso en una sola GPU con vLLM o TensorRT-LLM.
- Clasificacion y extraccion de informacion: se puede usar para etiquetar, resumir o extraer entidades de textos largos en lotes, con throughput alto por la compresion a 4 bits.
- Educacion y tutoria: respuestas conversacionales en multiples idiomas para plataformas de aprendizaje, con coste de serving contenido.
- Traduccion y reescritura: tareas de transformacion de texto en produccion, apoyandose en las capacidades multilingues del modelo base.

## Benchmarks y rendimiento

Resultados publicados en la model card, medidos en una NVIDIA H200 (SM90) con PyTorch y transformers 5.27.0, pesos dequantizados en proceso (W4A16, activaciones BF16) frente a la referencia BF16 completa:

| Conjunto | KL | Top-1 | Tamano |
|---|---:|---:|---:|
| WikiText-2 (80x512) | 0,023873 | 93,13 % | 2,822 GB |
| Chat (40x512) | 0,058978 | 92,36 % | 2,822 GB |
| Held-out multilingue/codigo/prosa (40x512) | 0,021945 | 94,06 % | 2,822 GB |
| Media 3 textos (KL) | 0,034932 | no disponible | 2,822 GB |

Verificacion de respuestas greedy: 31/33 aciertos, identico al BF16 (31/33), sin regresiones. Reduccion de MSE frente a RTN del mismo tamano: 80,24 %. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3 GB para los pesos en NVFP4, mas overhead de activaciones y cache KV; en la practica se recomienda al menos 8-12 GB para contexto largo.
- GPU recomendadas: NVIDIA H200 (SM90) segun la model card; arquitecturas Blackwell con soporte nativo NVFP4 para maximo rendimiento; Hopper (H100) compatible.
- Cabe en GPU consumer: si el runtime soporta NVFP4 (por ejemplo, Blackwell GeForce RTX 50 series); en GPUs sin soporte FP4 habria que dequantizar a BF16, requiriendo unos 8 GB de VRAM.
- Opciones de despliegue: transformers (formato ModelOpt), TensorRT-LLM y vLLM con soporte NVFP4, text-generation-inference (tag endpoints_compatible). No se documenta soporte GGUF ni llama.cpp para este checkpoint.
- Latencia y throughput: no disponibles en la informacion proporcionada; la model card no reclama ejecuciones en motores de serving externos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-Instruct-2507-NVFP4 | 4,02B | no disponible | NVFP4 (W4A16) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-4B-Instruct-2507 (BF16) | 4,02B | no disponible | BF16 | Apache 2.0 | Hugging Face |
| Qwen3-4B-Instruct-2507 en otras cuantizaciones (GPTQ/AWQ/GGUF) | 4,02B | no disponible | 4-8 bits | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion NVFP4 introduce divergencia respecto al BF16: KL media de 0,034932 en tres conjuntos, con mayor desviacion en chat (0,058978), lo que puede afectar a tareas sensibles a matices.
- Riesgo de alucinacion inherente al modelo base de 4B; no se documentan mitigaciones adicionales.
- La lista de idiomas soportados no esta disponible; conviene validar el rendimiento multilingue antes de produccion.
- La longitud de contexto no se detalla en esta ficha; se hereda del modelo base y debe verificarse en la model card de Qwen.
- El checkpoint esta empaquetado en formato ModelOpt NVFP4 y requiere runtimes con soporte especifico; no hay GGUF ni versiones para llama.cpp.
- No se reclama ejecucion verificada en motores de serving externos; las metricas proceden de un evaluador PyTorch en proceso.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar LICENSE y NOTICE del repositorio.
- Sesgos conocidos: no documentados en la informacion disponible; se remite al modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-NVFP4/blob/main/accuracy-by-size.csv
- Repositorio de la herramienta de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
