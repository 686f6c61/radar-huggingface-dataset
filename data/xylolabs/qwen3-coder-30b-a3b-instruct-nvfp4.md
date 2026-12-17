# Xylolabs/Qwen3-Coder-30B-A3B-Instruct-NVFP4

## Resumen

Xylolabs/Qwen3-Coder-30B-A3B-Instruct-NVFP4 es una cuantizacion weight-only en formato NVFP4 (W4A16) del modelo Qwen/Qwen3-Coder-30B-A3B-Instruct, un modelo MoE orientado a generacion de codigo. El trabajo lo publica Xylolabs y se distribuye en safetensors en formato NVIDIA ModelOpt, pensado para servirse con vLLM sobre GPUs NVIDIA Blackwell o Hopper.

La cuantizacion reduce el peso de 61,067 GB en BF16 a 18,094 GB repartidos en 4 shards, manteniendo en BF16 exacto los embeddings, las normalizaciones, los 48 routers MoE y la cabeza de salida `lm_head`. Las 18.624 proyecciones de atencion y de expertos MoE de las 48 capas se cuantizan a FP4 E2M1 con escalas de grupo de 16 en E4M3.

Su relevancia radica en que permite desplegar un modelo de codigo de 30B totales con solo unos 3B activos por token en un espacio de memoria mucho menor que el BF16, con una perdida de calidad medida inferior a la de una cuantizacion GGUF Q4_K_M de tamano similar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 MoE (transformer con mezcla de expertos), 48 capas |
| Parametros totales | 30B (segun nombre del modelo base); recuento sin verificar |
| Parametros activos | 3B (segun nombre del modelo base); recuento sin verificar |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 weight-only W4A16 (FP4 E2M1 con escalas E4M3 de grupo 16); embeddings, norms, routers y lm_head en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (NVIDIA ModelOpt), 4 shards, 18,094 GB |

## Arquitectura y entrenamiento

El modelo base es Qwen3-Coder-30B-A3B-Instruct, un transformer con mezcla de expertos (MoE) de 48 capas. Esta publicacion no entrena el modelo: aplica una cuantizacion post-entrenamiento weight-only en NVFP4 (W4A16) con NVIDIA ModelOpt. Las 18.624 proyecciones de atencion y de expertos MoE se convierten a FP4 E2M1 con escalas de grupo de 16 en E4M3, mientras que los embeddings, las normalizaciones, los 48 routers MoE y `lm_head` permanecen en BF16 sin perdida.

El resultado ocupa 18,094 GB en 4 shards frente a 61,067 GB en BF16. La evaluacion de fidelidad se realizo en una NVIDIA H200 tomando como referencia PyTorch BF16, con metricas de divergencia KL sobre WikiText-2, chat y texto reservado, ademas de acierto Top-1 y una bateria de 33 items. No se dispone de detalles sobre los datos de entrenamiento del modelo base ni sobre procesos de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto y codigo, segun la especializacion declarada del modelo base (Qwen3-Coder).
- Razonamiento y resolucion de problemas de programacion, heredados del modelo base.
- Conversacion multi-turno (tag `conversational`).
- Cuantizacion compatible con endpoints de inferencia (`endpoints_compatible`).
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Autocompletado y generacion de codigo en IDE: el modelo puede servir peticiones de completado gracias a su arquitectura MoE de 3B activos por token, que reduce el coste computacional por token frente a un denso de 30B.
- Asistente de programacion en produccion: al servirse con vLLM (`--quantization modelopt`) sobre GPUs Hopper o Blackwell, permite atender multiples peticiones concurrentes con un peso de 18 GB, lo que libera VRAM para cache KV y batching.
- Revision y refactorizacion de codigo en pipelines CI/CD: la cuantizacion W4A16 mantiene una fidelidad alta (KL medio 0,027843 frente a BF16) y un acierto Top-1 del 94,10 %, suficiente para tareas de analisis estatico asistido por LLM.
- Generacion de tests y documentacion tecnica: el modelo base esta orientado a codigo y la variante cuantizada conserva 32 de 33 items en la evaluacion de 33 items.
- Despliegue en entornos con VRAM limitada: con 18 GB de pesos, el modelo cabe en GPUs de 24 GB o superiores para inferencia con poca concurrencia, algo inviable en BF16 (61 GB).
- Evaluacion y benchmarking de tecnicas de cuantizacion: la publicacion incluye metricas KL y comparativas con GGUF Q4_K_M, lo que la hace util como referencia para estudios de compresion de modelos MoE.
- Servicio de chat tecnico especializado: el tag `conversational` y la naturaleza del modelo base permiten usarlo como asistente de consultas de programacion en entornos internos.

