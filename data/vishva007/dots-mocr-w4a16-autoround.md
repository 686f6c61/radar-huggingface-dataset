# Vishva007/dots.mocr-W4A16-AutoRound

## Resumen

dots.mocr-W4A16-AutoRound es una version cuantizada a 4 bits del modelo multimodal dots.mocr, desarrollado originalmente por dots-studio y cuantizado por Vishva007 (OpenTensorLab) mediante Intel AutoRound. Se trata de un modelo de imagen-a-texto especializado en OCR y parsing de documentos, capaz de convertir imagenes de documentos en Markdown estructurado, tablas HTML, formulas LaTeX y graficos SVG. Con aproximadamente 1.940 millones de parametros, es un modelo compacto disenado para despliegue en produccion con requisitos de memoria reducidos.

La relevancia de esta version radica en su receta de cuantizacion W4A16 (pesos de 4 bits, activaciones de 16 bits) con grupo simetrico de tamano 32, que reduce el peso del modelo a unos 12,8 GB de repositorio manteniendo el vision encoder en precision completa (quant_nontext_module=False) para preservar la precision de grounding sobre documentos. El proceso de calibracion utilizo 1.500 iteraciones sobre 1.024 muestras con longitud de secuencia de 8.192 y aceleracion via torch.compile.

