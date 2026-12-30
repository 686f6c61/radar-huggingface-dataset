# vtush/Qwen4-35B-A3B-GPTQ-w4a16

## Resumen

`vtush/Qwen4-35B-A3B-GPTQ-w4a16` es una version cuantizada a 4 bits (esquema W4A16, GPTQ con grupo de 128) del modelo MoE multimodal `Qwen/Qwen4-35B-A3B`, publicada por el usuario vtush el 30 de diciembre de 2026. El objetivo es habilitar la inferencia eficiente en GPU que no soportan de forma nativa la computacion en fp4 y fp8, en particular las tarjetas NVIDIA de generacion Ampere (SM80), manteniendo la precision del modelo original.

La cuantizacion se aplico unicamente a las proyecciones `gate`, `up` y `down` de los expertos (incluido el experto compartido) mediante `llmcompressor` 0.16.0 y el formato `compressed-tensors` 0.21.0, con calibracion sobre 576 muestras y longitud maxima de 4096 tokens. La distribucion del conjunto de calibracion esta sesgada hacia trazas agenticas (49,46 % de los ejemplos y aproximadamente la mitad de los tokens) y contenido en ruso (35,07 %), complementada con dialogos generales en ingles (15,47 %).

Es relevante ahora porque el modelo base es multimodal (tag `image-text-to-text`), usa arquitectura MoE, soporta contextos de hasta 65536 tokens en vLLM y se distribuye bajo licencia Apache 2.0, condiciones poco frecuentes en checkpoints cuantizados de este tipo. El repositorio ocupa 65,7 GB y el modelo cuenta con 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer multimodal (Qwen4MoE, clase `Qwen4MoeForConditionalGeneration`), segun los tags y el codigo de cuantizacion |
| Parametros totales | El nombre indica 35B; el recuento de parametros del repo no esta verificado y no se deben inferir tamanos de pesos a partir de el. No disponible |
| Parametros activos | El nombre indica A3B (aproximadamente 3B activos); el dato no esta verificado. No disponible |
| Longitud de contexto | Hasta 65536 tokens en la configuracion de vLLM documentada (dato del autor) |
| Tipos de cuantizacion | GPTQ W4A16 int4 con grupo de 128 (G128), formato `compressed-tensors`; el resto del modelo en bfloat16 |
| Idiomas soportados | Ruso (ru) e ingles (en), segun los metadatos del modelo |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo con libreria `transformers`, 65,7 GB) |

## Arquitectura y entrenamiento

El checkpoint deriva de `Qwen/Qwen4-35B-A3B`, un modelo MoE multimodal con capacidades de comprension de imagen y texto (pipeline `text-generation`, tags `image-text-to-text` y `moe`). La cuantizacion GPTQ se aplico solo a las proyecciones MLP de los expertos de cada capa (`experts.N.gate_proj`, `up_proj`, `down_proj` y `shared_expert.*`), dejando el resto de modulos en bfloat16. Se empleo `moe_calibrate_all_experts=True`, esquema W4A16, `actorder="static"`, bloque de 128, `dampening_frac=0.01` y cuantizacion secuencial por lotes de un elemento, en una A100 80GB PCIe con CUDA 13.0.

El conjunto de calibracion tiene 576 muestras y se construyo con trazas agenticas (nvidia/Open-SWE-Traces v1.1 y pyromind/agentic-tool-call-dataset-12k), datos en ruso (ZeroAgency/ru-big-russian-dataset) y dialogos en ingles de mlabonne/open-perfectblend. Por grupos: 231 ejemplos y 736.480 tokens agenticos (49,46 %), 212 ejemplos y 522.228 tokens en ruso (35,07 %) y 133 ejemplos y 230.389 tokens en ingles (15,47 %). No se dispone de informacion sobre los datos de preentrenamiento, el uso de RLHF o DPO, ni otros detalles del entrenamiento del modelo base. Como innovacion destacable, la carga se hace con `load_mtp=False` (se excluye el modulo de prediccion multi-token durante la cuantizacion) y la configuracion de vLLM menciona un componente "Engram" con offload a memoria de la CPU.

## Capacidades

