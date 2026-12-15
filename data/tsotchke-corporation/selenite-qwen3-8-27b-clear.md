# Tsotchke-Corporation/Selenite-Qwen3.8-27B-Clear

## Resumen

Selenite-Qwen3.8-27B-Clear es un checkpoint derivado de Qwen/Qwen3.8-27B (27.781.427.952 parametros) publicado por Tsotchke Corporation. No modifica los pesos del modelo base: aplica un codec de compresion sin perdida denominado GeoRefine Context v2 que almacena el checkpoint completo en tramas BCTX y PPCX, reduciendo el almacenamiento de 55,586 GB a 36,314 GB (ratio 1,530696x) con restauracion bit a bit identica de los 18 shards safetensors y 13 assets originales, incluidos pesos de lenguaje, torre de vision, pesos de prediccion multi-token (MTP), configuracion y tokenizer.

El modelo conserva las capacidades del base: multimodalidad image-text-to-text, razonamiento, generacion de codigo y uso agentico, con soporte para ingles, chino y multilingue. Su relevancia practica esta en el ahorro de almacenamiento (unos 19 GB menos por copia) y en las ganancias medidas de throughput con el runtime CUDA propio en Linux, aunque exige un runtime especifico y no es cargable con `transformers.from_pretrained` estandar.

La liberacion esta cualificada solo para Linux x86-64 con CUDA; Windows y macOS Metal no estan cualificados. La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con torre de vision y pesos MTP; arquitectura interna del base no detallada en la informacion disponible |
| Parametros totales | 27.781.427.952 |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible como spec del modelo; las pruebas del runtime usaron limite de 1.024 tokens |
| Tipos de cuantizacion | No disponible; el checkpoint se almacena en BF16 sin cuantizacion de pesos (compresion sin perdida) |
| Idiomas soportados | Ingles (en), chino (zh), multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | Codec propietario `bitexact-predictive-context-package-v1` (tramas BCTX/PPCX); restaurable a safetensors BF16 bit-exactos |

Datos adicionales: tamano del repo en Hugging Face 46,3 GB; almacenamiento del paquete 36.314.261.945 bytes frente a 55.586.113.293 bytes de la referencia padre; pipeline `image-text-to-text`; libreria declarada `transformers`.

## Arquitectura y entrenamiento

El modelo no introduce entrenamiento nuevo: es un checkpoint cuantizado/empaquetado del base Qwen/Qwen3.8-27B (revision `1d4bf0f2ff6012fd82039f2fa52739d0dd7c60c0`). La innovacion tecnica es el codec GeoRefine Context v2, que combina tramas de pesos BCTX con tramas predictivas PPCX condicionadas por referencia. Cada componente del checkpoint upstream se conserva verbatim y se restaura de forma identica bit a bit: 18 shards safetensors y 13 assets, con cero cuantizacion de pesos, cero poda y cero ablacion.

El runtime asociado, `georefine-context-fast-runtime==0.1.1+cu129`, usa kernels CUDA TBE21-v2 y un servidor por lotes (`glc_serve.context_batch_server`). En las mediciones se empleo MTP natural con `spec_k=1` y confirmacion solo de KV, frente a `spec_k=0` en la referencia BF16 densa; por tanto, las mejoras de rendimiento publicadas cubren la ruta combinada de codec, runtime, batching y MTP, no un ahorro aislado del codec. Los datos de entrenamiento del base (tokens, composicion, RLHF/DPO) no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional y razonamiento, segun las etiquetas del modelo (`conversational`, `reasoning`).
- Generacion de codigo (`coding`) y uso agentico (`agentic`).
- Capacidades multimodales image-text-to-text con torre de vision incluida en el paquete.
- Prediccion multi-token (MTP) integrada en los pesos, utilizada por el runtime para decodificacion especulativa.
- Soporte multilingue con enfasis en ingles y chino.
- Compatibilidad declarada con endpoints y con vLLM, MLX y llama.cpp en etiquetas; no obstante, la carga directa requiere el decodificador incluido o el runtime Linux CUDA emparejado.
- No se documentan en la informacion disponible capacidades de audio, tool calling explicito ni modo de razonamiento con etiquetas think.

