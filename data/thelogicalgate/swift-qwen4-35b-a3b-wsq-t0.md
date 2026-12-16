# thelogicalgate/Swift-Qwen4-35B-A3B-WSQ-T0

## Resumen

Swift-Qwen4-35B-A3B-WSQ-T0 es una cuantización WSQ (tier T0) del modelo multimodal ukisai/Swift-Qwen4-35B-A3B, publicada por el usuario thelogicalgate. Se distribuye en formato MLX y está pensada para ejecutarse en Macs con Apple Silicon mediante MLX-Serve, una implementación de inferencia nativa para macOS arm64. El modelo combina una arquitectura MoE (Mixture of Experts) con un codificador de visión BF16 heredado del upstream Qwen3-VL ViT, lo que permite tareas de image-text-to-text.

La relevancia de esta ficha radica en que empaqueta un modelo de 35B parámetros totales con solo 3B activos en un tamaño en disco de 27,4 GB y un consumo de RAM activa de 15,4 GiB a 64K de contexto, lo que lo hace viable en Macs de 16-24 GB. La cuantización T0 aplica 2,15 bits a los bancos de expertos MoE enrutados y 8 bits (g64) a las capas densas, atención, GDN, expertos compartidos, lm_head y cabeza MTP, con un tronco efectivo de 3,13 bpw. El autor reporta una retención de calidad del 98,9% frente a MLX 8-bit.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Qwen4 MoE) con codificador de visión Qwen3-VL ViT y cabeza MTP nativa |
| Parametros totales | 35B (A3B, según el nombre del modelo; recuento no verificado) |
| Parametros activos | 3B (A3B, según el nombre del modelo; no verificado) |
| Longitud de contexto | 64K (contexto de referencia usado en las mediciones de RAM) |
| Tipos de cuantizacion | WSQ T0: 2,15-bit MoE enrutado + 8-bit g64 denso; visión BF16; tabla n-gram 4-bit g32 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo base es ukisai/Swift-Qwen4-35B-A3B, un transformer MoE con 35B parámetros totales y 3B activos por token, que incluye un codificador de visión BF16 (Qwen3-VL ViT) y una cabeza de decodificación especulativa MTP (Multi-Token Prediction) nativa. La cuantización WSQ-T0 mantiene en alta precisión las capas sensibles (atención densa, GDN, expertos compartidos, lm_head y cabeza MTP en 8-bit g64; embeddings, routers, norms y visión en BF16) y comprime los 120 bancos de expertos MoE enrutados a 2,15 bits. Adicionalmente incluye una tabla n-gram de 4 bits (g32) de 12,8 GB mapeada en CPU bajo demanda.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base. La innovación técnica destacable de esta variante es el esquema WSQ (Weight-Specialized Quantization) para bancos de expertos MoE, que permite reducir el tronco a 3,13 bpw efectivos manteniendo el 98,9% de la calidad de MLX 8-bit, junto con la decodificación especulativa mediante la cabeza MTP nativa.

## Capacidades

- Generación de texto y razonamiento en el modelo base Qwen4 MoE.
- Procesamiento multimodal image-text-to-text mediante el codificador de visión BF16 Qwen3-VL ViT.
- Decodificación especulativa nativa mediante cabeza MTP incluida en 8-bit g64.
- Capacidades de código y matemáticas heredadas del modelo base (no se detallan benchmarks específicos en la información disponible).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible (idiomas no especificados).
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Asistente multimodal local en Mac: el modelo puede procesar imágenes y texto en un Mac de 16-24 GB gracias a los 15,4 GiB de RAM activa a 64K de contexto, permitiendo consultas sobre capturas, documentos escaneados o fotografías sin enviar datos a la nube.
- Generación de código asistida en local: con 238-245 tok/s en decodificación de código usando GPU PLE en un M5 Max, es adecuado para autocompletado y revisión de código en entornos de desarrollo con requisitos de privacidad.
- Procesamiento de documentos largos: la ventana de 64K tokens permite resumir, extraer información y responder preguntas sobre contratos, informes o artículos extensos en una sola pasada.
- Análisis de imágenes técnicas: el codificador de visión BF16 permite describir diagramas, gráficos o capturas de interfaz con fidelidad de precisión completa, útil para documentación técnica automatizada.
- Servidor de inferencia personal con MLX-Serve: el modelo puede exponerse mediante la API de MLX-Serve en macOS arm64, integrándose en flujos de trabajo locales que requieran un endpoint compatible con OpenAI.
- Prototipado de agentes con decodificación especulativa: la cabeza MTP incluida acelera la generación en escenarios de razonamiento multi-paso donde la latencia por token es crítica.
- Evaluación de cuantizaciones extremas: como referencia reproducible de cuantización WSQ T0 con 98,9% de retención de calidad, útil para investigadores que comparan esquemas de compresión MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor reporta métricas internas de calidad y rendimiento:

