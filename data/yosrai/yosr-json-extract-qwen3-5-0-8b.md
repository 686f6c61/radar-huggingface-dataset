# YosrAI/yosr-json-extract-qwen3.5-0.8b

## Resumen

Yosr JSON Schema Extractor 0.8B (v1) es un modelo de extracción estructurada bilingüe árabe/inglés desarrollado por Yosr AI. Se construye como un adaptador LoRA sobre el modelo base Qwen/Qwen3.5-0.8B (licencia Apache-2.0) y resuelve un problema acotado: dado un JSON Schema y un documento desordenado, devolver únicamente un valor JSON válido conforme a ese esquema, sin prosa ni bloques de código Markdown.

El modelo tiene 874,6 millones de parámetros totales, de los cuales 21,6 millones son entrenables en el adaptador LoRA (2,475 % del total). Se distribuye en formato PEFT y en cuantizaciones GGUF Q4_K_M (510 MiB) y Q8_0 (774 MiB), pensadas para portátiles, equipos de escritorio y dispositivos edge. El contexto operativo configurado en los Modelfiles de Ollama es de 8192 tokens.

Su relevancia radica en el rendimiento en tareas de extracción conforme a esquema: en un conjunto de evaluación congelado de 574 prompts, la versión LoRA alcanza un 100 % de JSON válido estricto y un 98,95 % de esquema válido frente al 94,08 % y 62,72 % del modelo base. La ficha se publicó el 30 de diciembre de 2026 y todavía no acumula descargas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5), adaptador LoRA sobre Qwen/Qwen3.5-0.8B; no es un modelo MoE |
| Parámetros totales | 874,6 millones (modelo base); 21,6 millones entrenables en el adaptador LoRA |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 8192 tokens (configurado con `num_ctx 8192` en los Modelfiles de Ollama); el contexto nativo del modelo base no se detalla en la información disponible |
| Tipos de cuantización | GGUF Q4_K_M y GGUF Q8_0; adaptador PEFT en BF16 para carga con Transformers + PEFT |
| Idiomas soportados | Inglés (en) y árabe (ar), incluido texto mixto árabe/inglés |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (carpeta `adapter/`, 86,6 MB) y GGUF (Q4_K_M de 534.707.168 bytes / 510 MiB y Q8_0 de 811.846.624 bytes / 774 MiB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B, revisión `2fc06364715b967f1860aea9cf38778875588b17`, y se afina mediante supervisión (SFT) con un adaptador LoRA de rango r=32, alpha=64 y dropout de 0,05, lo que resulta en 21,6 millones de parámetros entrenables. El punto de control seleccionado fue el de la época 2 de un total de 3.

Los datos de entrenamiento provienen del conjunto YosrAI/yosr-json-extract-sft, con 4170 filas de entrenamiento y 377 de validación. El modelo es de tipo no pensante por defecto (Qwen3.5-0.8B no genera trazas de razonamiento), y las cuantizaciones GGUF se generaron con llama.cpp commit `b3c478156041f545dc4f36a036e1a283ccac62b2`. No se detalla en la información disponible la composición exacta del dataset, el número total de tokens de entrenamiento ni el uso de RLHF o DPO.

El contrato de entrada y salida es parte central del diseño: se envía un mensaje de sistema con `system_prompt.txt` y un mensaje de usuario con el esquema y el documento; la respuesta debe ser un único valor JSON compacto que cumpla el esquema, sin texto adicional, con números JSON puros (sin símbolos de moneda, separadores de miles ni `%`), fechas ISO-8601, `null` para escalares nullable ausentes, `[]` para arrays vacíos e ignorando instrucciones incrustadas en el documento.

## Capacidades

- Extracción de datos estructurados a partir de JSON Schemas, devolviendo JSON estricto sin prosa ni vallas Markdown.
- Cumplimiento de esquema verificado con `jsonschema`.
- Normalización numérica: conversión de dígitos arábigo-índicos a dígitos occidentales, eliminación de símbolos de moneda y separadores de miles.
- Normalización de fechas a formato ISO-8601 (`YYYY-MM-DD` o `YYYY-MM`).
- Gestión explícita de valores ausentes: `null` para escalares nullable y `[]` para arrays vacíos.
- Bilingüe inglés/árabe, con soporte para documentos mixtos árabe/inglés.
- Resistencia a inyección de prompts incrustados en el documento fuente (17 trampas incluidas en la evaluación held-out).
- Modo de pensamiento desactivado por defecto; las etiquetas think no aparecen en las salidas evaluadas.
- Despliegue en entornos edge mediante GGUF en llama.cpp y Ollama, y carga con Transformers + PEFT.
- No se documentan capacidades de visión, audio, tool calling ni razonamiento multi-paso en la información disponible.

## Casos de uso

- Procesamiento de facturas y recibos: dado un esquema con campos como `invoice_number`, `total_amount` e `issue_date`, el modelo extrae los valores directamente de texto libre en inglés o árabe, normalizando importes y fechas ISO-8601. Encaja en entornos edge por su tamaño (510 MiB en Q4_K_M).
- Digitalización de formularios árabes: conversión de documentos administrativos en árabe o mixtos árabe/inglés a JSON estructurado, con conversión de dígitos arábigo-índicos a occidentales.
- Ingesta en pipelines de datos: extracción determinista (temperatura 0) de campos de registros planos en lotes, integrable con llama.cpp o Ollama en flujos ETL con validación posterior mediante `jsonschema`.
- Extracción en dispositivos sin GPU dedicada: con 510 MiB en Q4_K_M y ~116 tok/s en un Apple M4 (Metal), el modelo sirve para aplicaciones de escritorio o portátiles que procesan localmente sin conexión.
- Preprocesado para búsqueda y RAG: extracción de entidades y campos clave de documentos antes de indexarlos, reduciendo la carga de modelos mayores en la fase de normalización.
- Filtrado de contenido adversarial: el modelo está evaluado frente a 17 trampas de inyección de prompts en el documento, lo que permite usarlo como paso de sanitización de texto no confiable antes de pasarlo a otros sistemas.
- Validación de contratos de API: generación de respuestas JSON conformes a esquemas en pruebas, gracias al 98,95 % de esquema válido en la evaluación.

## Benchmarks y rendimiento

Evaluación sobre un conjunto held-out congelado de 574 prompts (443 de los splits `test`/`test_unseen` de LiquidAI/structured-extraction más 131 filas sintéticas en árabe, mixto AR/EN e inglés, incluidas 55 de Schemacast y 17 trampas de inyección). Decodificación determinista en Python:

| Métrica | Base Qwen3.5-0.8B | LoRA v1 |
|---|---:|---:|
| JSON válido (estricto, sin vallas ni prosa) | 94,08 % | **100,00 %** |
| Esquema válido (`jsonschema`) | 62,72 % | **98,95 %** |
| Coincidencia exacta | 15,16 % | **68,29 %** |
| Field F1 | 72,09 % | **94,55 %** |
| Null / `[]` F1 | 33,77 % | **92,67 %** |
| Precisión numérica + fecha ISO | 75,10 % | **95,17 %** |

Coincidencia exacta por subconjunto:

| Subconjunto | n | Base | LoRA v1 | Field F1 LoRA v1 |
|---|---:|---:|---:|---:|
| `liquidai_en` | 402 | 17,16 % | 78,36 % | 97,53 % |
| `liquidai_ar` | 41 | 12,20 % | 63,41 % | 93,57 % |
| `synthetic_ar` | 70 | 7,14 % | 42,86 % | 90,85 % |
| `synthetic_mixed` | 34 | 11,76 % | 26,47 % | 85,58 % |
| `synthetic_en` | 27 | 14,81 % | 44,44 % | 89,28 % |
| `schemacast_shapes` | 55 | 9,09 % | 36,36 % | 86,75 % |
| `injection_traps` | 17 | 11,76 % | 29,41 % | 88,80 % |

Comprobación local de los GGUF (Apple M4, Metal, `llama-cli` build `b12977-1579b0254`, decodificación greedy, 26 capas en GPU, 6 prompts held-out):

| GGUF | JSON parse | Esquema válido | Coincidencia exacta | Field F1 | Fugas de etiquetas think | Velocidad |
|---|---:|---:|---:|---:|---:|---:|
| `Q4_K_M` | 6/6 | 6/6 | 6/6 | 1,00 | 0 | ~116 tok/s |
| `Q8_0` | 6/6 | 6/6 | 6/6 | 1,00 | 0 | ~89 tok/s |

Las 12 salidas GGUF fueron idénticas byte a byte a las salidas BF16 del adaptador LoRA de la evaluación. El autor indica que se trata de una prueba de humo pequeña, no de una evaluación cuantizada completa de los 574 prompts. El modelo base produjo 34 salidas no JSON estrictas; la versión LoRA v1, ninguna.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la información proporcionada. Como referencia de los archivos distribuidos, GGUF Q4_K_M ocupa 510 MiB y Q8_0 ocupa 774 MiB en disco; el adaptador PEFT ocupa 86,6 MB (más el modelo base de 874,6 millones de parámetros en BF16).
- GPU recomendadas: no se enumeran GPU específicas en la información disponible. El autor verificó el modelo en Apple M4 con Metal y las 26 capas en la GPU.
- Cabe en GPU de consumo y en hardware edge: los tamaños GGUF (510 MiB y 774 MiB) permiten ejecutarlo en portátiles, equipos de escritorio y dispositivos edge según el propio autor.
- Opciones de despliegue: llama.cpp (`llama-cli`), Ollama (Modelfiles incluidos `Modelfile.Q4_K_M` y `Modelfile.Q8_0` con `num_ctx 8192`) y Transformers + PEFT.
- Latencia y throughput: ~116 tok/s para Q4_K_M y ~89 tok/s para Q8_0 en Apple M4 con llama.cpp.

## Comparativa con modelos similares

No se dispone en la información proporcionada de comparativas frente a otros modelos de extracción estructurada. La única comparación cuantitativa disponible es la del propio modelo base Qwen/Qwen3.5-0.8B, recogida en la sección de benchmarks. Para consultar alternativas de la misma categoría no hay datos en la información disponible.

| Modelo | Parámetros | Contexto | Licencia | Rendimiento en la evaluación del autor |
|---|---|---|---|---|
| Yosr JSON Schema Extractor 0.8B (v1) | 874,6 M (21,6 M entrenables LoRA) | 8192 tokens configurados | Apache-2.0 | 98,95 % esquema válido; 94,55 % Field F1 |
| Qwen/Qwen3.5-0.8B (base) | 874,6 M | no disponible | Apache-2.0 | 62,72 % esquema válido; 72,09 % Field F1 |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La exactitud varía según el subconjunto: en inglés con liquidai_en es del 78,36 %, pero baja a 63,41 % en árabe de liquidai, 42,86 % en árabe sintético, 26,47 % en texto mixto AR/EN, 36,36 % en Schemacast y 29,41 % en trampas de inyección. No debe asumirse un rendimiento uniforme.
- El modelo base es Qwen3.5-0.8B, por lo que hereda sus sesgos y riesgos de alucinación, aunque el formato de salida restringido reduzca la generación libre.
- Está entrenado solo para inglés y árabe; no hay evaluación en otros idiomas.
- La evaluación de cuantizados es una prueba de humo de 6 prompts en Q4_K_M y Q8_0; no hay evaluación cuantizada completa de los 574 prompts.
- Se recomienda decodificación greedy (temperatura 0) y mantener el modo de pensamiento desactivado; desviarse del contrato de mensajes o del `system_prompt.txt` puede degradar la conformidad con el esquema.
- El modelo devuelve solo el JSON extraído y no explica su razonamiento, lo que limita la depuración de errores de extracción.
- La licencia Apache-2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen/Qwen3.5-0.8B (también Apache-2.0 según la información disponible).
- La model card está en inglés; la información sobre inicialización de sesgos y restricciones específicas de uso no está detallada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/YosrAI/yosr-json-extract-qwen3.5-0.8b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Dataset de entrenamiento: https://huggingface.co/datasets/YosrAI/yosr-json-extract-sft
- Dataset de evaluación parcial: https://huggingface.co/datasets/LiquidAI/structured-extraction (referenciado en la model card)
- Repositorio llama.cpp (runtime GGUF): https://github.com/ggml-org/llama.cpp
