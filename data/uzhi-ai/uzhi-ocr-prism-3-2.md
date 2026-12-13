# Uzhi-AI/Uzhi-OCR-Prism-3.2

## Resumen

Uzhi-OCR-Prism-3.2 es un modelo de visión-lenguaje (VLM) de 1.415 millones de parámetros (1,2B) especializado en el análisis y parseo de documentos, desarrollado por KingdomAI (优智科技) y publicado bajo licencia Apache 2.0. Su función es convertir PDFs, escaneos, estados financieros, artículos académicos, fórmulas químicas y fotografías en Markdown y JSON estructurados y trazables, pensados para alimentar pipelines de LLM, RAG y flujos agénticos. Se construye sobre la arquitectura `Qwen2_5_VLForConditionalGeneration`, combinando un codificador visual ViT de 32 capas con un decodificador de lenguaje de 28 capas, ambos en bfloat16.

La propuesta diferencial del modelo es su diseño unificado en dos etapas con un único checkpoint de aproximadamente 2,8 GB: realiza análisis de layout de página completa, reconstrucción del orden de lectura y reconocimiento de alta resolución por región sin necesidad de un detector de layout externo. Además, incorpora soporte nativo para tablas HTML con celdas combinadas, fórmulas LaTeX equilibradas y notación química SMILES, junto con coordenadas de bounding box a nivel de bloque y de celda para atribución de fuentes.

El modelo es relevante ahora por su portabilidad de hardware dual: los pesos estándar de Qwen2.5-VL se ejecutan sin conversión tanto en GPUs NVIDIA (CUDA) como en aceleradores Huawei Ascend y aceleradores domésticos, con soporte para vLLM y Transformers. Con 130 descargas y una licencia permisiva, se posiciona como una alternativa ligera y comercialmente utilizable para el parseo documental de alta precisión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Qwen2_5_VLForConditionalGeneration` (ViT 32 capas + LLM 28 capas, bfloat16, 701 tensores, embeddings atados) |
| Parametros totales | 1.415.072.768 (1,2B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el ejemplo de despliegue usa `--max-model-len 16384`) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | zh, en, ja, ko, multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`, SHA-256 `8f8d497ee492779db12536c70225defdf8779c118ba6dda31f7b4698133d19d9`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen2.5-VL, con un codificador visual de tipo ViT de 32 capas acoplado a un decodificador de lenguaje de 28 capas, ambos en bfloat16 y con embeddings atados. El checkpoint contiene 701 tensores y un total de 1.415.072.768 parámetros. La innovación arquitectónica principal es el diseño unificado en dos etapas dentro de un único conjunto de pesos: una primera etapa de análisis de layout de página completa y reconstrucción del orden de lectura, seguida de una segunda etapa de reconocimiento de alta resolución por región. Esto elimina la dependencia de detectores de layout externos y reduce la complejidad del pipeline.

En cuanto a los datos de entrenamiento, la información proporcionada no detalla el número de tokens, la composición del dataset ni si se emplearon técnicas de RLHF o DPO; estos datos figuran como no disponibles. Sí se documentan innovaciones de producción destacables: un guardián de consistencia multilingüe de escritura, recuperación de bucles de repetición, procesamiento de PDF en streaming y aislamiento de fallos por página. El modelo incorpora además 14 tipos de datos estructurados de celda para tablas, fusión de tablas entre páginas y reconocimiento nativo de SMILES químicos.

## Capacidades

- Generación de Markdown y JSON estructurados y trazables a partir de documentos, con coordenadas de bounding box a nivel de bloque y de celda para atribución de fuentes.
- Análisis de layout de página completa y reconstrucción del orden de lectura sin detector externo.
- Reconocimiento de tablas complejas con celdas combinadas en HTML, 14 tipos de datos estructurados de celda y fusión de tablas entre páginas.
- Reconocimiento de fórmulas matemáticas en LaTeX equilibrado.
- Reconocimiento nativo de notación química SMILES.
- Procesamiento de PDFs, escaneos, estados financieros, artículos académicos, gráficos y fotografías.
- Capacidades multilingües con guardián de consistencia de escritura (chino, inglés, japonés, coreano y multilingüe).
- Procesamiento de PDF en streaming y aislamiento de fallos por página para estabilidad en producción.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking, visión o audio adicionales: no disponible en la información proporcionada.

## Casos de uso

- Ingesta documental para RAG: el modelo convierte PDFs y escaneos en Markdown estructurado con coordenadas de bloque, lo que permite indexar fragmentos y mantener la trazabilidad de la fuente en sistemas de recuperación aumentada.
- Parseo de estados financieros: gracias a su precisión en tablas con celdas combinadas (Table TEDS 96,83% en DP-Bench) y a la fusión de tablas entre páginas, es adecuado para extraer datos de informes financieros y filings.
- Digitalización de artículos académicos: reconoce fórmulas LaTeX equilibradas y orden de lectura, lo que facilita la conversión de papers a Markdown para su consulta y minado de contenido científico.
- Procesamiento de documentación química: el reconocimiento nativo de SMILES permite extraer estructuras químicas de publicaciones y patentes para bases de datos moleculares.
- Automatización de back-office con hardware heterogéneo: al ejecutarse sin conversión en NVIDIA CUDA y Huawei Ascend, encaja en infraestructuras con aceleradores domésticos para digitalización masiva de archivos.
- Extracción de datos de gráficos e informes: con el plugin de gráficos alcanza 91,71% en FinChart-60, útil para recuperar series de datos de gráficos en informes financieros.
- Construcción de pipelines agénticos con atribución: la salida JSON con coordenadas por celda permite que agentes verifiquen y citen la ubicación exacta de cada dato extraído.

