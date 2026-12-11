# OpenTensorLab/Qwen4-35B-A3B-GPTQ

## Resumen

Qwen4-35B-A3B-GPTQ es una cuantizacion de 4 bits del modelo multimodal Qwen4-35B-A3B desarrollada por OpenTensorLab. Se trata de un transformer de tipo Mixture of Experts (MoE) con 35B parametros totales y 3B parametros activos por token, orientado a tareas de imagen-texto-a-texto. La cuantizacion emplea el formato W4A16 (pesos de 4 bits, activaciones de 16 bits) mediante RTN (Round-To-Nearest) a traves de Intel AutoRound, con disposicion `auto_gptq`, `group_size=128` y cuantizacion simetrica.

El modelo base incorpora innovaciones arquitectonicas notables: atencion dispersa Qwen Sparse Attention (QSA) en 10 capas, capas de atencion lineal Gated DeltaNet, un embedding lexico parametrizado (PLE) de 20B con tabla N-gram de 10M entradas, y una capa de Multi-Token Prediction (MTP) de 2B para decodificacion especulativa. La cuantizacion preserva en BF16 los componentes criticos para precision y compatibilidad de kernels (encoder visual, atencion lineal, expertos compartidos, routers, indexadores QSA, PLE y cabezal MTP).

Es relevante porque permite servir un modelo MoE multimodal de 35B en una unica GPU profesional (RTX PRO 600) con un footprint de pesos de 25.84 GiB, manteniendo decodificacion especulativa MTP y un throughput de 300-400 tok/s en un solo stream. Requiere una build especifica de vLLM (`vllm/vllm-openai:qwen4`) que incluya el soporte de `Qwen4MoeForConditionalGeneration`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal con Qwen Sparse Attention (QSA), Gated DeltaNet linear attention, PLE y MTP |
| Parametros totales | 27.873.163.155 (segun safetensors); el autor declara 35B totales incluyendo 20B de PLE y 2B de MTP |
| Parametros activos | 3B por token |
| Longitud de contexto | 32k verificados en la configuracion de servicio (no se especifica el maximo nativo) |
| Tipos de cuantizacion | W4A16 (4-bit pesos, 16-bit activaciones), RTN, GPTQ, group_size=128, sym=True |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (layout `auto_gptq`), cuantizacion 4-bit con modulos preservados en BF16 |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 40 capas MoE y 256 expertos enrutados por capa, mas expertos compartidos. Incorpora 10 capas de Qwen Sparse Attention (QSA) con indexadores propios, capas de atencion lineal Gated DeltaNet, conexiones hiperbolicas con restriccion de variedad (Manifold-Constrained Hyper-Connections) y un embedding lexico parametrizado (PLE) de 20B con una tabla N-gram de 10M entradas. Dispone ademas de un cabezal de Multi-Token Prediction (MTP) de 2B para decodificacion especulativa. El pipeline es image-text-to-text, por lo que incluye un encoder visual.

La cuantizacion se genero con Intel AutoRound 0.18.0.dev355 en modo RTN con `iters=1`, sin el ajuste fino multi-iteracion SignRound. Se calibró con `NeelNanda/pile-10k` (256 muestras, longitud 2048). Se cuantizaron 30.760 de las 31.434 capas lineales: todos los expertos enrutados de las 40 capas MoE y todas las proyecciones q/k/v/o de las 10 capas QSA. El resto (encoder visual, atencion lineal, expertos compartidos, routers, hiper-conexiones, indexadores QSA, PLE, MTP y `lm_head`) se preserva en BF16. Los pesos MTP se sincronizaron con la actualizacion `1207` del modelo base. No se dispone de informacion sobre el dataset de preentrenamiento del modelo base ni sobre fases de RLHF/DPO.

## Capacidades

- Generacion de texto y razonamiento con modo thinking configurable (`reasoning_effort`: `xhigh`, `high`, `low`, `off`).
- Procesamiento multimodal imagen-texto-a-texto (pipeline `image-text-to-text`).
- Generacion de codigo y matematicas (el ejemplo de la model card incluye funciones Python).
- Tool calling / function calling nativo, con parser `qwen4` en vLLM y flag `--enable-auto-tool-choice`.
- Razonamiento multi-paso y soporte de agentes mediante parser de razonamiento dedicado.
- Decodificacion especulativa MTP con 3 tokens especulativos por paso (longitud media de aceptacion 2.39-2.85).
- Preservacion del contenido de razonamiento entre turnos (`preserve_thinking`).
- Capacidades multilingues: no disponible.

