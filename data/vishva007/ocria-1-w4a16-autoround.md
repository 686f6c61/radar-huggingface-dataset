# Vishva007/OCRia-1-W4A16-AutoRound

## Resumen

OCRia-1-W4A16-AutoRound es una version cuantizada a 4 bits (pesos) con activaciones en 16 bits del modelo OCRia-1 de LlamaIndex, un modelo multimodal de tipo image-text-to-text especializado en el parseo de documentos (PDF, tablas, graficos) y su conversion a Markdown y HTML estructurados. El modelo original deriva de Qwen/Qwen3.5-4B y ha sido ajustado especificamente para tareas de OCR y comprension de layout documental. Esta variante concreta ha sido producida por el usuario Vishva007 mediante Intel AutoRound (SignRoundConfig) y serializada en formato AutoRound para su uso con vLLM y Transformers.

La cuantizacion W4A16 reduce el peso del modelo a aproximadamente 6,7 GB en el repositorio, manteniendo en BF16 los modulos criticos para la fidelidad del OCR: el codificador visual completo (24 bloques y el patch merger), las proyecciones de atencion lineal del bloque GatedDeltaNet de Qwen3.5, los embeddings y la cabeza de salida. Solo se cuantizan las proyecciones de auto-atencion estandar y las capas MLP del decodificador de lenguaje. Esta decision de diseno busca preservar la precision en texto pequeno, formulas y etiquetas de graficos.