- Generacion de texto y razonamiento, con modo de razonamiento activado mediante el parser `qwen4` en vLLM (etiquetas think).
- Razonamiento matematico competitivo: los benchmarks del autor incluyen AIME 2025, MATH-500 y GSM8K-Platinum.
- Codigo y trazas agenticas SWE, presentes en el conjunto de calibracion y en los benchmarks del autor.
- Tool calling y function calling, con `--enable-auto-tool-choice` y `--tool-call-parser qwen4` en vLLM.
- Flujos de agente multi-paso, inferidos del uso de trazas agenticas y del parser de herramientas.
- Capacidad de imagen: el tag `image-text-to-text`, la clase `Qwen4MoeForConditionalGeneration` y la copia de `preprocessor_config.json` y `video_preprocessor_config.json` implican soporte de imagen y video, aunque no se detalla su alcance en la informacion disponible.
- Multilingue limitado a ruso e ingles segun los metadatos; el benchmark MGSM ru y MERA v2 miden el rendimiento en ruso.
- Cumplimiento de instrucciones evaluado con IFEval.

## Casos de uso

- Atencion al cliente en ruso: el modelo maneja conversaciones multi-turno de hasta 65536 tokens, lo que permite mantener el historial de sesiones extensas, y esta calibrado con dialogos en ruso para conservar la calidad en ese idioma.
- Agentes de programacion: con tool calling y parser de herramientas en vLLM, puede ejecutar planes multi-paso sobre repositorios; la calibracion con trazas SWE (49,46 % del dataset) preserva las capacidades agenticas.
- Despliegue en servidores con GPU Ampere: la cuantizacion W4A16 permite ejecutar el modelo en tarjetas como A100 80GB (configuracion documentada), L40S o A6000, reduciendo la memoria de pesos a frente a bfloat16 y sin requerir fp8 o fp4 nativo.
- Evaluacion y analisis documental con imagenes: el soporte `image-text-to-text` permite clasificar o extraer informacion de capturas y documentos escaneados, con el procesador de imagen y video incluido en el repo.
- Generacion de codigo y resolucion de problemas matematicos: los resultados en HumanEval no se reportan, pero el rendimiento en AIME 2025, MATH-500 y GSM8K-Platinum (ver seccion de benchmarks) lo hace apto para asistencia en problemas tecnicos.
- Automatizacion interna con tool calling: integracion como backend de asistentes con funciones en vLLM (`--tool-call-parser qwen4`), por ejemplo consultas a bases de datos o sistemas internos con verificacion de formato.
- Investigacion en cuantizacion: el repo documenta el script completo y los resultados de recuperacion frente a BF16, por lo que sirve como referencia reproducible para validar la perdida de precision en MoE cuantizados.

## Benchmarks y rendimiento

Todos los resultados provienen de la model card del autor, medidos con lm-eval 0.4.14.dev0 comparando el modelo en BF16 con el cuantizado W4A16-GPTQ:

| Benchmark | BF16 | W4A16-GPTQ | Recuperacion |
|---|---|---|---|
| GSM8K-Platinum | 98,68 | 98,92 | 100,25 % |
| MATH-500, 4-shot | 98,4 | 98,6 | 100,2 % |
| MATH-500, 0-shot | 95,0 | 96,6 | 101,7 % |
| IFEval | 81,89 | 81,70 | 99,8 % |
| AIME 2025 | 81,7 | 91,7 | 112,2 % |
| Global-MMLU ru | 72,28 | 71,38 | 98,75 % |
| MGSM ru native-CoT | 66,8 | 63,6 | 95,2 % |
| GPQA Diamond | 41,92 | 39,39 | 94,0 % |
| MMLU-ProX ru | 64,14 | 62,49 | 97,4 % |
| MMLU-Pro | 68,42 | 68,17 | 99,6 % |

MERA v2:

| MERA Text 2.0 | BF16 | W4A16-GPTQ | Recuperacion |
|---|---|---|---|
| Aggregated | 0,406 | 0,419 | 103,2 % |
| Reasoning | 0,513 | 0,482 | 94,0 % |
| Human Centric | 0,321 | 0,322 | 100,3 % |
| Agentic | 0,541 | 0,643 | 118,9 % |
| Culture Specific | 0,305 | 0,309 | 101,3 % |