## Casos de uso

- Atencion al cliente automatizada: con 32k de contexto verificado y KV cache fp8 de 54.24 GiB en una RTX PRO 600, permite 57.6x de concurrencia a 32K, adecuado para conversaciones multi-turno con historial largo.
- Generacion de codigo en produccion: el soporte de tool calling y el parser `qwen4` permiten integrarlo en pipelines de CI/CD y asistentes de IDE con llamadas a herramientas.
- Analisis de documentos con imagenes: el encoder visual preservado en BF16 permite procesar capturas, diagramas y formularios junto con texto.
- Agentes autonomos multi-paso: el modo thinking con `reasoning_effort` ajustable y la decodificacion MTP de 300-400 tok/s facilitan bucles de razonamiento con baja latencia.
- Servicio de inferencia economico: el footprint de 25.84 GiB de pesos en una sola GPU profesional abarata el coste por token frente a servir el modelo en BF16.
- Procesamiento batch de clasificacion y extraccion: la alta concurrencia (1.843.200 tokens de KV cache) permite lotes grandes de resumenes o extraccion estructurada.
- Asistente de investigacion con razonamiento profundo: el modo `xhigh` con preservacion de thinking es util para tareas analiticas de varios pasos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos de rendimiento son de serving:

| Metrica | Valor |
|---|---|
| Pesos + memoria no-torch en GPU | 25.84 GiB |
| Memoria pico de activaciones + CUDA graphs | 5.29 GiB (3.41 + 1.88) |
| KV cache disponible (fp8, 32k) | 54.24 GiB / 1.843.200 tokens / 57.60x concurrencia |
| Longitud media de aceptacion MTP | 2.39-2.85 tokens por paso |
| Throughput single-stream | 300-400 tok/s |

## Requisitos de hardware

- VRAM estimada: 25.84 GiB de pesos mas 5.29 GiB de activaciones y CUDA graphs; en total en torno a 31 GiB sin contar KV cache.
- GPU verificada: RTX PRO 600 (unica GPU, `--gpu-memory-utilization 0.90`).
- No cabe en GPUs consumer de 24 GB (RTX 4090) con el margen de KV cache indicado; requeriria reducir `max-model-len` o usar GPUs de 32 GB o mas.
- Despliegue: exclusivamente vLLM mediante la imagen `vllm/vllm-openai:qwen4` (o build con soporte `Qwen4MoeForConditionalGeneration` / `Qwen4Exp`). Las releases estables de vLLM no lo soportan aun.
- Requiere `--dtype bfloat16` obligatoriamente (el kernel QSA lanza `NotImplementedError` en float16).
- El embedding N-gram PLE (10M entradas) se fija automaticamente en RAM de host.
- Opciones de despliegue alternativas (llama.cpp, Ollama, TGI): no disponibles para esta arquitectura.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de benchmarks ni especificaciones de modelos comparables de la misma categoria (MoE multimodal de ~35B con cuantizacion 4-bit).

## Limitaciones y advertencias

- La cuantizacion RTN con `iters=1` omite el ajuste fino SignRound, por lo que la perdida de calidad puede ser mayor que en cuantizaciones GPTQ con calibracion multi-iteracion.
- Requiere una build no estable de vLLM; las releases estables no incluyen soporte para esta arquitectura, lo que complica el despliegue en produccion.
- El uso de `float16` esta bloqueado por el kernel QSA; obliga a `bfloat16`.
- El modelo base es de diciembre de 2026 y no se dispone de datos de benchmarks ni de evaluacion de sesgos; el riesgo de alucinacion no esta cuantificado.
- Idiomas soportados no disponibles; no se puede garantizar cobertura multilingue.
- Licencia apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen4-35B-A3B por si difieren.
- El consumo de RAM de host es relevante por la tabla PLE de 10M entradas fijada en memoria del sistema.
- No se dispone de informacion sobre el dataset de entrenamiento ni sobre alineacion (RLHF/DPO) del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/OpenTensorLab/Qwen4-35B-A3B-GPTQ
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Intel AutoRound: https://github.com/intel/auto-round
- Paper de referencia GPTQ: https://arxiv.org/abs/2309.05516
