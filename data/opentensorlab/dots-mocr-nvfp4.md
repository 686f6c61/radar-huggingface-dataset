# OpenTensorLab/dots.mocr-NVFP4

## Resumen

dots.mocr-NVFP4 es una versión cuantizada a 4 bits en formato NVFP4 del modelo multimodal dots.mocr, desarrollado originalmente por dots-studio y cuantizado por OpenTensorLab mediante Intel AutoRound. Se trata de un modelo de imagen-a-texto especializado en OCR y parsing de documentos, capaz de convertir imágenes de páginas en Markdown estructurado, tablas HTML, fórmulas LaTeX y gráficos SVG. Con 3.039 millones de parámetros totales, está pensado para despliegues de producción de alto rendimiento en tareas de extracción de documentos.

La relevancia de esta variante radica en su cuantización NVFP4 con group size 16, que reduce el peso del repositorio a 4,2 GB manteniendo el vision encoder en precisión completa (`quant_nontext_module=False`) para preservar la precisión de localización visual en documentos. Está optimizada para servirse con vLLM y soporta contextos de hasta 32.768 tokens según la configuración de despliegue recomendada por el autor.

El modelo cubre cinco idiomas declarados (inglés, chino, hindi, tamil y telugu) y su calibración incluyó muestras de doce lenguas índicas, lo que lo hace especialmente útil para pipelines de digitalización documental multilingüe en entornos con restricciones de VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con vision tower; código personalizado (`custom_code`) |
| Parametros totales | 3.039.179.264 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (configuración recomendada `--max-model-len 32768`) |
| Tipos de cuantizacion | NVFP4, group size 16, simétrico; vision encoder preservado en precisión completa |
| Idiomas soportados | en, zh, hi, ta, te |
| Licencia | MIT |
| Formato de pesos | safetensors (compressed-tensors / AutoRound GPTQ) |

## Arquitectura y entrenamiento

El modelo base dots.mocr es un transformer multimodal de tipo image-text-to-text orientado a parsing de documentos, con un vision tower que procesa la imagen y un decodificador de lenguaje que genera la salida estructurada. La variante NVFP4 aplica cuantización post-entrenamiento con Intel AutoRound: 1.200 iteraciones, 512 muestras, longitud de secuencia 4096 y aceleración con `torch.compile`. El recetario mantiene el módulo no textual (vision encoder) en precisión completa para no degradar el anclaje visual sobre el documento.

La calibración se realizó sobre un dataset mixto de 512 muestras: 224 muestras principales de `allenai/olmOCR-mix-1025` filtradas para texto natural en inglés más 39 de relleno, 144 muestras multilingües del mismo dataset, y 12 muestras por lengua de `CohereForAI/aya_dataset` cubriendo doce lenguas índicas (hindi, tamil, telugu, malayo, kannada, marathi, bengalí, gujarati, punyabí, odia, urdu y asamés). No se dispone de información sobre el número de tokens de preentrenamiento del modelo base ni sobre si se aplicó RLHF o DPO.

## Capacidades

- Conversión de imágenes de documentos a Markdown estructurado.
- Generación nativa de tablas HTML a partir de imágenes.
- Reconocimiento y transcripción de fórmulas matemáticas en LaTeX.
- Generación de gráficos SVG a partir de contenido visual.
- Parsing de documentos con preservación del orden de lectura.
- Procesamiento multimodal imagen-texto conversacional.
- Soporte multilingüe en inglés, chino, hindi, tamil y telugu, con calibración adicional en doce lenguas índicas.
- No se ha documentado soporte de tool calling, function calling ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Digitalización masiva de archivos PDF escaneados: el modelo convierte páginas en Markdown con orden de lectura preservado (0,029 de error en OmniDocBench v1.5), adecuado para pipelines de ingesta documental a gran escala servidos con vLLM.
- Extracción de tablas financieras: genera tablas HTML nativas directamente desde la imagen, lo que permite integrar los resultados en sistemas de contabilidad o BI sin post-procesado geométrico.
- Conversión de artículos científicos a formato estructurado: transcribe fórmulas LaTeX y texto con precisión, útil para repositorios académicos que necesitan contenido reutilizable y buscable.
- Atención al cliente con documentos adjuntos: el modelo puede procesar facturas, contratos o formularios enviados como imagen y devolver su contenido estructurado en una conversación multi-turno, gracias a la ventana de 32.768 tokens.
- Accesibilidad y lectura asistida: transcripción de material impreso a texto estructurado para lectores de pantalla o sistemas de texto a voz.
- Procesamiento de documentación multilingüe en India: la calibración con doce lenguas índicas permite extraer contenido de documentos en hindi, tamil, telugu y otras lenguas del subcontinente en un único pipeline.
- Generación de diagramas SVG: reconstrucción de gráficos y esquemas presentes en documentos como SVG editable para su reutilización en publicaciones o interfaces web.

