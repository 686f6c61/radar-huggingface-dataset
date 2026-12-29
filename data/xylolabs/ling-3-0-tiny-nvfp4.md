# Xylolabs/Ling-3.0-tiny-NVFP4

## Resumen

Ling-3.0-tiny-NVFP4 es una cuantización en NVFP4 publicada por Xylolabs del modelo inclusionAI/Ling-3.0-tiny, un transformer de arquitectura híbrida bailing orientado a generación de texto conversacional. El checkpoint empaqueta los pesos en formato NVFP4 (4 bits) mediante compressed-tensors, reduciendo el repositorio a 5,8 GB para su despliegue en vLLM y SGLang sobre GPUs Blackwell y DGX Spark.

El modelo está pensado para servir inferencia en producción con un presupuesto de memoria ajustado: con los pesos en 5,8 GB y una caché de 0,9 GB para 32K de contexto, la ejecución completa cabe en una GPU de 12 GB. Xylolabs calibra con OBS/GPTQ los expertos enrutados del modelo y mantiene en BF16 las capas densas, la atención, los expertos compartidos, los routers, los embeddings y la LM head.

Es relevante ahora porque demuestra que una cuantización NVFP4 bien calibrada conserva la calidad del checkpoint BF16 en perplexidad (19,5 frente a 19,2 en WikiText-2 sobre H200) mientras reduce el tamaño de pesos a una fracción y habilita despliegues de modelos MoE de última generación en hardware de gama de entrada para Blackwell.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido bailing (MoE, según referencia a expertos enrutados) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible en la ficha; el quickstart de vLLM usa `--max-model-len 32768` |
| Tipos de cuantización | NVFP4 (4 bits) en expertos enrutados, grupo 16 con escalas FP8 E4M3; W4A16 (pesos) y W4A4 (pesos y activaciones); resto de capas en BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento

El modelo base, inclusionAI/Ling-3.0-tiny, emplea una arquitectura híbrida denominada bailing con capas MoE: la cuantización de Xylolabs indica que los expertos enrutados se cuantizan de forma independiente y que existen routers y expertos compartidos, lo que confirma un patrón de mezcla de expertos con mecanismo de routing. El checkpoint cuantizado mantiene en BF16 las capas densas, la atención, los expertos compartidos, los routers, los embeddings y la LM head, y aplica NVFP4 grupo-16 con escalas FP8 E4M3 únicamente a los expertos enrutados, calibrados con OBS/GPTQ.

No se dispone de información sobre datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO) ni sobre innovaciones técnicas adicionales del modelo base en la documentación consultada. La quantización Xylolabs reporta métricas de fidelidad frente al checkpoint BF16 (KL y top-1) en WikiText-2, en textos conversacionales y en textos held-out, con resultados publicados en su `accuray-by-size.csv` y en el `BENCHMARKS.md` referenciados.

## Capacidades

- Generación de texto conversacional y autoconversacional, tanto en formato one-shot como multi-turno.
- Razonamiento y generación de código, heredados del modelo base Ling-3.0-tiny.
- Razonamiento iterativo y cadenas de pensamiento largas, si el modelo base soporta modo thinking (no se detalla en la ficha).
- Ejecución en modo servidor vía vLLM con `--trust-remote-code`, admitiendo batching hasta 64 secuencias simultáneas (`--max-num-seqs 64`).
- Compatibilidad con SGLang para anfitrións y programaciones asíncronas.
- Capacidades multilingües no especificadas; la ficha no declara idiomas soportados, por lo que no se puede garantizar cobertura más allá del modelo base.

## Casos de uso

- Atención al cliente multi-turno: el modelo mantiene conversaciones con hasta 32K tokens de contexto y una caché de 0,9 GB, encajando en una GPU de 12 GB para despliegues de bajo coste.
- Asistente de código en entornos de desarrollo: puede integrarse en un pipeline con vLLM para autocompletar y sugerir código, con un coste de memoria ajustado a estaciones de trabajo con RTX de gama media.
- Procesamiento de documentos extensos: la ventana de 32.768 tokens permite resumir, extraer información y responder preguntas sobre informes o contratos completos en una sola pasada.
- Servicios de chat personalizados sobre DGX Spark: el checkpoint está validado específicamente en WGX Spark con vLLM 0.35.0rc1.dev499, facilitando el despliegue on-premise de baja latencia.
- Análisis y clasificación masiva de texto en producción: el tamaño de 5,8 GB y la cuantización W4A16 permiten ejecutar varios workers por GPU sin superar los 12 GB de VRAM.
- Agentes conversacionales con memoria persistente: la combinación de contexto largo y MoE y un checkpoint liviano permite mantener historiales extensos en servidores modestos.
- Inferencia en entornos con limitaciones computacionales (edge devices o estaciones con CPU/GPU compartida) donde el BF16 original no cabría o no sería rentable.

## Benchmarks y rendimiento

