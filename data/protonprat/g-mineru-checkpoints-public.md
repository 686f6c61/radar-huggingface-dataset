# ProtonPrat/G-Mineru-checkpoints-public

## Resumen

G-Mineru-checkpoints-public es un repositorio de pesos intermedios (checkpoints) de un proyecto de investigación en OCR y parsing de documentos denominado G-Mineru, desarrollado por el usuario ProtonPrat. No se trata de un modelo final publicado con una model card convencional, sino de una copia de emergencia realizada el 3 de noviembre de 2026 ante la retirada inminente del sistema de ficheros FSx `/fsxvision_new`. El repositorio contiene únicamente los checkpoints que no estaban alojados en ningún otro repositorio de Hugging Face en esa fecha.

El contenido son ficheros `.pt` (PyTorch) de aproximadamente 1,5 GB cada uno, correspondientes a distintas fases de entrenamiento (E020, E027, E031, E032, E033) de un modelo basado en la arquitectura Florence-2, orientado a tareas de OCR y grounding de documentos. Se incluyen además ablaciones del experimento E031 con variaciones de configuración (tamaño de celda, función de pérdida de trazo, congelación del encoder, configuraciones de strips).

El repositorio tiene un carácter marcadamente interno y experimental: no hay resultados de benchmarks publicados en la información disponible, no se declaran idiomas soportados y la licencia figura como "other" sin texto adicional. Es relevante como material de reproducibilidad para el equipo de investigación, no como modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Florence-2 (transformer vision-language), según tags del repo |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other (texto de licencia no disponible) |
| Formato de pesos | PyTorch `.pt` (checkpoints); el repo declara tag safetensors pero los ficheros listados son `.pt` |

## Arquitectura y entrenamiento

Los checkpoints pertenecen a la familia Florence-2, un transformer vision-language con encoder de visión y decoder de texto, adaptado aquí para tareas de OCR denso y parsing de documentos (de ahí el nombre G-Mineru, en referencia a MinerU, herramienta de extracción de documentos). El tamaño de cada checkpoint ronda los 1,5 GB en precisión de entrenamiento, lo que sugiere un modelo de escala media (del orden de cientos de millones de parámetros), aunque el número exacto no está disponible.

El repositorio documenta experimentos de ablación del run E031 (21.000 pasos cada uno) que exploran: tamaño de celda de 2 px frente a 4 px, presencia o ausencia de stroke loss, encoder congelado frente a entrenado, torre grande frente a torre base, y configuraciones de strips (p2p3 4x64, p3 solo, 8x128). También incluye checkpoints intermedios de runs largos (E032 en el paso 59.978, E033 en el paso 29.552, E020 en el paso 2.949). No se especifican en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron RLHF o DPO.

## Capacidades

- OCR de documentos: extracción de texto a partir de imágenes, según los tags `ocr` y el nombre del proyecto.
- Grounding visual: los checkpoints E032 y E033 se asocian a un benchmark de "grounded OCR" (E030), lo que sugiere capacidad de localizar regiones de texto en la imagen.
- Parsing de documentos estructurados: el proyecto G-Mineru apunta a la conversión de documentos a formatos estructurados.
- Capacidades de vision-language heredadas de Florence-2 (descripción de imagen, detección de objetos), aunque no se confirman explícitamente en la información disponible.
- Tool calling, agentes, modo thinking, audio y capacidades multilingües: no disponible.

## Casos de uso

