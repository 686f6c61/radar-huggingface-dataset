# Vishva007/dots.mocr-W4A16-AutoRound-GPTQ

## Resumen

dots.mocr W4A16 AutoRound GPTQ es una versión cuantizada a 4 bits del modelo multimodal dots-studio/dots.mocr, orientada a la extracción de contenido estructurado a partir de imágenes de documentos (OCR de alta fidelidad, tablas, fórmulas y orden de lectura). El modelo base lo desarrolla dots-studio; esta variante la publica Vishva007 aplicando la receta de cuantización Intel AutoRound y exportándola al formato GPTQ para servirse directamente en vLLM. Con 3.039.179.264 parámetros totales, se posiciona como un modelo compacto de 3B especializado en parsing documental, no como un modelo generalista.

La relevancia de esta variante está en el binomio precisión/tamaño: mantiene el torre de visión en precisión completa (`quant_nontext_module=False`) para no degradar el anclaje visual, mientras cuantiza el resto del modelo a W4A16 con grupo de 32 y simetría. El resultado es un repositorio de 12,8 GB que puede servirse con `--max-model-len 32768`, caché de prefijo y prefill troceado, lo que lo hace viable en GPUs de gama alta de consumo y en nodos de inferencia estándar para pipelines de digitalización masiva.

El modelo base reporta 83,9 de puntuación global en olmOCR-Bench y errores muy bajos en OmniDocBench v1.5 (0,031 TextEdit, 0,029 Read OrderEdit), además de salida estructurada nativa a Markdown, tablas HTML, fórmulas LaTeX y SVG. Esta ficha describe la variante cuantizada, cuyas cifras de benchmark corresponden al modelo base original, no a la versión de 4 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text (torre de visión + modelo de lenguaje), con código personalizado (`custom_code`) |
| Parametros totales | 3.039.179.264 |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | 32.768 tokens en la configuración de servicio recomendada (`--max-model-len 32768`) |
| Tipos de cuantizacion | W4A16 (pesos 4 bits, activaciones 16 bits), grupo 32, simétrico; AutoRound nativo y exportación GPTQ |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | safetensors (formato GPTQ, requiere `--trust-remote-code`) |

## Arquitectura y entrenamiento

El modelo base es un sistema multimodal de tipo image-text-to-text: un codificador visual procesa la imagen del documento y un modelo de lenguaje genera la secuencia estructurada correspondiente (Markdown, HTML, LaTeX o SVG). La variante cuantizada conserva el codificador visual en precisión completa (`quant_nontext_module=False`), decisión explícita para preservar la precisión de anclaje sobre el documento, y aplica cuantización de solo pesos a 4 bits con activaciones en 16 bits sobre el resto de módulos. El proceso AutoRound se ejecutó durante 1.500 iteraciones sobre 1.024 muestras con longitud de secuencia 8.192 y aceleración mediante `torch.compile`.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO. La model card tampoco detalla innovaciones de decodificación (especulativa, atención lineal) ni variantes de atención; únicamente documenta la receta de cuantización y la configuración de despliegue. El repositorio incluye código personalizado, por lo que la carga exige `--trust-remote-code` en vLLM.

## Capacidades

- Reconocimiento óptico de caracteres (OCR) de alta fidelidad sobre imágenes de documentos, con preservación del orden de lectura.
- Salida estructurada nativa: conversión directa de imagen a Markdown, tablas HTML, fórmulas LaTeX y gráficos SVG.
- Parsing de documentos complejos: layouts multicolumna, tablas anidadas y fórmulas matemáticas.
- Procesamiento multimodal image-text-to-text con interacción conversacional.
- Soporte de contexto largo (hasta 32.768 tokens en la configuración recomendada), útil para documentos de varias páginas o salidas extensas.
- Capacidades multilingües limitadas a inglés y chino según los metadatos del modelo.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Digitalización masiva de facturas y albaranes: el modelo convierte cada imagen en Markdown o tablas HTML estructuradas, lo que permite alimentar un ERP o un pipeline ETL sin post-procesado manual extenso. La ventana de 32.768 tokens admite documentos de varias páginas en una sola pasada.
- Extracción de tablas financieras: gracias a la salida nativa en HTML, los balances y estados de resultados se pueden parsear directamente con librerías como pandas o BeautifulSoup, reduciendo la necesidad de heurísticas de reconstrucción de tablas.
- Conversión de artículos científicos a LaTeX: el modelo genera fórmulas en LaTeX a partir de la imagen, lo que agiliza la migración de PDFs escaneados a repositorios editables y a sistemas de publicación.
- Reconstrucción de orden de lectura en documentos históricos o mal maquetados: los bajos valores de Read OrderEdit en OmniDocBench indican que el modelo es adecuado para digitalizar archivos con columnas y notas al margen preservando la secuencia lógica del texto.
- Generación de SVG a partir de diagramas: útil para vectorizar esquemas, gráficos de flujo y figuras técnicas presentes en manuales, manteniendo una representación editable y escalable.
- Servicio de parsing documental de alta concurrencia: la variante GPTQ se sirve en vLLM con `--max-num-seqs 128`, caché de prefijo y prefill troceado, lo que permite atender cargas por lotes con latencia controlada en un solo nodo GPU.
- Indexación de archivos para RAG: la salida Markdown limpia y con estructura preservada se puede trocear y embeder directamente en una base vectorial, mejorando la recuperación sobre documentos escaneados.

