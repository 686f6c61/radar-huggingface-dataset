# zsample1/Hy4.1-flash-NVFP4-Hyperflare-GB10

## Resumen

Hy4.1-flash-NVFP4-Hyperflare-GB10 es una receta de despliegue y un conjunto de artefactos de inferencia (no un modelo entrenado desde cero) publicados por zsample1 sobre el checkpoint cuantizado `RadixArk/Hy4.1-flash-NVFP4`, derivado a su vez de `tencent/Hy4.1-flash`. El paquete incluye un parche de 25 ficheros que implementa el modulo `hyperflare_recipes/recipes/hy41/` para el runtime NVIDIA Hyperflare (`flare v0.7.11`), un sidecar de steering de rechazo en safetensors y resultados de benchmarks ejecutados en hardware NVIDIA DGX Spark GB10 (`sm_121`).

El modelo base es un transformer hibrido de 42 capas que combina 12 capas DSA (atención dispersa) y 30 capas SWA (atención de ventana deslizante) con sinks aprendibles, un bloque LatentMoE NVFP4 de 512 expertos con `top_k=16`, un modulo Engram de 4 capas y 118 GiB en BF16 con codificacion `EOS_XOR_MODULO`, y un drafter especulativo DFly2.1 integrado con `block_size=8`. La receta anade steering de activaciones en vivo por peticion (`core_parameters.steering_scale` en `[0.0, 1.0]`) mediante un sidecar de 678 KB con SVD de rango 2 sobre 28 capas (10..37), sin recuantizar el checkpoint ni recargar el servidor.

Su relevancia es de infraestructura: demuestra un despliegue "Day-0" funcional sobre GB10 sin modificar el motor Rust, con mejoras medidas de hasta 2,64x en decodificacion (TP=2 con Engram cacheado en RAM) y 26,1x en latencia de gather de Engram respecto a NVMe. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamano declarado del repo es 0.0 GB, ya que los pesos base no se alojan aqui y deben exportarse localmente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: 42 capas (12 DSA + 30 SWA con sinks aprendibles), LatentMoE NVFP4 de 512 expertos, 4-stream FP32 iHC, modulo Engram de 4 capas |
| Parametros totales | no disponible |
| Parametros activos | no disponible (MoE con 512 expertos y `top_k=16`) |
| Longitud de contexto | 1M tokens (capacidad de KV cache medida: 3.714.560 tokens en TP=1; 1.815.808 tokens en TP=2 con C=8) |
| Tipos de cuantizacion | NVFP4 (checkpoint base); Engram en BF16 (118 GiB); sidecar de steering en safetensors de 678 KB |
| Idiomas soportados | no disponible |
| Licencia | mitnc-1.0 (MIT + NO CLAUDE), declarada como `other` en metadatos |
| Formato de pesos | safetensors (sidecar de steering); pesos base exportados mediante `ignition export` desde `RadixArk/Hy4.1-flash-NVFP4` |

## Arquitectura y entrenamiento

La arquitectura del modelo base combina atencion dispersa (DSA) en 12 capas con atencion de ventana deslizante (SWA) en 30 capas, estas ultimas con sinks aprendibles para estabilizar la atencion sobre contextos largos. El bloque de mezcla de expertos es un LatentMoE cuantizado en NVFP4 con 512 expertos y `top_k=16`, lo que reduce el coste de memoria frente a un MoE en BF16. El modulo Engram, de 4 capas y 118 GiB en BF16, actua como memoria externa con codificacion `EOS_XOR_MODULO` y puede residir en disco, en RAM o en cache caliente. El estado interno se propaga mediante 4 streams en FP32 (iHC).

El paquete aportado no entrena pesos nuevos: es una receta de inferencia. Incluye un drafter especulativo DFly2.1 con `block_size=8` que no consume paginas KV adicionales, y un sidecar de steering de rechazo (`hy41-refusal-steering.safetensors`) construido con `flare-runtime-steering-v2` mediante SVD de rango 2 sobre las capas 10 a 37. El steering se aplica en vivo por peticion con `core_parameters.steering_scale`; con valor `0.0` la salida es bit-identica a los pesos originales. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto con contexto de hasta 1M tokens (capacidad de KV cache verificada en benchmarks).
- Razonamiento y matematicas: los benchmarks reportan velocidades especificas para cargas de math (54,2 tok/s) y reasoning (55,3 tok/s) en TP=2.
- Generacion de codigo: carga de coding medida en 35,69 tok/s en TP=1 con DFly2.1 + steering.
- Decodificacion especulativa integrada (DFly2.1, `block_size=8`, hasta 7 tokens de draft) con tasas de aceptacion por profundidad de 69,5% a 17,5% y 3,87 tokens por ronda.
- Steering de activaciones en vivo por peticion (`steering_scale` en `[0.0, 1.0]`) para modular el comportamiento de rechazo sin recargar el modelo.
- Memoria externa Engram con almacenamiento configurable (disco, RAM, cache caliente) y latencia de gather de 292,1 µs en RAM.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Vision y audio: no disponible en la informacion proporcionada.

