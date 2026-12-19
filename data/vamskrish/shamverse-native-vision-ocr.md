# vamskrish/shamverse-native-vision-ocr

## Resumen

`vamskrish/shamverse-native-vision-ocr` es un repositorio de investigación alojado en Hugging Face por el autor independiente Vamshi Krishna Adam (usuario `vamskrish`), etiquetado como `shamverse`, `research` y `from-scratch`. Según la model card, se trata de un trabajo sobre un "small page model" orientado a OCR y visión nativa, acompañado de un informe técnico, un manuscrito en estilo NeurIPS 2026 y material de reproducibilidad (notebook de Colab, código fuente y salida de referencia).

El punto crítico es que el propio autor declara explícitamente que **no se incluyen pesos entrenados ni resultados verificados con datos reales**: el repositorio contiene arquitectura, protocolo experimental, código y artefactos de compilación LaTeX, pero el tamaño del repo es de 0.0 GB. Por tanto, no es un modelo desplegable en la práctica, sino un esqueleto de investigación y reproducibilidad.

Su relevancia actual es limitada para desarrolladores: no hay pipeline definido, ni licencia, ni idiomas declarados, ni descargas. Debe tratarse como un artefacto académico en fase temprana, no como un modelo listo para evaluación o producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (la model card menciona un "small page model" nativo, sin detallar capas ni tipo de transformer) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (no se incluyen pesos; el repo contiene código Python y artefactos LaTeX) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna más allá de referirse a un "small page model" orientado a visión y OCR, con código organizado bajo el paquete `shamverse_llm/proprietary/vision_ocr/`. Los ficheros visibles (`__init__.py`, `__main__.py`, `_common.py`, `config.example.json`, `record.schema.json`) sugieren un pipeline de configuración y esquema de registros para OCR, pero no se especifica el tipo de red (transformer, CNN, híbrido) ni el mecanismo de atención.

No hay información sobre datos de entrenamiento, número de tokens, composición del dataset, ni sobre técnicas de alineación como RLHF o DPO. El autor indica que "verified real-data results and trained weights are not included yet", por lo que el entrenamiento descrito es, como máximo, un protocolo experimental pendiente de ejecución con datos reales.

## Capacidades

- OCR y procesamiento de documentos: el nombre y la estructura del paquete (`vision_ocr`) apuntan a lectura de páginas, aunque no hay pesos ni resultados que lo demuestren.
- Visión nativa: la etiqueta del repositorio sugiere integración de visión, sin detalles de resolución, preprocesado ni tokenización de imagen.
- Generación de texto: no confirmada; el título del informe ("When Can a Small Page Model Cite What It Reads?") sugiere citación de contenido leído, pero no se documenta.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (idiomas no declarados).
- Capacidades especiales (modo thinking, audio, etc.): no disponible.

## Casos de uso

- Reproducción académica de un protocolo de OCR: el repositorio incluye notebook de Colab, código fuente y `reference-run.json`, por lo que puede usarse para replicar el "engineering check" descrito por el autor, no para inferencia real.
- Estudio de esquemas de registro para OCR: los ficheros `record.schema.json` y `config.example.json` pueden servir como plantilla para definir contratos de datos en pipelines de digitalización documental.
- Base para investigación sobre citación de contenido leído: el manuscrito plantea evaluar si un modelo pequeño puede citar lo que lee, lo que puede inspirar experimentos propios de atribución en OCR.
- Revisión de literatura y preprints: el PDF en estilo NeurIPS 2026 y el proyecto Overleaf permiten citar y contrastar el enfoque en trabajos académicos.
- Punto de partida para implementar un OCR nativo desde cero: el código bajo `shamverse_llm/proprietary/vision_ocr` puede reutilizarse como esqueleto de módulo, siempre que se aporten pesos y datos propios.
- Evaluación de reproducibilidad en entornos educativos: útil como caso práctico de cómo estructurar un repo de investigación con código, paper y salida de referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que los resultados verificados con datos reales no están incluidos; el único artefacto de rendimiento es `reference-run.json`, descrito como "engineering check only", sin métricas de precisión OCR, MMLU, HumanEval ni similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no hay pesos ni tamaño de parámetros declarado).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no determinable sin pesos; el autor lo describe como "small page model", pero no cuantifica.
- Opciones de despliegue: no disponible; no hay formatos GGUF, safetensors ni integración con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No hay datos de parámetros, contexto, rendimiento ni licencia que permitan comparar este repositorio con alternativas de OCR o visión documental. La ausencia de pesos y de resultados impide establecer una comparativa técnica rigurosa.

## Limitaciones y advertencias

- No incluye pesos entrenados: el repositorio no es utilizable para inferencia ni para evaluación real.
- Sin resultados verificados con datos reales: el autor lo declara explícitamente; cualquier cifra de rendimiento sería especulativa.
- Licencia no disponible: no se puede asumir uso comercial ni redistribución.
- Idiomas no declarados: no hay garantía de soporte multilingüe.
- Pipeline no definido: no hay integración con `transformers` ni con servidores de inferencia estándar.
- Repositorio descrito como "private repository" en la model card, lo que genera ambigüedad sobre la disponibilidad real de los artefactos enlazados.
- Riesgo de alucinación y sesgos: no evaluables sin modelo entrenado ni dataset documentado.
- Fecha de creación (2026-12-19) y estado experimental: tratar como preprint en desarrollo, no como modelo estable.

## Enlaces

- Hugging Face: https://huggingface.co/vamskrish/shamverse-native-vision-ocr
- Informe técnico (referenciado en la model card): TECHNICAL-REPORT.md
- Manuscrito PDF: MANUSCRIPT.pdf
- Proyecto Overleaf: OVERLEAF.zip
- Notebook de Colab/Jupyter: run-reference.ipynb
- Código fuente: CODE.zip
- Salida de referencia: reference-run.json
- Manuscrito LaTeX: main.tex
- Bibliografía: references.bib
- Estilo NeurIPS: neurips_2026.sty
- Figuras: paper-figure-1.pdf, paper-figure-2.pdf
- Mapa de código: source-map.json
- Script de restauración: restore_source.py
