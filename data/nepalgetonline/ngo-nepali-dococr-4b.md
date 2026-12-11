# nepalgetonline/ngo-nepali-dococr-4b

## Resumen

ngo-nepali-dococr-4b es un modelo de visión-lenguaje especializado en OCR y extracción de información de documentos nepaleses, desarrollado por Nepal Get Online. Se trata de un fine-tune mediante LoRA del modelo Qwen/Qwen3-VL-4B-Instruct, orientado a digitalizar y estructurar el papeleo que manejan habitualmente las empresas nepalesas: facturas A4 con IVA del IRD (Inland Revenue Department), recibos térmicos de TPV, menús a dos columnas en nepalí e inglés y avisos públicos.

El modelo resuelve un problema concreto: no basta con transcribir el texto de una factura, sino que el usuario (típicamente un contador) necesita campos estructurados como el PAN (número de identificación fiscal), el importe del IVA al 13 % y el total. El modelo base leía el texto razonablemente pero fallaba estrepitosamente en los campos numéricos clave, mientras que este fine-tune ofrece dos modos de salida: Markdown limpio de la página completa (`OCR_MD`) o un objeto JSON estricto con los campos de la factura (`EXTRACT_IRD_JSON`).

Con 4.437.815.808 parámetros, licencia Apache-2.0 y soporte para nepalí (devanagari) e inglés, el modelo se distribuye en tres formatos (safetensors bf16, GGUF con proyector de visión y MLX), lo que facilita su despliegue tanto en servidores como en Apple Silicon. Su relevancia radica en cubrir un nicho escasamente atendido —el OCR de documentos administrativos nepaleses— con métricas publicadas y una licencia permisiva para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal vision-lenguaje (Qwen3-VL), fine-tune LoRA |
| Parametros totales | 4.437.815.808 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (presupuesto de imagen de ~1.280 tokens de visión por página) |
| Tipos de cuantizacion | bf16, GGUF Q4_K_M, GGUF Q8_0, MLX 4-bit, MLX 8-bit |
| Idiomas soportados | nepalí (devanagari), inglés |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, GGUF (+ mmproj), MLX |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-VL-4B-Instruct, un transformer multimodal que combina una torre de visión con un modelo de lenguaje. El fine-tune se realizó con LoRA de rango 16 y α=32 sobre las 7 proyecciones del modelo de lenguaje, con dropout 0.05, lo que supone 33,03 millones de parámetros entrenables (0,744 % del total). La torre de visión permaneció congelada durante todo el entrenamiento.

Los datos de entrenamiento son 1.500 páginas sintéticas (375 por cada tipo de documento) renderizadas con un generador propio a partir de HTML con fuentes devanagari de licencia OFL, degradadas con efectos de desvanecimiento térmico, sombras, inclinación y compresión JPEG, generando 3.000 ejemplos supervisados. No se usaron datasets de documentos de terceros. El entrenamiento se llevó a cabo con `mlx_vlm.train` 0.8.3 durante 1.200 iteraciones (300 pasos de optimizador), con LR 1,5e-4 con decaimiento coseno hasta 1e-5 y pérdida calculada solo sobre las completaciones. Se ejecutó en una Apple M5 Max de 128 GB con un pico de memoria de 15,93 GB, alcanzando una pérdida de validación de 0,00314 y una precisión de token del 99,92 % en el paso final.

## Capacidades

- OCR de página completa en Markdown limpio, conservando dígitos devanagari, fechas en Bikram Sambat y tablas como tablas GFM.
- Extracción estructurada en JSON estricto de facturas IRD: PAN, número de factura, fecha BS, líneas de detalle, importe imponible, IVA del 13 % y total general; los campos ausentes se devuelven como `null`.
- Procesamiento de cuatro tipos de documento: facturas A4 con IVA del IRD, recibos térmicos de TPV, menús a dos columnas en inglés y nepalí, y avisos públicos.
- Capacidad bilingüe nepalí-inglés, incluyendo texto mixto en un mismo documento.
- Sin bucles de repetición en las 40 páginas de prueba (0,00 %).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Digitalización de facturas de IVA para contabilidad: el modelo recibe la imagen de una factura A4 del IRD y devuelve un JSON con PAN, base imponible, IVA al 13 % y total, listo para volcar en un ERP o en una hoja de cálculo sin transcripción manual.
- Automatización de la declaración fiscal: al extraer el PAN y los importes exactos (95 % de acierto en IVA y total sobre las páginas de prueba), reduce la intervención del contador a la validación de excepciones.
- Procesamiento de recibos térmicos de TPV: los recibos degradados por el papel térmico se manejan gracias al entrenamiento con aumentación específica (desvanecimiento térmico, sombras, inclinación), permitiendo conciliar ventas diarias de pequeños comercios.
- Digitalización de menús de restaurante: el modo `OCR_MD` preserva la estructura a dos columnas y las tablas GFM, útil para publicar cartas en webs o apps de pedidos con texto bilingüe.
- Archivo y búsqueda de avisos públicos: la transcripción a Markdown con fechas en Bikram Sambat facilita indexar y buscar avisos oficiales nepaleses en un repositorio documental.
- Extracción de datos en pipelines batch: al distribuirse en GGUF Q4_K_M y MLX 4-bit (2,9 GB), puede ejecutarse en hardware modesto para procesar lotes de documentos sin depender de GPUs de datacenter.
- Validación cruzada de documentos: la salida JSON con campos `null` para datos ausentes permite detectar facturas incompletas antes de registrarlas.