## Benchmarks y rendimiento

Los resultados publicados corresponden al modelo base original, no a la variante cuantizada:

| Benchmark | Resultado |
|---|---|
| olmOCR-Bench (Overall) | 83,9 |
| OmniDocBench v1.5 (TextEdit) | 0,031 |
| OmniDocBench v1.5 (Read OrderEdit) | 0,029 |

No se han publicado resultados de benchmarks específicos para la versión NVFP4 en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4-5 GB para los pesos en NVFP4, más la caché KV en bfloat16 y el vision encoder en precisión completa; el autor recomienda `--gpu-memory-utilization 0.90`.
- GPU recomendadas: A100, H100 y L40S para despliegues de producción con vLLM; tarjetas con soporte de NVFP4 (arquitecturas Blackwell) para aprovechar el formato nativo.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 12-16 GB de VRAM (RTX 4090, RTX 4080) para inferencia individual, aunque el throughput óptimo requiere GPUs de centro de datos.
- Opciones de despliegue: vLLM es la vía documentada por el autor, con `--trust-remote-code`, `--enable-prefix-caching` y `--enable-chunked-prefill`. No se documenta soporte de llama.cpp u Ollama.
- Advertencia crítica: `--kv-cache-dtype` debe ser `auto` o `bfloat16`; usar `fp8` provoca respuestas vacías.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dots.mocr-NVFP4 | 3.039 M | 32.768 | OCR y parsing documental multimodal | MIT | Hugging Face |
| dots.mocr (base) | 3.039 M | no disponible | OCR y parsing documental multimodal | MIT | Hugging Face |
| Modelos OCR multimodales de la familia Qwen-VL | no disponible | no disponible | OCR y visión general | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos directos con otras alternativas en la información proporcionada.

## Limitaciones y advertencias

- La cuantización NVFP4 puede introducir degradación de precisión respecto al modelo base; no se han publicado métricas de la variante cuantizada.
- El uso de caché KV en `fp8` rompe la generación y devuelve respuestas vacías; es obligatorio mantener `auto` o `bfloat16`.
- El modelo está especializado en OCR y parsing documental; su rendimiento en tareas generales de razonamiento o código no está documentado.
- Los idiomas declarados son solo cinco (en, zh, hi, ta, te); el rendimiento fuera de ese conjunto no está garantizado.
- Riesgo de alucinación en documentos con baja calidad de imagen, manuscritos o layouts atípicos; conviene validar las salidas en producción.
- Requiere `--trust-remote-code` por el uso de código personalizado, lo que implica revisar el código antes de desplegar en entornos sensibles.
- La licencia MIT permite uso comercial, pero el modelo base y los datasets de calibración pueden tener sus propias condiciones que conviene verificar.
- El repositorio depende de la variante AutoRound para alto throughput; otras rutas de despliegue no están documentadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenTensorLab/dots.mocr-NVFP4
- Modelo base: https://huggingface.co/dots-studio/dots.mocr
- Intel AutoRound: https://github.com/intel/auto-round
- Dataset de calibración olmOCR: https://huggingface.co/datasets/allenai/olmOCR-mix-1025
- Dataset de calibración Aya: https://huggingface.co/datasets/CohereForAI/aya_dataset