| Metrica | Valor |
|---|---|
| Calidad retenida (376 items en vivo, vs MLX 8-bit) | 98,9% (-1,0 pp) |
| Calidad vs MLX 2-bit | +1,6 pp |
| Throughput decodificación (M5 Max 40-GPU, CPU-PLE) | 150 tok/s |
| Throughput decodificación (código, GPU PLE) | 238-245 tok/s |
| Prefill a 16K contexto | 2.649 t/s |
| Tamano en disco | 27,4 GB (13,7 GB tronco LM + 0,89 GB visión BF16 + 12,8 GB tabla n-gram 4-bit) |
| RAM activa a 64K contexto | 15,4 GiB (+0,83 GiB con visión) |

## Requisitos de hardware

- RAM activa: 15,4 GiB a 64K de contexto sin visión; 16,2 GiB con el codificador de visión BF16 activado.
- GPU recomendadas: Apple Silicon (M-series), con M5 Max 40-GPU como referencia de medición; el modelo está diseñado para Macs de 16-24 GB.
- Cabe en GPU consumer: sí, en Macs con Apple Silicon de 16 GB o más (pasar `--no-vision` en Macs de 16 GB para liberar 0,83 GiB).
- Opciones de despliegue: MLX-Serve v26.12.4 o v26.12.2 (macOS arm64) con el plugin nativo `wsq.dylib v1.0.3` obligatorio; no es compatible con vLLM, llama.cpp, Ollama ni TGI en el momento de la publicación.
- Latencia y throughput: 150 tok/s con CPU-PLE y 238-245 tok/s con GPU PLE en decodificación de código; 2.649 t/s en prefill a 16K.
- La tabla n-gram de 12,8 GB se mapea en CPU bajo demanda (0 VRAM GPU salvo que se active GPU PLE con `--ple-gpu`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad vs MLX 8-bit | Disco | RAM activa @ 64K | Licencia |
|---|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-WSQ-T0 | 35B / 3B activos | 64K | 98,9% | 27,4 GB | 15,4 GiB | Apache-2.0 |
| Swift-Qwen4-35B-A3B-WSQ-T1 | 35B / 3B activos | 64K | 98,9% | 29,5 GB | 17,4-18,7 GiB | Apache-2.0 |
| Swift-Qwen4-35B-A3B-WSQ-T2 | 35B / 3B activos | 64K | 100,1% | 31,5 GB | 19,1-19,5 GiB | Apache-2.0 |
| Swift-Qwen4-35B-A3B-WSQ-Cal-T0 | 35B / 3B activos | 64K | no disponible (KL 0,179 en 40 capas) | no disponible | no disponible | Apache-2.0 |

No se dispone de comparativas con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- Requiere un plugin nativo cerrado (`wsq.dylib v1.0.3`, binario precompilado de código cerrado) que se ejecuta en proceso con mlx-serve bajo los permisos del usuario; el autor recomienda verificar su SHA-256 y símbolos importados antes de habilitarlo.
- Sin el plugin `wsq.dylib` de la versión correspondiente de MLX-Serve, el modelo no puede decodificar los bancos de expertos WSQ.
- Solo funciona en macOS arm64 con Apple Silicon; no hay soporte para CUDA, ROCm ni CPU genérica.
- La cuantización T0 a 2,15 bits en los expertos MoE introduce una pérdida de calidad del 1,0 pp frente a MLX 8-bit; para máxima precisión se recomienda T2.
- El codificador de visión BF16 añade 0,83 GiB de RAM activa; en Macs de 16 GB debe desactivarse con `--no-vision`.
- Los idiomas soportados no están especificados en la información disponible.
- El recuento de parámetros (35B totales, 3B activos) no está verificado y procede del nombre del modelo.
- No se han publicado benchmarks estandar (MMLU, HumanEval, GSM8K) que permitan evaluar el rendimiento frente a modelos de otras familias.
- Riesgo de alucinación y sesgos: no documentados en la información proporcionada; aplican los del modelo base Qwen4.
- La licencia Apache-2.0 permite uso comercial, pero la dependencia del binario cerrado `wsq.dylib` debe evaluarse para despliegues en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thelogicalgate/Swift-Qwen4-35B-A3B-WSQ-T0
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Variante calibrada WSQ-Cal-T0: https://huggingface.co/thelogicalgate/Swift-Qwen4-35B-A3B-WSQ-Cal-T0
- Variante T1: https://huggingface.co/thelogicalgate/Swift-Qwen4-35B-A3B-WSQ-T1
- Variante T2: https://huggingface.co/thelogicalgate/Swift-Qwen4-35B-A3B-WSQ-T2
- Repositorio del plugin WSQ para MLX-Serve: https://github.com/thelogicalgate/wsq-mlx-serve
- Release v26.12.4 del plugin: https://github.com/thelogicalgate/wsq-mlx-serve/releases/tag/v1.0.3-mlx-serve-26.12.4
- Release v26.12.2 del plugin: https://github.com/thelogicalgate/wsq-mlx-serve/releases/tag/v1.0.3-mlx-serve-26.12.2
- Guía de instalación para agentes: https://github.com/thelogicalgate/wsq-mlx-serve/blob/main/AGENT_INSTALL.md
- MLX-Serve: https://github.com/ddalcu/mlx-serve
- Informe VirusTotal de `wsq.dylib v1.0.0`: https://www.virustotal.com/gui/file/78f805b8476de41a19bdf8fe527afc3cdcfb3cc464ce355aa42ffb4362ab1c15
