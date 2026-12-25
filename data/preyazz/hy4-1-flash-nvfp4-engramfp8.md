# Preyazz/Hy4.1-flash-NVFP4-EngramFP8

## Resumen

Hy4.1-flash-NVFP4-EngramFP8 es una cuantizacion calibrada de `tencent/Hy4.1-flash` publicada por el usuario Preyazz. Se trata de un modelo vision-language (pipeline `image-text-to-text`) pensado para inferencia local en GPUs NVIDIA Blackwell (`sm_120`/`sm_121`, incluido DGX Spark), que combina pesos NVFP4 W4A4 en las capas MLP con tablas de lookup Engram en FP8 E4M3. El checkpoint resultante ocupa 164,8 GB (153,5 GiB), frente a los 410 GiB del modelo base, y cabe al completo en memoria en dos DGX Spark con contexto de 262K activo y decodificacion especulativa DFly2.1.

La relevancia practica del checkpoint radica en que permite servir el modelo completo, incluido el tower de vision, sin offloading a SSD y con la torre de vision y el draft especulativo preservados en bf16. El proceso de cuantizacion se realizo con NVIDIA ModelOpt 0.49.0 sobre 131.072 tokens de calibracion (`Nemotron-Post-Training-Dataset-v1`) y no implica entrenamiento ni fine-tuning alguno: las capacidades, creditos y licencia pertenecen a Tencent.

El modelo base `Hy4.1-flash` no tiene parametros totales publicados en la informacion proporcionada (el recuento de parametros de la tarjeta no esta verificado y no debe usarse para inferir tamano o VRAM). El checkpoint se distribuye en safetensors con configuracion `hf_quant_config.json` compatible con vLLM, TensorFold y, pendiente de merge upstream, SGLang.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas MLP densa (layer 0), shared experts y routed experts, MLA/SWA en atencion, tablas Engram de lookup y tower de vision (VLM). Arquitectura `hy_v4_flash` |
| Parametros totales | No disponible (recuento de parametros sin verificar; no inferible del repo) |
| Parametros activos | No disponible |
| Longitud de contexto | 262.144 tokens (max-model-len en vLLM) |
| Tipos de cuantizacion | NVFP4 W4A4 (group_size 16, input_scale estatica) en MLP y expertos; FP8 E4M3 con escala BF16 por fila en tablas Engram; bf16 en vision tower, drafter DFly2.1, atencion, router, norms y embeddings; f32 en `lm_head` |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | tencent-hy-license (Tencent Hy License, Version 1.0) |
| Formato de pesos | Safetensors (formato transformers) |

## Arquitectura y entrenamiento

El modelo base es `tencent/Hy4.1-flash` (revision `e08355106a4203e212bc512c809912a28d2509ff`), de arquitectura `hy_v4_flash` con capa 0 MLP densa, expertos compartidos en las capas 1 a 41 (123 lineales) y expertos enrutados en las mismas capas con 512 expertos por capa (62.976 lineales en total). El modelo incorpora tablas Engram de lookup en las capas 1, 11, 21 y 31, con 63.500 millones de parametros almacenados en FP8, ademas de un tower de vision (`vit.*`, 441 tensores) que permite entrada de imagen y video, y un drafter de decodificacion especulativa DFly2.1 (`model.dfly_layers.*`, 91 tensores).

La cuantizacion se hizo con ModelOpt 0.49.0, calibrando 64 prompts de 2048 tokens (131.072 tokens, unos 4096 por experto) de `nvidia/Nemotron-Post-Training-Dataset-v1`. Las 63.102 lineales MLP se cuantizaron directamente desde el modelo upstream, no como repack de checkpoints solo de expertos. Las tablas Engram pasaron de 29,50 GiB a 15,06 GiB cada una, con una similitud coseno media de 0,999677 (minimo 0,999342) y SQNR de 31,78 dB tras el round-trip a FP8. No hubo entrenamiento: es exclusivamente una cuantizacion.

