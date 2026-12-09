# UntrainedExperts/Hy4-Flash-FITQ-4.64bpw

## Resumen

Hy4-Flash-FITQ-4.64bpw es una cuantizacion del modelo multimodal Tencent Hy4-flash-FP8, publicada por el usuario UntrainedExperts bajo el marco del proyecto Project Maya. Se trata de un checkpoint en formato propietario `.fitq` (FITQ 1.0) que reduce los pesos originales en FP8 a una media de 4,64 bits por peso mediante asignacion mixta de anchos por experto y trellis, con el objetivo de que el modelo completo quepa en una unica GPU de 96 GB. El modelo base es un transformer MoE multimodal (image-text-to-text) de la familia Hunyuan.

La relevancia de esta version radica en su ingenieria de despliegue: incluye un drafter de decodificacion especulativa DFly2 embebido, una cache KV FP16 sin perdida de 256K tokens y mantiene la tabla de lookup Engram de 63 GB en NVMe con lectura bajo demanda. Segun la model card, el checkpoint ocupa 161,15 GB en disco y unos 80 GiB de pesos de texto en VRAM con proyecciones `kExact` no-router en Q8_0.

El autor reporta que la cuantizacion preserva la distribucion del modelo original con una KL forward media de 0,2108 nats/tok frente a FP8 y un 87,80% de coincidencia top-1, ademas de mejoras de velocidad de prefill de hasta 1,9x a 64K respecto a una alternativa GGUF. Es, por tanto, una ficha orientada a evaluar el rendimiento de un checkpoint cuantizado concreto, no el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) con drafter especulativo DFly2 y tabla Engram |
| Parametros totales | no disponible |
| Parametros activos | no disponible (MoE con 512 expertos enrutados) |
| Longitud de contexto | 256K tokens (cache KV FP16 sin perdida) |
| Tipos de cuantizacion | FITQ 1.0, media de 4,64 bpw, anchos mixtos por experto, cabeza de salida `t6`, proyecciones `kExact` no-router en Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | tencent-hy-license (other) |
| Formato de pesos | `.fitq` (contenedor FITQ 1.0, fichero unico `model.fitq`) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) multimodal de la familia Hunyuan, con 512 expertos enrutados, proyecciones densas, una cabeza de salida y un drafter de decodificacion especulativa DFly2 integrado. Incorpora ademas una tabla de lookup Engram de 63 GB que, en esta cuantizacion, permanece en disco NVMe y se consulta bajo demanda. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO; esos datos corresponden al modelo original y no se reproducen aqui.

El proceso de cuantizacion se realizo con la herramienta Morrowmake/fitq en cuatro pasos: calibracion con 512 filas de 2.048 tokens (128 base y 384 de cobertura), escaneo completo de sensibilidad y enrutamiento MoE en GPU, calculo de la Hessiana de salida (`H_out`) en una sola pasada con gradientes Engram habilitados, y conversion con asignacion de bits por experto orientada a que el modelo quepa en una GPU. Se uso acumulacion Gram en FP32 (`FITQ_SYRK=ieee`) para mantener bien condicionada la Cholesky de `o_proj` en la capa 0 con `damp=0.01`. El checkpoint fue verificado con `fitq.verify` sobre 65.028 tensores y 758.606.721 escalas FP16 finitas, con SHA-256 publicado.

## Capacidades