## Casos de uso

- Servicio de chat con contexto de 1M tokens: el modelo puede mantener conversaciones largas o procesar documentos extensos gracias a una capacidad de KV cache de 3,7M tokens en TP=1, con TTFT de prefijo en caliente de 292 ms (98,2% de reutilizacion de prefijo).
- Asistentes de codigo en produccion: la carga de coding alcanza 35,69 tok/s en TP=1 con DFly2.1 y 44,34 tok/s medios en TP=2, adecuado para autocompletado y explicacion de codigo en entornos interactivos.
- Razonamiento matematico y analisis tecnico: las cargas de math y reasoning alcanzan 54,2 y 55,3 tok/s respectivamente en TP=2, con aceptacion especulativa de 3,87 tokens por ronda.
- Despliegue en clúster de dos DGX Spark sobre RoCEv2: la configuracion TP=2 con Engram cacheado en RAM (52G) reduce la memoria residente por rank a 43,14 GiB y aumenta el throughput agregado C=4 a 84,71 tok/s (frente a 36,60 tok/s en TP=1).
- Control de rechazos y moderacion por peticion: el sidecar de steering permite ajustar `steering_scale` entre 0.0 y 1.0 por llamada API, util para politicas de contenido variables sin reiniciar el servidor.
- Recuperacion de conocimiento con memoria externa: el modulo Engram con 118 GiB en BF16 y cache de 52G en RAM ofrece latencias de gather de 13,5 µs en tablas en RAM, util para tareas de recuperacion aumentada con corpus grandes.
- Inferencia de baja concurrencia en un solo GB10: TP=1 arranca en 22,5 s y sostiene 16,79 tok/s C=1 sin drafter o 27,59 tok/s con DFly2.1, viable para prototipos y evaluacion local.

## Benchmarks y rendimiento

Mediciones del autor con `bench_head_to_head.py --max-tokens 256 --prefix-tokens 2048 --concurrency 4 --warmup 1 --temperature 0.0 --seed 1234` (10/10 OK, 0 errores) sobre NVIDIA DGX Spark GB10, SM121, `flare v0.7.11`:

| Metrica | TP=1 sin drafter | TP=1 DFly2.1 + steering | TP=2 DFly2.1 + Engram en RAM |
|---|---:|---:|---:|
| GPU residente / Engram | 81,5 GiB / disco (118 GiB) | 84,0 GiB / disco (118 GiB) | 43,14 GiB/rank / 52G RAM (3/4 tablas, 44,3 GiB RAM + 7,9 GiB cache) |
| Arranque en frio hasta listo | 22,5 s | 24,7 s | 52,3 s |
| Capacidad KV cache (1M ctx) | 3.714.560 tok | 3.337.472 tok | 1.815.808 tok (14,1 GiB/rank, C=8) |
| Decodificacion media C=1 (tok/s) | 16,79 | 27,59 (+64,3%; coding 35,69; warm 41,15) | 44,34 (2,64x TP=1; math 54,2; reasoning 55,3; pico warm T3 72,47) |
| TTFT medio C=1 (ms) | 293,5 | 297,1 | 187,1 (-37%) |
| TTFT prefijo frio / caliente (ms) | 3090,7 / 292,0 (10,58x) | 3071,5 / 295,9 (10,38x, 98,2% reutilizacion) | 2222,4 / 188,7 (11,78x, 54,59 tok/s decodificacion media) |
| Agregado C=4 (tok/s) | 36,60 (9,41 por lane) | 50,57 (13,40 por lane; 54,5 GPU) | 84,71 (22,35 por lane; 91,5-94,9 GPU sostenido) |
| Latencia media gather Engram | 678 µs (w=1) | 7.627 µs (NVMe, w=8) | 292,1 µs (26,1x mas rapido; 13,5 µs en tablas RAM) |
| Aceptacion DFly2.1 profundidad 1..7 | — | 69,0 / 50,8 / 37,6 / 30,7 / 25,3 / 19,6 / 17,1% (3,53 tok/ronda) | 69,5 / 58,1 / 44,0 / 35,1 / 26,8 / 20,4 / 17,5% (3,87 tok/ronda) |

