# Vishva007/OCRia-1-W4A16-GPTQ

## Resumen

OCRia-1-W4A16-GPTQ es una versión cuantizada a 4 bits (pesos en 4 bits, activaciones en 16 bits) del modelo multimodal OCRia-1 de LlamaIndex, un modelo de imagen-a-texto especializado en el parseo de documentos. El modelo base parte de Qwen/Qwen3.5-4B y se ha afinado para convertir imágenes de páginas (PDF, escaneos) en Markdown estructurado, incluyendo tablas, gráficos y maquetación compleja. Esta variante concreta la publica el usuario Vishva007 aplicando Intel AutoRound con exportación en formato GPTQ.

La relevancia de esta ficha está en que ofrece una alternativa de despliegue eficiente: al reducir los pesos a 4 bits con preservación selectiva de capas críticas (codificador visual, atención lineal y embeddings en BF16), mantiene la fidelidad de OCR y estructura de tablas mientras reduce el coste de memoria frente al modelo original en BF16. El modelo tiene 2.616.439.296 parámetros totales y un repositorio de 6,7 GB.

El modelo está pensado para pipelines de digitalización documental, extracción de tablas y conversión de PDF a Markdown en producción, con integración directa en vLLM y Transformers. Su licencia es específica (ocria-1-license) y el idioma declarado es únicamente inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido multimodal: Qwen3.5 con GatedDeltaNet (atención lineal) + self-attention completa + Vision Transformer |
| Parametros totales | 2.616.439.296 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de servicio usa max-model-len 42k |
| Tipos de cuantizacion | W4A16 (4 bits pesos, 16 bits activaciones), simétrica, group_size=32; GPTQ/AutoGPTQ |
| Idiomas soportados | en (inglés) |
| Licencia | ocria-1-license (license: other) |
| Formato de pesos | safetensors (AutoGPTQ), compatible con vLLM y Transformers |

## Arquitectura y entrenamiento

El modelo base OCRia-1 deriva de Qwen3.5-4B y conserva su arquitectura híbrida: capas de atención lineal GatedDeltaNet combinadas con capas de self-attention completa, más un codificador visual tipo Vision Transformer con patch merger. Esta variante cuantizada aplica Intel AutoRound (SignRoundConfig, iters=1000, gradient_accumulate_steps=4, batch efectivo 8) con calibración sobre 512 muestras de NeelNanda/pile-10k a longitud de secuencia 4096.

La decisión técnica clave es la preservación selectiva de capas: el codificador visual completo (24 bloques y el merger), todas las proyecciones de atención lineal (in_proj_qkv, in_proj_z, in_proj_a, in_proj_b, out_proj), los embeddings y el lm_head se mantienen en BF16, mientras que solo se cuantizan las proyecciones de self-attention estándar (q_proj, k_proj, v_proj, o_proj) y las capas MLP (gate_proj, up_proj, down_proj). Esto busca evitar la degradación en texto pequeño, fórmulas y etiquetas de gráficos, y mantener la estabilidad numérica en páginas largas. No se detallan en la información disponible los datos de entrenamiento del modelo base ni si hubo RLHF/DPO.

## Capacidades

- Conversión de imágenes de documentos (PDF renderizado, escaneos) a Markdown estructurado.
- Extracción y reconstrucción de tablas densas y estructuras de maquetación compleja.
- Interpretación de gráficos y etiquetas visuales.
- Parseo de fórmulas y texto de pequeño tamaño gracias a la preservación del codificador visual en BF16.
- Capacidad multimodal imagen-a-texto (pipeline image-text-to-text).
- Integración con grounding de maquetación mediante los ficheros auxiliares incluidos (ocria_grounding/, fast_layout_models/).
- Soporte de plantillas de prompt específicas (prompt.txt incluido en el repositorio).
- No se documenta soporte de tool calling, agentes multi-paso ni audio en la información disponible.

## Casos de uso

