# Uzhi-AI/Uzhi-OCR-v3-1.2B

## Resumen

Uzhi-OCR-v3-1.2B es un modelo compacto de visión-lenguaje especializado en el análisis y la conversión de documentos a Markdown, desarrollado por Uzhi AI (优智科技). Con 1.415 millones de parámetros, se presenta como un checkpoint único que realiza el pipeline completo de parseo documental en dos etapas —detección de layout, orden de lectura, texto, tablas fusionadas multinivel y fórmulas LaTeX— sin necesidad de detectores de layout externos ni adaptadores LoRA obligatorios.

El modelo se construye sobre la arquitectura Qwen2.5-VL (ViT dinámico) combinada con un decodificador Qwen3-0.6B, partiendo del modelo base TeleOCR, también bajo licencia Apache-2.0. Una de sus características más destacadas es que los mismos pesos se ejecutan tanto en GPUs NVIDIA CUDA como en NPUs Huawei Ascend 910B sin conversión de pesos, lo que lo hace relevante para entornos con infraestructura de cómputo heterogénea.

Su relevancia actual reside en la combinación de tamaño reducido (1.2B), licencia permisiva Apache-2.0 y soporte de despliegue con vLLM (v0.11+ en CUDA, vllm-ascend en Ascend), lo que permite integrarlo en pipelines de digitalización documental con requisitos de hardware modestos y sin dependencias GPL/AGPL en su paquete Python.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (Qwen2.5-VL con ViT dinámico + decodificador Qwen3-0.6B) |
| Parámetros totales | 1.415.072.768 (1.2B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en BF16) |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo combina un codificador visual Qwen2.5-VL con ViT dinámico y un decodificador basado en Qwen3-0.6B, partiendo del modelo base open source TeleOCR (ecosistema Qwen2.5-VL / Qwen3). El pipeline de inferencia es de dos etapas: una primera etapa redimensiona la página completa a 1036×1036 (BICUBIC) con el prompt de análisis de layout y genera la estructura del documento con `temperature=0.0` y `max_tokens=6144`; una segunda etapa recorta cada región detectada de la página original en alta resolución y la decodifica con parámetros de penalización específicos para tablas, texto, fórmulas y código.

El entrenamiento fue realizado por Uzhi AI sobre el modelo base TeleOCR. La model card no detalla el número de tokens de entrenamiento ni la composición exacta del dataset, pero sí especifica que ningún sample de OmniDocBench se incluyó en los datos de entrenamiento. El modelo incorpora un preset opcional de alta precisión (TTS) que activa MBR Best-of-4 multiescala para fórmulas, zoom de fórmulas CJK y zoom condicionado por logprob para texto incierto. También admite adaptadores Multi-LoRA opcionales (+78 MB) para especialistas en gráficos y diagramas, con rango máximo 128.

## Capacidades

- Análisis de layout documental completo: detección de regiones, orden de lectura y estructura jerárquica de la página.
- Conversión de PDF a Markdown con preservación de estructura.
- Extracción de tablas multinivel fusionadas con estructura de tabla.
- Reconocimiento de fórmulas matemáticas y conversión a LaTeX.
- Generación de diagramas en formato Mermaid.
- Conversión de gráficos a tabla (chart-to-table).
- Parseo de código dentro de documentos.
- Modo de alta precisión (TTS) con MBR Best-of-4 para fórmulas y zoom condicionado por logprob para texto.
- Soporte de adaptadores Multi-LoRA para especialistas (gráficos, diagramas).
- Ejecución en NVIDIA CUDA y Huawei Ascend 910B con los mismos pesos.
- Idiomas: inglés y chino.

## Casos de uso

