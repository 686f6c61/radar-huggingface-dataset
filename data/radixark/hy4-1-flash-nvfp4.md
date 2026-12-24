# RadixArk/Hy4.1-flash-NVFP4

## Resumen

RadixArk/Hy4.1-flash-NVFP4 es la version cuantizada en NVFP4 del modelo multimodal tencent/Hy4.1-flash, producida por RadixArk con NVIDIA Model Optimizer v0.49.0. El modelo base es un transformer hibrido con atencion dispersa/SWA, capas LatentMoE y tablas Engram de embeddings N-gram, con un encoder de vision SigLIP2 adaptado de 27 capas y un drafter especulativo integrado (DFly2.1). Cuenta con aproximadamente 220.000 millones de parametros totales y unos 12.000 millones activos por token.

La cuantizacion aplica NVFP4 W4A4 con `group_size=16` a las 62.976 proyecciones lineales de los expertos enrutados de las 41 capas LatentMoE, reduciendo el checkpoint de 410,29 GiB (BF16) a 211,37 GiB repartidos en 28 shards de safetensors. El resto de tensores (vision encoder, tablas Engram, atencion, router, embeddings y drafter) conservan su precision original byte a byte.

Es relevante porque permite desplegar un modelo multimodal MoE de contexto nativo de hasta 1.048.576 tokens en GPUs NVIDIA Blackwell (validado en 4x B300 y 4x GB300) con TensorCores FP4 nativos y decodificacion especulativa integrada mediante SGLang.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: atencion dispersa IndexPool + SWA intercaladas 1:3, LatentMoE, Engram N-gram embeddings, vision encoder SigLIP2 de 27 capas, drafter especulativo DFly2.1 de 5 capas |
| Parametros totales | ~220.000 millones (155.500 M backbone de lenguaje + 63.500 M Engram + 430 M ViT + 850 M DFly2.1) |
| Parametros activos | ~12.000 millones por token (11.300 M texto + 430 M vision) |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | NVFP4 W4A4 (`group_size=16`, FP8-E4M3 block scales) en expertos enrutados; resto de tensores en precision original; no se documentan otros formatos publicados |
| Idiomas soportados | Ingles y chino (en, zh) |
| Licencia | Tencent Hy License (heredada de tencent/Hy4.1-flash) |
| Formato de pesos | Safetensors (28 shards, ~211,37 GiB) |

## Arquitectura y entrenamiento

El backbone de lenguaje tiene 42 capas: 1 capa densa (layer 0) y 41 capas LatentMoE, cada una con 512 expertos enrutados (top-16) mas 1 experto compartido. Incluye Hyper-Connections de identidad (iHC), tablas Engram en las capas 1, 11, 21 y 31, y un drafter especulativo DFly2.1 de 5 capas y 0,85B parametros integrado en el checkpoint. La atencion combina bloques IndexPool dispersos con ventana deslizante de 512 tokens en patron 1:3.

RadixArk no entrena ni ajusta el checkpoint: solo cuantiza los pesos del modelo base. La calibracion se realiza con activaciones reales en BF16 sobre 32.768 tokens empaquetados de serving sin relleno, capturados despues de `routed_latent_down`, con suelo minimo de 256 tokens por experto y mascara de atencion completa. La receta usa `input_scale_policy: calibrated` y `kv_scale_policy: forbidden` (sin escalas KV). Los datos de entrenamiento originales del modelo base (tokens, composicion, RLHF/DPO) no estan disponibles en esta ficha y se remiten a la model card de tencent/Hy4.1-flash.

## Capacidades

- Generacion de texto y razonamiento multimodal (entrada de texto e imagen, salida de texto).
- Razonamiento con modo de pensamiento (parser de razonamiento en SGLang).
- Tool calling y function calling (parser de herramientas en SGLang).
- Uso de agentes y razonamiento multi-paso, orientado a tareas de computer use.
- Desarrollo frontend y tareas de conocimiento general.
- Cargas de trabajo vision-lenguaje de contexto largo (hasta 1M tokens).
- Multilingue limitado a ingles y chino.
- Decodificacion especulativa nativa con drafter DFly2.1.
- Compatibilidad con HiCache L2 (migracion/restauracion de cache de atencion).

