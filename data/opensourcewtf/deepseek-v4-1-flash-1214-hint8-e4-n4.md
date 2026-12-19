# OpensourceWTF/DeepSeek-V4.1-Flash-1214-HINT8-E4-N4

## Resumen

DeepSeek-V4.1-Flash-1214-HINT8-E4-N4 es un pack cuantizado del modelo mixture-of-experts DeepSeek-V4.1-Flash-1214 (publicado por DeepSeek), preparado por OpensourceWTF para el servidor de inferencia mlx-serve en Apple silicon. El pack reorganiza los pesos del modelo base en tres componentes: el trunk en MXFP8, los expertos enrutados en MXFP4 (sin cambios respecto a la release) y las dos tablas n-gram (Engram) de las capas 1 y 14 en un formato propio de 4 bits denominado HINT4XL, además de una copia int8 adicional del trunk para acelerar el prefill.

El pack ocupa 424,03 GB en disco (394,9 GiB), de los cuales 113,67 GB corresponden a las tablas n-gram y 310,36 GB al resto. Está pensado para ejecutarse en un Mac con M5 Ultra y 512 GB de memoria unificada mediante el plugin `nvfp4_ds41` 0.3.0 de CommunityServe. La licencia declarada es MIT y el modelo base es deepseek-ai/DeepSeek-V4.1-Flash-1214.

Su relevancia radica en que demuestra una ruta de despliegue de un MoE de gran tamaño en hardware de consumo profesional (Apple silicon) con pérdida de precisión controlada: el autor reporta una KLD media de 0,011725 frente al modelo nativo, un 95,802 % de coincidencia en top-1 y una ratio de perplejidad de 1,00165.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) con tablas n-gram (Engram) en capas 1 y 14; trunk transformer |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (contexto medido en el pico de memoria de 447,9 GB) |
| Tipos de cuantizacion | MXFP8 (trunk), MXFP4 (expertos enrutados), HINT4XL 4 bits (tablas n-gram), HINT8-RF int8 (copia adicional del trunk), BF16 (LM head) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (424,03 GB en disco; 394,9 GiB) |

## Arquitectura y entrenamiento

El modelo base es un mixture-of-experts de DeepSeek. El pack mantiene los expertos enrutados en MXFP4 con los mismos bytes que la release y el trunk en MXFP8 (codigos FP8 E4M3 con una escala potencia de dos por cada 32 valores de fila, almacenadas en `model-mxfp8-scales.safetensors`). La release original usa una escala potencia de dos por cada tile de 32 × 32, de modo que cada fila del tile hereda la escala del tile; el pack conserva los mismos valores.