- Digitalización masiva de PDFs a Markdown: el modelo procesa documentos completos en dos etapas (layout + regiones) y genera Markdown estructurado listo para ingesta en sistemas RAG o bases de conocimiento, sin detectores de layout externos.
- Extracción de tablas financieras: la etapa 2 decodifica tablas multinivel fusionadas con penalizaciones específicas (`frequency_penalty=0.005`), adecuada para informes contables y balances que requieren preservar la estructura de celdas combinadas.
- Conversión de papers científicos: reconoce fórmulas matemáticas y las exporta a LaTeX, lo que permite reconstruir artículos académicos en formato Markdown con ecuaciones renderizables.
- Generación de diagramas Mermaid: convierte diagramas presentes en documentos a sintaxis Mermaid, útil para documentación técnica que necesita diagramas editables y versionables.
- Chart-to-table para análisis de datos: transforma gráficos de barras, líneas o sectores en tablas estructuradas, facilitando la extracción de series de datos de informes visuales.
- Despliegue en infraestructura Ascend: organizaciones con NPUs Huawei Ascend 910B pueden servir el modelo con vllm-ascend sin conversión de pesos, lo que resulta adecuado para entornos con restricciones de suministro de GPUs NVIDIA.
- Digitalización de documentación técnica con código: el modelo parsea bloques de código dentro de documentos con parámetros de decodificación ajustados, útil para manuales de ingeniería y documentación de APIs.
- Servicio de parseo en producción: el motor `uzhi-ocr-serve` opera en modo single-pass rápido por defecto y permite activar TTS bajo demanda para lotes que requieren mayor precisión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que las puntuaciones oficiales se publicarán una vez verificadas de forma independiente por los mantenedores del benchmark (OmniDocBench), y que los comandos de reproducción están documentados en `docs/evaluation.md` del repositorio de GitHub.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint en BF16 ocupa 2,83 GB (2.830.223.456 bytes), por lo que la inferencia en BF16 requiere aproximadamente 3 GB de VRAM más el overhead del motor de serving y del codificador visual.
- GPU recomendadas: NVIDIA con soporte CUDA para vLLM v0.11+; Huawei Ascend 910B con vllm-ascend v0.23.0+.
- Cabe en GPU de consumo: sí, con 3 GB de pesos en BF16 es viable en GPUs de consumo con al menos 6-8 GB de VRAM (por ejemplo, RTX 3060, RTX 4060, RTX 4090), aunque la model card no especifica configuraciones probadas.
- Opciones de despliegue: vLLM (CUDA y Ascend) como motor recomendado; el paquete `uzhi-ocr` se instala con `pip install -e ".[serve]"`. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El modo TTS (alta precisión) es más costoso que el single-pass por defecto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Uzhi-OCR-v3-1.2B | 1.2B | no disponible | Apache-2.0 | Parseo documental end-to-end (layout, tablas, fórmulas, Mermaid) | Hugging Face, ModelScope, GitHub |
| TeleOCR (base) | no disponible | no disponible | Apache-2.0 | Parseo documental (modelo base del que deriva) | no disponible en la información |
| Qwen2.5-VL | familia diversa | no disponible | Apache-2.0 (variantes) | Visión-lenguaje general | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Idiomas soportados limitados a inglés y chino; no se garantiza rendimiento en castellano u otros idiomas.
- Longitud de contexto no documentada, lo que dificulta planificar el procesamiento de documentos muy extensos por página o por lote.
- Las puntuaciones de benchmarks aún no están publicadas ni verificadas de forma independiente; no hay evidencia cuantitativa pública de su calidad frente a alternativas.
- Riesgo de alucinación inherente a los modelos de visión-lenguaje, especialmente en regiones de baja resolución, tablas complejas o fórmulas ambiguas.
- El modo de alta precisión (TTS) incrementa el coste computacional (Best-of-4 en fórmulas); el modo por defecto es single-pass.
- Los adaptadores Multi-LoRA especialistas no están incluidos en el checkpoint y deben montarse por separado.
- Aunque la licencia es Apache-2.0, el modelo deriva de TeleOCR y del ecosistema Qwen; conviene revisar las condiciones de los modelos base para uso comercial.
- El modelo está especializado en parseo documental; no es un modelo de propósito general para conversación, razonamiento o generación de código fuera del contexto documental.
- La fecha de creación del repositorio (2026-12-02) y el bajo número de descargas (43) sugieren un lanzamiento reciente con poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Uzhi-AI/Uzhi-OCR-v3-1.2B
- GitHub: https://github.com/Uzhi-AI/Uzhi-OCR-v3-1.2B
- ModelScope: https://modelscope.cn/models/Uzhi-AI/Uzhi-OCR-v3-1.2B
- Documentación de evaluación: https://github.com/Uzhi-AI/Uzhi-OCR-v3-1.2B/blob/main/docs/evaluation.md
- Licencias de terceros: https://github.com/Uzhi-AI/Uzhi-OCR-v3-1.2B/blob/main/THIRD_PARTY_LICENSES.md