- Investigación en OCR y parsing de documentos: los checkpoints permiten reproducir los experimentos E020, E027, E031, E032 y E033 y comparar configuraciones de ablación (celda de 2 px frente a 4 px, stroke loss, encoder congelado) sin reentrenar desde cero.
- Análisis de fallos en pipelines de OCR: el checkpoint `ckpt_e027_mid.pt` se usó específicamente en el análisis de fallos E029, por lo que sirve para estudiar modos de error del modelo en documentos reales.
- Evaluación comparativa de variantes: los ocho checkpoints de ablación E031 (A0_s0, A0_s1, A1–A6) permiten medir el impacto de cada decisión de diseño sobre las métricas de evaluación por imagen incluidas en el repo.
- Base para fine-tuning posterior: al ser pesos PyTorch completos con `config.json`, pueden cargarse con el código de GitHub `ProtonPratt/G-Mineru` y adaptarse a dominios documentales específicos (facturas, formularios, artículos científicos).
- Replicación de benchmarks internos: el checkpoint E032 (paso 59.978) se usó en el benchmark E030, de modo que sirve para reproducir esas cifras de referencia.
- Archivado y auditoría de experimentos: al incluir checksums SHA-256 y rutas de origen en FSx, el repo facilita la verificación de integridad de los pesos recuperados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona evaluaciones finales por imagen y logs dentro de las carpetas de ablación, pero no se incluyen cifras en el texto proporcionado, por lo que no se presentan datos numéricos.

## Requisitos de hardware

- VRAM estimada para inferencia: cada checkpoint ocupa aproximadamente 1,5 GB en precisión de entrenamiento; en FP16 la inferencia requeriría del orden de 3–4 GB de VRAM más memoria para activaciones, aunque la cifra exacta no está disponible.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, una GPU consumer con 8–16 GB (RTX 3060, 4060 Ti, 4070) sería suficiente para cargar un checkpoint en FP16, pero no se confirma.
- Cabe en GPU consumer: probablemente sí, dado el tamaño de los pesos, aunque no se especifica.
- Opciones de despliegue: el código asociado es `ProtonPratt/G-Mineru` en GitHub; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| G-Mineru-checkpoints-public | no disponible (~1,5 GB por checkpoint) | no disponible | OCR / parsing de documentos | other | Hugging Face, repo público |
| Florence-2 (Microsoft) | 0,23B / 0,77B | no disponible | Vision-language general, OCR, grounding | MIT | Hugging Face, público |
| MinerU (OpenDataLab) | no disponible | no disponible | Parsing de PDF a Markdown | AGPL-3.0 | GitHub, público |

La comparación es orientativa: G-Mineru deriva de Florence-2 y comparte su arquitectura, mientras que MinerU es una herramienta de pipeline completa. No se dispone de métricas comparativas para G-Mineru.

## Limitaciones y advertencias

- Repositorio de checkpoints intermedios, no un modelo final: los pesos corresponden a pasos concretos de entrenamiento y no se garantiza su convergencia ni calidad final.
- Ausencia de model card convencional: no se documentan idiomas, contexto, cuantizaciones ni instrucciones de uso.
- Licencia "other" sin texto: no se aclaran las restricciones de uso comercial; debe contactarse con el autor antes de cualquier uso en producción.
- Riesgo de alucinación y errores de OCR: inherente a los modelos de visión-lenguaje; no hay evaluaciones publicadas que cuantifiquen la tasa de error.
- Dependencia del código externo: los checkpoints requieren el repositorio GitHub `ProtonPratt/G-Mineru` para cargarse y ejecutarse; sin él, los ficheros `.pt` no son directamente utilizables.
- Fecha de creación futura (2026): el repositorio está fechado en noviembre de 2026, lo que debe tenerse en cuenta al evaluar su vigencia.
- Sin garantías de mantenimiento: el autor lo describe como copia de emergencia; los checkpoints principales están en un repo privado, lo que limita la reproducibilidad completa del proyecto.

## Enlaces

- Hugging Face: https://huggingface.co/ProtonPrat/G-Mineru-checkpoints-public
- Repositorio privado de checkpoints principales: https://huggingface.co/ProtonPrat/G-Mineru-checkpoints
- Código en GitHub: https://github.com/ProtonPratt/G-Mineru
- Florence-2 (modelo base): https://huggingface.co/microsoft/Florence-2-large
- MinerU (proyecto de referencia): https://github.com/opendatalab/MinerU
