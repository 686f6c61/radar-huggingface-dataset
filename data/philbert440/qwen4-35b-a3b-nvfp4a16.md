# philbert440/Qwen4-35B-A3B-NVFP4A16

## Resumen

Qwen4-35B-A3B-NVFP4A16 es una cuantización GPTQ en formato NVFP4A16 del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario philbert440. El objetivo no es otro que hacer viable la inferencia del modelo original en BF16 sobre GPUs Tesla V100 de 32 GB (arquitectura Volta, SM70), que carecen de soporte nativo para los formatos de 4 bits modernos (FP8/FP4 de Blackwell y Hopper) y que históricamente han quedado fuera de las optimizaciones de vLLM. El resultado es un checkpoint de 46,9 GB que conserva el contexto nativo completo de 1.048.576 tokens, la torre de visión y la decodificación especulativa DFlash2.

La cuantización aplica 4 bits E2M1 a los pesos de los expertos enrutados del MoE, con escalas de bloque E4M3FN de grupo 16 y escala global en float32, mientras preserva en precisión de origen las embeddings, el `lm_head`, la atención, la atención lineal GDN, los expertos compartidos, los routers y los módulos visuales. Se distribuye con licencia Apache 2.0 y está pensada para servirse con un fork específico de vLLM (1Cat-vLLM 1.6.1+cu128.qwen4sm70) que añade kernels SM70.

Es relevante ahora porque demuestra que un MoE multimodal de más de 56.000 millones de parámetros totales puede ejecutarse en hardware de 2017 con throughput razonable, lo que abarata enormemente el despliegue de modelos de contexto millonario en infraestructura legacy.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen4_moe) con atención lineal GDN, hyper-connections y módulo MTP; torre de visión integrada |
| Parametros totales | 56.823.261.843 |
| Parametros activos | 35B (denominación A3B del modelo base; el desglose exacto de parámetros activos no está disponible en la información proporcionada) |
| Longitud de contexto | 1.048.576 tokens (rope_type default, rope_theta 10000000, sin escalado YaRN/RoPE) |
| Tipos de cuantizacion | NVFP4A16: pesos E2M1 4-bit, escalas de bloque E4M3FN con group_size=16, escala global float32, formato compressed-tensors `nvfp4-pack-quantized`; shards PLE en FP8; resto en precisión de origen |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (11 shards, 46,91 GB), compatible con vLLM; incluye SHA256SUMS |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con atención lineal GDN (Gated DeltaNet u operador similar de atención lineal), hyper-connections y un módulo MTP (multi-token prediction). Incorpora además una torre de visión que lo convierte en un modelo image-text-to-text. La cuantización preserva explícitamente la atención, la GDN, los expertos compartidos, los routers, las hyper-connections, el MTP y todos los módulos `visual.*` en su precisión original, de modo que solo los expertos enrutados se comprimen a 4 bits.

El proceso de cuantización emplea GPTQ por capas con búsqueda de clipping basada en Hessiano diagonal sobre todos los expertos enrutados. La calibración usa 2.097.152 tokens (1.024 secuencias de 2.048 tokens): 512 de OpenThoughts3-1.2M, 256 de Magpie-Reasoning-V1-150K y 256 de wikitext-2-raw-v1, una mezcla que equilibra razonamiento, instrucciones y texto genérico. Los 128 shards PLE (n-gram) se cuantizan globalmente a FP8 (160.003.584 filas, 19,074 GiB). El autor indica que el checkpoint fue "hill-climbed" para 1, 2 y 4 V100 de 32 GB. No se dispone de información sobre el entrenamiento original del modelo base (número de tokens, composición del dataset, RLHF/DPO) en la documentación proporcionada.

## Capacidades

- Generación de texto y razonamiento multi-step, con modo thinking (parser `qwen3` en vLLM).
- Comprensión de imágenes y texto (pipeline image-text-to-text), con torre de visión preservada en precisión original.
- Tool calling / function calling, con parser `qwen3_coder` y `--enable-auto-tool-choice`.
- Capacidades de agente y razonamiento encadenado, verificado en el benchmark interno `mm_tool` (3/3 en thinking, tool y vision).
- Contexto extremo de 1.048.576 tokens, validado con prueba needle-in-a-haystack (9/9 a 1M en TP=4).
- Decodificación especulativa DFlash2 con k=7 tokens especulativos.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Análisis de repositorios completos: con 1M tokens de contexto, el modelo puede ingerir un monorepo mediano y responder preguntas de arquitectura o refactorización sin trocear el código, algo crítico para tareas de comprensión global.
- Procesamiento de documentación técnica extensa y contratos: la ventana de 1M tokens permite resumir o extraer cláusulas de manuales de cientos de páginas en una sola pasada, manteniendo coherencia entre secciones.
- Agentes con tool calling sobre infraestructura legacy: el soporte de function calling y el parser `qwen3_coder` permiten integrarlo en pipelines de automatización de operaciones (consulta de APIs, ejecución de scripts) sobre servidores con V100 ya amortizadas.
- Atención al cliente multimodal: al aceptar imagen y texto, puede gestionar tickets con capturas de pantalla o diagramas y conversaciones multi-turno largas, aprovechando el contexto extendido para conservar el historial completo.
- Extracción de información de documentos escaneados: la torre de visión combinada con contexto largo permite procesar lotes de facturas, formularios o informes y devolver estructuras JSON mediante tool calling.
- Investigación académica con presupuesto limitado: universidades con clústeres de V100 pueden servir un modelo de 56B multimillonario en contexto sin migrar a H100, gracias a los kernels SM70 del fork de vLLM.
- Generación de código en producción: con decodificación especulativa DFlash2 k=7 y throughput de hasta 784 tok/s en 4×V100 (C8), es viable como backend de autocompletado o generación en lote en pipelines de CI/CD.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre V100-SXM2-32GB sin throttling, con 1Cat-vLLM 1.6.1+cu128.qwen4sm70, DFlash2 k=7 y KV en INT8:

