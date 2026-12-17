# yunsooJ/qwen4-35b-a3b-tenstorrent-qb2

## Resumen

`yunsooJ/qwen4-35b-a3b-tenstorrent-qb2` es un repositorio de despliegue e inferencia optimizada para el modelo base `Qwen/Qwen4-35B-A3B`, publicado por el usuario yunsooJ. No redistribuye pesos: contiene la configuración, los kernels y los scripts necesarios para servir el modelo en hardware Tenstorrent (4 ASIC Blackhole P300c en configuración `1x4` `FABRIC_1D`, con 128 GB de GDDR6 y 256 GB de DDR5 de host).

El problema que resuelve es la ejecución eficiente de un modelo MoE de 35B parámetros totales con arquitectura híbrida (Gated DeltaNet más sparse attention QSA) y ventana de contexto de 1M tokens sobre aceleradores Tenstorrent, mediante vLLM 0.31.0 con el plugin `vllm_tt_plugin`, TTNN/TT-Metal y kernels C++ Tensix personalizados. Es relevante porque demuestra decodificación especulativa multi-paso, indexado disperso de atención por bloques y caché KV paginada en BFP8 sobre silicio no-GPU, con resultados medidos en hardware real.

La ficha se basa únicamente en la model card del repositorio; los datos del modelo base que no aparecen en ella se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida: Gated DeltaNet (30 capas) + QSA sparse attention (10 capas), M-RoPE, Multi-Token Prediction (MTP) |
| Parametros totales | 35B (según el nombre del modelo base) |
| Parametros activos | A3B, aproximadamente 3B activos (según el nombre del modelo base) |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | Caché KV en BFP8 (`ttnn.bfloat8_b`); cuantización de pesos no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos oficiales de `Qwen/Qwen4-35B-A3B` descargados al caché local de Hugging Face; formato concreto no disponible |

## Arquitectura y entrenamiento

El modelo base combina 30 capas de Gated DeltaNet con 10 capas de atención QSA (Qwen Sparse Attention) con indexador nativo por bloques de 128 tokens y presupuesto `budget=2048`, lo que mantiene un coste de atención aproximadamente constante `O(2K)` hasta 1M de contexto. Incluye M-RoPE, proyecciones `index_qk_proj` con `q/k_layernorm` y agregación `relu().sum(heads)` seguida de máximo por bloque y top-16 más sink. El repositorio no documenta el entrenamiento del modelo base (tokens, composición del dataset, RLHF/DPO): no disponible.

Las innovaciones del repositorio son de inferencia. Destacan: un kernel C++ Tensix multi-cabeza para Gated DeltaNet que recorre todas las cabezas por núcleo en un solo lanzamiento sobre 110 núcleos Blackhole (`PCC=1.000000`); kernels multi-paso `T=4/8/16` para verificación especulativa de GDN y convolución causal con SiLU y rollback hasta `T=29`; caché KV paginada en BFP8 con `block_size=128` que duplica la capacidad (2.101.248 tokens KV activos en 10,65 GiB por chip, permitiendo `1x1M` o `32x64K` concurrentes); y decodificación especulativa N-gram nativa de vLLM (`num_speculative_tokens=15`, `prompt_lookup_max=5`, `prompt_lookup_min=3`) más MTP con `max_mtp_draft=3`.

## Capacidades

- Generación de texto con decodificación de hasta 1M tokens de contexto y recuperación verbatim (needle) verificada a más de 522.000 tokens de profundidad.
- Razonamiento multi-paso con modo de pensamiento activable (etiquetas think), medido en 76,1 tok/s con `temp=0.7`.
- Generación y edición de código, con refactorización a 50% de profundidad de contexto y generación de código nuevo a 45,24 tok/s.
- Tool calling mediante el parser personalizado `Qwen4ToolParser` (`--tool-call-parser qwen4`), verificado con OpenCode.
- Integración con API compatible con OpenAI (`vllm serve :8000`), OpenWebUI y LiteLLM (`:4000`).
- Continuous batching nativo con `max_num_seqs=32`, prefill troceado y muestreo `topk(32)` en dispositivo.
- Decodificación especulativa N-gram y MTP multi-paso (`T=4/8/16`).

## Casos de uso

- Atención al cliente automatizada: el modelo sostiene conversaciones multi-turno con hasta 32 secuencias concurrentes y 1M de contexto por secuencia, con 426,5 tok/s en ventana de decodificación y 329,0 tok/s end-to-end en 32 flujos SSE simultáneos.
- Análisis de repositorios y documentos extensos: el indexador QSA con presupuesto 2048 mantiene 32,28 tok/s a 65.069 tokens y permite needle retrieval a más de 522.000 tokens, adecuado para búsqueda verbatim sobre bases de código o contratos largos.
- Asistentes de programación en IDE (OpenCode): el tool calling con `Qwen4ToolParser` y la edición de código a 206,3 tok/s con `temp=0.7` lo hacen apto para agentes de refactorización sobre archivos grandes.
- Generación de código en pipelines de CI/CD: la generación de código nuevo a 45,24 tok/s sin degradación respecto a contexto corto permite integrarlo en tareas de autocompletado y revisión automatizada.
- Servicio de inferencia self-hosted con API OpenAI: el despliegue vía `vllm serve` con plugin Tenstorrent expone endpoints estándar consumibles por LiteLLM y OpenWebUI sin cambios en el cliente.
- Procesamiento de contexto masivo de un solo usuario: con el motor especulativo `T=16` alcanza 213,94 tok/s en recuperación verbatim a 1M de contexto, útil para resúmenes y preguntas sobre corpus completos.
- Evaluación de hardware alternativo a GPU: sirve como referencia reproducible para medir rendimiento de MoE híbridos sobre Blackhole P300c con kernels Tensix personalizados.