## Benchmarks y rendimiento

Evaluación sobre 40 páginas sintéticas reservadas (10 por tipo de documento), sin solapamiento con el entrenamiento verificado por hash de contenido, PAN, número de factura y nombre del proveedor.

**Lectura de la página** (Word F1 mayor es mejor; CER y bucles menor es mejor)

| Modelo | Word F1 | CER | Bucles |
|---|---:|---:|---:|
| Ours bf16 | 0,9769 | 0,0083 | 0,00 % |
| Ours MLX 4-bit | 0,9706 | 0,0112 | 0,00 % |
| Base (Qwen3-VL-4B-Instruct) | 0,7876 | 0,1489 | 0,00 % |
| Himalaya AI (himalaya-ocr-0.96b) | 0,8113 | 0,1709 | 2,50 % |

**Salida estructurada** (F1 mayor es mejor)

| Modelo | Table F1 | JSON F1 |
|---|---:|---:|
| Ours bf16 | 0,9466 | 0,9086 |
| Ours MLX 4-bit | 0,9412 | 0,8897 |
| Base | 0,7218 | 0,4143 |
| Himalaya AI | 0,0000 | 0,0000 |

**Campos de factura IRD exactos** (porcentaje de páginas)

| Modelo | PAN | IVA | Total general |
|---|---:|---:|---:|
| Ours bf16 | 85,0 % | 95,0 % | 95,0 % |
| Ours MLX 4-bit | 85,0 % | 85,0 % | 85,0 % |
| Base | 50,0 % | 0,0 % | 0,0 % |
| Himalaya AI | 0,0 % | 0,0 % | 0,0 % |

## Requisitos de hardware

- VRAM estimada: 8,3 GB en bf16; aproximadamente 2,9 GB en MLX 4-bit; GGUF Q4_K_M y Q8_0 disponibles para `llama.cpp`.
- GPU recomendadas: cualquier GPU con al menos 12 GB de VRAM para bf16 (RTX 3090, RTX 4090, A100, H100); para cuantizaciones de 4 bits basta con 6-8 GB.
- Cabe en GPU de consumo: sí, en RTX 3060 de 12 GB o superiores con bf16, y en GPUs de 8 GB con cuantización Q4_K_M.
- Opciones de despliegue: Transformers (safetensors), `llama.cpp` (GGUF + mmproj), MLX en Apple Silicon. vLLM, Ollama y TGI no se mencionan en la información disponible.
- Latencia y throughput: no disponibles. El entrenamiento usó un presupuesto de ~1.280 tokens de visión por página (`max_pixels = 1.003.520`), lo que da una idea del coste de preprocesado por imagen.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Word F1 | JSON F1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ngo-nepali-dococr-4b | 4,44 B | no disponible | 0,9769 | 0,9086 | Apache-2.0 | HF (safetensors, GGUF, MLX) |
| Qwen3-VL-4B-Instruct (base) | ~4 B | no disponible | 0,7876 | 0,4143 | Apache-2.0 | HF |
| himalaya-ocr-0.96b | ~0,96 B | no disponible | 0,8113 | 0,0000 | no disponible | HF |

El modelo base es la referencia directa: mismo tamaño y licencia, pero sin especialización en documentos nepaleses y con un 0 % de acierto exacto en el IVA. Himalaya AI es el OCR nepalí público más cercano, pero es un modelo de texto plano que no genera tablas ni JSON.

## Limitaciones y advertencias

- Todas las páginas de evaluación son sintéticas, generadas por el propio equipo. Los autores advierten de que los resultados en facturas fotografiadas reales serán previsiblemente inferiores hasta que publiquen su conjunto de prueba con escaneos reales.
- El acierto exacto en PAN es del 85 %, inferior al de IVA y total (95 %); los campos de identificación fiscal requieren validación adicional en producción.
- En MLX 4-bit, el acierto exacto de IVA y total baja al 85 %, diez puntos por debajo de bf16.
- El modelo solo cubre nepalí e inglés; no se ha evaluado su robustez en otros idiomas ni en documentos no nepaleses.
- Riesgo de alucinación en campos ausentes: aunque el diseño devuelve `null` para campos que faltan, no se han publicado métricas específicas de falsos positivos en campos vacíos.
- Sesgos conocidos: no disponibles en la información proporcionada.
- La licencia Apache-2.0 permite uso comercial, pero la model card no detalla restricciones adicionales sobre los datos de entrenamiento sintéticos.
- El nombre interno `TodsAI-Nepali-DocOCR-4B v1` aparece en los system prompts del modelo, lo que puede filtrarse en las salidas si no se controla.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nepalgetonline/ngo-nepali-dococr-4b
- Perfil del autor en Hugging Face: https://huggingface.co/nepalgetonline
- Benchmark y leaderboard en vivo: https://nepalgetonline.com/nepali-ai/
- Sitio de Nepal Get Online: https://nepalgetonline.com
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Modelo comparado Himalaya AI: https://huggingface.co/himalaya-ai/himalaya-ocr-0.96b