## Casos de uso

- Despliegue de inferencia multimodal en produccion sobre Linux CUDA: el paquete se sirve directamente con `glc_serve.context_batch_server`, que en las pruebas alcanzo 787,17 tokens/s agregados con 64 usuarios y 855,49 tokens/s con 128 usuarios en una RTX PRO 6000 Blackwell de 96 GB.
- Reduccion de costes de almacenamiento y distribucion de checkpoints: el ratio 1,530696x ahorra unos 19,27 GB por copia frente al padre BF16, util en registros internos, pipelines de CI o nodos con disco limitado.
- Servicio conversacional multiusuario con batching: el runtime por lotes y el MTP permiten atender 64-128 usuarios concurrentes con tasas por peticion de 14,61 y 8,72 tokens/s respectivamente en la configuracion medida.
- Analisis de imagen y texto combinados: al conservar la torre de vision, el modelo puede usarse en tareas image-text-to-text como descripcion de imagenes o extraccion de informacion de documentos visuales.
- Asistencia de codigo y tareas agenticas: las etiquetas `coding` y `agentic` lo hacen adecuado para asistentes de programacion y flujos multi-paso, siempre que se sirva con el runtime cualificado.
- Evaluacion de compresion sin perdida en investigacion: el paquete incluye verificacion de exactitud (768 comparaciones identicas en la prueba Blackwell y 512/512 filas identicas en A100), lo que permite validar pipelines de compresion bit-exacta.
- Despliegue en entornos con GPU de 40 GB: la evidencia en A100-SXM4-40GB muestra que el modelo completo cabe con un pico de proceso de 40,13 GB, aunque con throughput agregado de 15,76 tokens/s y arranque externo de unos 907 s.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las unicas mediciones son de rendimiento y exactitud del runtime en Linux CUDA:

| Medicion | Resultado | Ambito |
|---|---|---|
| Referencia padre / paquete | 55.586.113.293 / 36.314.261.945 bytes; 1,530696x | Inventarios completos con metadatos |
| Carga util de tensores / paquete | 55.562.855.904 / 36.314.261.945 bytes; 1,530056x | Numerador de carga util de tensores |
| Restauracion del checkpoint original | 18 shards y 13 assets coincidentes | Restauracion sin perdida |
| Decodificacion por lotes vs BF16, 64 usuarios | 1,2106x; 14,6145 vs 12,0724 tokens/s | Tasa media por peticion |
| Decodificacion por lotes vs BF16, 128 usuarios | 1,4197x; 8,7160 vs 6,1393 tokens/s | Tasa media por peticion |
| Throughput extremo a extremo vs BF16, 64 usuarios | 1,2333x; 787,1734 vs 638,2456 tokens/s | Ventana completa de cliente |
| Throughput extremo a extremo vs BF16, 128 usuarios | 1,3412x; 855,4938 vs 637,8640 tokens/s | Ventana completa de cliente |
| Exactitud en el mismo runtime | 768 comparaciones identicas | Token/logit registrados en Blackwell |
| TTFT p99 | 2,4738 s a 64 usuarios; 5,7606 s a 128 usuarios | Marco Blackwell |
| Pico GPU del proceso completo | 93.306.486.784 bytes | Incluye proceso de servicio y asignaciones |
| Pico RSS de host | 67.127.918.592 bytes | Marco Blackwell |
| Componente CUDA TBE21 en Blackwell | 462 casos de matriz y una decodificacion BF16 completa; cero discrepancias | Resultado de componente separado |
| A100-SXM4-40GB, modelo completo | 512/512 filas identicas; 15,7556 tokens/s agregados; 17,9645 tokens/s de decodificacion por peticion; TTFT p99 0,6212 s; pico GPU 40.133.197.824 bytes | Ocho peticiones, una GPU visible |
| Arranque externo en A100 | 906,861 s / 908,570 s en dos etapas | Supera el limite original de 600 s |