## Benchmarks y rendimiento

Resultados medidos en hardware real (4x Blackhole P300c, pesos reales de 40 capas) según la model card:

| Escenario | Configuracion | Resultado |
|---|---|---|
| Decode por lotes, 40 capas | B=1 | 34,85 tok/s (28,69 ms) |
| Decode por lotes, 40 capas | B=16 | 429,9 tok/s (+16,5%) |
| Decode por lotes, 40 capas | B=32 | 759,4 tok/s dev / 757,2 tok/s E2E |
| Decode por lotes, 40 capas | B=64 | 855,8 tok/s E2E |
| `vllm serve` en vivo | B=1 | 32,57 tok/s (30,7 ms/tok ITL) |
| `vllm serve`, 32 flujos SSE | B=32 | 426,5 tok/s decode-window / 329,0 tok/s E2E |
| Contexto 64K en vivo | 65.069 tokens | 32,28 tok/s, needle PASS, prefill 867,2 tok/s |
| Contexto 1M, motor especulativo T=16 | 1.046.528 tokens | 213,94 tok/s recuperación verbatim (6,67x vs K=0) |
| Contexto 1M, needle 50% profundidad | 1.046.528 tokens | 166,73 tok/s (5,20x), needle PASS en pos. 522.999 |
| Prefill 1M | 1.046.528 tokens | 1.036,4 tok/s constante |
| Contexto 256K, T=8 | 262.144 tokens | 144,02 tok/s (4,44x) |
| OpenWebUI via LiteLLM | temp=0.0 | 304,4 tok/s, TTFT 370 ms |
| OpenWebUI via LiteLLM | temp=0.7 | 206,3 tok/s (edición de código) |
| Decode con thinking activo | temp=0.7 | 76,1 tok/s |
| Kernel GDN multi-cabeza | B=1 / B=32 / B=64 | 0,74 ms / 5,22 ms / 8,65 ms por 30 capas (PCC=1.000000) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: 4 ASIC Tenstorrent Blackhole P300c en topología `1x4` `FABRIC_1D`, con 128 GB de GDDR6 y 256 GB de DDR5 de host.
- Caché KV en BFP8: 10,65 GiB por chip, con 2.101.248 tokens KV activos (un contexto de 1M o 32 de 64K concurrentes).
- No cabe en GPU de consumo: el despliegue depende de TT-Metal/TTNN y kernels Tensix, no de CUDA.
- Opciones de despliegue: vLLM 0.31.0 con `vllm_tt_plugin`, TTNN/TT-Metal, script `./scripts/serve_qwen4.sh start`, y frontales LiteLLM y OpenWebUI.
- Latencia y throughput: 32,57 tok/s con B=1 en `vllm serve` (30,7 ms/tok ITL); 757,2 tok/s E2E con B=32; prefill constante de 1.036,4 tok/s a 1M de contexto.
- GPU recomendadas: no aplica; no disponible información sobre ejecución en A100, H100 o RTX 4090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (este despliegue) | 35B totales / ~3B activos | 1M | 757,2 tok/s E2E a B=32 en 4x Blackhole P300c | Apache 2.0 | Pesos en `Qwen/Qwen4-35B-A3B`; despliegue en este repo |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / ~3B activos | 1M | no disponible | Apache 2.0 | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El repositorio no redistribuye pesos: es obligatorio descargar `Qwen/Qwen4-35B-A3B` al caché local de Hugging Face.
- Dependencia total de hardware Tenstorrent Blackhole P300c y de TT-Metal/TTNN; no es portable a GPU sin trabajo adicional.
- Los kernels personalizados (`ttnn.generic_op`) son específicos de la topología `1x4` y de 110 núcleos; cambios de configuración de hardware pueden invalidar los resultados.
- La decodificación especulativa N-gram cae a 32,0 tok/s en prompts sin solapamiento (0% de acierto), con `k_by_rows=((1, 15), (32, 1))`.
- El modo de pensamiento reduce el rendimiento a 76,1 tok/s frente a 206,3 tok/s sin él.
- Sesgos conocidos, riesgo de alucinación e idiomas soportados del modelo base: no disponibles en la información proporcionada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validación comunitaria.
- Licencia Apache 2.0 permite uso comercial, pero las restricciones del modelo base no se detallan en la model card.

## Enlaces

- Repositorio: https://huggingface.co/yunsooJ/qwen4-35b-a3b-tenstorrent-qb2
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
