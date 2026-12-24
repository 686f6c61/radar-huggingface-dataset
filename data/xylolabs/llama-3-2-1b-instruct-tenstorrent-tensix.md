# Xylolabs/Llama-3.2-1B-Instruct-Tenstorrent-Tensix

## Resumen

Llama-3.2-1B-Instruct-Tenstorrent-Tensix es una version cuantizada de meta-llama/Llama-3.2-1B-Instruct empaquetada por Xylolabs para aceleradores Tenstorrent Tensix (Blackhole y Wormhole). El modelo mantiene la arquitectura transformer autorregresiva de Llama 3.2 con Grouped-Query Attention (GQA) y embeddings compartidos, pero sustituye los pesos estandar por tiles Tensix en formato block-floating-point (BFP), con una precision distinta por carpeta.

Resuelve un problema muy concreto: ejecutar un LLM instructivo de 1.23B de parametros directamente sobre NPUs Tensix sin pasar por GPUs NVIDIA. El repositorio ofrece dos variantes: BFP4 (atencion en bfloat8_b, MLP en bfloat4_b) y BFP8 (atencion y MLP en bfloat8_b), con pesos empaquetados de 1.575 GB y 1.950 GB respectivamente. La variante BFP4 prioriza velocidad y huella de memoria (KL media de 0.07910, top-1 del 84.59% frente a la referencia), mientras que BFP8 conserva fidelidad numerica (KL media de 0.00119, top-1 del 97.86%).

Es relevante para desarrolladores que trabajan con hardware alternativo a GPUs y quieren evaluar el impacto real de la cuantizacion block-floating-point en un modelo de tamano pequeno. El proyecto es independiente y no esta afiliado a Tenstorrent.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autorregresivo Llama 3.2 con GQA y embeddings compartidos, empaquetado en tiles Tensix |
| Parametros totales | 1.23B |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 8k segun la model card de la version cuantizada de Llama 3.2 |
| Tipos de cuantizacion | Block-floating-point: bfloat4_b, bfloat8_b, bf16 en embeddings, norms y head |
| Idiomas soportados | Ingles, aleman, frances, italiano, portugues, hindi, espanol y thai oficialmente; el modelo base cubre mas idiomas |
| Licencia | Llama 3.2 Community License con Acceptable Use Policy |
| Formato de pesos | safetensors empaquetado en tiles Tensix (carpetas bfp4-packed/ y bfp8-packed/) |

Detalle de las variantes:

| Carpeta | Formatos | Tamano empaquetado (GB) | KL media | Top-1 |
|---|---|---:|---:|---:|
| bfp4-packed/ | Atencion bfloat8_b, MLP bfloat4_b; embeddings, norms y head en bf16 | 1.575 | 0.07910 | 84.59% |
| bfp8-packed/ | Atencion y MLP bfloat8_b; embeddings, norms y head en bf16 | 1.950 | 0.00119 | 97.86% |

La KL se calcula sobre 8.188 posiciones de WikiText-2 test y Wikipedia en coreano con plantilla de chat.

## Arquitectura y entrenamiento

El modelo base Llama 3.2 1B Instruct es un transformer causal autorregresivo con atencion de co-consulta agrupada (GQA), embeddings compartidos entre entrada y head de salida, y 1.23B de parametros totales. Meta lo entreno sobre una mezcla nueva de datos publicos en linea de hasta 9 billones de tokens, con corte de conocimiento en diciembre de 2023. El alineamiento se realizo con supervised fine-tuning (SFT) y RLHF.

La modificacion de Xylolabs no altera la arquitectura de red, sino la representacion numerica de los pesos. Los tensores se remuestrean en tiles Tensix con precision block-floating-point por bloque: bfloat4_b para el MLP en la variante agresiva y bfloat8_b para atencion y/o MLP en las dos carpetas. Los pesos se empaquetan especificamente para el formato de ejecucion de TT-NN y tt-metal, de modo que no son directamente cargables con transformers. El autor incluye referencias a los articulos arXiv:2204.05149 y arXiv:2405.16406, relacionados con la tecnica de cuantizacion BFP.