- Digitalización masiva de PDF a Markdown: renderizar páginas a 300 DPI y ~4,1 megapíxeles y procesar una imagen por petición con el prompt del sistema incluido, obteniendo Markdown con tablas y estructura preservada.
- Extracción de tablas financieras o técnicas: el modelo reconstruye tablas densas en Markdown/HTML, útil para pipelines de datos estructurados a partir de informes escaneados.
- Procesamiento de documentación científica: interpretación de gráficos, fórmulas y texto pequeño, donde la conservación del codificador visual en BF16 reduce errores de lectura.
- Ingesta para RAG documental: convertir documentos a Markdown limpio antes de trocear e indexar en un sistema de recuperación aumentada.
- Despliegue en producción con vLLM: servir el modelo con kernels GPTQ/Marlin, prefix caching y chunked prefill para alto throughput en colas de documentos.
- Automatización de back-office: extracción de datos de facturas, contratos o formularios escaneados en inglés para sistemas internos de gestión.
- Evaluación de calidad de OCR en pipelines (ParseBench): el modelo está etiquetado para parsebench y puede integrarse en pruebas de regresión de parseo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: al tratarse de un modelo de ~2,6B parámetros con pesos en 4 bits y módulos visuales/atención lineal/embeddings en BF16, el peso combinado ronda varios GB; el repositorio ocupa 6,7 GB. El ejemplo oficial de vLLM usa `--gpu-memory-utilization 0.90` y `--kv-cache-dtype fp8`, sin indicar VRAM mínima exacta.
- GPU recomendadas: no especificadas en la información disponible; por tamaño, cabría en GPUs de consumo con suficiente VRAM, aunque el codificador visual y la caché KV a contexto largo (42k) elevan el requisito.
- Despliegue: vLLM >= 0.30 (kernels GPTQ/Marlin), Transformers y AutoGPTQ. El arranque compila kernels Triton/CUDA, por lo que se requiere nvcc disponible (incluido en imágenes vllm/vllm-openai).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OCRia-1-W4A16-GPTQ (esta ficha) | 2,6B | no disponible (ejemplo 42k) | W4A16 GPTQ | ocria-1-license | Hugging Face |
| OCRia-1 (base, llamaindex) | no disponible | no disponible | BF16 | ocria-1-license | Hugging Face |
| OCRia-1-W4A16-AutoRound | 2,6B (misma receta) | no disponible | W4A16 AutoRound | ocria-1-license | Hugging Face |
| OCRia-1-W4A16-LLM-Compressor | 2,6B (misma receta) | no disponible | W4A16 Compressed-Tensors | ocria-1-license | Hugging Face |

Las tres variantes cuantizadas comparten exactamente los mismos pesos de calibración SignRound y solo difieren en el esquema de serialización. No se dispone de datos de rendimiento comparado con otros modelos OCR en la información proporcionada.

## Limitaciones y advertencias

- Idioma: solo se declara inglés; el rendimiento en otros idiomas no está garantizado.
- Modo thinking: la plantilla de chat de Qwen3.5 activa thinking por defecto; debe desactivarse (`enable_thinking: False`) porque rompe el formato de salida Markdown/HTML estructurado.
- Decodificación: se recomienda greedy (`temperature=0.0`) para reproducir el formato esperado.
- Una imagen por petición: el ejemplo limita a una imagen por prompt (`limit-mm-per-prompt`), por lo que el procesamiento multipágina requiere orquestación externa.
- Riesgo de alucinación: como todo modelo generativo, puede inventar contenido en tablas o texto poco legibles; conviene validación posterior en producción.
- Licencia: `ocria-1-license` (license: other); es necesario revisar el fichero LICENSE antes de uso comercial.
- Cuantización: aunque se preservan capas críticas, la cuantización W4A16 puede introducir degradación frente al modelo BF16 en casos límite; no se aportan métricas de la pérdida.
- Preprocesado sensible: requiere renderizar a 300 DPI y escalar a ~4,1 megapíxeles; un preprocesado distinto puede afectar a la calidad.
- No se documentan sesgos específicos en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Vishva007/OCRia-1-W4A16-GPTQ
- Modelo base: https://huggingface.co/llamaindex/OCRia-1
- Modelo origen Qwen: https://huggingface.co/Qwen/Qwen3.5-4B
- Variante AutoRound: https://huggingface.co/OpenTensorLab/OCRia-1-W4A16-AutoRound
- Variante LLM-Compressor: https://huggingface.co/OpenTensorLab/OCRia-1-W4A16-LLM-Compressor
- Intel AutoRound: https://github.com/intel/auto-round
- Paper referenciado en tags: arxiv:2611.00092 (no verificado en la información disponible)
