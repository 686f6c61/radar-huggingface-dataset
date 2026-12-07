# tobiwiecz/cvp-vlm-ivon

## Resumen

`cvp-vlm-ivon` es un repositorio de artefactos de investigación publicado por el usuario tobiwiecz, asociado a la release de código de CVP (Calibrated Variance Propagation). No se trata de un modelo generativo entrenado de forma convencional, sino de un conjunto de posteriores bayesianos (pesos ajustados con IVON) para tres configuraciones de transformers visión-lenguaje: ViLT sobre VQAv2, BEiT-3 sobre VQAv2 y BEiT-3 sobre NLVR2, cada una con una semilla (seed 1).

El objetivo del repositorio es servir de soporte reproducible para métodos de estimación de incertidumbre y calibración de varianza en modelos visión-lenguaje. Incluye, además de los pesos en safetensors, informes JSON con las puntuaciones de cada método por semilla y ficheros `.pt` con las escalas de varianza ajustadas para CVP y Streamlining. El tamaño del repositorio es de 11,8 GB.

Por su naturaleza, es un artefacto para investigadores que replican experimentos de incertidumbre bayesiana en VQA y razonamiento visual, no un modelo listo para despliegue en producción. La información pública disponible es muy limitada: no hay pipeline declarado, no se especifican idiomas y la licencia figura como "other", remitiendo a las licencias de las redes base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformers visión-lenguaje (ViLT y BEiT-3) con posteriores bayesianos IVON |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors) |
| Idiomas soportados | no disponible |
| Licencia | other (sujeta a licencias base: ViLT Apache-2.0, BEiT-3 MIT; y a los términos de VQAv2, COCO y NLVR2) |
| Formato de pesos | safetensors; ficheros `.pt` para escalas de varianza ajustadas; JSON para informes |

## Arquitectura y entrenamiento

El repositorio agrupa tres posteriores bayesianos identificados como `nlvr2_beit3_ivon` (seed 1), `vqav2_vilt_ivon` (seed 1) y `vqav2_beit3_ivon` (seed 1). La técnica de ajuste es IVON (posteriores bayesianos variacionales), aplicada sobre las redes base ViLT y BEiT-3. ViLT es un transformer visión-lenguaje que unifica el codificado de imagen y texto en una sola torre con atención conjunta; BEiT-3 es un modelo multimodal de mayor escala que trata imagen, texto y pares imagen-texto con una arquitectura unificada basada en expertos multimodales.

Los datos de entrenamiento corresponden a los conjuntos estándar de la tarea: VQAv2 y COCO para las variantes VQA, y NLVR2 para la variante de razonamiento visual. No se dispone de información sobre número de tokens, composición exacta del dataset ni sobre si hubo RLHF o DPO, ya que la model card no los detalla. La innovación técnica del repositorio no está en la arquitectura del modelo, sino en el procedimiento de calibración de incertidumbre: los informes `reports/<model>/report_seed<N>.json` recogen las puntuaciones de cada método y los ficheros `fits/<model>/fit_<method>_seed<N>.pt` contienen las escalas de varianza ajustadas de CVP y Streamlining.

## Capacidades

- Respuesta a preguntas visuales (VQA) sobre imágenes, en las variantes ViLT y BEiT-3 entrenadas sobre VQAv2.
- Razonamiento visual composicional sobre pares de imágenes y afirmaciones de lenguaje natural, en la variante BEiT-3 sobre NLVR2.
- Estimación de incertidumbre calibrada mediante posteriores bayesianos IVON y escalas de varianza ajustadas (CVP y Streamlining).
- Evaluación reproducible de métodos de calibración por semilla, con informes JSON y ficheros de ajuste.
- No se documenta soporte de tool calling, function calling, agentes, modo thinking, audio ni otras capacidades generativas más allá de las tareas VQA y NLVR2.
- Cobertura multilingüe: no disponible.

## Casos de uso

- Investigación en calibración de incertidumbre: usar los posteriores IVON y los informes por semilla para comparar CVP y Streamlining frente a métodos base en VQAv2 y NLVR2, reproduciendo las puntuaciones publicadas.
- Replicación de experimentos: cargar los ficheros `fits/<model>/fit_<method>_seed<N>.pt` para aplicar las escalas de varianza ajustadas sobre las redes base ViLT y BEiT-3 y verificar los resultados del paper de CVP.
- Evaluación de robustez en VQA: emplear la variante ViLT sobre VQAv2 para medir cómo se comporta la incertidumbre del modelo ante preguntas ambiguas o imágenes ruidosas.
- Razonamiento visual composicional: usar la variante BEiT-3 sobre NLVR2 para estudiar la calibración en tareas que requieren comparar dos imágenes con una afirmación lingüística.
- Análisis de sensibilidad a la semilla: comparar los artefactos de seed 1 con nuevas ejecuciones para cuantificar la varianza entre inicializaciones en el ajuste bayesiano.
- Base para métodos de abstención: integrar las estimaciones de incertidumbre calibrada en sistemas que deban decidir cuándo no responder en tareas visión-lenguaje.
- Docencia y formación: material de referencia para cursos de aprendizaje profundo bayesiano aplicado a modelos multimodales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que los informes `reports/<model>/report_seed<N>.json` contienen las puntuaciones de cada método por semilla, pero no se incluyen cifras en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio ocupa 11,8 GB e incluye pesos de tres configuraciones más ficheros de ajuste, por lo que cargar una sola variante requiere bastante menos que el total.
- GPU recomendadas: no disponible. Por el tamaño de las redes base (ViLT y BEiT-3), se necesita al menos una GPU con memoria suficiente para cargar los pesos completos en precisión nativa; no se especifican modelos concretos.
- Cabe en GPU consumer: no disponible; depende de la variante y de la precisión de carga, dato no documentado.
- Opciones de despliegue: no disponible. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI; al ser artefactos de investigación en safetensors y `.pt`, el uso esperado es mediante código Python propio.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cvp-vlm-ivon (este repo) | no disponible | no disponible | VQA y NLVR2 con incertidumbre calibrada | other (base Apache-2.0 / MIT) | Hugging Face, 0 descargas |
| ViLT base | no disponible | no disponible | VQA y retrieval visión-lenguaje | Apache-2.0 | Hugging Face |
| BEiT-3 base | no disponible | no disponible | VQA, NLVR2, retrieval y otras tareas multimodales | MIT | Hugging Face |

La comparación directa con alternativas de la misma categoría (artefactos de incertidumbre bayesiana para VLM) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Artefacto de investigación: no es un modelo listo para producción; requiere código propio para cargar posteriores y escalas de varianza.
- Licencia "other": el uso comercial queda sujeto a las licencias de las redes base (ViLT Apache-2.0, BEiT-3 MIT) y a los términos de VQAv2, COCO y NLVR2, que pueden imponer restricciones adicionales.
- Solo se publica la semilla 1 de cada configuración, lo que limita el análisis de variabilidad entre semillas sin ejecuciones adicionales.
- No hay información sobre sesgos, idiomas soportados ni riesgo de alucinación específico de estos posteriores.
- La evaluación se limita a VQAv2 y NLVR2; no se documenta comportamiento en otras tareas visión-lenguaje.
- No se declaran pipelines de Hugging Face ni demos, y el repositorio no tiene descargas ni likes, por lo que la validación por la comunidad es nula.
- Las fechas de creación y actualización del repositorio (diciembre de 2026) no son verificables en la información disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/tobiwiecz/cvp-vlm-ivon
- No se han encontrado otros enlaces (papers, blogs, repositorios de código o demos) en la información proporcionada.
