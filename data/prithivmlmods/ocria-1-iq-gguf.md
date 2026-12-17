# prithivMLmods/OCRia-1-IQ-GGUF

## Resumen

OCRia-1-IQ-GGUF es una cuantización en formato GGUF del modelo OCRia-1, un modelo de visión-lenguaje de 4.000 millones de parámetros desarrollado por LlamaIndex sobre la base de Qwen3.5-4B. Su propósito es el parseo de documentos de una sola página directamente desde imágenes, sin depender de motores OCR externos ni de capas de texto embebidas, convirtiendo el contenido en Markdown estructurado.

El modelo destaca por su capacidad para transcribir tablas complejas (incluidas celdas combinadas con `colspan`/`rowspan`) a elementos HTML `<table>`, gráficos a tablas HTML, diagramas a bloques Mermaid, matemáticas y escritura manual a LaTeX, y formatos finos (tachado, subrayado, resaltados, casillas) a etiquetas semánticas. Se entrenó sobre 100.979 páginas reales y sintéticas mediante ajuste supervisado, RL con GRPO y promediado de checkpoints.

Esta variante GGUF, publicada por prithivMLmods, incorpora Multi-Token Prediction (MTP) repackaging para decodificación especulativa integrada en los propios pesos, lo que acelera la inferencia local sin necesidad de un modelo borrador separado. Está pensada para despliegues con llama.cpp y Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer basada en Qwen3.5-4B con MTP (multi-token prediction) |
| Parametros totales | 4B (modelo base OCRia-1) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con cuantización IQ (importance-matrix / imatrix calibration) |
| Idiomas soportados | en (inglés) |
| Licencia | ocria-1-license (OCRia-1 Model and Code License) |
| Formato de pesos | GGUF (MTP-repackaged); el modelo original en BF16 safetensors (10,35 GB) |

## Arquitectura y entrenamiento

OCRia-1 se construye sobre Qwen3.5-4B como columna vertebral multimodal de tipo vision-language, con pipeline `image-text-to-text`. El entrenamiento combinó tres fases: ajuste supervisado sobre 100.979 páginas reales y sintéticas, aprendizaje por refuerzo con GRPO usando recompensas verificables específicas por dimensión, y promediado de checkpoints. El resultado es un modelo especializado en parseo documental de alta fidelidad.

La variante GGUF añade Multi-Token Prediction (MTP), un formato extendido que integra cabezas adicionales de predicción de tokens futuros dentro de la arquitectura principal. Esto permite decodificación especulativa sin modelo borrador externo, acelerando la inferencia local. La cuantización emplea calibración por matriz de importancia (imatrix) para preservar la calidad en las capas más sensibles.

## Capacidades

- Parseo de documentos de una sola página desde imagen a Markdown estructurado.
- Conversión de tablas multi-nivel y con celdas combinadas (`colspan`/`rowspan`) a HTML `<table>`.
- Conversión de gráficos y diagramas a tablas HTML y bloques Mermaid.
- Reconocimiento de matemáticas y escritura manual a LaTeX.
- Detección de formato fino: tachado, subrayado, resaltados, casillas, elementos de página y marcas de agua, con etiquetas semánticas.
- Grounding visual opcional mediante `ocria_grounding`.
- Modo de razonamiento desactivable (`--reasoning off`).
- Decodificación especulativa integrada vía MTP.
- Capacidad multimodal imagen-texto a texto.

## Casos de uso

- Digitalización de facturas y albaranes: el modelo convierte tablas con celdas combinadas a HTML estructurado, facilitando la extracción de campos contables sin OCR previo.
- Procesamiento de informes financieros con gráficos: los gráficos se transcriben a tablas HTML, permitiendo análisis posteriores de series y comparativas.
- Extracción de documentación técnica con diagramas: los diagramas se convierten a bloques Mermaid, útiles para reconstruir arquitecturas y flujos en wikis internas.
- Digitalización de apuntes manuscritos y fórmulas: la transcripción a LaTeX permite reutilizar contenido matemático en entornos de edición científica.
- Pipeline de ingesta documental en LlamaIndex: integración directa con el ecosistema del autor para indexar PDFs e imágenes en bases vectoriales.
- Automatización de formularios escaneados: la detección de casillas y formatos finos permite extraer respuestas y marcar campos de forma semántica.
- Archivado de documentos con marcas de agua y elementos de página: la identificación de estos elementos ayuda a filtrar ruido en procesos de digitalización masiva.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| ParseBench 2 | 85,24 overall | Sobre 4.317 páginas; mejor modelo open-weight |
| ParseBench 1 | 84,65 overall | Sobre 2.078 páginas |
| ParseBench 1 (charts) | 82,47 | Subconjunto de gráficos |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el modelo base en BF16 ocupa 10,35 GB; las cuantizaciones GGUF IQ reducen sustancialmente este requisito (el tamaño exacto por cuantización IQ no está detallado en la información disponible).
- GPU recomendadas: A100, H100 para despliegues de producción con vLLM; RTX 4090 y GPUs consumer de gama alta para inferencia local con llama.cpp u Ollama.
- Cabe en GPU consumer: sí, en configuraciones cuantizadas GGUF de gama alta (RTX 3090/4090 o superiores).
- Opciones de despliegue: llama.cpp, Ollama, vLLM, Transformers y text-generation-inference.
- Latencia y throughput: no disponibles; la decodificación especulativa vía MTP debe mejorar la velocidad frente a la inferencia estándar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OCRia-1 (GGUF) | 4B | no disponible | ParseBench 2: 85,24 | ocria-1-license | Hugging Face |
| OCRia-1 (BF16) | 4B | no disponible | ParseBench 2: 85,24 | ocria-1-license | Hugging Face |
| Qwen3.5-4B (base) | 4B | no disponible | no disponible | según Qwen | Hugging Face |

No se dispone de datos comparativos con otros modelos de parseo documental en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no se garantiza rendimiento en otros idiomas.
- Diseñado para páginas individuales; el parseo multipágina no está confirmado.
- Riesgo de alucinación en documentos de baja calidad, manuscritos ilegibles o tablas muy densas.
- La licencia ocria-1-license es gratuita para investigación, uso personal y organizaciones no competidoras con menos de 2 millones de dólares en ingresos y financiación anuales; el uso comercial por encima de ese umbral requiere licencia específica.
- Se recomienda usar el system message `prompt.txt` sin texto adicional del usuario y con razonamiento desactivado (`--reasoning off`) para obtener el mejor rendimiento.
- La cuantización GGUF IQ puede introducir degradación en tareas de parseo fino; conviene validar con el conjunto de evaluación propio.
- El modelo está especializado en parseo documental; no es adecuado para tareas generales de conversación o razonamiento abierto.

## Enlaces

- Hugging Face (esta variante): https://huggingface.co/prithivMLmods/OCRia-1-IQ-GGUF
- Modelo original: https://huggingface.co/llamaindex/OCRia-1
- Licencia: https://huggingface.co/llamaindex/OCRia-1/blob/main/LICENSE
- Prompt de sistema: https://huggingface.co/llamaindex/OCRia-1/blob/main/prompt.txt
- llama.cpp: https://github.com/ggml-org/llama.cpp