El modelo esta pensado para servir con vLLM y soporta contextos de hasta 32.768 tokens segun la configuracion de despliegue recomendada. Su licencia MIT y su soporte para ingles y chino lo hacen adecuado para pipelines de digitalizacion documental, extraccion estructurada y automatizacion de back-office.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal image-text-to-text (vision encoder + decoder transformer), codigo personalizado (custom_code) |
| Parametros totales | 1.938.819.584 (~1,94 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (segun configuracion de despliegue recomendada en vLLM) |
| Tipos de cuantizacion | W4A16 (4 bits pesos, 16 bits activaciones), grupo 32 simetrico, AutoRound y exportacion GPTQ |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | MIT |
| Formato de pesos | safetensors (AutoRound nativo y GPTQ para vLLM) |

## Arquitectura y entrenamiento

El modelo base dots.mocr es un modelo multimodal de imagen-a-texto con un vision tower y un decoder de lenguaje, orientado especificamente a la comprension y transcripcion de documentos. Esta version cuantizada conserva el vision encoder en precision completa (quant_nontext_module=False), una decision de diseno que busca evitar la degradacion de las capacidades de grounding visual, criticas para localizar y transcribir texto en documentos densos. La cuantizacion se aplica unicamente a los modulos de texto, con pesos de 4 bits y activaciones de 16 bits, grupo simetrico de tamano 32.

El proceso de AutoRound se realizo con 1.500 iteraciones de ajuste sobre 1.024 muestras de calibracion, con longitud de secuencia de 8.192 tokens y aceleracion mediante torch.compile, una receta orientada a mantener la precision en contextos largos y parsing multimodal. No se dispone de informacion detallada sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto a partir de imagenes de documentos (image-text-to-text).
- OCR y transcripcion de documentos a Markdown estructurado.
- Conversion de tablas a HTML.
- Generacion de formulas matematicas en LaTeX.
- Generacion de graficos vectoriales en SVG.
- Salida estructurada nativa (Markdown, HTML, LaTeX, SVG) sin post-procesado complejo.
- Soporte multilingue limitado a ingles y chino.
- Capacidad conversacional multi-turno (tag conversational).
- Parsing de documentos de formato largo gracias a su ventana de contexto extendida.
- No se ha documentado soporte de tool calling ni de razonamiento agente multi-paso.

## Casos de uso

- Digitalizacion masiva de facturas y albaranes: el modelo transcribe documentos escaneados a Markdown estructurado, extrayendo lineas de detalle y totales en tablas HTML listas para su ingestion en sistemas ERP.
- Extraccion de tablas financieras: convierte tablas complejas de informes anuales o balances en HTML semantico, preservando la estructura de filas y columnas para su posterior validacion automatica.
- Conversion de papers academicos a Markdown: procesa articulos con formulas y las exporta en LaTeX, facilitando la reutilizacion de contenido cientifico en repositorios y bases de conocimiento.
- Automatizacion de back-office en aseguradoras: extrae datos de polizas y siniestros escaneados con contexto largo, permitiendo procesar documentos de varias paginas en una sola pasada gracias a los 32.768 tokens de contexto.
- Generacion de diagramas SVG desde documentos tecnicos: reconstruye esquemas y graficos presentes en manuales como SVG editable, util para equipos de documentacion tecnica.
- Pipeline de enriquecimiento documental con vLLM: despliegue de alto throughput con prefix caching y chunked prefill para procesar lotes de documentos en paralelo, adecuado para plataformas de gestion documental.
- Archivado y busqueda semantica: conversion de PDFs escaneados a Markdown para indexacion en motores de busqueda o sistemas RAG, mejorando la recuperabilidad de contenido no digitalizado.

## Benchmarks y rendimiento

Los unicos datos disponibles corresponden al modelo base original (no a esta version cuantizada), segun la model card:

| Benchmark | Resultado (modelo base) |
|---|---|
| olmOCR-Bench (Overall) | 83,9 |
| OmniDocBench v1.5 (TextEdit) | 0,031 |
| OmniDocBench v1.5 (Read OrderEdit) | 0,029 |

No se han publicado resultados de benchmarks especificos para la version cuantizada W4A16 en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 12,8 GB; con pesos de 4 bits y vision encoder en precision completa, se estima un consumo en torno a 4-6 GB para pesos, mas la cache KV y activaciones. No disponible una cifra oficial medida.
- GPU recomendadas: A100, H100 o L40S para despliegue de alto throughput con vLLM; RTX 4090 y GPU consumer de 16 GB o mas para inferencia individual.
- Cabe en GPU consumer: si, previsiblemente en RTX 4090 (24 GB), RTX 4080 (16 GB) y modelos con 16 GB o mas, aunque no se ha verificado oficialmente.
- Opciones de despliegue: vLLM (recomendado por el autor, con `--trust-remote-code`, `--dtype bfloat16`, `--kv-cache-dtype auto`, `--max-model-len 32768`, `--enable-prefix-caching` y `--enable-chunked-prefill`); la variante GPTQ esta optimizada para vLLM. No se documenta soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dots.mocr-W4A16-AutoRound (este) | ~1,94 mil millones | 32.768 tokens | OCR y parsing documental multimodal | MIT | Hugging Face |
| dots-studio/dots.mocr (base) | ~1,94 mil millones | No disponible | OCR y parsing documental multimodal | MIT | Hugging Face |
| Modelos OCR multimodales de gran tamano (p. ej. familia Qwen-VL) | No disponible | No disponible | Vision-lenguaje general | No disponible | No disponible |

No se dispone de datos suficientes en la informacion proporcionada para una comparativa cuantitativa con alternativas concretas de la misma categoria.

## Limitaciones y advertencias

- La cuantizacion a 4 bits puede introducir degradacion en la precision de transcripcion respecto al modelo base; no se han publicado metricas comparativas para esta version.
- El modelo solo soporta ingles y chino; el rendimiento en castellano u otros idiomas no esta garantizado.
- Riesgo de alucinacion en documentos con baja calidad de escaneo, texto manuscrito o tipografias poco legibles.
- Advertencia critica del autor: la cache KV debe mantenerse en `auto` o `bfloat16`; el uso de formatos de baja precision como `fp8` provoca salidas vacias o fallos de generacion.
- Requiere `--trust-remote-code` en vLLM debido al codigo personalizado del modelo, lo que implica ejecutar codigo del repositorio.
- No se documenta soporte de tool calling ni de razonamiento agente, por lo que no es adecuado para flujos agenticos complejos.
- La licencia MIT permite uso comercial, pero el modelo base y sus dependencias deben verificarse por separado.
- El repositorio incluye enlaces de afiliado a RunPod en la model card; no afectan a la licencia ni al uso del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Vishva007/dots.mocr-W4A16-AutoRound
- Modelo base: https://huggingface.co/dots-studio/dots.mocr
- Variante GPTQ (OpenTensorLab): https://huggingface.co/OpenTensorLab/dots.mocr-W4A16-AutoRound-GPTQ
- Variante AutoRound nativa (OpenTensorLab): https://huggingface.co/OpenTensorLab/dots.mocr-W4A16-AutoRound
- Repositorio de Intel AutoRound: https://github.com/intel/auto-round
- RunPod (enlace de afiliado presente en la model card): https://runpod.io?ref=iabrlp7z