## Capacidades

- Generacion de texto en conversaciones multi-turno, con contexto verificado de hasta 262K tokens.
- Entrada multimodal imagen-texto (pipeline `image-text-to-text`), con tower de vision conservado en bf16.
- Razonamiento con modo "thinking" (etiquetas think) y modo sin pensar (`no_think`).
- Generacion de codigo y capacidades de programacion medidas en los benchmarks del autor.
- Soporte multilingue limitado a ingles y chino.
- Decodificacion especulativa DFly2.1 integrada (`num_speculative_tokens` configurable, 5 a 7 en las pruebas).
- Compatibilidad de serving con vLLM (`modelopt_fp4`, `--enable-expert-parallel`) y TensorFold; SGLang con schema compatible pendiente de verificar en upstream.
- No se documenta soporte de tool calling ni de agentes multi-paso en la informacion disponible.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con contexto largo (hasta 262K tokens) en ingles y chino, util para historiales de cliente extensos sin truncado agresivo.
- Generacion de codigo asistida: en las pruebas del autor rinde 51,70 tok/s en modo `no_think` y 33,57-35,44 tok/s en modo coding con thinking activado, adecuado para asistencia de programacion autoalojada.
- Analisis de documentos extensos: la ventana de 262K con needle recall PASS a 47K, 94K y 189K tokens permite recuperar informacion en prompts muy largos (TTFT de 24 s a 47K y 75,8 s a 189K).
- Procesamiento de imagenes y descripcion visual: al conservar el tower de vision en bf16, permite tareas de VQA y analisis de imagen en local.
- Despliegue en hardware DGX Spark: pensado para entornos con dos GB10 en red 200GbE RoCEv2, sin offloading a SSD, con 48,33 GiB de pesos y 18,8 GiB de KV cache por Spark.
- Razonamiento en chino e ingles: rendimiento medido de 36,12 tok/s (TensorFold) y 31,84 tok/s (vLLM) en tareas en chino a 32K de contexto.
- Evaluacion comparativa de motores de inferencia: estandar para validar vLLM frente a TensorFold en configuraciones Blackwell con FP8 Engram residente.

## Benchmarks y rendimiento

Medido en 2x DGX Spark GB10 (SM 12.1, TP=2 sobre 200GbE RoCEv2), `temperature=0.0`, SSE en streaming, Engram en FP8 en RAM y DFly2.1 activado:

| Prueba (vLLM 262K, TP=2 + EP, DFly=7) | Resultado |
|---|---|
| Memoria | 48,33 GiB pesos + 18,8 GiB KV cache por Spark (cache de encoder multimodal activa: 10.240 tokens) |
| Coding (`no_think`, 512 tok) | 51,70 tok/s (TTFT 288 ms) |
| Reasoning (`think`, 512 tok) | 46,80 tok/s (TTFT 334 ms) |

| Profundidad de prompt | Tokens de prompt | Prefill (tok/s) | Decode (tok/s) | TTFT | Needle recall |
|---|---:|---:|---:|---:|---|
| ~47K | 46.883 | 1.952,1 | 30,00 | 24,02 s | PASS |
| ~94K | 94.333 | 2.384,6 | 30,86 | 39,56 s | PASS |
| ~189K | 188.583 | 2.487,9 | 23,87 | 75,80 s | PASS |

Comparativa vLLM vs TensorFold a 32K, thinking ON, `temp=0.0`:

| Motor | Pesos/Spark | Warmup (256 tok) | Coding (384 tok) | Reasoning (384 tok) | Chino (300 tok) | Concurrente (c=4) |
|---|---:|---|---|---|---|---:|
| vLLM (`hy41-flash`, stock, DFly=5) | 48,33 GiB | 40,98 tok/s (315 ms) | 33,57 tok/s (281 ms) | 47,18 tok/s (353 ms) | 31,84 tok/s (362 ms) | 79,56 agg tok/s |
| TensorFold (CUDA `sm_121`, FP8 Engram residente + DFly2.1) | 50,94 GiB | 42,03 tok/s (185 ms) | 35,44 tok/s (155 ms) | 49,57 tok/s (186 ms) | 36,12 tok/s (176 ms) | 73,91 agg tok/s |

