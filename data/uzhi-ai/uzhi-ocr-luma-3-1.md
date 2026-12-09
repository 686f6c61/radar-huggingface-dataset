# Uzhi-AI/Uzhi-OCR-Luma-3.1

## Resumen

Uzhi-OCR-Luma-3.1 es un modelo de visión-lenguaje ultraligero (852.985.920 parámetros, aproximadamente 0,85B) especializado en el parseo de documentos, desarrollado por KingdomAI (优智科技) bajo licencia Apache-2.0. Su función es convertir imágenes de páginas y PDF en Markdown estructurado con tablas HTML, fórmulas LaTeX y coordenadas de bloques, cubriendo el hueco entre los pipelines OCR tradicionales de varias etapas y los modelos de visión de gran tamaño, con un coste de cómputo mucho menor.

El modelo se construye sobre la arquitectura `Qwen3_5ForConditionalGeneration` y se distribuye como un único checkpoint BF16 de 1,7 GB. Su rasgo distintivo es una arquitectura adaptativa que el autor denomina "1.5-Stage": las páginas convencionales se resuelven en una sola pasada de página completa, mientras que las tablas complejas, las tablas rotadas, las fotos de cámara con inclinación o desenfoque y las fórmulas difíciles activan una verificación y reparación visual dirigida. Esta aproximación reduce el coste frente a los pipelines estrictamente de dos etapas.

Es relevante ahora porque el autor publica resultados de evaluación propios que sitúan al modelo por delante de referentes como PaddleOCR-VL-1.8, MinerU2.5-Pro, Upstage Document Parse Enhanced y olmOCR-2-7B en varios conjuntos de documentos, con un tamaño mucho menor. Los datos están autoevaluados y no verificados de forma independiente, lo que conviene tener en cuenta al interpretarlos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `Qwen3_5ForConditionalGeneration` (transformer visión-lenguaje) |
| Parámetros totales | 852.985.920 (aproximadamente 0,85B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (según `--max-model-len 32768` del ejemplo de despliegue) |
| Tipos de cuantización | BF16 (checkpoint oficial); otras cuantizaciones no disponibles |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16, 1.706.030.496 bytes) |

## Arquitectura y entrenamiento

El modelo es un vision-language model construido sobre la clase `Qwen3_5ForConditionalGeneration`, orientado a la tarea image-text-to-text. No se detalla en la información disponible la composición del dataset de entrenamiento, el número de tokens utilizados ni si se aplicaron fases de RLHF o DPO. El autor tampoco describe innovaciones como decodificación especulativa o atención lineal.

La innovación declarada es de tipo procedimental y de orquestación: la arquitectura "1.5-Stage" combina una pasada única de página completa para las páginas rutinarias con un mecanismo de verificación y reparación visual dirigida que se activa automáticamente ante tablas complejas o rotadas, fotos de cámara con inclinación o desenfoque y fórmulas difíciles. Existe además un modo opcional `pure_1pass` para máxima velocidad. El modelo se sirve mediante vLLM con el contenedor fijado a la versión 0.17.1 para garantizar un preprocesado de visión consistente.

## Capacidades

- Conversión de documentos a Markdown limpio, con tablas en HTML y fórmulas en LaTeX.
- Parseo de estructura de tablas, incluida la reconstrucción de tablas densas y de varias columnas.
- Trazabilidad con coordenadas de cuatro esquinas a nivel de bloque y orden de lectura.
- Procesamiento de fotos de móvil y documentos con degradaciones físicas: escaneos, iluminación desigual, fotos de pantalla, curvatura de página e inclinación.
- Manejo de documentos financieros con desenfoque y sellos rojos, y extracción de datos de gráficos.
- Reconocimiento de escritura manual y de texto multiescritura.
- Procesamiento de PDF largos, escaneos antiguos y matemáticas de arXiv.
- Capacidad de abstención en páginas limpias (protección frente a sobre-parseo).
- Soporte de despliegue mediante vLLM con API compatible con OpenAI (`endpoints_compatible`).
- Idiomas: inglés y chino.

## Casos de uso

- Digitalización masiva de PDF y escaneos a Markdown: el modelo convierte páginas completas en una sola pasada, lo que permite procesar grandes volúmenes de archivo con un único checkpoint de 1,7 GB y un throughput alto.
- Ingesta para RAG empresarial: la salida en Markdown con tablas HTML y coordenadas de bloque facilita la fragmentación y la citación de fuentes en sistemas de recuperación aumentada.
- Procesamiento de documentos financieros: el modelo rinde especialmente en documentos con desenfoque y sellos rojos (98,78% NumF1 en FinBlur-40 según el autor), útil para extraer datos de estados financieros y presentaciones.
- Extracción de datos de gráficos: convierte gráficos de informes en datos estructurados (94,69% en FinChart-120), aplicable a la automatización de análisis de informes periódicos.
- Digitalización de fotos de móvil: adecuado para aplicaciones de captura con smartphone donde la imagen presenta inclinación, curvatura o iluminación desigual, gracias a su tratamiento de degradaciones físicas.
- Procesamiento de contratos e informes de investigación: el parseo de tablas y el orden de lectura permiten extraer cláusulas y datos tabulares de documentos legales y técnicos.
- Digitalización de documentos históricos y escaneos antiguos: el buen resultado en olmOCR-Bench (83,30% Macro) lo hace apto para archivos con texto pequeño y escaneos de baja calidad.
- Automatización de pipelines documentales en CI/CD: al servirse con vLLM y API compatible con OpenAI, puede integrarse en flujos automatizados de conversión de documentos.

## Benchmarks y rendimiento

