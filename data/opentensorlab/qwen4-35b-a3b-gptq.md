# OpenTensorLab/Qwen4-35B-A3B-GPTQ

## Resumen

Qwen4-35B-A3B-GPTQ es una cuantización de 4 bits (W4A16) del modelo multimodal Qwen/Qwen4-35B-A3B, publicada por OpenTensorLab. Se trata de un transformer de tipo Mixture-of-Experts (MoE) con 40 capas de expertos enrutados (256 expertos por capa), atención híbrida que combina Qwen Sparse Attention (QSA) con capas de atención lineal Gated DeltaNet, y un cabezal de predicción multi-token (MTP) para decodificación especulativa. El modelo base declara 35B parámetros totales con 3B activos por token, más una tabla de embeddings léxicos N-gram (PLE) de 20B entradas y una capa MTP de 2B.

La relevancia de esta publicación es doble: por un lado reduce el peso del modelo base a un formato GPTQ de 4 bits apto para servir con vLLM; por otro, documenta con detalle el procedimiento de cuantización (RTN de una iteración vía Intel AutoRound), los módulos que se mantienen en BF16 por compatibilidad de kernels y el footprint real de memoria en producción. La ficha del autor incluye una advertencia explícita: es necesario usar la imagen Docker `vllm/vllm-openai:qwen4` (o un build de vLLM con soporte de `Qwen4MoeForConditionalGeneration`, QSA y PLE), porque las versiones estables de vLLM todavía no incorporan estas arquitecturas.

El pipeline declarado es image-text-to-text, por lo que el modelo está pensado para tareas multimodales (visión y texto) además de generación de texto, razonamiento y código. La licencia es Apache 2.0. El repositorio ocupa 65,8 GB y, según los safetensors, contiene 27.873.163.155 parámetros almacenados, un dato que conviene interpretar con cautela porque la model card habla de 35B totales y el recuento del fichero puede no incluir la tabla PLE offloaded ni todos los componentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con Qwen Sparse Attention (QSA) y atencion lineal Gated DeltaNet; capa MTP de decodificacion especulativa |
| Parametros totales | 35B declarados en la model card (27.873.163.155 segun safetensors) |
| Parametros activos | 3B por token (MoE con 256 expertos enrutados por capa, 40 capas) |
| Longitud de contexto | 32k configurado en el ejemplo de despliegue de vLLM; contexto nativo maximo no disponible |
| Tipos de cuantizacion | W4A16 GPTQ (group_size=128, sym=True), generado con Intel AutoRound RTN; pesos en 4 bits, activaciones en 16 bits |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (layout auto_gptq), libreria transformers |

## Arquitectura y entrenamiento

El modelo base combina tres mecanismos de atención y cómputo: 40 capas MoE con 256 expertos enrutados cada una (más expertos compartidos y routers), 10 capas de Qwen Sparse Attention con indexadores propios, y capas de atención lineal Gated DeltaNet. A ello se suma una capa de Parameterized Lexical Embedding (PLE) con una tabla N-gram de 10 millones de entradas, y un cabezal Multi-Token Prediction (MTP) que actúa como draft model para decodificación especulativa. La cuantización preserva en BF16 el encoder visual, las capas `linear_attn.*`, los expertos compartidos y routers, las conexiones hiperbólicas, los indexadores QSA, el módulo PLE, el cabezal MTP y `lm_head`; se cuantizan 30.760 de las 31.434 capas lineales (todos los expertos enrutados y las proyecciones q/k/v/o de las capas QSA).

El proceso de cuantización usó Intel AutoRound 0.18.0.dev355 en modo RTN (una iteración, sin el ajuste multi-iteración SignRound), con calibración sobre NeelNanda/pile-10k (256 muestras, longitud de secuencia 2048). No se dispone de información sobre el dataset de entrenamiento del modelo base, el número de tokens procesados ni si hubo fases de RLHF o DPO. La model card menciona modos de razonamiento configurables (`reasoning_effort` con valores `xhigh`, `high`, `low`, `off`), lo que sugiere un ajuste específico para cadenas de pensamiento, pero no se detalla el procedimiento.

## Capacidades