La prueba en Blackwell uso 48 vCPU, 180 GiB de RAM nominal, 1.024 tokens de contexto y 64 tokens de salida, con prompts de unos 68 tokens y tres peticiones secuenciales por worker tras el calentamiento (192 peticiones a 64 usuarios y 384 a 128).

## Requisitos de hardware

- VRAM estimada: el pico de proceso medido fue de 93,31 GB en RTX PRO 6000 Blackwell de 96 GB y de 40,13 GB en A100-SXM4-40GB; el almacenamiento comprimido en disco es de 36,31 GB.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell 96 GB (configuracion medida) y A100-SXM4-40GB (evidencia de worker residente).
- GPU de consumo: no hay evidencia publicada de ejecucion en GPU consumer; el paquete esta cualificado solo para Linux x86-64/CUDA.
- Despliegue: runtime `georefine-context-fast-runtime==0.1.1+cu129` con `glc_serve.context_batch_server` y kernels TBE21-v2; las etiquetas mencionan vLLM, MLX y llama.cpp, pero no hay mediciones que los cualifiquen.
- Latencia y throughput: TTFT p99 de 2,47 s (64 usuarios) y 5,76 s (128 usuarios) en Blackwell; 0,62 s en A100 con una peticion por worker. Throughput agregado de 787,17 y 855,49 tokens/s en Blackwell y 15,76 tokens/s en A100.
- Host: la prueba Blackwell uso 180 GiB de RAM nominal y 67,13 GB de pico RSS; la prueba A100 uso una VM de dos GPU con 170 GiB de RAM de host.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Selenite-Qwen3.8-27B-Clear | 27.781.427.952 | No disponible (pruebas a 1.024 tokens) | 1,21-1,42x en decodificacion frente a BF16 con el runtime propio; calidad sin datos | Apache-2.0 | Hugging Face, 43 descargas, 2 likes; requiere runtime Linux CUDA |
| Qwen/Qwen3.8-27B (padre) | 27.781.427.952 | No disponible | Referencia BF16 de las comparaciones del runtime | Apache-2.0 | Hugging Face (modelo base) |
| Alternativas de ~27B de otros autores | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparacion documentada es contra el propio modelo base en BF16; no hay datos de benchmarks de calidad ni de modelos de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- El checkpoint no se carga con `transformers.from_pretrained` estandar: hay que restaurar el BF16 bit-exacto con el decodificador incluido o servir con el runtime Linux CUDA emparejado.
- Cualificacion limitada a Linux x86-64/CUDA; Windows y macOS Metal no estan cualificados.
- Las ganancias de velocidad publicadas cubren la ruta combinada de codec, runtime, batching y MTP, no un ahorro aislado del codec, y no constituyen una comparacion independiente frente al runtime del padre en Hugging Face.
- El pico de memoria GPU del proceso (93,31 GB) no equivale al ratio de compresion de pesos almacenados; no debe usarse como estimacion de VRAM para configuraciones distintas.
- El arranque externo en A100 (unos 907 s) supera el limite original de 600 s, lo que puede ser problematica en entornos con timeouts de inicio.
- Las pruebas de rendimiento usaron un limite de contexto de 1.024 tokens y 64 tokens de salida; no hay datos de comportamiento con contextos largos.
- No hay benchmarks de calidad publicados; el riesgo de alucinacion y los sesgos heredados del modelo base no estan cuantificados en la informacion disponible.
- El soporte multilingue declarado se centra en ingles y chino; no hay evaluacion de otros idiomas.
- La licencia Apache-2.0 permite uso comercial, pero exige preservar la licencia y los avisos del modelo upstream.
- La adopcion es muy baja (43 descargas, 2 likes) y el modelo se creo en octubre de 2026, por lo que la evidencia de produccion es escasa.

## Enlaces

- Hugging Face: https://huggingface.co/Tsotchke-Corporation/Selenite-Qwen3.8-27B-Clear
- Repositorio GeoRefine (runtime): https://github.com/Tsotchke-Corporation/GeoRefine/tree/main/context-runtime
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