Resultados autoevaluados por el autor (no verificados de forma independiente):

| Benchmark | Métrica | Uzhi-OCR-Luma-3.1 | Referencia comparada |
|---|---|---|---|
| OmniDocBench v1.6 (1.651 páginas) | Overall | 97,48% | PaddleOCR-VL-1.8: 97,44% (+0,04 pp) |
| OmniDocBench v1.6 | Text | 97,70% | no disponible |
| OmniDocBench v1.6 | Formula CDM | 98,66% | no disponible |
| OmniDocBench v1.6 | Table TEDS | 96,09% | no disponible |
| OmniDocBench v1.6 | RO | 0,1076 | no disponible |
| Real5-OmniDocBench (243 páginas) | Overall | 94,17% | MinerU2.5-Pro: 90,32% (+3,85 pp) |
| DP-Bench (200 páginas) | Overall | 98,04% | Upstage Document Parse Enhanced: 96,62% (+1,22 pp) |
| DP-Bench | NID | 97,84% | no disponible |
| olmOCR-Bench (1.403 PDF) | Macro | 83,30% | olmOCR-2-7B: 82,40% (+0,90 pp) |
| olmOCR-Bench | Micro | 87,10% | no disponible |
| CC-OCR Doc (800 imágenes) | Overall | 73,68% | MinerU2.5-Pro: 67,35% (+6,33 pp) |
| CC-OCR Doc | 9 subconjuntos OCR | 80,90% | no disponible |
| FinBlur-40 | NumF1 | 98,78% | MinerU2.5-Pro: 90,36% (+8,42 pp) |
| FinChart-120 | Overall | 94,69% | no disponible |

El autor indica 0 timeouts en las reproducciones de OmniDocBench, Real5-OmniDocBench y olmOCR-Bench.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 2 GB para los pesos más overhead de activaciones y caché KV; con contexto de 32.768 tokens el consumo crece de forma apreciable.
- GPU recomendadas: cualquier GPU con al menos 8-16 GB de VRAM para uso cómodo; A100, H100 o L40S para despliegue de alto throughput con vLLM.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060 (12 GB), RTX 4060 Ti (16 GB), RTX 4070, RTX 4080 y RTX 4090, dado el reducido tamaño del checkpoint.
- Opciones de despliegue: vLLM 0.17.1 (contenedor recomendado por el autor), con API compatible con OpenAI; el pipeline `uzhi-ocr-luma` se conecta mediante `--vllm-url`. Otros motores no están documentados en la información disponible.
- Latencia y throughput: el autor afirma hasta 10 veces más rápido que pipelines de dos etapas en páginas rutinarias, pero no publica cifras absolutas de latencia ni de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Enfoque | Licencia | Contexto | Rendimiento declarado |
|---|---|---|---|---|---|
| Uzhi-OCR-Luma-3.1 | 0,85B | 1.5-Stage adaptativo | Apache-2.0 | 32.768 | OmniDocBench 97,48%; olmOCR 83,30% Macro |
| Uzhi-OCR-Prism-3.2 | 1,2B | 2-Stage, precisión en tablas densas | no disponible en la información | no disponible | no disponible |
| PaddleOCR-VL-1.8 | no disponible | OCR-VL | no disponible | no disponible | OmniDocBench 97,44% |
| MinerU2.5-Pro | no disponible | pipeline documental | no disponible | no disponible | Real5 90,32%; CC-OCR 67,35% |
| olmOCR-2-7B | 7B | OCR de PDF | no disponible | no disponible | olmOCR-Bench 82,40% Macro |

El modelo hermano de la misma familia, Uzhi-OCR-Prism-3.2 (1,2B, dos etapas), está orientado a PDF nativos de alta precisión y tablas densas, con coordenadas a nivel de celda y SMILES químicos nativos; Luma prioriza velocidad, robustez ante degradaciones y extracción de gráficos y valores financieros.

## Limitaciones y advertencias

- Los benchmarks son autoevaluados por el autor con scripts propios; no se han verificado de forma independiente y deben interpretarse con cautela.
- Idiomas soportados limitados a inglés y chino; el rendimiento en otros idiomas no está documentado.
- El modelo está especializado en parseo de documentos; no es un modelo de propósito general y su uso fuera de esa tarea no está avalado.
- Riesgo de alucinación en la transcripción de texto y en la reconstrucción de tablas y fórmulas, especialmente en documentos muy degradados; el autor menciona una función de abstención en páginas limpias, pero su fiabilidad no está cuantificada de forma independiente.
- El contexto de 32.768 tokens limita el tamaño de página o de lote procesable en una sola petición.
- Aunque la licencia es Apache-2.0 y permite uso comercial, conviene revisar las dependencias del pipeline y del contenedor vLLM empleado.
- El despliegue recomendado fija vLLM a la versión 0.17.1 por consistencia del preprocesado de visión; versiones distintas pueden alterar los resultados.
- No se documentan sesgos específicos del modelo en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Uzhi-AI/Uzhi-OCR-Luma-3.1
- GitHub: https://github.com/Uzhi-AI/uzhi-ocr-luma
- ModelScope: https://modelscope.cn/models/Uzhi-AI/Uzhi-OCR-Luma-3.1
- Modelo hermano Uzhi-OCR-Prism-3.2 (GitHub): https://github.com/Uzhi-AI/uzhi-ocr-prism
- Modelo hermano Uzhi-OCR-Prism-3.2 (Hugging Face): https://huggingface.co/Uzhi-AI/Uzhi-OCR-Prism-3.2
- Scripts de evaluación: https://github.com/Uzhi-AI/uzhi-ocr-luma/blob/main/docs/evaluation.md