- Generación de texto y razonamiento multi-paso con modo de pensamiento configurable (`reasoning_effort`: `xhigh`, `high`, `low`, `off`) y preservación opcional del bloque de razonamiento (`preserve_thinking`).
- Procesamiento multimodal image-text-to-text: el pipeline declarado incluye entrada de imagen y texto, con encoder visual preservado en BF16.
- Generación de código: el ejemplo de la model card incluye una petición de función Python, y el parser de tool calling `qwen4` está soportado en vLLM.
- Tool calling y function calling: `--enable-auto-tool-choice` y `--tool-call-parser qwen4` en el despliegue de referencia.
- Decodificación especulativa con MTP: `num_speculative_tokens=3` verificado con longitud media de aceptación de 2,39 a 2,85 tokens por paso.
- Soporte de agentes y razonamiento multi-paso mediante el parser de razonamiento `qwen4`.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Atención al cliente multimodal: el modelo acepta imágenes y texto, y con 32k de contexto configurado puede gestionar conversaciones multi-turno con historial largo e imágenes adjuntas (capturas, facturas, productos).
- Generación de código en producción: el soporte de tool calling y el parser `qwen4` permiten integrarlo en pipelines de CI/CD o asistentes de IDE que invocan funciones externas (ejecutar tests, consultar repositorios).
- Agentes autónomos con razonamiento multi-paso: el modo `reasoning_effort` y el parser de razonamiento permiten separar la cadena de pensamiento de la respuesta final, útil en orquestadores de agentes.
- Análisis de documentos con imagen: al preservar el encoder visual en BF16 y aceptar entradas image-text, sirve para extracción de información de capturas, diagramas o formularios.
- Servicio de inferencia de alto throughput: con 54,24 GiB de KV cache en fp8 y 57,60x de concurrencia a 32k, es adecuado para despliegues con muchas peticiones simultáneas en una sola GPU.
- Generación asistida de baja latencia: la decodificación especulativa MTP ofrece 300-400 tok/s en single-stream en una RTX PRO 600, útil para autocompletado o chat interactivo.
- Razonamiento matemático y analítico: el modo de pensamiento `xhigh` está pensado para tareas que requieren cadenas de razonamiento largas, como problemas de lógica o cálculo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta métricas de despliegue: footprint de pesos y memoria no-torch de 25,84 GiB, pico de activaciones y CUDA graphs de 5,29 GiB, KV cache fp8 de 54,24 GiB (1.843.200 tokens, 57,60x de concurrencia a 32k), y aceptación media de 2,39-2,85 tokens por paso con MTP.

## Requisitos de hardware

- VRAM estimada para inferencia: 25,84 GiB de pesos más memoria no-torch, más 5,29 GiB de pico de activaciones y CUDA graphs; el total depende del contexto y de la KV cache configurada.
- KV cache: 54,24 GiB en fp8 con `--max-model-len 32k` y `--gpu-memory-utilization 0.90` en el ejemplo verificado.
- GPU recomendadas: RTX PRO 600 verificada en la model card; se requiere una GPU con al menos ~32-40 GiB de VRAM para el escenario base y más para contextos largos o alta concurrencia.
- Cabe en GPU consumer: no confirmado; el footprint de pesos (25,84 GiB) más activaciones y KV cache excede la VRAM de una RTX 4090 (24 GiB) en la configuración documentada.
- Opciones de despliegue: vLLM con la imagen `vllm/vllm-openai:qwen4` (obligatoria por el momento); llama.cpp, Ollama y TGI no están documentados para esta arquitectura.
- Latencia y throughput: 300-400 tok/s en single-stream con MTP en RTX PRO 600; no hay datos de throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-GPTQ (este) | 35B totales / 3B activos (MoE) | 32k configurado | Apache 2.0 | Hugging Face, requiere vLLM con soporte qwen4 |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos (MoE) | no disponible | Apache 2.0 | Hugging Face |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros modelos comparables de la misma categoría (MoE multimodal de ~35B con cuantización de 4 bits) en la documentación proporcionada.

## Limitaciones y advertencias

- Compatibilidad de vLLM restringida: es obligatorio usar la imagen `vllm/vllm-openai:qwen4` o un build con soporte de `Qwen4MoeForConditionalGeneration`, QSA y PLE; las versiones estables no funcionan.
- `--dtype bfloat16` es obligatorio: el kernel QSA lanza `NotImplementedError` si se carga en float16.
- La cuantización RTN de una sola iteración (sin SignRound multi-iteración) puede degradar la calidad frente a una cuantización GPTQ con ajuste, especialmente en tareas sensibles a precisión.
- El recuento de parámetros de safetensors (27.873.163.155) no coincide con los 35B declarados; conviene verificar el inventario real antes de dimensionar infraestructura.
- Riesgo de alucinación: no cuantificado en la información disponible.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles; no se puede garantizar calidad fuera del inglés sin evaluación previa.
- La tabla PLE de 10 millones de entradas se offloadea a RAM del host, lo que exige memoria del sistema suficiente además de la VRAM.
- Licencia Apache 2.0 permite uso comercial, pero la model card no incluye cláusulas adicionales; conviene revisar la licencia del modelo base.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria del artefacto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/OpenTensorLab/Qwen4-35B-A3B-GPTQ
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Intel AutoRound: https://github.com/intel/auto-round
- Paper de referencia GPTQ: https://arxiv.org/abs/2309.05516
- RunPod (mencionado en la model card): https://runpod.io
