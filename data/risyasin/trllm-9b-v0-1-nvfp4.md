# risyasin/trllm-9B-v0.1-NVFP4

## Resumen

`trllm-9B-v0.1-NVFP4` es la variante cuantizada en NVFP4 del modelo `risyasin/trllm-9B-v0.1`, un modelo de 9.000 millones de parametros orientado a turco, matematicas y conversacion, construido sobre la arquitectura Qwen3.5. Lo publica el usuario `risyasin` en Hugging Face y la cuantizacion se ha generado con NVIDIA TensorRT Model Optimizer (ModelOpt) 0.49.0.

El checkpoint emplea cuantizacion NVFP4 solo en las capas MLP (`nvfp4_mlp_only`, tamano de grupo 16), manteniendo en alta precision la atencion, la atencion lineal, los embeddings, `lm_head` y la torre de vision. El pipeline declarado es `image-text-to-text`, lo que indica que el modelo base conserva capacidad de entrada de imagen, aunque la informacion disponible no detalla el componente de vision.

Su relevancia radica en ofrecer una version de 11,9 GB en dos shards de safetensors, compatible con vLLM (`modelopt_fp4`) y SGLang, pensada para desplegar el modelo base con menor huella de memoria. El modelo base declara una ventana de contexto de 262.144 tokens y esta publicado bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3.5 con atencion lineal (segun referencias a `linear-attention` y `fla-core`); detalles completos no disponibles |
| Parametros totales | 9B (segun el nombre del modelo; recuento no verificado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens en el modelo base; el ejemplo de vLLM limita a 4.096 por KV cache |
| Tipos de cuantizacion | NVFP4 MLP-only, tamano de grupo 16; atencion, atencion lineal, embeddings, `lm_head` y torre de vision en alta precision; KV cache en FP16 |
| Idiomas soportados | Turco (`tr`) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors en 2 shards (`model-00001-of-00002.safetensors`, `model-00002-of-00002.safetensors`), 11,9 GB totales, mas `hf_quant_config.json` |

## Arquitectura y entrenamiento

El modelo base es un transformer de la familia Qwen3.5 con capas de atencion lineal, segun las referencias de la model card a `linear-attention` y a la dependencia `fla-core` 0.6.2. El checkpoint cuantizado conserva en alta precision las capas de atencion y atencion lineal, los embeddings, `lm_head` y la torre de vision, y aplica NVFP4 unicamente a las capas MLP con tamano de grupo 16. La KV cache permanece en FP16 (`kv_cache_quant_algo: null`).

La calibracion de la cuantizacion se realizo con el dataset `nvidia/OpenMathReasoning` (subconjuntos `cot`, `tir` y `genselect`), con 512 muestras y longitud maxima de secuencia de 512. La model card indica que el dataset de referencia `nvidia/Nemotron-Post-Training-Dataset-v2` estaba restringido, por lo que se uso el conjunto publico de matematicas. El toolchain empleado fue ModelOpt 0.49.0, Transformers 5.17.0, torch 2.15.0 y `fla-core` 0.6.2.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset del modelo base ni si se aplicaron tecnicas de RLHF o DPO. Las etiquetas del modelo indican SFT e instruction-tuning y un enfoque en matematicas.

## Capacidades

- Generacion de texto conversacional en turco, con plantilla de chat de Qwen3.5 (`chat_template.jinja`).
- Razonamiento matematico, reforzado por las etiquetas `math` y por el uso de un dataset de matematicas en la calibracion.
- Entrada de imagen y texto (`image-text-to-text`), con torre de vision conservada en alta precision.
- Modo de razonamiento configurable mediante la plantilla de chat, con `enable_thinking=False` en el ejemplo de uso (etiquetas think de Qwen3.5).
- Ajuste por instrucciones (SFT, instruction-tuning) segun las etiquetas del modelo.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo turco declarado.

## Casos de uso

- Asistente conversacional en turco: el modelo puede gestionar dialogos multi-turno con la plantilla de chat de Qwen3.5 y una ventana de hasta 262.144 tokens en el modelo base, util para atencion al cliente o soporte en turco.
- Resolucion de problemas matematicos: el enfoque en matematicas y la calibracion con `OpenMathReasoning` lo hacen adecuado para tutoria o generacion de soluciones paso a paso en turco.
- Procesamiento de documentos con imagen y texto: al declarar pipeline `image-text-to-text`, puede emplearse para extraer y razonar sobre contenido de imagenes acompanadas de texto en turco.
- Despliegue con vLLM en GPU compartida: la cuantizacion NVFP4 reduce la huella de memoria y permite servir el modelo con `--quantization modelopt_fp4` y `--gpu-memory-utilization` ajustable.
- Servicio con SGLang: la model card incluye una configuracion de referencia con `--quantization modelopt_fp4`, `--tp 1` y `--reasoning-parser qwen3` para despliegues con parser de razonamiento.
- Evaluacion comparativa de cuantizacion: util como punto de partida para medir el impacto de NVFP4 frente al modelo base FP16 en tareas de matematicas y turco.
- Generacion de contenido educativo en turco: explicaciones, ejercicios y resumenes con instrucciones en turco gracias al ajuste SFT.

## Benchmarks y rendimiento

La model card solo reporta resultados del modelo base FP16, no de esta variante NVFP4:

| Benchmark | Resultado | Nota |
|---|---|---|
| OpenLLM Turkish Leaderboard v0.2 | 61,30 (media) | Resultado del modelo base FP16 |
| Benchmark privado | 0,825 (1.º de 9) | Resultado del modelo base FP16 |

La model card indica explicitamente que este checkpoint NVFP4 no ha sido reevaluado y que esas puntuaciones no se atribuyen a la variante cuantizada. No se han publicado resultados de benchmarks propios de esta variante en la informacion disponible.

## Requisitos de hardware

- Huella en disco: 11,9 GB en dos shards de safetensors.
- VRAM estimada para inferencia: no disponible de forma explicita; el ejemplo de vLLM usa `--gpu-memory-utilization 0.45` en una GPU compartida, sin especificar el modelo de GPU.
- GPU recomendadas: no disponibles; el uso de NVFP4 y ModelOpt sugiere GPUs NVIDIA compatibles con FP4, pero la model card no lo detalla.
- Cabe en GPU consumer: no disponible.
- Opciones de despliegue: vLLM (`--quantization modelopt_fp4`), SGLang (`--quantization modelopt_fp4`, `--tp 1`, `--reasoning-parser qwen3`); llama.cpp, Ollama y TGI no se mencionan.
- Latencia y throughput: no disponibles; el ejemplo de vLLM usa `--enforce-eager` para la prueba de humo y senala que puede retirarse para mayor throughput.
- Contexto practico: el ejemplo limita `--max-model-len 4096` por la KV cache disponible, aunque el modelo base soporta 262.144 tokens.

## Comparativa con modelos similares

No se dispone de datos suficientes en la informacion proporcionada para comparar esta variante con alternativas concretas de la misma categoria (modelos de 9B orientados a turco o matematicas). Los unicos datos comparativos son del modelo base: 61,30 de media en OpenLLM Turkish Leaderboard v0.2 y 0,825 en un benchmark privado (1.º de 9), sin identificar los modelos rivales.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `risyasin/trllm-9B-v0.1-NVFP4` | 9B (no verificado) | 262.144 (base) | Apache-2.0 | Hugging Face |
| `risyasin/trllm-9B-v0.1` (base, FP16) | 9B (no verificado) | 262.144 | Apache-2.0 | Hugging Face |
| Alternativas de 9B en turco | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La variante NVFP4 no ha sido reevaluada; los resultados de benchmarks reportados corresponden al modelo base FP16 y no deben asumirse para el checkpoint cuantizado.
- Solo se declara soporte de turco; el rendimiento en otros idiomas no esta documentado.
- La cuantizacion afecta unicamente a las capas MLP; el resto de componentes permanece en alta precision, por lo que la reduccion de memoria es parcial.
- La calibracion se hizo con un dataset publico de matematicas (512 muestras, secuencia maxima 512) porque el dataset de referencia estaba restringido; puede no representar todos los dominios de uso.
- La KV cache permanece en FP16, lo que limita el contexto practico en funcion de la VRAM disponible (el ejemplo usa 4.096 tokens).
- Riesgo de alucinacion y sesgos: no documentados en la informacion proporcionada.
- Licencia Apache-2.0 heredada del modelo base; la model card advierte de revisar los terminos de los datasets upstream antes de redistribuir o usar comercialmente.
- El recuento de parametros no esta verificado y no debe inferirse tamano de pesos ni VRAM a partir de el.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; se trata de un checkpoint reciente sin validacion de la comunidad.

## Enlaces

- Hugging Face (checkpoint NVFP4): https://huggingface.co/risyasin/trllm-9B-v0.1-NVFP4
- Modelo base: https://huggingface.co/risyasin/trllm-9B-v0.1
- Dataset de calibracion: https://huggingface.co/datasets/nvidia/OpenMathReasoning
- Dataset de referencia (restringido): https://huggingface.co/datasets/nvidia/Nemotron-Post-Training-Dataset-v2
