# OpenTensorLab/OCRia-1-W4A16-LLM-Compressor

## Resumen

OCRia-1-W4A16-LLM-Compressor es una version cuantizada a 4 bits (W4A16) del modelo multimodal OCRia-1 de LlamaIndex, un modelo especializado en conversion de documentos a Markdown estructurado. El modelo original parte de Qwen/Qwen3.5-4B y ha sido ajustado especificamente para tareas de OCR, parsing de PDF, extraccion de tablas y graficos, y grounding de layout. Esta version concreta ha sido producida por OpenTensorLab mediante Intel AutoRound y empaquetada en formato Compressed-Tensors para su uso con vLLM.

El modelo resuelve el problema de la digitalizacion estructurada de documentos: convierte imagenes de paginas (PDF renderizados, escaneos) en Markdown limpio preservando estructura de tablas, formulas, graficos y jerarquia de contenido. Es relevante porque ofrece un pipeline de document parsing de calidad en un modelo de solo 3.016 millones de parametros, lo que permite desplegarlo en hardware modesto gracias a la cuantizacion W4A16.

La arquitectura subyacente es hibrida: combina capas de atencion lineal GatedDeltaNet con atencion completa y un Vision Transformer, todo sobre la base de Qwen3.5-4B. Esta version cuantizada mantiene el encoder visual, las capas de atencion lineal y los embeddings en BF16 para preservar la fidelidad de OCR, cuantizando unicamente las proyecciones de atencion completa y las capas MLP del decoder de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido (GatedDeltaNet linear attention + full self-attention + Vision Transformer), base Qwen3.5-4B |
| Parametros totales | 3.016.209.152 (dato real de safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 42k tokens (configuracion recomendada en vLLM con `--max-model-len 42k`) |
| Tipos de cuantizacion | W4A16 (4-bit pesos, 16-bit activaciones), simetrica, group_size=32; vision encoder, linear attention, embeddings y lm_head en BF16 |
| Idiomas soportados | en (ingles) |
| Licencia | ocria-1-license (licencia propia, `license: other`) |
| Formato de pesos | safetensors con Compressed-Tensors (llm-compressor); tambien disponible en variantes GPTQ y AutoRound del mismo autor |

## Arquitectura y entrenamiento

El modelo base OCRia-1 se construye sobre Qwen3.5-4B, una arquitectura hibrida que combina capas de atencion lineal recurrente GatedDeltaNet con capas de atencion completa tradicional, mas un Vision Transformer de 24 bloques con patch merger para el procesamiento de imagenes. El ajuste fino realizado por LlamaIndex esta orientado a document parsing: conversion de imagenes de paginas a Markdown, HTML estructurado, tablas y grounding de layout. El modelo incluye utilidades auxiliares como `ocria_grounding/`, `fast_layout_models/` y `parse_rl_utils/`, lo que sugiere un entrenamiento con refuerzo (RL) sobre tareas de parsing.

Esta version cuantizada aplica Intel AutoRound con `SignRoundConfig` (iters=1000, gradient_accumulate_steps=4, batch efectivo 8) sobre 512 muestras de calibracion de NeelNanda/pile-10k a longitud de secuencia 4096. La estrategia de cuantizacion selectiva preserva en BF16 el encoder visual completo (24 bloques y patch merger), todas las proyecciones de atencion lineal GatedDeltaNet (`in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b`, `out_proj`), los embeddings y el lm_head. Solo se cuantizan las proyecciones de atencion completa (q/k/v/o_proj) y las capas MLP (gate/up/down_proj) del decoder de lenguaje. Esta decision de diseno busca mantener la fidelidad en texto pequeno, formulas y etiquetas de graficos, asi como la estabilidad numerica en paginas largas.

## Capacidades

- Conversion de imagenes de documentos a Markdown estructurado, incluyendo jerarquia de titulos, listas y parrafos.
- Extraccion y reconstruccion de tablas densas preservando estructura de filas y columnas.
- Reconocimiento de formulas matematicas y notacion cientifica.
- Interpretacion de graficos y etiquetas de ejes.
- Grounding de layout: localizacion de elementos en la pagina.
- Salida en HTML estructurado ademas de Markdown.
- Procesamiento de una imagen de pagina por peticion (limite de 1 imagen por prompt en la configuracion recomendada).
- Capacidad multimodal image-text-to-text (vision + lenguaje).
- Soporte de modo thinking del template de chat de Qwen3.5, aunque la model card recomienda desactivarlo para mantener el formato de salida estructurado.
- No se documenta soporte de tool calling ni function calling en la informacion disponible.
- Capacidades multilingues limitadas al ingles segun los metadatos del modelo.

## Casos de uso

- Digitalizacion masiva de PDFs corporativos: renderizar paginas a 300 DPI (~4.1 megapixeles) y convertir cada pagina a Markdown para alimentar un indice de busqueda o un RAG sobre documentacion interna, aprovechando la preservacion de tablas y estructura.
- Extraccion de tablas de informes financieros: el modelo reconstruye tablas densas en Markdown, lo que permite posteriormente parsearlas a CSV o DataFrames para analisis automatico de balances y estados de resultados.
- Procesamiento de articulos cientificos: conversion de papers con formulas, figuras y referencias a Markdown estructurado, manteniendo la notacion matematica y las etiquetas de graficos gracias al vision encoder sin cuantizar.
- Pipeline de ingesta documental en produccion: servir con vLLM (Compressed-Tensors / Marlin kernels) detras de una API compatible con OpenAI, con prefix caching y chunked prefill para procesar lotes de paginas con latencia controlada.
- Archivado y preservacion digital: conversion de escaneos historicos a texto estructurado buscable, usando decodificacion greedy (temperature=0.0) para salidas deterministas y reproducibles.
- Extraccion de datos de facturas y albaranes: el grounding de layout permite localizar campos clave en la pagina ademas de transcribir el contenido, util para automatizacion contable.
- Preprocesado para entrenamiento de otros modelos: generar corpus Markdown de alta calidad a partir de documentos PDF para fine-tuning posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona la etiqueta `parsebench` y el repositorio incluye utilidades de evaluacion (`parse_rl_utils/`), pero no se proporcionan cifras numericas de MMLU, HumanEval, GSM8K ni de benchmarks de OCR o parsing documental.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 6.7 GB; con cuantizacion W4A16 y vision encoder en BF16, se estima un uso de VRAM en el rango de 6-10 GB para el modelo, mas la cache KV (configurable en fp8 con `--kv-cache-dtype fp8`).
- GPU recomendadas: A100, H100 o L40S para produccion con contexto largo (42k) y multiples peticiones concurrentes; RTX 4090 o RTX 3090 para uso individual.
- Cabe en GPU consumer: si, en tarjetas con 12-16 GB o mas de VRAM (RTX 4070 Ti Super, RTX 4080, RTX 4090) para una imagen por peticion y contexto moderado.
- Opciones de despliegue: vLLM >= 0.30 es el runtime objetivo (kernels Compressed-Tensors / Marlin); requiere `--trust-remote-code` y toolkit CUDA (nvcc) disponible por la compilacion de kernels Triton/CUDA de las capas hibridas de Qwen3.5. Tambien compatible con Transformers y con el ecosistema Neural Magic. No se documenta soporte de llama.cpp u Ollama en la informacion disponible.
- Configuracion recomendada de vLLM: `--max-model-len 42k`, `--kv-cache-dtype fp8`, `--gpu-memory-utilization 0.90`, `--enable-prefix-caching`, `--enable-chunked-prefill`, `--dtype bfloat16`, `--limit-mm-per-prompt '{"image": 1}'`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OCRia-1-W4A16-LLM-Compressor (este) | 3.016 M | 42k | W4A16 Compressed-Tensors | ocria-1-license | Hugging Face |
| OCRia-1-W4A16-GPTQ | 3.016 M (base) | 42k | W4A16 AutoGPTQ | ocria-1-license | Hugging Face |
| OCRia-1-W4A16-AutoRound | 3.016 M (base) | 42k | W4A16 AutoRound | ocria-1-license | Hugging Face |
| llamaindex/OCRia-1 (original) | ~4B (base Qwen3.5-4B) | no disponible | BF16 sin cuantizar | ocria-1-license | Hugging Face |

Las tres variantes cuantizadas comparten exactamente los mismos pesos de calibracion SignRound (group_size=32, simetrica) y difieren solo en el esquema de serializacion: GPTQ para kernels GPTQ/Marlin en vLLM y TGI, AutoRound para Transformers y AutoRound, y Compressed-Tensors (esta ficha) para kernels Compressed-Tensors/Marlin en vLLM y Neural Magic. No se dispone de datos de rendimiento comparativo entre variantes ni frente a otros modelos de OCR en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles segun los metadatos del modelo; el rendimiento en otros idiomas no esta documentado.
- El template de chat de Qwen3.5 activa el modo thinking por defecto, lo que rompe el formato de salida Markdown/HTML estructurado de OCRia-1; es obligatorio pasar `enable_thinking: False`.
- Se recomienda decodificacion greedy (temperature=0.0) para salidas deterministas; otras configuraciones de sampling pueden degradar la estructura.
- Limite de una imagen por peticion en la configuracion recomendada (`--limit-mm-per-prompt '{"image": 1}'`); el procesamiento multipagina requiere orquestacion externa.
- La cuantizacion W4A16 puede introducir degradacion en casos limite; el autor mitiga esto preservando vision encoder, atencion lineal, embeddings y lm_head en BF16, pero no se publican metricas de la perdida de calidad frente al modelo original.
- Riesgo de alucinacion inherente a modelos generativos: puede inventar contenido en paginas con baja calidad de escaneo, texto muy pequeno o layouts atipicos.
- Licencia `ocria-1-license` (no estandar): es necesario revisar los terminos del archivo LICENSE antes de uso comercial; no es una licencia open source permisiva conocida.
- Requiere vLLM >= 0.30 y compilacion de kernels Triton/CUDA al arrancar, lo que anade tiempo de inicializacion y dependencia del toolkit CUDA.
- El repo tiene muy pocas descargas (88) y likes (1) en el momento de la consulta, lo que sugiere validacion comunitaria limitada.
- No se documentan capacidades de tool calling ni de agentes multi-paso.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/OpenTensorLab/OCRia-1-W4A16-LLM-Compressor
- Variante GPTQ: https://huggingface.co/OpenTensorLab/OCRia-1-W4A16-GPTQ
- Variante AutoRound: https://huggingface.co/OpenTensorLab/OCRia-1-W4A16-AutoRound
- Modelo base: https://huggingface.co/llamaindex/OCRia-1
- Modelo Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Intel AutoRound: https://github.com/intel/auto-round
- Dataset de calibracion: https://huggingface.co/datasets/NeelNanda/pile-10k
- Paper referenciado (arxiv:2611.00092): https://arxiv.org/abs/2611.00092
