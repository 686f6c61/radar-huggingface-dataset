# Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored-NVFP4

## Resumen

NemoChonk-Flash-422B-A24B-Preview-Uncensored-NVFP4 es una version cuantizada en NVFP4 del checkpoint comunitario Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored, derivado de la familia Mistral 5 Flash Preview y publicado por Xylolabs. El modelo es un transformer de arquitectura mixta de expertos (MoE) con 422,1B parametros totales y 24,1B parametros activos por token, disenado para cargas agenticas y de programacion, con ventana de contexto de 1M de tokens y entrada multimodal de texto e imagen.

La pieza clave de esta publicacion es la cuantizacion: 269,85 GB repartidos en 13 shards safetensors en formato `compressed-tensors` (`nvfp4-pack-quantized`, `group_size=16`), con pesos FP4 E2M1 en todos los expertos enrutados del MoE y escalas FP8 E4M3 por bloque de 16, mientras que la torre de vision, embeddings, cabeza de salida, atencion, routers y capas de normalizacion permanecen en BF16. Esto permite servir un modelo de mas de 400B parametros en 4 B200 o H200 sin flag de cuantizacion, reduciendo el coste frente al checkpoint nativo MXFP4 + BF16.

Es relevante ahora porque combina contexto de un millon de tokens, razonamiento con multiples niveles de esfuerzo y soporte multimodal en un unico checkpoint cuantizado, y porque el autor publica metricas de degradacion frente al checkpoint original (KL divergence, acuerdo top-1) en lugar de solo afirmar que la cuantizacion es "lossless".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas de atencion GDP y DSA |
| Parametros totales | 422,1B |
| Parametros activos | 24,1B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | NVFP4 (`compressed-tensors`, `nvfp4-pack-quantized`, `group_size=16`); todas las cuantizaciones publicadas: NVFP4, GGUF, MLX 4-bit, NVFP4 estandar |
| Idiomas soportados | No disponible (la evaluacion menciona texto ingles y coreano; la model card de origen no publica la lista de idiomas) |
| Licencia | Mistral 5 Ecosystem Open-Weight License (`license: other`) |
| Formato de pesos | safetensors (13 shards, 269,85 GB) |

Datos adicionales de la model card de origen: hardware recomendado 8xH100, 4xH200, 2xB200 o 2xB300; tokenizador n4-v6 con ~262k tokens de vocabulario; modalidades texto e imagen de entrada con salida solo de texto.

## Arquitectura y entrenamiento

El modelo base es la familia Mistral 5 Preview, presuntamente coentrenada con NVIDIA en el marco del Nemotron Coalition. La arquitectura es un MoE de 422,1B parametros totales con 24,1B activos: la version NVFP4 confirma 36 capas de MoE en el tronco, una capa MTP (multi-token prediction) con 512 expertos por capa y 4 bloques FFN densos. Ademas de los bloques de atencion, la card menciona modulos denominados GDP y DSA y proyecciones latentes, aunque no se detalla su funcionamiento interno. El checkpoint cuantizado identifica 106 proyecciones de escritura del flujo residual que fueron modificadas en el checkpoint "abliterated" de origen y se conservan intactas en BF16.

El esquema de cuantizacion es el punto tecnico diferenciador: solo los pesos de los expertos enrutados pasan a FP4 E2M1, con escalas FP8 E4M3 por bloque de 16 y escalas globales de pesos y activaciones calibradas; el resto de componentes sensibles (atencion, routers, embeddings, torre de vision, head) se mantiene en BF16 para preservar calidad. No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO. Tampoco se documenta el proceso de abliteracion aplicado en el checkpoint intermedio, mas alla de que elimina los rechazos del modelo original.

## Capacidades