| Build | Tamaño | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Mean KL |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 5,81 GB | 0,106748 | 93,83 % | 0,036230 | 95,27 % | 0,063466 | 93,97 % | 0,068815 |
| Xylolabs NVFP4 (W4A4) | 5,81 GB | 0,190012 | 91,77 % | 0,076437 | 93,17 % | 0,131580 | 91,54 % | 0,132677 |
| RTN NVFP4 (W4A16) | 5,81 GB | 0,145944 | 92,76 % | 0,057845 | 93,99 % | 0,100962 | 92,66 % | 0,101584 |
| RTN NVFP4 (W4A4) | 5,81 GB | 0,230691 | 90,94 % | 0,094270 | 92,24 % | 0,158297 | 91,09 % | 0,161086 |

| Servido en vLLM | Redondeo | Perplejidad WikiText-2 | Perplejidad Held-out |
|---|---|---:|---:|
| Xylolabs NVFP4, NVIDIA H200 | solo pesos | 19,5 | 17,7 |
| BF16, NVIDIA H200 | - | 19,2 | 17,6 |
| Xylolabs NVFP4, NVIDIA DGX Spark | pesos y activaciones | 20,0 | 18,2 |
| BF16, NVIDIA DGX Spark | - | 19,2 | 17,6 |

Los datos muestran que la variante W4A16 de Xylolabs supera a la cuantización RTN de igual tamaño en todas las métricas (Mean KL 0,0688 frente a 0,1016), y que la pérdida de perplejidad frente a BF16 es de 0,3 puntos en WikiText-2 en H200.

## Requisitos de hardware

- VRAM estimada: 5,8 GB de pesos más 0,9 GB de caché para 32K de contexto; con los buffers de vLLM, se recomienda una GPU de 12 GB.
- GPU recomendadas: NVIDIA H200 (validado), NVIDIA DGX Spark (validado con vLLM 0.35.0rc1.dev499). Compatible con GPUs Blackwell que soporten NVFP4.
- Cabe en una GPU de consumo de 12 GB; si soporta FP4 nativo, se aprovechará el formato; en GPUs sin soporte NVFP4 el rendimiento puede degradarse o no ser compatible.
- Opciones de despliegue: vLLM (`vllm serve ... --trust-remote-code --max-model-len 32768 --max-num-seqs 64 --gpu-memory-utilization 0.8`) y SGLang.
- Latencia y throughput: no disponibles.
- En H200 la perplejidad servida es de 19,5 (WikiText-2) y 17,7 (Held-out); en DGX Spark 20,0 y 18,2 respectivamente.

## Comparativa con modelos similares

| Modelo | Tamaño | Contexto | Licencia | Disponibilidad | Notas |
|---|---:|---:|---|---|---|
| Xylolabs/Ling-3.0-tiny-NVFP4 | 5,81 GB | 32K (según quickstart) | MIT | Hugging Face | Cuantización NVFP4 calibrada con OBS/GPTQ |
| inclusionAI/Ling-3.0-tiny (BF16) | no disponible | no disponible | no disponible en la información | Hugging Face | Modelo base; referencia de calidad |
| RTN NVFP4 de Ling-3.0-tiny | 5,81 GB | 32K | MIT (heredada) | no disponible | Mismo tamaño, peor fidelidad (Mean KL 0,1016 frente a 0,0688) |

No se dispone de otros modelos comparables en la misma categoría (mismo tamaño o misma tarea) dentro de la información proporcionada.

## Limitaciones y advertencias

- Los idiomas soportados no están documentados; no se garantiza un rendimiento multilingüe más allá del comportamiento del modelo base.
- La cuantización NVFP4 introduce pérdida de calidad medible: la variante W4A4 degrada más que la W4A16 (Mean KL 0,1327 frente a 0,0688).
- El modelo requiere `--trust-remote-code` en vLLM, lo que implica ejecutar código remoto del checkpoint.
- No se han publicado datos sobre sesgos, tasas de alucinación o seguridad.
- El formato NVFP4 está optimizado para GPUs Blackwell/DGX Spark; su uso en GPUs sin soporte nativo no está garantizado.
- Los parámetros totales y activos no están verificados en la ficha; no se deben inferir del tamaño de los pesos.
- La licencia MIT permite uso comercial, pero se recomienda revisar `LICENSE` y `NOTICE` del repositorio para condiciones adicionales.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Ling-3.0-tiny-NVFP4
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.0-tiny
- Guía de ejecución de Model Zoo: https://modelzoo.xylolabs.com/m/ling-3.0-tiny-nvfp4/
- vLLM: https://github.com/vllm-project/vllm
- Repositorio de herramientas Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Detalles de benchmarks: BENCHMARKS.md (en el repositorio del modelo)
- Precisión por tamaño: accuracy-by-size.csv (en el repositorio del modelo)
- Manifiesto: MANIFEST (en el repositorio del modelo)