## Benchmarks y rendimiento

Los datos disponibles corresponden al modelo base original, no a esta variante cuantizada. No se han publicado resultados de benchmarks de la versión W4A16 en la información disponible.

| Benchmark | Metrica | Resultado (modelo base) |
|---|---|---|
| olmOCR-Bench | Overall | 83,9 |
| OmniDocBench v1.5 | TextEdit | 0,031 |
| OmniDocBench v1.5 | Read OrderEdit | 0,029 |

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 12,8 GB en disco; con pesos W4A16 y torre de visión en precisión completa, se recomienda un mínimo de 16 GB de VRAM para contexto moderado y 24 GB o más para aprovechar los 32.768 tokens de contexto.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 para producción; RTX 3090/4080 como mínimo viable en consumo.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) y previsiblemente en RTX 3090 (24 GB); en tarjetas de 16 GB requerirá reducir `--max-model-len` y el número de secuencias concurrentes.
- Opciones de despliegue: vLLM es la vía documentada y recomendada para la variante GPTQ; la variante AutoRound nativa (`OpenTensorLab/dots.mocr-W4A16-AutoRound`) es la alternativa sin exportar. No se documenta soporte de llama.cpp, Ollama ni TGI.
- Configuración de servicio documentada: `--dtype bfloat16`, `--kv-cache-dtype auto`, `--max-model-len 32768`, `--max-num-seqs 128`, `--gpu-memory-utilization 0.90`, `--enable-prefix-caching`, `--enable-chunked-prefill`, `--chat-template-content-format string`.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de esta variante cuantizada ni de especificaciones detalladas de modelos alternativos en la información proporcionada, por lo que la comparación cuantitativa no está disponible. A modo de referencia estructural:

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| dots.mocr W4A16 AutoRound GPTQ (esta ficha) | 3,04 B | 32.768 | MIT | safetensors GPTQ |
| dots.mocr (base, sin cuantizar) | no disponible | no disponible | MIT | safetensors |
| Alternativas OCR multimodales de tamano similar | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Los benchmarks reportados corresponden al modelo base sin cuantizar; la cuantización W4A16 puede introducir degradación adicional no medida en la información disponible.
- Idiomas soportados limitados a inglés y chino; el rendimiento en castellano no está documentado y no debería asumirse.
- Riesgo de alucinación inherente a los modelos generativos: en OCR, esto puede manifestarse como texto inventado en regiones de baja calidad, tablas mal reconstruidas o fórmulas alteradas. Se recomienda validación cruzada en dominios críticos.
- Advertencia crítica de despliegue: `--kv-cache-dtype` debe mantenerse en `auto` o `bfloat16`; el uso de `fp8` u otros formatos de baja precisión provoca salidas vacías o fallo total de generación.
- Requiere `--trust-remote-code` por el código personalizado del modelo, lo que implica ejecutar código del repositorio; conviene auditar antes de desplegar en entornos sensibles.
- La licencia MIT permite uso comercial, pero al derivar del modelo base conviene verificar que las condiciones del modelo original (dots-studio/dots.mocr) sean compatibles; la model card indica MIT tanto en el repositorio como en los metadatos.
- No se documentan sesgos específicos, pero al estar entrenado principalmente en inglés y chino puede presentar sesgos lingüísticos y culturales en esos dominios.
- El repositorio tiene un volumen de descargas bajo (97) y un solo like, lo que sugiere escasa validación comunitaria; para producción conviene evaluar contra el modelo base y contra alternativas establecidas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Vishva007/dots.mocr-W4A16-AutoRound-GPTQ
- Modelo base: https://huggingface.co/dots-studio/dots.mocr
- Variante AutoRound nativa: https://huggingface.co/OpenTensorLab/dots.mocr-W4A16-AutoRound
- Variante GPTQ en OpenTensorLab: https://huggingface.co/OpenTensorLab/dots.mocr-W4A16-AutoRound-GPTQ
- Intel AutoRound (repositorio): https://github.com/intel/auto-round
- RunPod (plataforma de despliegue referenciada en la model card): https://runpod.io