Paridad CUDA SM121 frente a referencia FP32 (15/15 PASS): L0 DSA prefill/decode cos = 0,999729 / 0,999767; L2 SWA prefill/decode cos = 0,999734 / 0,999720; L1 NVFP4 LatentMoE (512 expertos, `top_k=16`) cos = 0,999992.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 81,5 GiB por GPU en TP=1 sin drafter; 84,0 GiB en TP=1 con DFly2.1 y steering; 43,14 GiB por rank en TP=2 con Engram cacheado en RAM (52G adicionales de RAM del sistema).
- GPU recomendadas: NVIDIA DGX Spark GB10 (`sm_121`), verificado en configuraciones de 1x y 2x unidades conectadas por RoCEv2.
- GPU de consumo: no disponible; el requisito de 81,5 GiB en TP=1 excede la VRAM de cualquier GPU de consumo actual.
- Opciones de despliegue: runtime NVIDIA Hyperflare (`flare v0.7.11`) con `ignition export` para exportar el checkpoint y `flare run` para servir; el repositorio declara `library_name: hyperflare` y requiere aplicar `hy41_recipe.patch` sobre `hyperflare-recipes`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: arranque de 22,5 s (TP=1) a 52,3 s (TP=2); decodificacion C=1 de 16,79 a 44,34 tok/s; agregado C=4 de 36,60 a 84,71 tok/s; TTFT de 187,1 ms en TP=2.
- Exportacion del checkpoint: aproximadamente 15-20 minutos en GB10 con `--autotune-effort off`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4.1-flash-NVFP4-Hyperflare-GB10 (esta ficha) | no disponible (MoE 512 expertos, `top_k=16`) | 1M tokens | 44,34 tok/s C=1 en TP=2 GB10; 84,71 tok/s C=4 | mitnc-1.0 | Repo de receta y sidecar en HF; pesos base via `RadixArk/Hy4.1-flash-NVFP4` |
| tencent/Hy4.1-flash (base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| RadixArk/Hy4.1-flash-NVFP4 (checkpoint cuantizado) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de benchmarks ni especificaciones de modelos alternativos de la misma categoria en la informacion proporcionada, por lo que la comparativa se limita a la relacion de dependencia con el modelo base y el checkpoint cuantizado.

## Limitaciones y advertencias

- El repositorio no contiene los pesos del modelo (tamano 0.0 GB); es necesario exportarlos localmente desde `RadixArk/Hy4.1-flash-NVFP4` con `ignition export`, lo que anade 15-20 minutos de preparacion.
- Dependencia estricta del runtime NVIDIA Hyperflare (`flare v0.7.11`) y de aplicar `hy41_recipe.patch` sobre `hyperflare-recipes`; no hay soporte declarado para otros motores de inferencia.
- Hardware muy especifico: solo verificado en NVIDIA DGX Spark GB10 (`sm_121`); no hay datos de funcionamiento en A100, H100 ni RTX.
- La licencia `mitnc-1.0` (MIT + NO CLAUDE) es una licencia personalizada con restriccion adicional sobre Claude; debe revisarse el fichero `LICENSE` antes de uso comercial.
- El sidecar de steering de rechazo modula el comportamiento de rechazo del modelo; su uso en produccion requiere validar que la escala elegida no degrade la calidad de las respuestas.
- El modo TP=2 reduce la capacidad de KV cache a 1.815.808 tokens (frente a 3.714.560 en TP=1) y aumenta el arranque en frio a 52,3 s.
- El modulo Engram en disco presenta latencias de gather de 7.627 µs (w=8); sin cache en RAM el rendimiento se degrada hasta 26,1x respecto al modo cacheado.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada.
- Idiomas soportados: no disponible; no se puede garantizar cobertura multilingue.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo dia (25 de diciembre de 2026); no hay evidencia de uso en produccion por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/zsample1/Hy4.1-flash-NVFP4-Hyperflare-GB10
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Checkpoint NVFP4: https://huggingface.co/RadixArk/Hy4.1-flash-NVFP4
- Runtime de inferencia: https://github.com/NVIDIA/hyperflare-inference
- Repositorio del autor (parches, tests de paridad, benchmarks): https://github.com/ZackSample/hyperflare-dgx-spark/tree/main/hy41-nvfp4-dfly21