Un dato operativo relevante es la validacion numerica: en la variante BFP8, la prediccion greedy de 32 tokens coincide 32/32 con transformers y la PCC minima por capa es de 0.999986 sobre las placas probadas. En BFP4, el autor tambien reporta coincidencia 32/32 pero con mayor deriva acumulada, coherente con la KL media.

## Capacidades

- Generacion de texto multilingue en el modelo base, con ocho idiomas oficialmente soportados.
- Razonamiento conversacional de un turno y multiturno con plantilla de chat instructiva.
- Generacion de codigo, aunque esta limitada por el tamano de 1.23B parametros.
- Seguimiento de instrucciones (supervisado con SFT y alineado con RLHF en el modelo base).
- Recuperacion agentica y resumen de texto, segun la documentacion de Meta para la familia Llama 3.2 instruct.
- Ejecucion nativa sobre NPU Tenstorrent Tensix mediante tensix-runner y kernels TT-NN, sin GPU NVIDIA.
- Compatibilidad con decodificacion greedy y sampling sobre top-k/p; no aparece modo thinking ni vision ni audio.
- Soporte de trazas de ejecucion (--trace) y benchmark de pp512/tg128/d4096 en el runner.
- No se documenta tool calling, function calling ni orquestacion multi-agente en la model card; hay que verificar con el modelo base.

## Casos de uso

- Inferencia en NPU Tenstorrent sin GPU: cargar la carpeta bfp8-packed/ con tensix-runner sobre Blackhole o Wormhole para ejecutar un asistente de chat con 8k de contexto en hardware distinto al ecosistema CUDA.
- I+D en cuantizacion block-floating-point: comparar BFP4 frente a BFP8 sobre el mismo modelo para medir degradacion (KL media de 0.07910 frente a 0.00119) y elegir precision en funcion del caso de uso.
- Validacion de portabilidad de modelos Llama a hardware no convencional: usar la coincidencia greedy 32/32 y la PCC minima por capa (>= 0.999986) como criterio de aceptacion al integrar un nuevo acelerador.
- Generacion de texto y resumen multilingue en ingles, espanol, frances y aleman en un entorno concreto: el modelo base esta entrenado hasta 9T tokens y soporta esos idiomas de forma oficial.
- Prototipado de pipelines de chat embebidos: el tamano de 1.575 GB permite embeber el modelo en un servidor compacto con 1 NPU Blackhole a un consumo de 65.6 W.
- Experimentos de eficiencia energetica: el repositorio reporta 0.205 J/tok en BFP4 con una placa Blackhole, util para comparar coste por token frente a alternativas GPU.
- Formacion y tutoriales sobre TT-NN: los scripts de tensix-runner y las trazas permiten aislar el comportamiento de kernels Tensix con un modelo manejable de 1.23B.

## Benchmarks y rendimiento

Rendimiento reportado por el autor en Blackhole p300c (limite de placa 180 W), batch 1, decodificacion trazada sin MTP, TT-NN 0.83.0:

| Carpeta | Chips | pp512 | tg128 | d4096 | Steady | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| bfp4-packed/ | 1 | 10,724.73 | 279.54 | 239.09 | 320.48 | 65.6 | 0.205 |
| bfp4-packed/ | 2 | 19,007.13 | 382.47 | 325.38 | 427.12 | 111.9 | 0.262 |
| bfp4-packed/ | 4 | 13,003.27 | 346.24 | 289.36 | 381.37 | 181.6 | 0.476 |
| bfp8-packed/ | 1 | 13,300.56 | 243.77 | 212.08 | 264.82 | 67.5 | 0.255 |
| bfp8-packed/ | 2 | 19,729.80 | 353.80 | 300.50 | 382.60 | 125.1 | 0.327 |
| bfp8-packed/ | 4 | 18,677.63 | 350.56 | 300.34 | 381.81 | 190.6 | 0.499 |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible; las metricas anteriores son de ejecucion en NPU, no de calidad del modelo.