## Benchmarks y rendimiento

Metricas de fidelidad frente a la referencia PyTorch BF16 en NVIDIA H200:

| Cuantizacion | Precision | Tamano (GB) | Wiki KL | Chat KL | Held KL | Mean KL | Top-1 | 33-item |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 | W4A16 | 18,094 | 0,024198 | 0,031244 | 0,028085 | 0,027843 | 94,10 % | 32/33 |
| Stock llama.cpp Q4_K_M | GGUF | 18,557 | 0,028340 | 0,036210 | 0,029940 | 0,031497 | 93,48 % | 32/33 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 18,094 GB solo para pesos; hay que anadir cache KV y overhead de runtime, por lo que se recomienda al menos 24 GB para concurrencia baja.
- GPU recomendadas: NVIDIA Blackwell o Hopper, segun la model card (por ejemplo H100, H200, B200); la evaluacion se realizo en H200.
- Cabe en GPU consumer: no disponible de forma explicita; por tamano de pesos encajaria en GPUs de 24 GB o mas, pero el soporte NVFP4 en consumer no se detalla en la informacion proporcionada.
- Opciones de despliegue: vLLM con `--quantization modelopt` (soporte indicado en la model card); llama.cpp, Ollama o TGI no se mencionan como compatibles con este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Formato |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-Coder-30B-A3B-Instruct-NVFP4 | 30B totales / 3B activos (sin verificar) | no disponible | Mean KL 0,027843; Top-1 94,10 % | Apache 2.0 | safetensors NVFP4, 18,094 GB |
| Qwen/Qwen3-Coder-30B-A3B-Instruct (BF16) | 30B totales / 3B activos (sin verificar) | no disponible | Referencia BF16 | Apache 2.0 | safetensors BF16, 61,067 GB |
| GGUF Q4_K_M del mismo base | 30B totales / 3B activos (sin verificar) | no disponible | Mean KL 0,031497; Top-1 93,48 % | Apache 2.0 (heredada) | GGUF, 18,557 GB |

La variante NVFP4 obtiene un KL medio ligeramente inferior al GGUF Q4_K_M (0,027843 frente a 0,031497) con un tamano tambien algo menor (18,094 GB frente a 18,557 GB), a cambio de requerir hardware y runtime compatibles con ModelOpt/vLLM.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no evaluado en la informacion disponible; como todo LLM de codigo, puede generar APIs o fragmentos inexistentes.
- Limitaciones de contexto o idioma: no se detalla la longitud de contexto ni los idiomas soportados.
- Restricciones de licencia: Apache 2.0, permisiva para uso comercial; se recomienda revisar LICENSE, NOTICE y MANIFEST del repositorio.
- Compatibilidad de hardware restringida: el formato NVFP4 con ModelOpt requiere GPUs NVIDIA Blackwell o Hopper y vLLM con `--quantization modelopt`; no es portable a runtimes habituales de cuantizacion como llama.cpp u Ollama.
- El recuento de parametros no esta verificado; el tamano de pesos y la VRAM no deben inferirse del identificador del modelo.
- La cuantizacion introduce divergencia respecto a BF16 (Mean KL 0,027843), lo que puede afectar a tareas sensibles a precision numerica.
- Repositorio con pocas descargas (103) y 0 likes en el momento de la consulta; conviene validar su reproducibilidad antes de usarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-Coder-30B-A3B-Instruct-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-Coder-30B-A3B-Instruct
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md y accuracy-by-size.csv: referenciados en la model card dentro del repositorio de Hugging Face.