No se reportan resultados de HumanEval, y las mejoras en AIME 2025 y en la dimension Agentic de MERA v2 pueden deberse a varianza de muestreo (el autor usa semilla y numero de few-shot configurables). No se han encontrado en la informacion proporcionada comparativas con otros modelos de tamano similar.

## Requisitos de hardware

- La unica configuracion verificada por el autor es 1 x NVIDIA A100 80GB PCIe (SM80) con CUDA 13.0 para la cuantizacion, y la misma tarjeta para la inferencia con vLLM 0.36.0 y offload del componente Engram a memoria de la CPU.
- El repo ocupa 65,7 GB; no se debe inferir la VRAM necesaria a partir del recuento de parametros del nombre. La VRAM exacta para inferencia con W4A16 no esta consolidada en la informacion disponible.
- Cabe en GPU Ampere (A100, A6000, 3090) y posteriores por el esquema SM80; la GPU consumer concreta no esta verificada.
- Despliegue: vLLM 0.36.0 documentado con `--trust-remote-code`, `--max-model-len 65536`, `--max-num-seqs 16`, `--gpu-memory-utilization 0.95`, `--kv-cache-dtype bfloat16`, `--reasoning-parser qwen4` y `--tool-call-parser qwen4`. Soporte de transformers. No se confirma soporte de llama.cpp u Ollama; el formato es safetensors cuantizado, no GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vtush/Qwen4-35B-A3B-GPTQ-w4a16 | 35B (A3B, segun nombre; no verificado) | 65536 en vLLM | GPTQ W4A16 G128 | Apache 2.0 | 0 descargas, creado 2026-12-30 |
| Qwen/Qwen4-35B-A3B (base) | 35B (A3B, segun nombre) | No disponible | BF16/fp8/fp4 nativos (segun el autor) | Apache 2.0 | Modelo base referenciado por el autor |
| vtush/Qwen4-35B-A3B-W4A16-GPTQ-G128 | 35B (A3B) | No disponible | GPTQ W4A16 G128 | Apache 2.0 | Ruta de salida del script de cuantizacion |

No se dispone de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La calibracion esta muy sesgada hacia trazas agenticas y ruso; el rendimiento en otros dominios o idiomas puede degradarse mas que en los benchmarks reportados, especialmente el ingles (solo 15,47 % de los tokens de calibracion).
- La recuperacion cae por debajo del 100 % en GPQA Diamond (94,0 %), MGSM ru (95,2 %) y razonamiento en MERA (94,0 %); en tareas de razonamiento complejo la perdida es medible.
- Riesgo de alucinacion presente como en cualquier modelo de lenguaje de este tamano; las mejoras en AIME 2025 y Agentic pueden reflejar variabilidad de evaluacion y no una ganancia real.
- Contexto: 65536 tokens en vLLM requieren `gpu-memory-utilization 0.95` y offload a CPU del componente Engram, lo que puede limitar la concurrencia en tarjetas de 80 GB o menores.
- Licencia Apache 2.0 permite uso comercial, pero deben revisarse las restricciones de los datasets de calibracion (por ejemplo, Open-SWE-Traces es CC BY 4.0 con atribucion a NVIDIA) si se redistribuye el checkpoint.
- Repo creado el 2026-12-30, con 0 descargas y 0 likes: no hay validacion comunitaria independiente de los resultados.
- Requiere `--trust-remote-code` en vLLM, con la implicacion de ejecutar codigo remoto del checkpoint.
- No se confirma soporte de llama.cpp, Ollama ni formato GGUF; el despliegue documentado se limita a vLLM.

## Enlaces

- Hugging Face: https://huggingface.co/vtush/Qwen4-35B-A3B-GPTQ-w4a16
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Datasets de calibracion:
  - https://huggingface.co/datasets/nvidia/Open-SWE-Traces
  - https://huggingface.co/datasets/pyromind/agentic-tool-call-dataset-12k
  - https://huggingface.co/datasets/ZeroAgency/ru-big-russian-dataset
  - https://huggingface.co/datasets/mlabonne/open-perfectblend
- Herramientas citadas: `llmcompressor` 0.16.0, `compressed-tensors` 0.21.0, `transformers` 5.27.1, `torch` 2.12.0+cu130, vLLM 0.36.0, lm-eval 0.4.14.dev0.