| Config | C1 T=0.0 (tok/s) | C1 T=1.0 (tok/s) | C2 / C4 / C8 (tok/s) | Decode 1M / Needle | mm_tool |
|---|---:|---:|---:|---:|---|
| 1× V100 (TP=1, Host-KV 131K) | 142,3–179,4 | 188,0 | — | 73,0 tok/s · 9/9 | 3/3 |
| 2× V100 (TP=2 NV2, GPU 1M) | 254,0 | 174,1 | 338,2 / 487,8 / — | — | 3/3 |
| 4× V100 (TP=4, GPU 1M) | 302,0–396,7 | 250,8–289,4 | 419,2–435,4 / 598,0–608,6 / 761,8–784,1 | 142,3 tok/s · 9/9 | 3/3 |

| Benchmark | Resultado |
|---|---|
| GPQA Diamond (198/198, TP=4, DFlash2 k=7, xhigh) | 168/198 (84,85 %), 0 errores |
| WikiText-2 perplexity (seq_len 2048, stride 512, 578 ventanas) | 6,7006 |

No se han publicado resultados comparativos con otros modelos (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM: el checkpoint ocupa 46,91 GB en disco; en TP=1 requiere prácticamente toda la memoria de una V100 de 32 GB más offload de KV a host (131K tokens) y 20 GiB de PLE en host. En TP=2 se recomiendan 10 GiB de PLE en host; en TP=4 todo el KV, PLE y visión residen en GPU.
- GPU validadas: 1, 2 o 4× Tesla V100-SXM2-32GB (SM70). No hay datos publicados para A100, H100, RTX 4090 u otras arquitecturas; el formato NVFP4A16 con kernels SM70 es específico de este fork de vLLM, por lo que en GPUs más modernas conviene usar el checkpoint AWQ o GGUF de la misma familia.
- Consumer GPU: no hay evidencia de que quepa en una RTX 4090 (24 GB) sin cuantización adicional; el tamaño del checkpoint (46,9 GB) lo impide en una sola tarjeta.
- Despliegue: vLLM con el wheel 1Cat-vLLM 1.6.1+cu128.qwen4sm70 (sha256 4413b4fa…); scripts en `philbert440/qwen4-v100`. Alternativas de la familia: AWQ (W4A16), GGUF (imatrix + MTP + mmproj) y MLX 4/6-bit.
- Latencia y throughput: ver tabla de benchmarks; en TP=4 se alcanzan 761,8–784,1 tok/s con 8 peticiones concurrentes y 142,3 tok/s de decode a 1M de contexto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-NVFP4A16 (este) | 56,8B totales | 1.048.576 | Apache 2.0 | HF, vLLM SM70 | Cuantización 4-bit para V100 |
| Qwen4-35B-A3B (BF16, base) | 56,8B totales | 1.048.576 | Apache 2.0 | HF | Referencia sin cuantizar; no cabe en V100 de 32 GB |
| Qwen4-35B-A3B-AWQ (misma familia) | 56,8B totales | no disponible | Apache 2.0 | HF | W4A16-AWQ, orientado a GPUs con soporte AWQ |
| Qwen4-35B-A3B-GGUF (misma familia) | 56,8B totales | no disponible | Apache 2.0 | HF | GGUF con imatrix, MTP y mmproj para llama.cpp |

No se dispone de datos de benchmarks comparativos frente a modelos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Cuantización agresiva a 4 bits en los expertos enrutados: la perplexity en WikiText-2 (6,7006) puede degradar tareas de razonamiento fino respecto al BF16; conviene validar en el dominio propio antes de producción.
- Dependencia de un fork no oficial de vLLM (1Cat-vLLM) y de kernels SM70 específicos: no funciona con vLLM upstream ni con versiones estándar, lo que complica el mantenimiento y la actualización.
- El formato NVFP4A16 está pensado para V100; en GPUs más modernas el rendimiento puede ser subóptimo o directamente no funcionar.
- Sin información sobre idiomas soportados ni sobre sesgos del modelo base; se desconoce el comportamiento en castellano y otras lenguas distintas del inglés.
- Riesgo de alucinación inherente a los modelos generativos, agravado en contextos muy largos donde la recuperación de información puede degradarse pese al needle 9/9.
- El autor reporta 0 descargas y 1 like en el momento de la ficha: es un artefacto reciente y poco validado por la comunidad, sin revisión independiente de los benchmarks.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los términos de Qwen deben verificarse por separado; la model card no detalla restricciones adicionales.
- El offload de PLE y KV a host en TP=1 y TP=2 introduce dependencia del ancho de banda PCIe y de la RAM del sistema, lo que puede limitar el throughput en servidores mal dimensionados.

## Enlaces

- Hugging Face: https://huggingface.co/philbert440/Qwen4-35B-A3B-NVFP4A16
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio del motor y recetas: https://github.com/philbert440/qwen4-v100
- Modelo especulativo DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Cuantización AWQ: https://huggingface.co/philbert440/Qwen4-35B-A3B-AWQ
- Cuantización GGUF: https://huggingface.co/philbert440/Qwen4-35B-A3B-GGUF
- Cuantización MLX 4-bit: https://huggingface.co/philbert440/Qwen4-35B-A3B-MLX-4bit
- Cuantización MLX 6-bit: https://huggingface.co/philbert440/Qwen4-35B-A3B-MLX-6bit
