# neural-nova/Qwen3-235B-A22B-Instruct-2507-optimized

## Resumen

El repositorio `neural-nova/Qwen3-235B-A22B-Instruct-2507-optimized` no contiene un modelo de lenguaje nuevo, sino una receta de despliegue y un conjunto de scripts para servir Qwen3-235B-A22B con vLLM v0.21.0. El modelo subyacente es un transformer causal de tipo mezcla de expertos (MoE) disperso desarrollado por Alibaba Qwen, con 235 mil millones de parametros totales y 22 mil millones activos por token. La relevancia de este repositorio reside en que documenta y automatiza una configuracion de inferencia afinada sobre 8 GPU NVIDIA H100 de 80 GB en un solo nodo, con metricas reproducibles.

El autor, `neural-nova`, publica bajo licencia Apache 2.0 un Dockerfile, un script de arranque (`launch_server.sh`) y un script de reproduccion de benchmarks (`run_benchmark.sh`) que comparan una configuracion base con una optimizada. Las optimizaciones incluyen limitar `--max-num-batched-tokens` a 8192, elevar `--max-num-seqs` a 512, activar chunked prefill y prefix caching, y usar el backend Triton para las capas MoE. Segun la model card, estas mejoras casi duplican el throughput de peticiones y multiplican por 2,4 el throughput de tokens de salida.

Es importante subrayar que el repositorio no aloja pesos: `vllm serve` descarga los pesos directamente desde `Qwen/Qwen3-235B-A22B` en el primer arranque. Por tanto, las capacidades, limitaciones y comportamiento del modelo son las del modelo base de Qwen, y esta ficha debe leerse como una ficha del modelo base con las particularidades de despliegue que anade esta receta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal MoE disperso (sparse MoE causal LM) |
| Parametros totales | 235B |
| Parametros activos | 22B por token |
| Longitud de contexto | 32.768 tokens nativos; 131.072 con YaRN |
| Tipos de cuantizacion | BF16 (unica precision documentada en la receta); otras no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible en el repositorio (los pesos se descargan del repo upstream; la receta usa BF16) |
| Expertos | 128 en total, 8 activos por token |
| Capas | 94 |
| Dimension oculta | 4.096 |
| Cabezas de atencion | 64 query / 4 KV (GQA) |
| Hardware de referencia | 8x NVIDIA H100-80GB, nodo unico |
| Version de vLLM | v0.21.0 (imagen `vllm/vllm-openai:v0.21.0`) |
| Paralelismo | Tensor-parallel 8, ejecutor distribuido `mp` |

## Arquitectura y entrenamiento

El modelo base es un transformer causal con mezcla de expertos dispersa: 128 expertos por capa con activacion de 8 por token, lo que da 22B parametros activos sobre un total de 235B. Emplea atencion con grouped-query attention (64 cabezas de query y 4 de clave/valor), 94 capas y una dimension oculta de 4.096. La ventana de contexto nativa es de 32.768 tokens, extensible a 131.072 mediante YaRN.

La model card de este repositorio no aporta informacion sobre el entrenamiento del modelo base: no detalla el volumen de tokens, la composicion del dataset ni si hubo etapas de RLHF o DPO. Tampoco describe innovaciones de decodificacion especulativa ni mecanismos de atencion lineal. Lo que si documenta es la configuracion de servicio: chunked prefill, prefix caching, backend Triton para MoE, ejecutor distribuido `mp` y variables de entorno `VLLM_WORKER_MULTIPROC_METHOD=spawn` y `CUDA_DEVICE_MAX_CONNECTIONS=1`.

## Capacidades

- Generacion de texto y razonamiento general, heredados del modelo base Qwen3-235B-A22B.
- Generacion de codigo y matematicas (capacidades del modelo base; no se aportan benchmarks en esta receta).
- Servicio compatible con la API OpenAI a traves de vLLM (`/v1/completions`, endpoint de salud `/health`).
- Soporte de batching profundo: hasta 512 secuencias concurrentes en la configuracion optimizada.
- Prefix caching y chunked prefill, utiles para cargas con prefijos repetidos o prompts largos.
- Tool calling, agentes, vision o modo thinking: no disponible en la informacion proporcionada para esta receta.

## Casos de uso