El modelo resulta relevante porque permite desplegar un parser documental multimodal de 2.616 millones de parametros en GPUs de consumo con vLLM, manteniendo buena parte de la calidad del modelo original. Esta pensado para pipelines de ingestion documental, digitalizacion de facturas, extraccion estructurada de tablas y conversion masiva de PDF a Markdown.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido multimodal: GatedDeltaNet (atencion lineal) + auto-atencion completa + Vision Transformer (Qwen3.5 con adaptacion OCR) |
| Parametros totales | 2.616.439.296 (aprox. 2,62 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 42k tokens en configuracion vLLM recomendada |
| Tipos de cuantizacion | W4A16 (4-bit pesos, 16-bit activaciones), simetrica, group_size=32 |
| Idiomas soportados | en (ingles) |
| Licencia | ocria-1-license (license: other) |
| Formato de pesos | safetensors (AutoRound), compatible con vLLM y Transformers |

## Arquitectura y entrenamiento

El modelo base OCRia-1 se construye sobre Qwen3.5-4B, que combina capas de atencion lineal GatedDeltaNet con capas de auto-atencion completa, mas un codificador visual tipo Vision Transformer con 24 bloques y un patch merger. Sobre esta base, LlamaIndex realizo un ajuste fino orientado a tareas de parseo documental (OCR, tablas, graficos, layout) con el objetivo de producir Markdown y HTML estructurados. No se dispone en la informacion proporcionada del numero exacto de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo original.

La cuantizacion se realizo con Intel AutoRound usando SignRoundConfig con 1000 iteraciones, gradient_accumulate_steps=4 y tamano de lote efectivo 8, calibrada con 512 muestras de NeelNanda/pile-10k a longitud de secuencia 4096. Se aplico preservacion selectiva de capas: el codificador visual y el merger permanecen en BF16 (quant_nontext_module=False), las proyecciones de atencion lineal (in_proj_qkv, in_proj_z, in_proj_a, in_proj_b, out_proj) se excluyen de la cuantizacion para mantener estabilidad numerica en paginas largas, y embeddings y lm_head se conservan en bfloat16. Solo se cuantizan q_proj, k_proj, v_proj, o_proj y las capas MLP (gate_proj, up_proj, down_proj) del decodificador. La serializacion AutoRound es compatible con los kernels GPTQ y Marlin de vLLM.

## Capacidades

- Conversion de imagenes de paginas PDF a Markdown estructurado, con deteccion de layout y jerarquia de secciones.
- Parseo de tablas densas preservando la estructura de filas y columnas.
- Interpretacion de graficos y extraccion de etiquetas y valores.
- Reconocimiento de texto pequeno y formulas, gracias al codificador visual mantenido en BF16.
- Salida en HTML ademas de Markdown, segun el prompt de sistema incluido.
- Grounding de layout mediante los modulos auxiliares ocria_grounding y fast_layout_models incluidos en el repositorio.
- Procesamiento de una pagina por peticion en el flujo recomendado.
- Capacidades multilingues limitadas al ingles segun la model card.
- No se documenta soporte de tool calling ni de razonamiento multi-paso en la informacion disponible.
- El modo thinking del template de Qwen3.5 debe desactivarse (enable_thinking: False); el modelo no usa etiquetas think en su salida estructurada.

## Casos de uso

- Digitalizacion masiva de PDF a Markdown: renderizando cada pagina a 300 DPI y unos 4,1 megapixeles, el modelo convierte documentos completos en Markdown listo para indexar en un RAG, aprovechando el contexto de hasta 42k tokens para paginas densas.
- Extraccion estructurada de tablas en facturas y estados financieros: el modelo preserva la estructura de filas y columnas en la salida, lo que permite post-procesar el Markdown y cargar los datos en bases de datos relacionales.
- Ingestion documental para asistentes corporativos: integrado en un pipeline con vLLM y la API compatible con OpenAI, el modelo alimenta un almacen vectorial con contenido limpio y estructurado.
- Conversion de articulos cientificos y papers: la preservacion del codificador visual en BF16 facilita la lectura de formulas, notacion matematica y etiquetas de figuras, adecuada para repositorios academicos.
- Procesamiento de informes con graficos: el modelo interpreta graficos e infografias y extrae etiquetas y valores en texto, util para analisis de informes periodicos o de mercado.
- Despliegue en infraestructura de bajo coste: con cuantizacion W4A16 y aproximadamente 6,7 GB de pesos, cabe en GPUs de consumo y permite servir OCR de calidad en entornos sin aceleradores de datacenter.
- Automatizacion de back-office: extraccion de datos de albaranes, contratos y formularios escaneados en lotes, con decodificacion greedy (temperature=0.0) para salidas deterministas y reproducibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona la etiqueta parsebench y eval-results, pero no incluye cifras concretas de MMLU, HumanEval, GSM8K ni de benchmarks de OCR o parseo documental.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6,7 GB de pesos en W4A16, mas overhead de KV cache y activaciones; con --kv-cache-dtype fp8 y --max-model-len 42k se recomienda reservar al menos 16-24 GB de VRAM para margen.
- GPU recomendadas: A100, H100 o L40S para produccion con concurrencia; RTX 4090 (24 GB) para despliegues de una sola GPU.
- GPU de consumo: cabe en RTX 4090 y previsiblemente en RTX 3090 (24 GB); en GPUs de 16 GB puede requerir reducir max-model-len o el tamano de imagen.
- Opciones de despliegue: vLLM >= 0.30 (kernels GPTQ/Marlin), Transformers con AutoRound, TGI y AutoGPTQ segun la variante de serializacion; se requiere CUDA toolkit (nvcc) disponible porque las capas hibridas de Qwen3.5 compilan kernels Triton/CUDA al arrancar.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Configuracion recomendada de vLLM: --enable-prefix-caching, --enable-chunked-prefill, --gpu-memory-utilization 0.90, --limit-mm-per-prompt '{"image": 1}', --dtype bfloat16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OCRia-1-W4A16-AutoRound (este) | 2,62 mil millones | hasta 42k | W4A16 AutoRound | ocria-1-license | Hugging Face, vLLM, Transformers |
| OCRia-1-W4A16-GPTQ | 2,62 mil millones | hasta 42k | W4A16 AutoGPTQ | ocria-1-license | Hugging Face, vLLM, TGI |
| OCRia-1-W4A16-LLM-Compressor | 2,62 mil millones | hasta 42k | W4A16 Compressed-Tensors | ocria-1-license | Hugging Face, vLLM |
| llamaindex/OCRia-1 (original) | no disponible | no disponible | BF16 | ocria-1-license | Hugging Face |

Las tres variantes cuantizadas comparten los mismos pesos de calibracion SignRound (group_size=32, simetrica) y solo difieren en el esquema de serializacion y los kernels de destino. No se dispone de datos de rendimiento comparativo entre ellas ni frente al modelo original en la informacion proporcionada.

## Limitaciones y advertencias

- Idioma: la model card declara unicamente ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Riesgo de alucinacion: como todo modelo generativo, puede inventar contenido en paginas con baja calidad de escaneo, ruido o layouts atipicos.
- Modo thinking: el template de chat de Qwen3.5 activa el razonamiento por defecto, lo que rompe el formato de salida estructurado de OCRia-1; es obligatorio pasar enable_thinking: False.
- Decodificacion: se recomienda temperature=0.0 (greedy) para salidas deterministas; otros valores pueden degradar la estructura del Markdown.
- Una imagen por peticion en el flujo recomendado; el procesamiento multipagina debe orquestarse externamente.
- Preprocesado sensible: renderizar a 300 DPI y reducir a unos 4,1 megapixeles; desviarse de estas guias puede afectar la fidelidad del OCR.
- Licencia ocria-1-license (license: other): es necesario revisar el archivo LICENSE del repositorio antes de un uso comercial.
- La cuantizacion puede introducir degradacion en casos limite pese a la preservacion selectiva de capas; conviene validar con un conjunto propio antes de produccion.
- Requiere vLLM >= 0.30 y compilacion de kernels CUDA/Triton al arrancar, lo que anade tiempo de inicio y dependencia del entorno CUDA.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Vishva007/OCRia-1-W4A16-AutoRound
- Modelo base: https://huggingface.co/llamaindex/OCRia-1
- Modelo Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Variante GPTQ: https://huggingface.co/OpenTensorLab/OCRia-1-W4A16-GPTQ
- Variante AutoRound (referencia del autor): https://huggingface.co/OpenTensorLab/OCRia-1-W4A16-AutoRound
- Variante LLM-Compressor: https://huggingface.co/OpenTensorLab/OCRia-1-W4A16-LLM-Compressor
- Intel AutoRound: https://github.com/intel/auto-round
