# Xylolabs/Qwen2.5-7B-Instruct-NVFP4

## Resumen

Xylolabs/Qwen2.5-7B-Instruct-NVFP4 es una version cuantizada en formato NVFP4 (FP4 con escalas FP8 E4M3) del modelo Qwen2.5-7B-Instruct de Alibaba Qwen. La publica Xylolabs, un laboratorio especializado en tecnicas de cuantizacion post-entrenamiento, y su objetivo es reducir el peso del checkpoint de ~15 GB en BF16 a 5,851 GB manteniendo una fidelidad alta respecto al modelo original. Emplea la tecnica Full-Hessian Block-OBS combinada con GPTQ intra-bloque, refit de escalas E4M3 y descenso por coordenadas.

El modelo base es un transformer decoder-only denso de 7.615.616.512 parametros (7,6 mil millones), con 28 capas y 196 proyecciones lineales en el decodificador. La cuantizacion afecta a esas 196 lineales, mientras que `embed_tokens`, `lm_head` y las capas de normalizacion se conservan en BF16 bit-exacto. El resultado es un checkpoint W4A16 (pesos de 4 bits, activaciones BF16) empaquetado en el formato NVFP4 de NVIDIA ModelOpt.

La relevancia de esta ficha es doble: por un lado, demuestra que la cuantizacion a 4 bits con tecnicas de segundo orden puede acercarse mucho al modelo original (KL media de 0,037341 en tres conjuntos de texto, con un 92-94 % de acuerdo top-1); por otro, el checkpoint esta pensado para servir en GPUs NVIDIA Hopper (SM90) y arquitecturas posteriores con soporte nativo de FP4, lo que lo hace atractivo para despliegues de inferencia de bajo coste. La licencia Apache 2.0 heredada del modelo base facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen2), 28 capas, 196 proyecciones lineales cuantizadas |
| Parametros totales | 7.615.616.512 (7,6 mil millones) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | NVFP4 (W4A16): pesos FP4 empaquetados en uint8, escala de pesos FP8 E4M3, escala secundaria FP32; `embed_tokens`, `lm_head` y normas en BF16 bit-exacto |
| Idiomas soportados | No disponible en la informacion proporcionada (el modelo base Qwen2.5 soporta multiples idiomas, pero esta ficha no detalla la lista) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (2 shards, 5,851 GB), formato ModelOpt NVFP4 con `quantization_config` en `config.json` |

## Arquitectura y entrenamiento

El modelo base Qwen2.5-7B-Instruct es un transformer decoder-only denso con 28 capas, atencion multi-cabeza con RoPE, normalizacion RMSNorm y activacion SwiGLU en las capas MLP. Sobre esa arquitectura, Xylolabs aplica una cuantizacion post-entrenamiento de 4 bits: las 196 proyecciones lineales del decodificador (incluidas `gate_proj` y `up_proj`, con `weight_scale_2` unificada) se cuantizan a NVFP4, mientras que las proyecciones de embedding, la cabeza de salida y las capas de normalizacion se mantienen en BF16 sin perdida.

La innovacion tecnica principal es el pipeline de cuantizacion: Full-Hessian Block-OBS (optimizacion basada en la matriz de segundo orden por bloques) combinado con GPTQ intra-bloque, seguido de un refit de escalas E4M3 y descenso por coordenadas. Segun la model card, este enfoque logra una reduccion del 80,09 % en el error cuadratico medio (MSE) de la funcion de perdida completa frente a una cuantizacion RTN del mismo tamano, y una KL media de 0,037341 en tres conjuntos de texto (WikiText-2, chat y datos multilingues/codigo/prosa). No se detalla el proceso de entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO); esa informacion corresponde a la model card de Qwen/Qwen2.5-7B-Instruct, que no se ha incluido en esta ficha.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del modelo base Qwen2.5-7B-Instruct.
- Razonamiento y matematicas de nivel medio, segun las capacidades del modelo base.
- Generacion de codigo y comprension de lenguajes de programacion.
- Soporte de tool calling / function calling (capacidad del modelo base, no verificada especificamente en esta cuantizacion).
- Capacidades multilingues (el modelo base soporta varios idiomas; la lista exacta no se detalla en la informacion disponible).
- No se mencionan capacidades de vision, audio ni modo thinking explicito en esta model card.

## Casos de uso