Las dos tablas n-gram (Engram) de las capas 1 y 14 se almacenan en HINT4XL, un formato de fila de 4 bits con 4,625 bits por valor (56,83 GB cada una frente a unos 101,4 GB en FP8 con sus escalas). Esta es la única modificación con pérdida del pack y el autor la acepta como excepción a su regla de cambios con pérdida. Además se añade `hint8/trunk.safetensors`, una copia int8 (HINT8-RF: códigos int8 con una escala f32 por fila, 2.569.011.200 bytes de códigos y 3.952.640 bytes de escalas) de 100 matrices de pesos de las capas 0 a 19, que el plugin usa solo en prefill para pasadas de 1.024 tokens o más sobre las unidades int8 de los aceleradores neuronales de la GPU. El LM head permanece en BF16. El pack incluye también `draft-vocab.txt`, el vocabulario del drafter integrado DSpark de DeepSeek, lo que sugiere soporte de decodificación especulativa.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento de tipo MoE de gran escala (capacidades heredadas del modelo base DeepSeek-V4.1-Flash-1214).
- Prefill acelerado mediante copia int8 de las capas 0 a 19 en pasadas de 1.024 tokens o más.
- Decodificación especulativa potencial gracias al vocabulario de drafter DSpark incluido (`draft-vocab.txt`).
- Contexto de hasta 32.768 tokens en la configuración medida.
- Soporte de tool calling, agentes, visión o audio: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Inferencia local de un MoE grande en Apple silicon: el pack está diseñado para mlx-serve con el plugin `nvfp4_ds41` en un Mac con M5 Ultra y 512 GB de memoria unificada, lo que permite ejecutar un modelo que de otro modo requeriría hardware de centro de datos.
- Procesamiento de prompts largos en local: el prefill con la copia int8 alcanza 6.366,9 tok/s en prompts de unos 17.600 tokens (greedy, media de 3), un 39,2 % por encima de la release de DeepSeek en layout nativo, adecuado para tareas de resumen o análisis de documentos extensos.
- Evaluación de cuantización en investigación: el pack documenta KLD, coincidencia top-1 y ratio de perplejidad frente al modelo nativo, lo que lo convierte en una referencia reproducible para estudiar el impacto de cuantizar tablas n-gram a 4 bits.
- Desarrollo de plugins de servidores LLM: sirve como caso de prueba para el sistema de plugins de mlx-serve (CommunityServe) y para el marcador `hint8_trunk` en `config.json`.
- Despliegue con memoria contenida: con las tablas n-gram en memoria, el pico medido es de 447,9 GB a 32.768 tokens de contexto, lo que permite planificar configuraciones de memoria unificada en equipos de 512 GB.
- Benchmarking de kernels int8: la comparación entre el nivel 5 (`NVFP4_DS41_PF_INT8`) y el nivel 4 del plugin permite evaluar cuantizadores y kernels alternativos sobre las mismas cinco matrices por capa.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| KLD media (servido vs nativo) | 0,011725 | Medido en proceso con layout nativo, tablas n-gram FP8 y copia int8 creada al cargar |
| Coincidencia top-1 | 95,802 % | Misma medición |
| Ratio de perplejidad | 1,00165 | Misma medición |
| Prefill | 6.366,9 tok/s | Prompts de ~17.600 tokens, greedy, media de 3; 39,2 % sobre la release en layout nativo |
| Decode | no disponible | No comparado de forma equivalente según el autor |
| Pico de memoria | 447,9 GB | Contexto de 32.768 tokens con tablas n-gram en memoria |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 447,9 GB de pico medido a 32.768 tokens de contexto con las tablas n-gram en memoria; 424,03 GB en disco.
- GPU recomendada: Apple M5 Ultra con 512 GB de memoria unificada (configuración objetivo del plugin `nvfp4_ds41`).
- GPU de consumo: no cabe en GPUs consumer convencionales (RTX 4090, etc.) por el tamaño del pack.
- Opciones de despliegue: mlx-serve con el plugin `nvfp4_ds41` 0.3.0 (CommunityServe/plugins, commit `5feb856a`); vLLM, llama.cpp, Ollama o TGI no están documentados para este pack.
- Latencia y throughput: prefill de 6.366,9 tok/s en prompts de ~17.600 tokens; decode no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-HINT8-E4-N4 (este pack) | no disponible | 32.768 (medido) | KLD 0,011725; prefill 6.366,9 tok/s | MIT | Hugging Face, 116 descargas |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (release nativa) | no disponible | no disponible | Referencia; el pack reporta +39,2 % en prefill | no disponible | Hugging Face |
| Otras cuantizaciones del mismo modelo base | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Las tablas n-gram (Engram) se recuantizan de FP8 a HINT4XL con pérdida; el propio autor las acepta como excepción a su regla de cambios con pérdida.
- El pack está orientado exclusivamente a mlx-serve en Apple silicon; no hay soporte documentado para otros runtimes.
- El pico de memoria de 447,9 GB exige hardware de 512 GB de memoria unificada; no es viable en equipos con menos memoria.
- La comparación de decode frente a la release nativa no se realizó de forma equivalente, por lo que el rendimiento de generación no está validado.
- El recuento de parámetros del repositorio no está verificado y no debe inferirse el tamaño del modelo a partir de él.
- No hay información sobre sesgos, riesgo de alucinación, idiomas soportados ni restricciones adicionales de la licencia MIT más allá de las estándar.
- La licencia MIT se aplica al pack; deben verificarse las condiciones de la release de DeepSeek para el modelo base.

## Enlaces

- Pack en Hugging Face: https://huggingface.co/OpensourceWTF/DeepSeek-V4.1-Flash-1214-HINT8-E4-N4
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- mlx-serve: https://github.com/ddalcu/mlx-serve
- Plugin en CommunityServe/plugins (commit): https://github.com/CommunityServe/plugins/commit/5feb856afb8f3e2d0ac46a4979f69a0cd8d7ff83
- Pull request 129 del plugin: https://github.com/CommunityServe/plugins/pull/129