- Generacion de texto y conversacion multi-turno en formato image-text-to-text.
- Procesamiento de imagenes junto a texto (pipeline multimodal).
- Razonamiento de varios pasos y modo de pensamiento (la model card menciona `no_think` como opcion de ejecucion, es decir, etiquetas think desactivables).
- Generacion de codigo: evaluado en HumanEval, HumanEval+, MBPP y MBPP+.
- Tool calling y function calling: evaluado con BFCL v3 en sus cinco divisiones AST.
- Decodificacion especulativa mediante el drafter DFly2 embebido.
- Contexto largo de hasta 256K tokens con cache KV FP16.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistencia de codigo en produccion: el modelo obtiene un 92,1% en HumanEval y 87,2% en HumanEval+ segun el autor, por lo que puede integrarse en pipelines de CI/CD o asistentes de IDE que requieran generacion y verificacion de funciones con ejecucion real de tests.
- Agentes con tool calling: con un 80,16% en BFCL v3 (incluyendo divisiones `parallel` y `parallel_multiple`), es adecuado para orquestar llamadas a APIs y funciones en flujos multi-paso.
- Analisis de documentos largos con imagen: la ventana de 256K tokens y la modalidad image-text-to-text permiten procesar informes, manuales o capturas junto a texto extenso en una sola pasada.
- Despliegue en una unica GPU de 96 GB: pensado para servidores con RTX PRO 6000 Blackwell, donde el checkpoint completo, el drafter y la cache KV caben en VRAM, evitando la orquestacion multi-GPU.
- Servicio de inferencia de baja latencia: el prefill medido de 3.775 tok/s a 1K y 2.994 tok/s a 64K, junto con 146,5 tok/s de decodificacion agregada, lo hace apto para APIs conversacionales con carga sostenida.
- Procesamiento por lotes con contexto largo: la cache KV de 256K y el rendimiento estable a 64K/128K (177,3 y 176,2 tok/s de decodificacion) permiten tareas de resumen o extraccion sobre corpus extensos.
- Investigacion sobre cuantizacion: el checkpoint incluye metadatos (`auto_width_map.json`, `fitq_stats.json`, `eval_report.json`, `benchmark_comparison.json`) utiles para estudiar el impacto de la cuantizacion mixta en modelos MoE multimodales.

## Benchmarks y rendimiento

Los datos siguientes proceden de la model card del autor y se midieron en una RTX PRO 6000 Blackwell de 96 GB (`vanta`, `sm_120`, NVMe), comparando esta build FITQ con Maya-L GGUF (`IQ4_XS`/`Q5_K` + 60 GiB Engram) y, como referencia publica, Basalt NVFP4.

| Test | FITQ 4.64 bpw | Maya-L GGUF | Basalt NVFP4 (ref.) |
|---|---:|---:|---:|
| WikiText-2 KL forward media (nats/tok) | 0,2108 | 0,3126 | 0,2090 |
| WikiText-2 KL mediana | 0,0195 | 0,0338 | no disponible |
| WikiText-2 KL cola p99 | 4,359 | 6,239 | no disponible |
| WikiText-2 coincidencia top-1 | 87,80% | 84,50% | 86,14% |
| `fitq eval` KL forward (48 docs) | 0,1683 | no disponible | no disponible |
| `fitq eval` top-1 / top-5 | 90,37% / 98,54% | no disponible | no disponible |
| `fitq eval` PPL vs FP8 original | 18,425 vs 18,479 (-0,29%) | no disponible | no disponible |

| Benchmark | Tareas | FITQ 4.64 bpw | Maya-L GGUF | Delta |
|---|---:|---:|---:|---:|
| HumanEval | 164 | 92,1% | 91,5% | +0,6 pp |
| HumanEval+ | 164 | 87,2% | 87,8% | -0,6 pp |
| MBPP | 378 | 91,0% | 91,3% | -0,3 pp |
| MBPP+ | 378 | 77,5% | 77,5% | 0,0 pp |
| BFCL v3 (5 splits AST) | 1.240 | 80,16% | 79,44% | +0,72 pp |

| Metrica de velocidad | FITQ 4.64 bpw | Maya-L GGUF | Basalt NVFP4 (ref.) |
|---|---:|---:|---:|
| Prefill 1K F16 KV (tok/s) | 3.775 | 811 | no disponible |
| Prefill 64K / 128K Q8 KV (tok/s) | 2.994 / 2.547 | 1.569 / 1.850 | 2.997 / 2.263 |
| Carga en frio NVMe a listo | 128 s (11,4 s en caliente) | 329 s | no disponible |
| Decodificacion agregada (tok/s) | 146,5 | 146,3 | 121 prosa / 130 conv / 248 struct |
| Decodificacion 64K / 128K (tok/s) | 177,3 / 176,2 | 169,3 / 182,9 | no disponible |
| Throughput (correct/hr) | 96,7 | 92,6 | no disponible |

