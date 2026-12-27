# NeuralNotwerk/NemoChonk-Nano-95B-A7B-Heretic-Radiance-IQ8R-IQ4R-IQ3R-MTP-DFlash2-R9700

## Resumen

NemoChonk-Nano-95B-A7B-Heretic-Radiance-IQ8R-IQ4R-IQ3R-MTP-DFlash2-R9700 es un repositorio de cuantizaciones calibradas en formato Radiance (`.rad`) del modelo synthetic0x/NemoChonk-Nano-95B-A7B-Heretic, la versión abliterada (sin alineamiento de rechazo) del Mistral NemoChonk-Nano-95B-A7B-Preview. El autor del repositorio es NeuralNotwerk, y el modelo original deriva de Mistral AI. Se trata de un modelo MoE de 95.000 millones de parámetros totales con unos 7.000 millones de parámetros activos por token (A7B), con capacidades de texto e imagen (pipeline image-text-to-text) y una ventana de contexto declarada de 1.048.576 tokens.

El repositorio ofrece tres builds cuantizados: IQ8R (8-bit, 59,9 GB), IQ4R (4-bit, 59,4 GB) e IQ3R (3-bit, 47,7 GB), todos con GPTQ y calibración por capa. La peculiaridad es que los expertos enrutados proceden de los pesos MXFP4 originales de Mistral (4-bit) y solo el archivo de 3 bits los recuantiza a trellis de 3 bits, por lo que los tamaños de 8 y 4 bits son casi idénticos. Cada archivo incluye dos drafters especulativos (la cabeza MTP de Mistral y DFlash2 de tlwu) seleccionables por configuración.

Es relevante porque está optimizado para GPUs AMD RDNA4 (Radeon AI PRO R9700 de 32 GB, ROCm), un nicho con escaso soporte de cuantizaciones de calidad, y demuestra inferencia de contexto muy largo (hasta 1M tokens) en dos tarjetas consumer/prosumer con throughput medido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE basada en transformer (NemoChonk-Nano), con cabeza MTP y drafter especulativo DFlash2 |
| Parametros totales | 95B (95.000 millones) |
| Parametros activos | 7B (A7B, aproximadamente 7.000 millones por token) |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | IQ8R (8-bit), IQ4R (4-bit), IQ3R (3-bit); GPTQ calibrado; expertos MXFP4 (4-bit) en builds 8/4-bit; MXFP4 e int8 en capas densas; BF16 en embeddings y torre de visión |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (otro) |
| Formato de pesos | Radiance (`.rad`) |
| Tamaño del repo | 167,0 GB |
| Pipeline | image-text-to-text |
| Libreria | radiance |
| Modelo base | synthetic0x/NemoChonk-Nano-95B-A7B-Heretic; tlwu/NemoChonk-Nano-95B-A7B-DFlash2 |
| Descargas / likes | 187 / 1 |

## Arquitectura y entrenamiento

El modelo subyacente es un Mixture-of-Experts de Mistral (familia NemoChonk-Nano 95B-A7B) con 95.000 millones de parámetros totales y aproximadamente 7.000 millones activos por token, lo que reduce el coste de inferencia por token frente a un modelo denso de tamaño equivalente. Incluye una torre de visión en BF16 (entrada image-text-to-text), una cabeza MTP (multi-token prediction) de Mistral y un drafter especulativo adicional DFlash2 de tlwu que se empaqueta junto al modelo principal.

Las cuantizaciones de NeuralNotwerk utilizan GPTQ con calibración por capa sobre las capas de atención, densas, expertos compartidos, proyecciones latentes y `lm_head` (int8 con activaciones int8), manteniendo los expertos enrutados en su MXFP4 original en los builds 8 y 4 bits y recuantizándolos a trellis IQ4R-V4 (4 bits) o IQ3R-V4 (3 bits) con activaciones int8 en el build 4 y 3 bits respectivamente. Las embeddings y la torre de visión permanecen en BF16. Los archivos integran dos drafters seleccionables por configuración y requieren un plugin incluido en `plugin/` sobre Radiance 2.12.0.

No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni proceso RLHF/DPO del modelo base en la información proporcionada; el tag "heretic" indica que se trata de una versión abliterada.

## Capacidades

- Generación de texto y razonamiento de contexto largo (hasta 1M tokens).
- Procesamiento de imagen y texto (pipeline image-text-to-text, torre de visión BF16).
- Modo de razonamiento con "thinking" activable (etiquetas think).
- Decodificación especulativa mediante dos drafters: cabeza MTP de Mistral y DFlash2 de tlwu.
- Ejecución en AMD ROCm/RDNA4 con plugin Radiance para archivos de dos drafters.
- Capacidades multilingües: no disponible en la información proporcionada.
- Tool calling / function calling: no documentado en la información disponible.
- Modo agentico y razonamiento multi-paso: no documentado en la información disponible.

## Casos de uso

- Análisis de documentación técnica masiva: el build de 3 bits permite introducir prompts de hasta ~1M tokens (se midió un prompt de 991.000 tokens leído a 4.900 tok/s), útil para resumir o comparar bases de código y documentación completas.
- Generación de informes técnicos con razonamiento: en las pruebas del autor, el modelo escribe informes técnicos con el modo thinking activado a 200-250 tok/s de salida sobre prompts de 5k a 100k tokens.
- Recuperación de datos en contextos largos ("long needle"): el modelo encontró 5 códigos ocultos en un texto de 989.000 tokens a distintos porcentajes, útil para tareas de extracción de campos en documentos gigantes.
- Servicio en infraestructura AMD: build orientado a dos Radeon AI PRO R9700 32 GB con ROCm, útil en entornos que no disponen de GPUs NVIDIA pero necesitan un MoE de 95B.
- Procesamiento por lotes con concurrencia: el diseño con KV cache int8-clase y tensor parallel 2 soporta múltiples peticiones simultáneas (el autor reporta tablas de throughput total para 10k in / 2k out por petición).
- Aplicaciones sin filtros de contenido: la variante "heretic" abliterated puede usarse en escenarios donde se requiera contenido sin rechazo, con la debida advertencia sobre sesgos y seguridad.
- Análisis multimodal ligero (imagen-texto): la torre de visión permite tareas de visión por computador como pregunta-respuesta sobre imágenes o descripción de documentos escaneados, aunque la cuantización no se aplica a esa torre.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible (MMLU, HumanEval, GSM8K, etc.). Sí se publican mediciones de inferencia:

| Metrica (2x R9700 32 GB, 210 W, TP2) | 8-bit MTP | 4-bit MTP | 3-bit MTP | 8-bit DFlash2 | 4-bit DFlash2 |
|---|---:|---:|---:|---:|---:|
| Salida a 5k prompt (tok/s) | 215 | 230 | 250 | 188 | 175 |
| Salida a 100k prompt (tok/s) | 191 | 186 | 201 | 153 | 140 |
| Salida a 500k prompt (tok/s) | 169 | 154 | 155 | 145 | 124 |
| Prompt tok/s a 5k | 10.900 | 10.700 | 10.500 | - | - |
| Prompt tok/s a 500k | 7.200 | 7.000 | 7.000 | - | - |

- A 500k, el primer token tarda 70 s (8-bit) y 72 s (4/3-bit).
- A 991.000 tokens (3-bit, MTP): 200 s para leer el prompt (4.900 tok/s) y 118 tok/s de generación.
- Capacidad de contexto en dos tarjetas de 32 GB: 445.000 (8-bit), 600.000 (4-bit), 1.508.000 (3-bit).

## Requisitos de hardware

- VRAM estimada: los archivos pesan 59,9 GB (8-bit), 59,4 GB (4-bit) y 47,7 GB (3-bit), requiriendo al menos dos GPUs de 32 GB para dejar margen de contexto.
- GPUs recomendadas: dos Radeon AI PRO R9700 32 GB (RDNA4, ROCm), tensor parallel 2; no se documentan otros backends.
- GPU consumer: el tamaño excede de una RTX 4090 (24 GB); no es viable en una sola GPU consumer convencional.
- Despliegue: Radiance 2.12.0 con el plugin de `plugin/` (engine oficial; el plugin propio de NemoChonk no soporta el archivo de dos drafters). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información.
- Throughput/latencia: según la tabla anterior, 118-250 tok/s de salida; mayor velocidad en tarjetas sin limitar (el autor estima 10-25% más a 300 W, sin medir).
- Limitación de potencia: todas las pruebas se hicieron con las tarjetas limitadas a 210 W (por defecto 300 W), por lo que las cifras son conservadoras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Heretic-Radiance (este) | 95B totales / 7B activos | 1.048.576 | mistral-5-ecosystem-open-weight-license | HF (NeuralNotwerk) | Cuantizaciones Radiance para AMD RDNA4, plugin requerido |
| synthesis0x/NemoChonk-Nano-95B-A7B-Heretic | 95B / 7B activos | no disponible | no disponible | HF | Modelo base abliterado sin cuantizar |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B / 7B activos | no disponible | no disponible | HF | Original de Mistral, no abliterated |
| tlwu/NemoChonk-Nano-95B-A7B-DFlash2 | 95B / 7B activos | no disponible | no disponible | HF | Variante con drafter DFlash2 |

## Limitaciones y advertencias

- Es una versión "heretic" abliterated: la eliminación de mecanismos de rechazo puede aumentar la generación de contenido inseguro, sesgado o inapropiado; debe revisarse el cumplimiento en producción.
- Riesgo de alucinación: no hay datos de benchmarks de calidad (MMLU, HumanEval, etc.) en la información disponible.
- Los archivos de 8-bit y 4-bit apenas difieren en tamaño (los expertos ya eran MXFP4 de Mistral); solo el de 3-bit reduce realmente el peso de los expertos y "drift" aproximadamente el doble respecto al original.
- Licencia mistral-5-ecosystem-open-weight-license: requiere verificar los términos de uso comercial del ecosistema Mistral antes de desplegar.
- Requiere el plugin de `plugin/` sobre Radiance 2.12.0; el plugin oficial de NemoChonk no soporta el archivo de dos drafters.
- El repositorio upstream de Radiance en Codeberg no está accesible (diciembre de 2026); los enlaces apuntan a una copia no oficial.
- Las mediciones se realizaron con tarjetas limitadas a 210 W y con otras cargas en la máquina en algunos tests, por lo que las diferencias pequeñas entre builds no son significativas.
- Idiomas soportados no disponibles; no se garantiza cobertura multilingüe.
- El test de "long needle" a 1M es una prueba de recuperación, no demuestra razonamiento correcto sobre todo el contexto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/NeuralNotwerk/NemoChonk-Nano-95B-A7B-Heretic-Radiance-IQ8R-IQ4R-IQ3R-MTP-DFlash2-R9700
- Modelo base (Heretic): https://huggingface.co/synthetic0x/NemoChonk-Nano-95B-A7B-Heretic
- Modelo base (DFlash2): https://huggingface.co/tlwu/NemoChonk-Nano-95B-A7B-DFlash2
- Modelo original de Mistral: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Copia de retención de Radiance (no oficial): https://github.com/NeuralNotwerk/StillDeadcode-Radiance
- Script de prueba long needle: `scripts/longneedle.py` (incluido en el repo)
