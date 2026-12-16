# sharonjunjun/Lingee-OCR

## Resumen

Lingee-OCR es un modelo especializado en parsing de documentos (OCR y reconocimiento de estructura) derivado de SoMark OXR-1.0, desarrollado por el usuario sharonjunjun a partir del modelo base de SoMarkAI. Se trata de un fine-tune mediante LoRA del componente de modelo de lenguaje del reconocedor OXR-1.0, con el adaptador fusionado de vuelta en los pesos, orientado específicamente a la mejora del reconocimiento de fórmulas en formato display. El resto del pipeline (modelo de layout, plugin de vLLM, tokenizer y prompts) permanece idéntico al original.

El modelo resuelve el problema de la extracción estructurada de contenido desde documentos: texto, fórmulas matemáticas, tablas y orden de lectura, con salida en formato que preserva la estructura del documento. Es relevante porque alcanza el primer puesto en la evaluación end-to-end de OmniDocBench v1.6_full (1.651 páginas) con un 97,49 de puntuación global, superando a alternativas como PaddleOCR-VL-1.8, Ki-OCR, Sangfor-OCR y al propio OXR-1.0.

Con aproximadamente 1.534 millones de parámetros (etiquetado como 1,3B en la comparativa), se distribuye en formato safetensors con código personalizado y requiere el despliegue all-in-one oficial de OXR para su funcionamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de visión-lenguaje especializado (VLM) para parsing de documentos, basado en SoMark OXR-1.0; arquitectura interna no detallada en la información disponible |
| Parametros totales | 1.534.378.216 (aproximadamente 1,53B; etiquetado como 1,3B en la comparativa) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | OXR Open Source License (Apache 2.0 con términos adicionales) |
| Formato de pesos | safetensors (con código personalizado) |

## Arquitectura y entrenamiento

Lingee-OCR es un fine-tune del modelo de reconocimiento de SoMark OXR-1.0, un VLM especializado en parsing de documentos. El ajuste se realizó únicamente sobre la parte de modelo de lenguaje del reconocedor, mediante LoRA para el reconocimiento de fórmulas en formato display, y el adaptador se fusionó posteriormente en los pesos. Los nombres de tensores, formas y tipos de datos son idénticos a los de OXR-1.0, lo que garantiza compatibilidad total con el pipeline de inferencia original. Los modelos de layout (`layout_analysis/`), el plugin de vLLM (`plugins/`), la configuración, el tokenizer, el pipeline de inferencia y los prompts no se modificaron.

Los datos de entrenamiento no contienen muestras de OmniDocBench, y los datos de entrenamiento de fórmulas fueron deduplicados frente a OmniDocBench para evitar contaminación en la evaluación. No se dispone de información sobre el número total de tokens de entrenamiento, la composición detallada del dataset ni el uso de técnicas como RLHF o DPO. El modelo base OXR-1.0 no tiene detalles de arquitectura interna publicados en la información disponible.

## Capacidades

- Reconocimiento óptico de caracteres (OCR) sobre documentos con salida estructurada.
- Reconocimiento de fórmulas matemáticas, con especial énfasis en fórmulas en formato display (mejorado respecto a OXR-1.0).
- Extracción de tablas con métricas de estructura (TEDS y TEDS-S).
- Análisis de layout de documentos mediante el modelo de layout incluido en el pipeline OXR.
- Determinación del orden de lectura del documento.
- Parsing de documentos multilingüe limitado a inglés y chino.
- Integración con vLLM mediante el plugin oficial de OXR.
- No se dispone de información sobre soporte de tool calling, function calling, capacidades de agente o modos de razonamiento especiales.

## Casos de uso

- Digitalización de documentación técnica con fórmulas: el modelo reconoce fórmulas matemáticas en formato display con un CDM de 98,31 en OmniDocBench, lo que lo hace adecuado para convertir artículos científicos, manuales de ingeniería y libros de texto a formatos estructurados como Markdown o LaTeX.
- Extracción de tablas de informes financieros: con un TEDS de 96,70 y TEDS-S de 98,49, el modelo puede procesar estados contables y tablas complejas manteniendo la estructura de filas y columnas para su posterior carga en bases de datos o hojas de cálculo.
- Procesamiento masivo de archivos PDF corporativos: el pipeline all-in-one de OXR permite desplegar el modelo con vLLM para procesar lotes de documentos con orden de lectura fiable (Edit de 0,1189), útil en flujos de gestión documental.
- Construcción de corpus de entrenamiento para LLM: la salida estructurada del modelo (texto, fórmulas, tablas y orden de lectura) permite generar datasets de alta calidad a partir de documentos escaneados en inglés y chino.
- Digitalización de literatura académica bilingüe: el soporte de inglés y chino lo hace adecuado para repositorios de papers y publicaciones técnicas en ambos idiomas.
- Integración en pipelines de RAG documental: el parsing estructurado alimenta índices de recuperación con contenido limpio y con jerarquía preservada, mejorando la calidad de las respuestas en sistemas de preguntas y respuestas sobre documentos.
- Benchmarking y evaluación de sistemas OCR: el modelo está pensado explícitamente para investigación y benchmarking en parsing de documentos, con instrucciones de reproducción sobre OmniDocBench incluidas en el repositorio.

## Benchmarks y rendimiento

Resultados en OmniDocBench v1.6_full (1.651 páginas), evaluación end-to-end con el evaluador oficial (quick_match, métricas a nivel de página), ejecutado sobre 1× NVIDIA H200:

| Modelo | Método | Tamaño | Overall ↑ | Text Edit ↓ | Formula CDM ↑ | Table TEDS ↑ | Table TEDS-S ↑ | Read Order Edit ↓ |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Lingee-OCR | Specialized VLMs | 1.3B | 97.49 | 0.0253 | 98.3086 | 96.6999 | 98.4932 | 0.1189 |
| PaddleOCR-VL-1.8 | Specialized VLMs | 0.9B | 97.43 | 0.0259 | 98.2547 | 96.6264 | 98.3333 | 0.1129 |
| Ki-OCR | Specialized VLMs | 1.3B | 97.27 | 0.0241 | 97.5894 | 96.6351 | 98.4606 | 0.1203 |
| Sangfor-OCR | Specialized VLMs | 1.2B | 97.12 | 0.0288 | 98.5932 | 95.6527 | 97.5051 | 0.1174 |
| Youtu-Parsing-Omni | Omni-modal Parser | 5B | 97.11 | 0.026 | 96.84 | 97.13 | 98.55 | 0.11 |
| OXR-1.0 | Specialized VLMs | 1.3B | 97.03 | 0.0244 | 96.93 | 96.61 | 98.44 | 0.1216 |

Los resultados de Lingee-OCR corresponden a una ejecución propia del evaluador oficial de OmniDocBench sobre predicciones del pipeline all-in-one de OXR. El resto de filas provienen del leaderboard de OmniDocBench a fecha de 2026-12-16.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 1,53B parámetros en safetensors (repo de 3,2 GB), una estimación razonable en fp16 sería de aproximadamente 3-4 GB para los pesos, más el modelo de layout y el overhead del pipeline OXR.
- GPU recomendadas: la evaluación oficial se ejecutó en 1× NVIDIA H200. No se especifican requisitos mínimos.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible; por tamaño de parámetros podría caber en GPUs de consumo con suficiente VRAM, pero el pipeline completo (reconocedor + layout) no ha sido verificado en ese escenario.
- Opciones de despliegue: pipeline all-in-one oficial de OXR con plugin de vLLM. El repositorio incluye `scripts/serve.sh` para servir el modelo con la imagen oficial de OXR (pesos montados en `/models/oxr-model`). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Overall OmniDocBench | Formula CDM | Table TEDS | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| Lingee-OCR | 1,3B (1,53B reales) | 97,49 | 98,31 | 96,70 | OXR Open Source License | Hugging Face (sharonjunjun/Lingee-OCR) |
| PaddleOCR-VL-1.8 | 0,9B | 97,43 | 98,25 | 96,63 | No disponible | Leaderboard OmniDocBench |
| Ki-OCR | 1,3B | 97,27 | 97,59 | 96,64 | No disponible | Leaderboard OmniDocBench |
| Sangfor-OCR | 1,2B | 97,12 | 98,59 | 95,65 | No disponible | Leaderboard OmniDocBench |
| Youtu-Parsing-Omni | 5B | 97,11 | 96,84 | 97,13 | No disponible | Leaderboard OmniDocBench |
| OXR-1.0 | 1,3B | 97,03 | 96,93 | 96,61 | OXR Open Source License | Hugging Face (SoMarkAI/OXR-1.0) |

Lingee-OCR lidera la puntuación global con un tamaño comparable a Ki-OCR y OXR-1.0, y supera a Youtu-Parsing-Omni pese a ser cuatro veces menor. Su principal mejora frente a OXR-1.0 se concentra en el reconocimiento de fórmulas (98,31 frente a 96,93 de CDM). Sangfor-OCR obtiene un CDM ligeramente superior (98,59) pero peor rendimiento en tablas y en la métrica global.

## Limitaciones y advertencias

- Sesgos conocidos: no se han documentado sesgos específicos en la información disponible.
- Riesgo de alucinación: no cuantificado; como modelo generativo de reconocimiento, existe riesgo de transcripción incorrecta en documentos de baja calidad o con tipografías inusuales.
- Limitaciones de idioma: solo soporta inglés y chino; no hay información sobre el rendimiento en otros idiomas.
- Limitaciones de contexto: la longitud de contexto no está documentada, lo que dificulta planificar el procesamiento de páginas o documentos muy extensos.
- Restricciones de licencia: la OXR Open Source License es Apache 2.0 con términos adicionales; cualquier uso comercial está sujeto a esos términos adicionales, que deben revisarse en el archivo LICENSE del repositorio. Es un trabajo derivado de OXR-1.0 y los cambios se listan en NOTICE.
- El modelo no forma parte de ningún producto de Kingdee Software y no se ofrece API alojada; el despliegue corre a cargo del usuario.
- Dependencia del pipeline OXR: el modelo no funciona de forma aislada; requiere el modelo de layout, el plugin de vLLM y la configuración del pipeline oficial de OXR.
- El modelo está orientado a investigación y benchmarking en parsing de documentos; no se documenta su validación en entornos de producción a gran escala.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; se trata de un lanzamiento muy reciente (creado el 2026-12-16) sin adopción verificada por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/sharonjunjun/Lingee-OCR
- Repositorio GitHub: https://github.com/sharonjunjun/Lingee-OCR
- README en chino: https://github.com/sharonjunjun/Lingee-OCR/blob/main/README_zh.md
- Modelo base OXR-1.0 en Hugging Face: https://huggingface.co/SoMarkAI/OXR-1.0
- Repositorio GitHub de SoMark OXR: https://github.com/SoMarkAI/OXR
- Leaderboard de OmniDocBench: https://github.com/opendatalab/OmniDocBench#end-to-end-evaluation