## Requisitos de hardware

- VRAM estimada: aproximadamente 80 GiB de pesos de texto en VRAM con proyecciones `kExact` no-router en Q8_0, mas la cache KV FP16 de 256K y el drafter DFly2, todo dentro de una GPU de 96 GB.
- Almacenamiento: 161,15 GB en disco para `model.fitq`; la tabla Engram de 63 GB permanece en NVMe y se lee bajo demanda, por lo que se recomienda almacenamiento NVMe rapido.
- GPU recomendadas: RTX PRO 6000 Blackwell de 96 GB (unica configuracion probada por el autor). No se documenta soporte en A100, H100 ni en GPUs de consumo.
- GPU de consumo: no cabe en GPUs consumer (RTX 4090 de 24 GB, etc.) segun los requisitos descritos.
- Opciones de despliegue: runtime con soporte FITQ 1.0 y formato `.fitq` (Morrowmake/fitq); la model card menciona una API compatible con OpenAI (`maya-hy4`) usada para las evaluaciones. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill de 3.775 tok/s a 1K y 2.994 tok/s a 64K; decodificacion agregada de 146,5 tok/s; carga en frio de 128 s (11,4 s con cache caliente).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Rendimiento reportado | Licencia |
|---|---|---|---|---|---|
| Hy4-Flash-FITQ-4.64bpw | no disponible (MoE 512 expertos) | 256K | `.fitq` 4,64 bpw | HumanEval 92,1%; BFCL v3 80,16%; KL 0,2108 | tencent-hy-license |
| Maya-L GGUF (mismo base) | no disponible | no disponible | GGUF `IQ4_XS`/`Q5_K` + 60 GiB Engram | HumanEval 91,5%; BFCL v3 79,44%; KL 0,3126 | no disponible |
| Basalt NVFP4 (mismo base) | no disponible | no disponible | NVFP4 | KL 0,2090 vs BF16; top-1 86,14% | no disponible |

Las tres variantes comparadas derivan del mismo modelo base `tencent/Hy4-flash-FP8`; no se dispone de datos de modelos de otros autores para una comparativa cruzada.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos, tasas de alucinacion ni evaluaciones de seguridad.
- El checkpoint es una cuantizacion a 4,64 bpw: aunque la KL reportada es baja, existe una perdida medible frente a FP8 (top-1 del 87,80% en WikiText-2, no del 100%).
- El rendimiento depende de hardware especifico (RTX PRO 6000 Blackwell, `sm_120`); el prefill mejorado se atribuye a la MMA INT8 nativa de esa arquitectura y podria no reproducirse en otras GPUs.
- Requiere un runtime propietario (FITQ 1.0) y formato `.fitq`, lo que limita la portabilidad frente a GGUF o safetensors y reduce las opciones de despliegue.
- La tabla Engram de 63 GB se lee desde NVMe bajo demanda, por lo que el rendimiento depende de la velocidad del almacenamiento.
- Licencia `tencent-hy-license`: es necesario revisar el texto completo en el enlace de licencia antes de cualquier uso comercial; la model card no aclara las condiciones.
- No se dispone de informacion sobre idiomas soportados, numero de parametros ni composicion del entrenamiento en la informacion proporcionada.
- El checkpoint tiene 0 descargas y 0 likes en el momento de la consulta, y el autor figura como "UntrainedExperts", lo que conviene tener en cuenta para validacion independiente en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/UntrainedExperts/Hy4-Flash-FITQ-4.64bpw
- Licencia: https://huggingface.co/UntrainedExperts/Hy4-Flash-FITQ-4.64bpw/blob/main/LICENSE
- Modelo base: https://huggingface.co/tencent/Hy4-flash-FP8
- Herramienta de cuantizacion FITQ: https://github.com/Morrowmake/fitq