No hay resultados MMLU, HumanEval ni GSM8K en la informacion disponible; los datos antedichos son mediciones de latencia y throughput del propio checkpoint.

## Requisitos de hardware

- Hardware objetivo: NVIDIA Blackwell `sm_120`/`sm_121`, especificamente 2x DGX Spark GB10 con TP=2 sobre RoCEv2.
- Memoria: 164,8 GB de checkpoint; en serving con vLLM, 48,33 GiB de pesos y 18,8 GiB de KV cache por Spark con `--gpu-memory-utilization 0.85`.
- GPU recomendadas: DGX Spark GB10; no se documenta despliegue en A100, H100 ni RTX 4090 (NVFP4 requiere Blackwell).
- Consumer GPU: no cabe; el tamano del checkpoint (164,8 GB) excede la VRAM de GPUs de consumo actuales.
- Despliegue: vLLM (`vllm/vllm-openai:hy41-flash`, stock, `--quantization modelopt_fp4`, `--enable-expert-parallel`, contexto 262K), TensorFold (`tensorfold-native serve --backend cuda`, TP=2, contexto 32K en las pruebas) y SGLang con schema compatible pendiente de merge upstream.
- Latencia y throughput: como referencia, 51,70 tok/s en coding y 46,80 tok/s en reasoning con vLLM 262K; 35,44 y 49,57 tok/s respectivamente en TensorFold a 32K; 79,56 tok/s agregados en concurrencia 4 con vLLM.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de modelos comparables de la misma categoria con parametros, contexto, rendimiento y disponibilidad verificables. La unica referencia directa es el modelo base `tencent/Hy4.1-flash`, del que este checkpoint es una cuantizacion: el base ocupa 410 GiB frente a los 153,5 GiB (164,8 GB) del cuantizado, con la salvedad de que no hay benchmarks publicados del base en la informacion disponible.

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos especificos, pero al tratarse de un modelo preentrenado en ingles y chino puede heredar los del modelo base.
- Alucinacion: riesgo no cuantificado en la informacion disponible; el modo thinking y la decodificacion especulativa pueden afectar a la fidelidad en tareas factuales.
- Contexto e idioma: solo en y zh; el contexto maximo medido con needle recall es 189K (PASS), no se certifica recall a 262K.
- Licencia: Tencent Hy License v1.0 aplicable al derivado cuantizado; cualquier uso comercial debe cumplirla.
- Produccion: la compatibilidad con SGLang no esta verificada en vivo (depende del merge de `sgl-project/sglang#61121`); el modelo solo es desplegable en hardware Blackwell con vLLM o TensorFold; la cuantizacion NVFP4 W4A4 puede degradar tareas numericas o de baja precision no cubiertas por la calibracion.
- Se trata de un checkpoint cuantizado sin entrenamiento adicional; los fallos de rendimiento deben atribuirse al modelo base o a la cuantizacion, no a un fine-tuning.

## Enlaces

- Hugging Face: https://huggingface.co/Preyazz/Hy4.1-flash-NVFP4-EngramFP8
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Licencia Tencent Hy (LICENSE en el repo): https://huggingface.co/Preyazz/Hy4.1-flash-NVFP4-EngramFP8/blob/main/LICENSE
- Dataset de calibracion: `nvidia/Nemotron-Post-Training-Dataset-v1` (referenciado en la model card; no se ha verificado el enlace)
- Issue de SGLang: `sgl-project/sglang#61121` (referenciado en la model card; no se ha verificado el enlace)
