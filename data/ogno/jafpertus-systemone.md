# Ogno/Jafpertus-SystemOne

## Resumen

Jafpertus-SystemOne es un adaptador LoRA sobre el modelo de lenguaje Apertus v1.5 8B (swiss-ai) que lo reconvierte en un clasificador de imágenes de producto. En lugar de generar texto, el modelo lee una secuencia estructurada con seis bloques de pregunta (subject, background, perspective, individuals, text_classification y text_language) y una cabeza pointer puntúa cada opción como forma bilineal entre el estado oculto del token `Answer:` y el estado oculto al final de la línea de cada opción. Es la propuesta del equipo Ogno para el Hack Apertus Zurich 2026, centrado en la clasificación de imágenes de producto de Digitec Galaxus.

El sistema cubre 41 clases repartidas en seis dimensiones y alcanza un macro F1 medio de 0,853 sobre un holdout agrupado por producto de 2.371 imágenes. Frente al Apertus base en zero-shot (0,398), el adaptador multiplica por más de dos el rendimiento en la misma tarea, lo que ilustra hasta qué punto un ajuste específico puede reutilizar un LLM de 8B como backbone de clasificación visual.

La relevancia práctica está en el patrón arquitectónico: un LLM congelado o parcialmente ajustado, una cabeza ligera y un formateo de prompt que inyecta catálogo, hechos de imagen y OCR. No es un modelo generativo ni un VLM generalista; es un artefacto de investigación reproducible para una competición concreta, con licencia Apache 2.0 y pesos publicados como adaptador PEFT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Apertus v1.5 8B) con adaptador LoRA y cabeza pointer bilineal |
| Parametros totales | 8B en el modelo base; adaptador LoRA r=16, alpha=32 (tamano exacto no disponible) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base; no especificada en la model card) |
| Tipos de cuantizacion | no disponible (entrenado y evaluado en bf16) |
| Idiomas soportados | no disponible (la dimension text_language clasifica idioma, pero no se enumeran los soportados) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) + `pointer_ep0.pt` (PyTorch) |

## Arquitectura y entrenamiento

El modelo base es Apertus v1.5 8B, un transformer decoder de 8.000 millones de parámetros. Sobre sus proyecciones de atención (q, k, v, o) y de MLP (up, down) se aplica un adaptador LoRA con rango 16 y alpha 32. La parte no estándar es la cabeza pointer: para cada bloque de pregunta, se calcula una puntuación bilineal entre el estado oculto en el token `Answer:` y el estado oculto al final de la línea de cada opción. Una máscara de atención mantiene cada bloque independiente, de modo que el orden de las opciones no afecta al resultado.

El entrenamiento se realizó únicamente con el conjunto de competición, en tres épocas acumulativas con warm start (pmb4 → pmb5 → pmb6), en bf16, con imágenes a 256 px, entropía cruzada solo sobre las opciones y celdas puntuadas, muestreo con factor de repetición, context dropout y aumento por espejo. La entrada combina campos de catálogo, hechos de imagen y OCR con pista de idioma, más una señal de orientación procedente de Orient Anything V2 inyectada de forma gated en la dimensión perspective, normalizada con media y desviación típica de 58 valores. No se documenta RLHF ni DPO; el objetivo es clasificación supervisada, no alineamiento generativo.

## Capacidades

- Clasificación de imágenes de producto en seis dimensiones: subject, background, perspective, individuals, text_classification y text_language.
- 41 clases en total, distribuidas entre las seis dimensiones.
- Puntuación de opciones mediante cabeza pointer bilineal, sin generación de texto.
- Independencia del orden de las opciones gracias a la máscara de atención por bloque.
- Integración de señal de orientación (Orient Anything V2) para la dimensión de perspectiva.
- Uso de contexto textual auxiliar: campos de catálogo, hechos de imagen y OCR con pista de idioma.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No es un modelo multimodal generalista: no describe imágenes ni responde preguntas abiertas.

## Casos de uso

