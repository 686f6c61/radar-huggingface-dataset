# sharonjunjun/Lingee-OCR-v1.1

## Resumen

Lingee-OCR v1.1 es un modelo especializado en parsing de documentos (OCR y recuperación de estructura) desarrollado por el usuario sharonjunjun y derivado por fine-tuning de SoMark OXR-1.0, un modelo de vision-lenguaje de 1,3 mil millones de parámetros publicado por el equipo de algoritmos multimodales de Kingdee Software (China) con fines de investigación y benchmarking.

La versión 1.1 mantiene intacto el pipeline de OXR-1.0 (modelo de layout, API de parsing y prompts) y sustituye el modelo de reconocimiento por tres variantes LoRA de OXR-1.0, una por tipo de bloque de layout: texto (también usada para orden de lectura y otros bloques), fórmulas en display y tablas. Cada variante está fusionada en su propio archivo de pesos, con los adaptadores originales disponibles en la carpeta `adapters/`.

Su relevancia radica en que encabeza la tabla comparativa publicada por el autor sobre OmniDocBench v1.6_full (1.651 páginas) con un score global de 97,61, por delante de Uzhi-OCR Luma 3.1 (97,52), Lingee-OCR v1.0 (97,49), PaddleOCR-VL-1.8 (97,43), Ki-OCR (97,27) y el propio OXR-1.0 (97,03). Es un modelo de nicho, con 0 descargas y 1 like en el momento de la consulta, pensado para investigación en parsing documental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje especializada en parsing documental; modelo base OXR-1.0 con tres adaptadores LoRA fusionados por tipo de bloque (text, formula, table). Arquitectura interna no disponible |
| Parametros totales | 1,3B (modelo de reconocimiento OXR-1.0) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | OXR Open Source License (`oxr-license`): Apache 2.0 con terminos adicionales |
| Formato de pesos | safetensors (tres archivos `model.safetensors`, uno por carpeta) |

## Arquitectura y entrenamiento

Lingee-OCR v1.1 es un fine-tuning de SoMark OXR-1.0, un VLM de 1,3B parámetros orientado a document parsing. El pipeline de inferencia no cambia respecto a v1.0: un modelo de layout detecta los bloques de la página y el modelo de reconocimiento procesa cada bloque. La innovación de v1.1 es la especialización por tipo de bloque mediante tres variantes LoRA de OXR-1.0, cada una fusionada en un checkpoint independiente: `text/` para bloques de texto, orden de lectura y resto de tipos; `formula/` para fórmulas en display; y `table/` para tablas. Cada petición de reconocimiento ejecuta una sola de las tres variantes.

La model card indica que los datos de entrenamiento no contienen muestras de OmniDocBench y fueron deduplicados frente a ese benchmark. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. El despliegue oficial se realiza con la imagen all-in-one de OXR; el autor recomienda una NVIDIA H200 para reproducción.

## Capacidades

- Reconocimiento de texto (OCR) en documentos en inglés y chino.
- Parsing de layout documental con detección de bloques y orden de lectura.
- Reconocimiento de fórmulas matemáticas en display (variante `formula/`).
- Reconocimiento y extracción de estructura de tablas (variante `table/`).
- Producción de salida estructurada de documentos según el formato del pipeline OXR.
- Procesamiento bilingüe inglés-chino.
- No se documenta soporte de tool calling, function calling, modo agente, razonamiento multi-paso, visión general fuera del ámbito documental, audio ni modo thinking.

## Casos de uso

- Digitalización de archivos empresariales: el pipeline de layout y OCR permite convertir facturas, contratos y formularios en inglés o chino a texto estructurado, con variantes especializadas para tablas y fórmulas.
- Extracción de tablas financieras: la variante `table/` logra un TEDS de 96,9983 en OmniDocBench v1.6_full, lo que la hace adecuada para informes trimestrales, balances y hojas de cálculo escaneadas.
- Procesamiento de literatura científica: la variante `formula/` (CDM 98,2846) reconoce fórmulas en display de papers en inglés o chino para su conversión a LaTeX o a texto estructurado.
- Benchmarking de sistemas OCR: el repositorio incluye scripts (`eval_omnidocbench.sh`) y la imagen oficial del evaluador para reproducir resultados sobre OmniDocBench v1.6_full con 1.651 páginas.
- Investigación en parsing documental: al ser un fine-tuning documentado con adaptadores LoRA en `adapters/`, sirve como base para estudiar especialización por tipo de bloque en modelos VLM pequeños.
- Pipeline de digitalización multiidioma: con soporte para en y zh, puede integrarse en flujos de digitalización de documentación corporativa bilingüe (China-España, por ejemplo), usando la imagen Docker oficial de OXR como servicio.
- Reconstrucción de orden de lectura: la variante `text/` gestiona el orden de lectura (Edit 0,1193), útil para convertir PDFs o escaneos en texto lineal correctamente secuenciado.

## Benchmarks y rendimiento

Resultados del autor sobre OmniDocBench v1.6_full (1.651 páginas, evaluador oficial `ghcr.io/zeng-weijun/omnidocbench-eval:repro-ubuntu2204`, quick_match, métricas a nivel de página, 1× NVIDIA H200). El resto de filas proviene del leaderboard de OmniDocBench a fecha 2026-12-23.