## Benchmarks y rendimiento

Resultados de autoevaluación internos reproducibles publicados por el autor, usando datasets y scripts oficiales sin modificar:

| Benchmark | Metrica | Resultado |
|---|---|---|
| OmniDocBench v1.6_full (1.651 paginas) | Overall | 97,78% |
| OmniDocBench v1.6_full | Text Edit | 0,0273 |
| OmniDocBench v1.6_full | Formula CDM | 97,95% |
| OmniDocBench v1.6_full | Table TEDS | 97,93% |
| OmniDocBench v1.6_full | Table Struct TEDS-S | 98,95% |
| OmniDocBench v1.6_full | Reading Order | 0,1177 |
| DP-Bench (200 paginas) | Text NID | 97,27% |
| DP-Bench | Table TEDS | 96,83% |
| DP-Bench | Table Struct TEDS-S | 97,44% |
| CC-OCR Doc (800 imagenes, 10 subsets) | Overall average | 69,01% |
| olmOCR-Bench (1.403 PDFs) | Macro | 80,75% |
| Real5-OmniDocBench (243 paginas) | Overall | 89,97% |
| Wild-1.350 | Overall | 91,38% |
| FinBlur-40 | NumF1 | 93,02% |
| FinChart-60 (chart plugin) | Overall | 91,71% |

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa aproximadamente 2,8 GB en bfloat16; se estima un consumo de VRAM en el rango de 6 a 10 GB según la longitud de contexto y el lote, aunque no se proporciona una cifra oficial.
- GPU recomendadas: NVIDIA con soporte CUDA (el autor recomienda vLLM para producción) y aceleradores Huawei Ascend y domésticos, con pesos que se ejecutan sin conversión.
- Cabe en GPU de consumo: sí, por el tamaño del checkpoint (2,8 GB) es viable en GPUs de consumo con suficiente VRAM, aunque no se especifican modelos concretos.
- Opciones de despliegue: vLLM (`vllm serve` con `--dtype bfloat16 --max-model-len 16384`), Transformers, CLI `uzhi-ocr` con pasarela de serving, y text-generation-inference (según tags).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documental | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Uzhi-OCR-Prism-3.2 | 1,2B | No disponible | OmniDocBench 97,78%; DP-Bench 97,27% | Apache 2.0 | Hugging Face, ModelScope |
| Uzhi-OCR-Luma-3.1 | 0,85B | No disponible | OmniDocBench 97,56%; Real5-OmniDocBench 95,57%; DP-Bench 97,84% | No disponible | Hugging Face, GitHub |
| Uzhi-OCR-Zero | No disponible | No disponible | No disponible | No disponible | Próximamente |

El autor recomienda Luma-3.1 como modelo insignia para cargas de alto rendimiento (RAG de alto throughput, fotos de cámara móvil, escaneos borrosos con sellos rojos, gráficos y PDFs largos), con entre 10 y 20 veces menos llamadas al VLM, y sugiere Prism 3.2 cuando se necesita precisión en tablas combinadas ultra densas, SMILES químicos o trazabilidad a nivel de píxel por celda. No se dispone de comparativas con modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- Los benchmarks presentados son autoevaluaciones internas del autor, no evaluaciones independientes de terceros; conviene tratarlos con cautela hasta su reproducción externa.
- El rendimiento en CC-OCR Doc es notablemente inferior (69,01% de media en 10 subsets) en comparación con OmniDocBench, lo que sugiere degradación en subconjuntos específicos.
- No se detalla la composición del dataset de entrenamiento ni si se aplicaron técnicas de alineación (RLHF/DPO), lo que dificulta evaluar sesgos conocidos.
- Riesgo de alucinación no cuantificado en la información disponible; como VLM generativo, puede producir texto o estructuras plausibles pero incorrectas en documentos degradados.
- La longitud de contexto no está especificada; el ejemplo de despliegue limita a 16.384 tokens, lo que puede restringir documentos muy largos sin segmentación.
- La cobertura lingüística declarada se limita a chino, inglés, japonés, coreano y multilingüe; no se garantiza un rendimiento uniforme en otras lenguas.
- Licencia Apache 2.0 permite uso comercial, pero deben revisarse los ficheros `LICENSE` y `NOTICE` por posibles atribuciones adicionales.
- Para producción se recomienda evaluar Luma-3.1 en cargas de alto throughput, ya que Prism 3.2 prioriza precisión en tablas y trazabilidad sobre eficiencia de llamadas.

## Enlaces

- Hugging Face: https://huggingface.co/Uzhi-AI/Uzhi-OCR-Prism-3.2
- ModelScope: https://modelscope.cn/models/Uzhi-AI/Uzhi-OCR-Prism-3.2
- GitHub del modelo: https://github.com/Uzhi-AI/uzhi-ocr-prism
- Organización en GitHub: https://github.com/Uzhi-AI
- Documentación de evaluación: https://github.com/Uzhi-AI/uzhi-ocr-prism/blob/main/docs/evaluation.md
- Modelo insignia Uzhi-OCR-Luma-3.1: https://huggingface.co/Uzhi-AI/Uzhi-OCR-Luma-3.1
- GitHub de Luma: https://github.com/Uzhi-AI/uzhi-ocr-luma