- Servicio de inferencia a gran escala en un nodo de 8x H100: la receta optimizada alcanza 6,98 req/s y 1.812 tokens de salida por segundo con prompts de 2.048 tokens de entrada y 256 de salida, adecuada para backends de chat o generacion masiva.
- Despliegue reproducible en produccion: el Dockerfile y `launch_server.sh` permiten levantar el servidor con flags identicos en cada entorno, reduciendo la deriva de configuracion entre clusters.
- Evaluacion comparativa de configuraciones de vLLM: `run_benchmark.sh both` arranca servidor base y optimizado, ejecuta 1.000 prompts cada uno y emite la tabla comparativa, util para validar cambios de flags antes de desplegarlos.
- Aplicaciones con prefijos compartidos: la prefix caching activada reduce el coste de prefill en escenarios con system prompts largos o plantillas repetidas.
- Cargas con alta concurrencia: `--max-num-seqs 512` y tasa de peticiones ilimitada permiten saturar el nodo y medir el punto de saturacion real del hardware.
- Integracion con clientes compatibles con OpenAI: al exponer la API de vLLM, herramientas existentes (SDKs, gateways, frameworks de agentes) pueden apuntar al endpoint sin cambios de codigo.
- Reproduccion de resultados en investigacion: los JSON de benchmark y los logs de arranque quedan en `/workspace` y pueden extraerse con `docker cp` para auditoria.

## Benchmarks y rendimiento

Resultados medidos sobre 8x H100-80GB con vLLM v0.21.0, dataset sintetico `random` (ratio 0.8), entrada 409-3.686 tokens (nominal 2.048), salida 51-460 tokens (nominal 256), 1.000 prompts medidos y 10 de calentamiento, tasa de peticiones ilimitada y concurrencia maxima de 512.

| Metrica | Baseline | Optimizado |
|---|---|---|
| Throughput de peticiones (req/s) | 2,92 | 6,98 |
| Tokens de salida por segundo | 759,0 | 1.812,0 |
| TTFT medio (ms) | 4.304,4 | 3.786,8 |
| TTFT p99 (ms) | 16.379,8 | 105.526,9 |
| TPOT medio (ms) | 146,3 | 53,9 |
| TPOT p99 (ms) | 195,1 | 72,6 |
| ITL medio (ms) | 144,3 | no disponible (truncado en la model card) |

La mejora en throughput y en TPOT es sustancial, pero la cola de TTFT p99 empeora drasticamente en la configuracion optimizada (de 16,4 s a 105,5 s), un efecto esperable al aumentar el batching y reducir el presupuesto de tokens por lote. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: la receta esta dimensionada para 8x H100-80GB (640 GB agregados) con `--gpu-memory-utilization 0.90`. Con 235B parametros en BF16, el modelo no cabe en una sola GPU de consumo.
- GPU recomendadas: 8x H100-80GB en un nodo unico con tensor-parallel 8; no se documentan alternativas como A100 o H200.
- GPU de consumo: no cabe en RTX 4090 ni en configuraciones consumer; se requeriria cuantizacion agresiva no documentada en esta receta.
- Opciones de despliegue: vLLM v0.21.0 sobre la imagen `vllm/vllm-openai:v0.21.0`, con ejecutor `mp`, backend MoE Triton, chunked prefill y prefix caching. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: con la configuracion optimizada, TTFT medio de 3,79 s, TPOT medio de 53,9 ms y 1.812 tokens de salida por segundo a concurrencia 512.
- Primer arranque: la carga inicial puede tardar varios minutos porque los pesos se descargan y se cargan en memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3-235B-A22B (esta receta) | 235B | 22B | 32.768 / 131.072 con YaRN | Apache 2.0 | Receta de servicio vLLM con benchmarks reproducibles |
| Qwen3-235B-A22B (upstream) | 235B | 22B | 32.768 / 131.072 con YaRN | Apache 2.0 | Pesos originales; mismas capacidades, sin receta de optimizacion |
| Alternativas de tamano similar | no disponible | no disponible | no disponible | no disponible | No se aportan datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- El repositorio no contiene pesos: depende de la disponibilidad y de la licencia del repositorio upstream `Qwen/Qwen3-235B-A22B`.
- La model card incluye un TODO sin resolver sobre anadir el valor de licencia del modelo upstream al frontmatter; conviene verificar la licencia efectiva de los pesos antes de uso comercial.
- La configuracion optimizada degrada severamente la cola de latencia: TTFT p99 pasa de 16,4 s a 105,5 s, lo que puede ser inaceptable en aplicaciones interactivas sensibles a la cola.
- Los benchmarks usan un dataset sintetico `random`, no prompts reales; los numeros pueden no trasladarse a cargas de produccion con distribuciones de longitud distintas.
- No se documentan sesgos, tasas de alucinacion ni evaluaciones de calidad del modelo base en esta receta.
- Idiomas soportados: no disponible en la informacion proporcionada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no hay validacion externa de los resultados.
- La receta esta ligada a vLLM v0.21.0 y a 8x H100; cambios de version o de hardware pueden invalidar los resultados.

## Enlaces

- Repositorio del modelo: https://huggingface.co/neural-nova/Qwen3-235B-A22B-Instruct-2507-optimized
- Modelo base: https://huggingface.co/Qwen/Qwen3-235B-A22B
- Imagen base de vLLM: `vllm/vllm-openai:v0.21.0` (referenciada en la model card; sin URL directa en la informacion proporcionada)
- Papers, blogs, repos y demos adicionales: no disponible en la informacion proporcionada.