| Modelo | Tamaño | Overall ↑ | Text Edit ↓ | Formula CDM ↑ | Table TEDS ↑ | Table TEDS-S ↑ | Read Order Edit ↓ |
|---|---:|---:|---:|---:|---:|---:|---:|
| Lingee-OCR v1.1 | 1,3B | 97,61 | 0,0244 | 98,2846 | 96,9983 | 98,7112 | 0,1193 |
| Uzhi-OCR Luma 3.1 | 0,85B | 97,52 | 0,0231 | 98,8063 | 96,0696 | 98,1477 | 0,1074 |
| Lingee-OCR v1.0 | 1,3B | 97,49 | 0,0251 | 98,2992 | 96,6924 | 98,5026 | 0,1195 |
| PaddleOCR-VL-1.8 | 0,9B | 97,43 | 0,0259 | 98,2547 | 96,6264 | 98,3333 | 0,1129 |
| Ki-OCR | 1,3B | 97,27 | 0,0241 | 97,5894 | 96,6351 | 98,4606 | 0,1203 |
| OXR-1.0 | 1,3B | 97,03 | 0,0244 | 96,93 | 96,61 | 98,44 | 0,1216 |

Nota: el tamaño de 1,3B de Lingee-OCR v1.1 corresponde a las tres variantes LoRA del modelo de reconocimiento OXR-1.0; cada petición ejecuta solo una. No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el autor recomienda una NVIDIA H200 para reproducción y validación de los resultados. Al ser un modelo de 1,3B con tres checkpoints separados, la medición de VRAM real dependerá de cuántos se carguen simultáneamente.
- GPU recomendadas: NVIDIA H200 según el autor; no se documentan otras GPU soportadas.
- GPU de consumo: no confirmado. El tamaño de parámetros (1,3B) sugiere que podría caber en GPU de consumo con cuantización, pero la información no lo confirma y no se listan tipos de cuantización.
- Opciones de despliegue: imagen Docker all-in-one oficial de OXR (`scripts/serve_v1.1.sh`), con API de parsing OXR. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Tamaño del repositorio: 9,4 GB, que incluye los tres checkpoints de pesos, los adaptadores y demás artefactos.

## Comparativa con modelos similares

| Modelo | Tamaño | Overall (OmniDocBench v1.6_full) | Text Edit | Formula CDM | Table TEDS | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---:|---|---|
| Lingee-OCR v1.1 | 1,3B† | 97,61 | 0,0244 | 98,2846 | 96,9983 | OXR (Apache 2.0 + términos) | Hugging Face, 0 descargas, 1 like |
| Uzhi-OCR Luma 3.1 | 0,85B | 97,52 | 0,0231 | 98,8063 | 96,0696 | No disponible | Leaderboard OmniDocBench |
| Lingee-OCR v1.0 | 1,3B | 97,49 | 0,0251 | 98,2992 | 96,6924 | OXR | Hugging Face |
| PaddleOCR-VL-1.8 | 0,9B | 97,43 | 0,0259 | 98,2547 | 96,6264 | No disponible | Leaderboard OmniDocBench |
| Ki-OCR | 1,3B | 97,27 | 0,0241 | 97,5894 | 96,6351 | No disponible | Leaderboard OmniDocBench |
| OXR-1.0 | 1,3B | 97,03 | 0,0244 | 96,93 | 96,61 | OXR | Hugging Face |

† Tres variantes LoRA de 1,3B; se ejecuta una por petición.

## Limitaciones y advertencias

- Modelo de nicho con muy poca tracción: 0 descargas y 1 like en el momento de la consulta, lo que implica un ecosistema de soporte mínimo.
- Idiomas limitados a inglés y chino; no se documenta soporte para español ni otros idiomas.
- Contexto, cuantizaciones y requisitos reales de VRAM no documentados.
- Al ser un fine-tuning reciente (creado el 23-12-2026), no existe validación externa más allá de los resultados reportados por el propio autor.
- Licencia OXR Open Source License: Apache 2.0 con términos adicionales. Cualquier uso comercial debe revisar el archivo `LICENSE` y la sección de atribución; los cambios respecto a OXR-1.0 constan en `NOTICE`.
- Al derivar de OXR-1.0, hereda las limitaciones del modelo base; estas no se detallan en la model card.
- Riesgo de alucinación en OCR: no se documenta una evaluación específica de errores de contenido inventado, solo métricas de edición (Edit) y reconocimiento (CDM, TEDS).
- Dependencia del pipeline OXR: los prompts, el modelo de layout y la API son los de OXR-1.0; no és una implementación independiente.
- El despliegue recomendado usa la imagen Docker de OXR y una H200; no se documenta un camino ligero para entornos de consumo.
- No se publican resultados en benchmarks generales (MMLU, HumanEval, GSM8K), por lo que no se conoce su comportamiento fuera de parsing documental.
- Sin API alojada y sin producto asociado: el autor declara que no forma parte de ningún producto de Kingdee.

## Enlaces

- Hugging Face: https://huggingface.co/sharonjunjun/Lingee-OCR-v1.1
- Versión anterior (v1.0): https://huggingface.co/sharonjunjun/Lingee-OCR
- Modelo base OXR-1.0: https://huggingface.co/SoMarkAI/OXR-1.0
- Repositorio GitHub del modelo: https://github.com/sharonjunjun/Lingee-OCR
- README en chino: https://github.com/sharonjunjun/Lingee-OCR/blob/main/README_zh.md
- Repositorio OXR: https://github.com/SoMarkAI/OXR
- Leaderboard OmniDocBench: https://github.com/opendatalab/OmniDocBench#end-to-end-evaluation