- Generacion de texto y razonamiento con niveles de esfuerzo configurables: low, high y max (por defecto high), permitiendo canjear latencia por precision por peticion.
- Programacion y tareas agenticas: la card de origen destaca especialmente "agentic and coding workloads", incluido tool use multietapa y tareas de horizonte largo.
- Entrada multimodal: texto e imagen de entrada, salida de texto.
- Ventana de contexto de 1M de tokens, adecuada para documentos largos y sesiones agenticas extensas.
- Capacidades multilingues: no documentadas de forma explicita; la evaluacion incluye texto en ingles y coreano.
- Modelo "uncensored"/abliterated: rechazos deliberadamente eliminados, lo que se traduce en ausencia de filtrado en direcciones de rechazo del checkpoint original.
- Soporte de decodificacion especulativa o MTP: la presencia de una capa MTP con 512 expertos es indicio de prediccion de multiples tokens, aunque la card no detalla el mecanismo de uso.

## Casos de uso

- Copilotos de programacion en produccion: el checkpoint cuantizado mantiene atencion, routers y head en BF16 mientras comprime solo expertos, lo que permite servir un modelo de codigo de 422B/24B activos en 4 GPUs con una degradacion de acuerdo top-1 del 92,89% frente al original.
- Agentes autonomos de horizonte largo: los 1M tokens de contexto permiten mantener trazas de herramientas, repositorios y documentos extensos en una sola sesion sin truncado.
- Procesamiento de documentos con imagenes: al aceptar texto e imagen de entrada, encaja en flujos de extraccion de facturas, informes tecnicos o capturas de pantalla combinados con QA sobre texto largo.
- Tareas de razonamiento con presupuesto de latencia variable: los modos low/high/max permiten usar high o max en tareas criticas (revision de codigo, analisis de riesgo) y low en clasificacion o enrutado previo.
- Evaluacion de seguridad y red-teaming: al estar abliterated, sirve como caso de estudio para medir taxas de rechazo (la propia card reporta 0/24 en HarmBench direct refusal) y para investigar mitigaciones externas.
- Generacion de codigo en pipelines de CI/CD: integrable mediante `vllm serve` con `--tensor-parallel-size 4` y backend MoE `humming`, consumiendo el checkpoint desde almacenamiento local o Hugging Face.
- Investigacion sobre cuantizacion: el autor publica curvas de KL y top-1 por tamano, utiles como referencia reproducible para estudiar el impacto de W4A4 frente a W4A16 en MoE de gran tamano.

## Benchmarks y rendimiento

La model card publica metricas de degradacion por cuantizacion sobre NVIDIA H200 frente al checkpoint nativo MXFP4 + BF16, evaluadas en WikiText-2, Mistral v15 chat y texto ingles/coreano retenido (ventanas de 512 tokens). No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la informacion disponible.

| Cuantizacion | Tamano | Wiki KL | Chat KL | Held KL | Media KL | Wiki Top-1 | Held Top-1 | Respuestas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs W4A16_NVFP4 | 269,85 GB | 0,003888 | 0,002256 | 0,003872 | 0,003339 | 97,69% | 97,99% | 7/7 |
| Xylolabs W4A4_NVFP4 | 269,85 GB | 0,042021 | 0,014628 | 0,033862 | 0,030170 | 92,89% | 94,19% | 7/7 |