- Inferencia de bajo coste en GPUs Hopper: el checkpoint de 5,851 GB permite desplegar un modelo de 7,6 mil millones de parametros con un consumo de VRAM notablemente inferior al BF16, adecuado para entornos con H200 o H100 donde el ahorro de memoria permite mayor concurrencia.
- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con la calidad del Qwen2.5-7B-Instruct original, con una fidelidad de KL de 0,058661 en el conjunto de chat y un 92,73 % de acuerdo top-1, suficiente para respuestas de soporte.
- Generacion de codigo en pipelines de CI/CD: al conservar las capacidades de codigo del modelo base y un KL bajo en datos de codigo (incluido en el conjunto held-out), puede integrarse en herramientas de revision o autocompletado.
- Procesamiento de documentacion tecnica: la preservacion bit-exacta de `embed_tokens` y `lm_head` en BF16 reduce el riesgo de degradacion en tareas de recuperacion y generacion sobre vocabulario extenso.
- Despliegue en entornos con restricciones de memoria: la cuantizacion W4A16 permite ejecutar el modelo en GPUs consumer de gama alta (por ejemplo, RTX 4090 con 24 GB) siempre que el runtime soporte NVFP4, liberando VRAM para el contexto.
- Evaluacion comparativa de tecnicas de cuantizacion: el checkpoint incluye BENCHMARKS.md, accuracy-by-size.csv y graficos, lo que lo convierte en una referencia util para investigadores que comparen NVFP4 frente a otras tecnicas (GPTQ, AWQ, RTN).

## Benchmarks y rendimiento

Los datos publicados en la model card comparan la cuantizacion NVFP4 con la referencia BF16 en PyTorch sobre una NVIDIA H200 (SM90), con pesos dequantizados en proceso y activaciones BF16:

| Conjunto | KL | Top-1 | Tamano |
|---|---:|---:|---:|
| WikiText-2 (80x512) | 0,031770 | 92,42 % | 5,851 GB |
| Chat (40x512) | 0,058661 | 92,73 % | 5,851 GB |
| Held-out multilingue/codigo/prosa (40x512) | 0,021591 | 93,81 % | 5,851 GB |
| Media de tres textos | 0,037341 | — | 5,851 GB |

Ademas, la model card indica una reduccion del 80,09 % en el MSE de la funcion de perdida completa frente a RTN del mismo tamano, y una comprobacion de respuestas greedy de 30/33 aciertos (frente a 29/33 del BF16, con 0 regresiones y 1 casi empate). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6 GB solo para pesos (5,851 GB), mas overhead de activaciones, KV cache y runtime; en la practica se recomienda al menos 8-10 GB para contextos cortos y mas para contextos largos.
- GPU recomendadas: NVIDIA H200 y H100 (SM90) son el objetivo declarado, con soporte nativo de FP4; tambien GPUs con soporte de NVFP4 en el runtime (arquitecturas posteriores a Hopper).
- Cabe en GPU consumer: si el runtime soporta NVFP4, podria caber en RTX 4090 (24 GB) y GPUs con 16 GB o mas, aunque la model card no confirma compatibilidad con arquitecturas consumer.
- Opciones de despliegue: el checkpoint esta en formato ModelOpt NVFP4 con `quantization_config` para `transformers`; la model card no confirma ejecucion en vLLM, llama.cpp, Ollama o TGI, y senala que no se reclama ninguna ejecucion en motor de serving externo (las metricas provienen de un evaluador PyTorch en proceso).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-7B-Instruct-NVFP4 | 7,6 mil millones | No disponible | NVFP4 W4A16 | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen2.5-7B-Instruct (BF16) | 7,6 mil millones | No disponible en esta ficha | BF16 | Apache 2.0 | Hugging Face (modelo base) |
| Otras cuantizaciones de Qwen2.5-7B (GPTQ, AWQ, GGUF) | 7,6 mil millones | Variable | 4-8 bits | Apache 2.0 | Hugging Face |

La comparativa se limita al modelo base y a otras cuantizaciones del mismo modelo, ya que la informacion proporcionada no incluye datos de modelos alternativos de otros autores. No se dispone de resultados de benchmarks estandar para comparar rendimiento entre estas variantes.

## Limitaciones y advertencias

- Alucinacion: como cualquier modelo de lenguaje, puede generar contenido falso o inventado; la cuantizacion no corrige este comportamiento.
- Sesgos: hereda los sesgos del modelo base Qwen2.5-7B-Instruct, no evaluados en esta ficha.
- Limitaciones de contexto e idioma: la longitud de contexto y la lista de idiomas no se detallan en la informacion proporcionada; deben consultarse en la model card del modelo base.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar el archivo NOTICE y la licencia del modelo base.
- Caveat de produccion: la model card no confirma ejecucion en motores de serving externos (vLLM, TGI, llama.cpp); las metricas provienen de un evaluador PyTorch en proceso con pesos dequantizados, por lo que el rendimiento real en produccion puede diferir.
- Compatibilidad de hardware: NVFP4 requiere soporte en el runtime y en la GPU; en arquitecturas sin soporte nativo puede ser necesario dequantizar, lo que anula parte del ahorro de memoria.
- Madurez: el checkpoint tiene 0 descargas y 0 likes en el momento de la consulta, y fue publicado recientemente; no hay evidencia de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-NVFP4/blob/main/accuracy-by-size.csv
- Grafico de KL media: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-NVFP4/resolve/main/accuracy-mean-kl-dark.png
- Grafico de acuerdo top-1: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-NVFP4/resolve/main/accuracy-top1-dark.png
- Repositorio de la tecnica de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