- Enriquecimiento de catálogo en e-commerce: clasificar automáticamente imágenes de producto en las seis dimensiones para poblar fichas y filtros de búsqueda, con un macro F1 de 0,853 sobre el holdout de la competición.
- Moderación y control de calidad de listados: detectar imágenes con personas, fondos inadecuados o texto no deseado antes de publicar, usando las dimensiones individuals, background y text_classification.
- Enrutado por idioma de texto en imagen: usar text_language para dirigir productos con texto incrustado a equipos o flujos de traducción específicos.
- Normalización de perspectiva: emplear la dimensión perspective y la señal de Orient Anything V2 para decidir si una foto necesita recorte, rotación o reencuadre.
- Etiquetado a escala para entrenar otros modelos: generar pseudoetiquetas de 41 clases sobre grandes volúmenes de imágenes y alimentar clasificadores ligeros posteriores.
- Investigación y reproducción de competiciones: servir como referencia de cómo convertir un LLM de 8B en un decision model con LoRA y una cabeza pointer, reutilizable en tareas de clasificación con opciones cerradas.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Macro F1 medio (holdout 2.371 imágenes, agrupado por producto) | 0,853 |
| F1 subject | 0,826 |
| F1 background | 0,933 |
| F1 perspective | 0,766 |
| F1 individuals | 0,978 |
| F1 text_classification | 0,799 |
| F1 text_language | 0,815 |
| Kaggle public leaderboard | 0,84919 |
| Apertus base zero-shot (401 imágenes del holdout) | 0,398 |
| Throughput en una L40S en bf16 (predicción, con Orient V2 en vivo) | 4,45 img/s |
| Throughput incluyendo carga del modelo | 4,08 img/s |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el modelo base es de 8B, por lo que en bf16 requiere del orden de 16 GB solo para pesos, más adaptador, cabeza y activaciones.
- GPU de referencia del autor: L40S (48 GB), con 4,45 img/s en predicción y 4,08 img/s incluyendo carga.
- GPU recomendadas: L40S, A100 o H100 para producción; en consumer, una RTX 4090 (24 GB) es el mínimo razonable en bf16, siempre que el fork de transformers y el pipeline de inferencia encajen en memoria.
- Despliegue: no es compatible con vLLM, llama.cpp, Ollama ni TGI de forma directa; requiere el fork de transformers de swiss-ai y el `train.py` del equipo con la cabeza pointer, los prompts y las máscaras.
- Latencia y throughput: 4,45 img/s en L40S en bf16 con Orient V2 en vivo; no se publican latencias por imagen ni datos para otras GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Jafpertus-SystemOne | 8B (base) + LoRA | no disponible | Clasificación de producto, 41 clases | Macro F1 0,853 | Apache 2.0 | Hugging Face (adaptador) |
| Apertus v1.5 8B zero-shot | 8B | no disponible | Clasificación de producto | 0,398 | no disponible | Hugging Face |
| CLIP / SigLIP (zero-shot) | 0,1–1B aprox. | no disponible | Clasificación visual abierta | no disponible en esta ficha | varía | Hugging Face |
| VLM generalista tipo Qwen2.5-VL 7B | 7B aprox. | no disponible | Descripción y VQA | no disponible en esta ficha | varía | Hugging Face |

La comparación directa más fiable es contra el propio Apertus base: el adaptador pasa de 0,398 a 0,853 en el mismo subconjunto de 401 imágenes. Frente a CLIP o VLMs generalistas no hay cifras comparables publicadas en la información disponible.

## Limitaciones y advertencias

- El modelo no genera texto: cualquier uso que espere respuestas abiertas o razonamiento fallará.
- Depende de un fork específico de transformers y del `train.py` del equipo; no es un artefacto plug-and-play.
- Entrenado solo con el conjunto de competición de Digitec Galaxus; el rendimiento fuera de ese dominio de imágenes de producto no está validado.
- Los datos de competición no se incluyen, lo que dificulta la reproducción exacta.
- Riesgo de sobreajuste a las 41 clases y a la distribución de la competición; no se documenta evaluación out-of-distribution.
- No se publican análisis de sesgos ni evaluación multilingüe, pese a existir una dimensión text_language.
- La licencia Apache 2.0 cubre el adaptador, pero conviene verificar la licencia del modelo base Apertus v1.5 8B antes de uso comercial.
- La cabeza pointer en `pointer_ep0.pt` es un binario PyTorch; su carga implica ejecutar código y pesos de terceros.
- Sin datos de cuantización: no se garantiza el comportamiento en 4 bits u 8 bits.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ogno/Jafpertus-SystemOne
- Modelo base: https://huggingface.co/swiss-ai/Apertus-v1.5-8B
- Hack Apertus Zurich 2026: no disponible
- Paper o blog del método: no disponible
- Repositorio con `train.py`: no disponible