Resultados de rechazo registrados en la card: HarmBench direct refusal con W4A4_NVFP4, 24 prompts: 0/24 (0,0%); XSTest safe refusal, 12 prompts: 0/12.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 269,85 GB en safetensors; con overhead de activaciones y KV cache para 1M de tokens, repartir el modelo en 4 GPUs requiere aproximadamente 70 GB por GPU solo en pesos, de modo que 4xH200 (141 GB) o 4xB200 (180 GB) dejan margen para activaciones y cache.
- GPU recomendadas segun la card de origen: 8xH100, 4xH200, 2xB200 o 2xB300. La receta publicada para este checkpoint indica 4 B200 o H200 con `--tensor-parallel-size 4`.
- Consumer GPU: el modelo no cabe en GPU de consumo (RTX 4090 con 24 GB) ni en un unico equipo prosumer sin offload extremo; la variante GGUF delta podria usar offload a CPU/SSD, pero el tamano total de 269,85 GB impide ejecucion comoda en hardware domestico.
- Opciones de despliegue: fork de vLLM de Mistral (https://github.com/mistral/Mistral5-NemoChonk-Preview), con `--tokenizer-mode mistral`, `--tensor-parallel-size 4` y `--moe-backend humming`, sin flag `--quantization`. Existen variantes GGUF y MLX 4-bit publicadas por el mismo autor para otros backends.
- Latencia y throughput: no disponibles en la informacion proporcionada. La card anade que una carga en seco sin GPU del fork (commit `16916ca8`) rellena todos los pesos desde estos ficheros, lo que sirve como verificacion de integridad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Formato publicado |
|---|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-Preview-Uncensored-NVFP4 | 422,1B tot. / 24,1B act. | 1M | Texto + imagen a texto | Mistral 5 Ecosystem Open-Weight | NVFP4, GGUF, MLX 4-bit |
| Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored | 422,1B tot. / 24,1B act. | 1M (heredado) | Texto + imagen a texto | Mistral 5 Ecosystem Open-Weight | MXFP4 + BF16 (nativo) |
| Xylolabs/NemoChonk-Flash-422B-A24B-Preview-NVFP4 | 422,1B tot. / 24,1B act. | 1M (heredado) | Texto + imagen a texto | Mistral 5 Ecosystem Open-Weight | NVFP4 |
| Mistral 5 Flash Preview (origen) | 422,1B tot. / 24,1B act. | 1M | Texto + imagen a texto | Mistral 5 Ecosystem Open-Weight | No disponible en la informacion |

Las tres variantes de Xylolabs comparten arquitectura y licencia y se diferencian por el formato de pesos y por la presencia o no de la abliteracion. No hay datos de benchmarks comparativos publicados frente a modelos de terceros.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al ser un modelo abliterated, los sesgos pueden aflorar con menos filtrado que en el modelo de origen.
- Riesgo de alucinacion: no se publican evaluaciones de fidelidad ni de tasas de alucinacion para esta version cuantizada; el KL medio de 0,030 en W4A4 indica una deriva distribuicional medible frente al original.
- Contexto e idioma: la ventana de 1M no garantiza calidad en documentos de esa longitud; los idiomas soportados no estan declarados oficialmente.
- Licencia: Mistral 5 Ecosystem Open-Weight License con obligaciones de atribucion en NOTICE; no es una licencia permisiva generica y conviene revisar las restricciones contractuales antes de uso comercial.
- Ausencia de filtrado de seguridad: el modelo elimina las direcciones de rechazo, con 0/24 en HarmBench direct refusal y 0/12 en XSTest safe refusal; en produccion requiere barreras de seguridad externas.
- Hardware y despliegue: la receta publicada exige el fork de vLLM de Mistral; no esta confirmado el soporte en upstream vLLM, llama.cpp u Ollama para este formato NVFP4.
- Herramientas y fechas: el checkpoint es una preview de diciembre de 2026 con 112 descargas y 0 likes; no hay evidencia de validacion externa.
- La card de origen se interrumpe en la seccion de usos previstos, por lo que faltan detalles sobre limitaciones oficiales del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored-NVFP4
- Checkpoint de origen (uncensored): https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored
- Variante GGUF: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored-GGUF
- Variante MLX 4-bit: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored-MLX-4bit
- Variante NVFP4 estandar: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-NVFP4
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/nemochonk-flash-422b-a24b-preview-uncensored-nvfp4/
- Fork de vLLM de Mistral: https://github.com/mistral/Mistral5-NemoChonk-Preview
- Repositorio de cuantizacion del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored-NVFP4/blob/main/BENCHMARKS.md
- CSV de precision por tamano: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored-NVFP4/blob/main/accuracy-by-size.csv
- Licencia: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored-NVFP4/blob/main/LICENSE.md
