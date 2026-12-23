# sharonjunjun/Lingee-OCR-v1.1

## Resumen

Lingee-OCR v1.1 es un modelo especializado en análisis de documentos (document parsing) y OCR desarrollado por el usuario sharonjunjun, derivado mediante fine-tuning del modelo base SoMark OXR-1.0 (1.3B parámetros). Su propósito es convertir imágenes de páginas de documentos en representaciones estructuradas (texto, fórmulas y tablas), preservando el orden de lectura y la estructura del contenido. Es relevante ahora porque compite con modelos especializados del mismo tamaño en el benchmark OmniDocBench v1.6_full, donde obtiene el mejor resultado global (97.61) entre los modelos comparados.

La versión 1.1 mantiene sin cambios el pipeline de OXR-1.0 (modelo de layout, API de parsing y prompts) e introduce tres variantes LoRA del modelo de reconocimiento de 1.3B, una por tipo de bloque de layout: texto (incluye orden de lectura y otros tipos), fórmulas en display y tablas. Cada variante se ha fusionado (merged) en su propio archivo de pesos, y los adaptadores LoRA previos a la fusión se conservan en el directorio `adapters/`.

El modelo está orientado a investigación y benchmarking de document parsing, con soporte de inglés y chino, y se distribuye bajo la licencia OXR Open Source License (Apache 2.0 con términos adicionales). El repositorio ocupa 9.4 GB y no ofrece API alojada; el despliegue se realiza con la imagen todo-en-uno oficial de OXR y una sola GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de visión-lenguaje especializado para document parsing, derivado de OXR-1.0) |
| Parametros totales | 1.3B (modelo de reconocimiento OXR-1.0; tres variantes LoRA fusionadas) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | OXR Open Source License (Apache 2.0 con términos adicionales) |
| Formato de pesos | safetensors (`model.safetensors` por carpeta: `text/`, `formula/`, `table/`; adaptadores LoRA en `adapters/`) |

## Arquitectura y entrenamiento

Lingee-OCR v1.1 es un fine-tuning de SoMark OXR-1.0, un modelo de visión-lenguaje de 1.3B parámetros especializado en document parsing. La arquitectura interna del backbone (tipo transformer, componentes de visión, etc.) no se detalla en la información disponible. El pipeline de OXR-1.0 se mantiene intacto: un modelo de layout detecta y clasifica los bloques de la página, y el modelo de reconocimiento procesa cada bloque según su tipo.

La innovación principal de la versión 1.1 es el uso de tres variantes LoRA del modelo de reconocimiento de OXR-1.0, cada una fusionada en su propio archivo de pesos: `text/` para bloques de texto, orden de lectura y resto de tipos; `formula/` para fórmulas en display; y `table/` para tablas. Los adaptadores LoRA sin fusionar se incluyen en `adapters/`. Los datos de entrenamiento no contienen muestras de OmniDocBench y fueron deduplicados frente a dicho benchmark. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas como RLHF o DPO.

## Capacidades

- Reconocimiento óptico de caracteres (OCR) sobre imágenes de documentos, con soporte de inglés y chino.
- Parsing de layout: detección y clasificación de bloques (texto, fórmulas, tablas y otros tipos).
- Reconocimiento de fórmulas matemáticas en display (evaluado con CDM en OmniDocBench).
- Reconocimiento de tablas con estructura preservada (evaluado con TEDS y TEDS-S).
- Orden de lectura de la página (evaluado con métrica Edit de read order).
- Salida estructurada orientada a document parsing (representación del contenido por bloques).
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso ni modo de razonamiento (thinking).

## Casos de uso

- Digitalización de documentos históricos o administrativos: el modelo convierte páginas escaneadas en texto estructurado con orden de lectura correcto, adecuado para archivos que mezclan párrafos, tablas y fórmulas en inglés o chino.
- Extracción de tablas de informes financieros: la variante `table/` reconoce la estructura de tablas (TEDS 96.9983 en OmniDocBench), lo que permite volcar tablas a formatos estructurados para análisis posterior.
- Conversión de artículos científicos a Markdown/LaTeX: la variante `formula/` reconoce fórmulas en display (CDM 98.2846) y la variante `text/` gestiona el orden de lectura, facilitando la reconstrucción de papers con ecuaciones.
- Pipeline de ingesta para RAG sobre documentos corporativos: el parsing por bloques con orden de lectura permite trocear documentos de forma coherente antes de indexarlos en un sistema de recuperación.
- Evaluación comparativa de sistemas OCR: el modelo sirve como referencia reproducible en OmniDocBench v1.6_full con el evaluador oficial y scripts incluidos en el repositorio.
- Procesamiento por lotes en un único servidor GPU: al requerir una sola GPU y desplegarse con la imagen todo-en-uno de OXR, es viable procesar lotes de páginas en entornos de investigación sin infraestructura distribuida.
- Benchmarking de investigación en document parsing: el modelo está publicado explícitamente para investigación y benchmarking, con hashes SHA-256 de los pesos para verificar reproducibilidad.

## Benchmarks y rendimiento

Resultados en OmniDocBench v1.6_full (1.651 páginas), según la model card. La fila de Lingee-OCR v1.1 corresponde a una ejecución propia con el evaluador oficial (quick_match, métricas a nivel de página) en 1× NVIDIA H200; el resto de filas provienen del leaderboard de OmniDocBench a fecha 2026-12-23.

