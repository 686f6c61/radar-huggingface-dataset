# Xylolabs/Spark-X2.6-4B-Base-Tenstorrent-Tensix

## Resumen

Spark-X2.6-4B-Base-Tenstorrent-Tensix es una distribucion cuantizada del modelo base XHToken/Spark-X2.6-4B-Base, publicada por Xylolabs y optimizada especificamente para aceleradores Tenstorrent con arquitectura Tensix (Wormhole y Blackhole). El modelo original lo desarrolla el SparkLLM Team y esta orientado a agentes en dispositivo (on-device agents) para tareas del mundo real, segun indica la cita de la model card. Xylolabs se encarga de la conversion a formatos de coma flotante por bloques (block-floating-point, BFP) compatibles con tt-metal y ttnn.

La relevancia de esta publicacion es que no se trata de un modelo nuevo, sino de un artefacto de despliegue: pesos empaquetados en bfloat4_b (BFP4) y bfloat8_b (BFP8) para ejecutarse directamente sobre hardware Tenstorrent, con metadatos de particionado (sharding) e indices de cuantizacion por capa. Esto permite llevar un transformer de 4B parametros a aceleradores de inferencia de bajo consumo sin pasar por CUDA ni por GPUs convencionales.

El repositorio ocupa 16,4 GB e incluye dos carpetas de formato (bfp4 y bfp8), scripts de empaquetado y verificacion, y un informe de benchmarks comparativo frente a una cuantizacion Q4_K_M para llama.cpp. El modelo base es un transformer denso de aproximadamente 4B parametros con soporte de ingles y chino, licencia Apache 2.0 y un contexto cuya longitud no se detalla en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Spark-X2.6-4B-Base; codigo `configuration_spark.py` / `modeling_spark.py`) |
| Parametros totales | 4B (segun nombre del modelo base); la cita menciona "4B&1.7B", sin desglose disponible |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (bfloat4_b en MLP y atencion, resto bf16), BFP8 (bfloat8_b en MLP y atencion, resto bf16), Q4_K_M (GGUF, repo separado) |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con empaquetado tt-metal/ttnn (BFP4 y BFP8); GGUF Q4_K_M en repositorio separado |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de aproximadamente 4B parametros con atencion estandar y proyecciones q_k_v fusionadas (36 matrices `q_k_v_proj` fusionadas, segun la model card). El codigo de modelado proviene del repositorio original XHToken/Spark-X2.6-4B-Base y requiere `trust_remote_code=True`, apuntando a transformers 4.57.1. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

La innovacion tecnica de esta distribucion es la cuantizacion por bloques en formatos BFP nativos de Tenstorrent: en lugar de un escalar por tensor o por canal, se usa una mantisa compartida por bloque, lo que encaja con la unidad de computo Tensix. La model card reporta divergencia KL respecto a BF16 medida sobre 8.188 posiciones de texto en ingles y coreano: 0,03158 para BFP4 y 0,00029 para BFP8, con tamanos empaquetados de 2,798 GB y 4,685 GB respectivamente. Incluye scripts `pack_tensix.py` y `verify_grid.py` para empaquetar matrices y verificar la rejilla de cuantizacion, con opcion de round-trip contra dispositivo. Las matrices fusionadas q_k_v se almacenan en el orden de filas del modelo base pero solo caen en la rejilla BFP4 en el orden de filas del dispositivo, un detalle critico para la conversion correcta.

## Capacidades

- Generacion de texto autoregresiva (modelo base preentrenado, no ajustado para instrucciones; continua texto en lugar de seguir instrucciones).
- Razonamiento y generacion de codigo heredados del modelo base Spark-X2.6-4B-Base (sin benchmarks publicados en esta distribucion).
- Capacidades multilingues limitadas a ingles y chino segun los metadatos del modelo.
- Inferencia sobre aceleradores Tenstorrent Wormhole y Blackhole mediante tt-metal y ttnn.
- Ejecucion en transformers con `trust_remote_code=True` para validacion en CPU/GPU antes del despliegue en Tensix.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo thinking en la informacion disponible.

## Casos de uso