## Casos de uso

- Atencion al cliente automatizada: gestiona conversaciones multi-turno con hasta 1M tokens de contexto, util para historiales extensos y documentos de referencia sin recortar.
- Generacion de codigo en produccion: soporta tool calling y razonamiento, integrable en pipelines CI/CD via API compatible con SGLang.
- Computer use y automatizacion de navegador: el soporte de agentes y la entrada de imagen permiten interpretar pantallas y ejecutar acciones.
- Analisis de documentos largos con imagenes: informes con graficos, PDFs escaneados y tablas, aprovechando la ventana de 1M tokens y el encoder de vision.
- Desarrollo frontend asistido: generacion de componentes y revision de capturas de UI mediante entrada multimodal.
- Razonamiento con modo de pensamiento: resolucion de problemas numericos y logicos con parser de razonamiento dedicado.
- Serving de alto rendimiento en Blackwell: despliegue en 4x B300 o 4x GB300 con TensorCores FP4 y drafter DFly2.1 para reducir latencia por token.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks completos en la informacion disponible. La model card solo indica que el checkpoint se valido con SGLang en GSM8K (primeras 200 preguntas) y en pruebas de humo de vision-lenguaje, tool calling y razonamiento, sin cifras publicadas.

| Evaluacion | Resultado |
|---|---|
| GSM8K (primeras 200 preguntas) | validado, sin cifra publicada |
| Vision-lenguaje | smoke tests, sin cifra publicada |
| Tool calling y razonamiento | smoke tests, sin cifra publicada |
| HiCache L2 eviction/restore | paridad needle y KL verificada, sin cifra publicada |

## Requisitos de hardware

- VRAM estimada: ~54,88 GB por GPU en TP4 (211,37 GiB totales de checkpoint repartidos en 4 GPUs).
- GPU validada: 4x NVIDIA B300 o 4x NVIDIA GB300 (arquitectura Blackwell, FP4 TensorCore nativo).
- No cabe en GPUs de consumo: la cuantizacion NVFP4 requiere Blackwell y el modelo no tiene variantes GGUF ni de menor precision documentadas.
- Despliegue: SGLang con la imagen `lmsysorg/sglang:hy4.1-flash` (x86_64 y arm64), flag `--quantization modelopt_fp4`, `--tp 4`, `--speculative-algorithm DFLY`.
- Sistema operativo: Linux.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RadixArk/Hy4.1-flash-NVFP4 | ~220B total / ~12B activos | 1M | NVFP4 W4A4 en expertos | Tencent Hy License | Hugging Face |
| tencent/Hy4.1-flash | ~220B total / ~12B activos | 1M | BF16 | Tencent Hy License | Hugging Face |
| Alternativas equivalentes de otro vendedor | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La cuantizacion NVFP4 solo esta validada en NVIDIA Blackwell; no hay soporte documentado en GPUs anteriores ni en formatos GGUF o AWQ.
- No se han publicado metricas de calidad tras la cuantizacion (perplejidad, benchmarks), por lo que el impacto de la perdida de precision no esta cuantificado.
- El checkpoint no lo entrena ni mantiene RadixArk; las limitaciones del modelo base se heredan de tencent/Hy4.1-flash.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta documentado.
- La licencia Tencent Hy License puede imponer restricciones para uso comercial; es necesario revisar el texto completo antes de desplegar en produccion.
- Requiere `--trust-remote-code` en SGLang.
- Riesgo de alucinacion no evaluado en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RadixArk/Hy4.1-flash-NVFP4
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Licencia: https://huggingface.co/tencent/Hy4.1-flash/blob/main/LICENSE
- Model card del modelo base: https://huggingface.co/tencent/Hy4.1-flash
- NVIDIA Model Optimizer: https://github.com/NVIDIA/Model-Optimizer
- SGLang: https://github.com/sgl-project/sglang
- Cookbook de SGLang para Hy4.1-flash: https://docs.sglang.io/cookbook/autoregressive/Tencent/Hy4.1-flash