| Modelo | Método | Tamaño | Overall ↑ | Text Edit ↓ | Formula CDM ↑ | Table TEDS ↑ | Table TEDS-S ↑ | Read Order Edit ↓ |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Lingee-OCR v1.1 | VLMs especializados | 1.3B | 97.61 | 0.0244 | 98.2846 | 96.9983 | 98.7112 | 0.1193 |
| Uzhi-OCR Luma 3.1 | VLMs especializados | 0.85B | 97.52 | 0.0231 | 98.8063 | 96.0696 | 98.1477 | 0.1074 |
| Lingee-OCR v1.0 | VLMs especializados | 1.3B | 97.49 | 0.0251 | 98.2992 | 96.6924 | 98.5026 | 0.1195 |
| PaddleOCR-VL-1.8 | VLMs especializados | 0.9B | 97.43 | 0.0259 | 98.2547 | 96.6264 | 98.3333 | 0.1129 |
| Ki-OCR | VLMs especializados | 1.3B | 97.27 | 0.0241 | 97.5894 | 96.6351 | 98.4606 | 0.1203 |
| OXR-1.0 | VLMs especializados | 1.3B | 97.03 | 0.0244 | 96.93 | 96.61 | 98.44 | 0.1216 |

Nota: el tamaño de 1.3B de Lingee-OCR v1.1 corresponde a tres variantes LoRA del modelo de reconocimiento de 1.3B; cada petición de reconocimiento ejecuta una de ellas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo base de reconocimiento tiene 1.3B parámetros y el repositorio completo pesa 9.4 GB (tres variantes fusionadas más adaptadores).
- GPU recomendadas: la evaluación oficial se realizó en 1× NVIDIA H200; la model card indica que una sola GPU es suficiente para el despliegue con la imagen todo-en-uno de OXR.
- Cabe en GPU de consumo: no se especifica; con 1.3B parámetros es plausible en GPUs de consumo con suficiente VRAM, pero no hay datos confirmados en la información disponible.
- Opciones de despliegue: imagen todo-en-uno oficial de OXR (`scripts/serve_v1.1.sh`); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tamaño | Overall (OmniDocBench v1.6_full) | Licencia | Disponibilidad |
|---|---:|---:|---|---|
| Lingee-OCR v1.1 | 1.3B | 97.61 | OXR Open Source License | Hugging Face (sharonjunjun/Lingee-OCR-v1.1) |
| Uzhi-OCR Luma 3.1 | 0.85B | 97.52 | No disponible | No disponible |
| PaddleOCR-VL-1.8 | 0.9B | 97.43 | No disponible | No disponible |
| Ki-OCR | 1.3B | 97.27 | No disponible | No disponible |
| OXR-1.0 (base) | 1.3B | 97.03 | OXR Open Source License | Hugging Face (SoMarkAI/OXR-1.0) |

Lingee-OCR v1.1 supera en Overall a Uzhi-OCR Luma 3.1 (97.52), PaddleOCR-VL-1.8 (97.43), Ki-OCR (97.27) y su base OXR-1.0 (97.03), aunque Uzhi-OCR Luma 3.1 obtiene mejores métricas en Text Edit (0.0231), Formula CDM (98.8063) y Read Order Edit (0.1074).

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.
- Riesgo de alucinación: no se documenta; como modelo generativo de OCR, el riesgo existe pero no hay datos publicados al respecto.
- Limitaciones de idioma: solo se declaran inglés y chino; no hay soporte documentado para otros idiomas.
- Restricciones de licencia: se distribuye bajo la OXR Open Source License (Apache 2.0 con términos adicionales); cualquier uso de los pesos queda sujeto a dicha licencia, que debe revisarse antes de uso comercial.
- El modelo se publica para investigación y benchmarking de document parsing; no forma parte de ningún producto de Kingdee y no se ofrece API alojada.
- Los resultados de Lingee-OCR v1.1 en OmniDocBench son una ejecución propia del autor con el evaluador oficial en una H200, no una entrada verificada del leaderboard; las comparaciones con otras filas proceden del leaderboard a fecha 2026-12-23.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un modelo recién publicado sin validación comunitaria.
- La arquitectura interna, la longitud de contexto y las opciones de cuantización no están documentadas, lo que dificulta planificar el despliegue en producción.
- El pipeline requiere ejecutar una de las tres variantes LoRA según el tipo de bloque, lo que añade complejidad de orquestación frente a un modelo único.

## Enlaces

- Hugging Face: https://huggingface.co/sharonjunjun/Lingee-OCR-v1.1
- Repositorio GitHub: https://github.com/sharonjunjun/Lingee-OCR
- README en chino: https://github.com/sharonjunjun/Lingee-OCR/blob/main/README_zh.md
- Lingee-OCR v1.0: https://huggingface.co/sharonjunjun/Lingee-OCR
- Modelo base SoMark OXR-1.0: https://huggingface.co/SoMarkAI/OXR-1.0
- Repositorio SoMark OXR: https://github.com/SoMarkAI/OXR
- Leaderboard OmniDocBench: https://github.com/opendatalab/OmniDocBench#end-to-end-evaluation