- Despliegue en aceleradores Tenstorrent: cargar la carpeta `bfp4/` o `bfp8/` directamente en Wormhole o Blackhole para servir generacion de texto sin GPU, aprovechando el formato BFP nativo del hardware Tensix.
- Validacion de calidad de cuantizacion: usar la divergencia KL reportada (0,03158 en BFP4, 0,00029 en BFP8) para decidir entre ambos formatos segun el presupuesto de memoria y la tolerancia a degradacion.
- Inferencia en el borde con presupuesto de memoria reducido: BFP4 ocupa 2,798 GB empaquetados, lo que permite alojar el modelo completo en DRAM de un acelerador Tensix de gama de entrada.
- Comparativa de backends: el mismo modelo esta disponible en Q4_K_M para llama.cpp (2,600 GB, KL 0,02702), lo que permite contrastar precision y rendimiento entre la ruta Tensix y la ruta CPU/GPU convencional.
- Investigacion en cuantizacion BFP: los scripts `pack_tensix.py` y `verify_grid.py` sirven como referencia reproducible para empaquetar otras matrices en la rejilla bfloat4_b/bfloat8_b.
- Generacion de texto en ingles y chino como modelo base: util para tareas de continuacion, evaluacion de perplejidad o como punto de partida para fine-tuning posterior.
- Prototipado en transformers: cargar la carpeta bfp4 con dtype bfloat16 y `device_map="auto"` para inspeccionar el comportamiento antes de mover los pesos al dispositivo Tensix.

## Benchmarks y rendimiento

| Formato | Tamano empaquetado (GB) | KL medio a BF16 | Notas |
|---|---|---|---|
| BFP4 (bfloat4_b en MLP y atencion) | 2,798 | 0,03158 | 8.188 posiciones de ingles y coreano |
| BFP8 (bfloat8_b en MLP y atencion) | 4,685 | 0,00029 | 8.188 posiciones de ingles y coreano |
| Q4_K_M (llama.cpp) | 2,600 | 0,02702 | Repositorio separado |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible; solo se reportan metricas de divergencia KL frente a BF16. La model card remite a BENCHMARKS.md para la comparativa completa, cuyo contenido no se incluye en la informacion proporcionada.

## Requisitos de hardware

- VRAM/memoria: BFP4 requiere aproximadamente 2,8 GB empaquetados; BFP8 aproximadamente 4,7 GB. La carga en transformers con dtype bfloat16 consume mas memoria que el peso empaquetado.
- Aceleradores objetivo: Tenstorrent Wormhole y Blackhole (arquitectura Tensix), mediante tt-metal y ttnn.
- GPU consumer: no se documenta soporte CUDA especifico para los pesos BFP; la ruta consumer equivalente es el repositorio GGUF Q4_K_M para llama.cpp (2,6 GB).
- Opciones de despliegue: ttnn sobre Tensix (ruta principal), transformers 4.57.1 con `trust_remote_code=True` (validacion), llama.cpp con Q4_K_M (repo separado).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Spark-X2.6-4B-Base (Tensix, esta ficha) | ~4B | no disponible | BFP4, BFP8, Q4_K_M | Apache 2.0 | Tenstorrent Wormhole/Blackhole |
| Spark-X2.6-4B-Base (original, XHToken) | ~4B | no disponible | bf16 (original) | Apache 2.0 | GPU/CPU generica |
| Spark-X2.6-4B-Base GGUF Q4_K_M (Xylolabs) | ~4B | no disponible | Q4_K_M | Apache 2.0 | CPU/GPU via llama.cpp |

No se dispone de datos de benchmarks de tareas para comparar el rendimiento frente a alternativas de la misma categoria; la unica metrica comparable es la divergencia KL frente a BF16 entre los tres formatos de cuantizacion.

## Limitaciones y advertencias

- Es un modelo base preentrenado: no sigue instrucciones ni mantiene conversacion; la plantilla de chat del repositorio base se conserva pero el modelo solo continua texto.
- Idiomas limitados a ingles y chino; el calculo de KL se hizo sobre texto en ingles y coreano, lo que no garantiza calidad en castellano.
- La cuantizacion BFP4 introduce una divergencia KL de 0,03158, notablemente superior a la de BFP8 (0,00029); evaluar el impacto en la tarea concreta antes de produccion.
- Las 36 matrices fusionadas q_k_v_proj solo caen en la rejilla BFP4 en el orden de filas del dispositivo, no en el del modelo base; un empaquetado incorrecto degrada la inferencia sin aviso evidente.
- El codigo de modelado requiere `trust_remote_code=True` y transformers 4.57.1; en transformers 5.x necesita dos parches (`_tied_weights_keys` como mapa y `create_causal_mask` con `inputs_embeds`).
- Riesgo de alucinacion y sesgos: no se documentan evaluaciones de sesgo ni de seguridad en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero los cambios de Xylolabs se detallan en NOTICE y conviene revisarlos antes de redistribuir.
- El repositorio tiene 44 descargas y 0 likes, lo que indica validacion comunitaria muy limitada.

## Enlaces

- Hugging Face (esta distribucion): https://huggingface.co/Xylolabs/Spark-X2.6-4B-Base-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/XHToken/Spark-X2.6-4B-Base
- Version GGUF Q4_K_M: https://huggingface.co/Xylolabs/Spark-X2.6-4B-Base-GGUF
- Codigo de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Informe de benchmarks: BENCHMARKS.md dentro del repositorio de Hugging Face