## Requisitos de hardware

- Inferencia nativa en Tenstorrent Blackhole y Wormhole; el repositorio reporta pruebas en una placa Blackhole p300c con limite de 180 W.
- Huella de pesos: 1.575 GB en bfp4-packed/ y 1.950 GB en bfp8-packed/, mas margen para activaciones y KV cache (contexto 8k).
- GPU NVIDIA no requerida para la ruta de inferencia oficial; no hay paquetes GGUF ni de vLLM, llama.cpp, Ollama o TGI en el repositorio.
- Despliegue con tensix-runner y kernels TT-NN; el comando de ejemplo descarga la carpeta y ejecuta un prompt de prueba.
- Consumo reportado: 65.6 W (BFP4, 1 chip) a 190.6 W (BFP8, 4 chips).
- Rendimiento observado: entre 239 y 427 tokens/s en generacion segun configuracion (tg128 y Steady).
- No se han publicado metricas de latencia de primer token ni requisitos de RAM de host mas alla del tamano de pesos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs Llama-3.2-1B-Instruct-Tenstorrent-Tensix (BFP4/BFP8) | 1.23B | 8k (version cuantizada) | bfloat4_b, bfloat8_b, bf16 | Llama 3.2 Community | NPU Tenstorrent (Blackhole, Wormhole) |
| meta-llama/Llama-3.2-1B-Instruct (original en bf16) | 1.23B | 128k | bf16 sin cuantizar | Llama 3.2 Community | GPU NVIDIA o CPU con transformers |
| Llama-3.2-1B-Instruct cuantizado en GGUF (Q4/Q8) | 1.23B | 8k/128k segun recipiente | Q4_K, Q8, etc. | Llama 3.2 Community | CPU/GPU con llama.cpp, Ollama |
| Llama-3.2-3B-Instruct | 3.21B | 128k (8k cuantizado) | bf16 original | Llama 3.2 Community | GPU NVIDIA o CPU |

La ventaja principal de esta variante es la ejecucion nativa en Tensix, con metricas de J/tok y rendimiento reportadas por el autor; la desventaja es la ausencia de formatos genericos (GGUF, safetensors compatibles con transformers) y de soporte para contextos de 128k como el modelo original.

## Limitaciones y advertencias

- La cuantizacion BFP4 degrada notablemente la fidelidad: top-1 del 84.59% frente al 97.86% de BFP8 sobre las posiciones evaluadas.
- La version cuantizada limita el contexto a 8k frente a los 128k del modelo original.
- Los pesos estan empaquetados en tiles Tensix; no se pueden cargar directamente con transformers, vLLM, llama.cpp u Ollama.
- El proyecto es independiente y no esta respaldado por Tenstorrent; la compatibilidad con versiones futuras de TT-NN o drivers de placa no esta garantizada.
- El modelo base tiene corte de conocimiento en diciembre de 2023 y no es un modelo actualizado.
- Los modelos de 1B presentan mayor riesgo de alucinacion y menor capacidad de razonamiento multi-paso que modelos mayores.
- Licencia Llama 3.2 Community License con Acceptable Use Policy; el uso comercial requiere revisar los terminos especificos (uso por encima de 700 millones de usuarios activos mensuales requiere licencia adicional de Meta) y el aviso de modificaciones en NOTICE.
- La ficha original de Meta declara el modelo como estatico y entrenado con un dataset offline; no hay version mejorada de seguridad garantizada.
- No se documenta tool calling ni function calling en esta variante; no asumir compatibilidad automatica con pipelines de agentes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Llama-3.2-1B-Instruct-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct
- Runner y codigo: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Guia en Model Zoo: https://modelzoo.xylolabs.com/m/llama-3.2-1b-instruct-tenstorrent-tensix/
- Articulo arXiv:2204.05149: https://arxiv.org/abs/2204.05149
- Articulo arXiv:2405.16406: https://arxiv.org/abs/2405.16406
