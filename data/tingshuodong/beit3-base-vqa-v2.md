# TingshuoDong/beit3-base-vqa-v2

## Resumen

BEiT-3 Base A para VQA v2 es un modelo de respuesta visual a preguntas (VQA) en inglés, desarrollado por TingshuoDong como checkpoint recomendado del proyecto Multimodal VQA and VQA Studio. Se basa en la arquitectura BEiT-3 Base, un transformer multimodal que combina codificadores de visión y texto, al que se añade una cabeza de clasificación sobre un vocabulario fijo de 5.000 respuestas extraídas del conjunto de entrenamiento de VQA v2.

El modelo resuelve el problema de responder preguntas en lenguaje natural sobre imágenes mediante clasificación sobre un vocabulario cerrado, no mediante generación libre de texto. Con 0,9 GB de pesos y entrada de imagen de 480×480 píxeles, está pensado para investigación y demostraciones. Su relevancia radica en que ofrece un punto de partida reproducible con 74,22 de puntuación en el protocolo oficial de validación pública de VQA v2 (214.354 preguntas), superando el fallback ViLT (68,42).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BEiT-3 Base con cabeza de clasificación VQA (transformer multimodal visión-texto) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (vocabulario fijo de 5.000 respuestas) |
| Tipos de cuantizacion | no disponible (pesos PyTorch `best.pt` en punto flotante) |
| Idiomas soportados | inglés |
| Licencia | other (código del proyecto bajo MIT; pesos y datasets con sus propios términos) |
| Formato de pesos | PyTorch (`best.pt`) junto con tokenizador SentencePiece (`beit3.spm`) |

## Arquitectura y entrenamiento

El modelo emplea BEiT-3 Base, un transformer multimodal que procesa imágenes (entrada de 480×480 píxeles) y texto en inglés, y sobre el que se añade una cabeza de clasificación VQA con un vocabulario cerrado de las 5.000 respuestas más frecuentes del conjunto de entrenamiento de VQA v2. No es un modelo generativo de texto libre: la salida es una respuesta clasificada dentro de ese vocabulario.

El checkpoint seleccionado corresponde a la época 9 de entrenamiento. Los resultados publicados provienen de dos ejecuciones coincidentes del mismo checkpoint con el toolkit oficial, no de réplicas independientes con semillas distintas ni de puntuaciones de la leaderboard de test oculto. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicó RLHF o DPO.

## Capacidades

- Respuesta visual a preguntas (VQA) en inglés sobre imágenes de 480×480 píxeles.
- Clasificación sobre un vocabulario cerrado de 5.000 respuestas (no genera texto libre).
- Procesamiento multimodal imagen-texto mediante BEiT-3 Base.
- Inferencia únicamente en inglés.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión generativa, audio ni modo de pensamiento.

## Casos de uso

- Investigación en VQA: evaluación reproducible sobre la validación pública de VQA v2 (214.354 preguntas) usando el toolkit oficial y el protocolo documentado.
- Punto de partida para fine-tuning: el checkpoint `best.pt` permite ajustar la cabeza de clasificación o el codificador BEiT-3 Base a dominios específicos con vocabulario cerrado.
- Demostraciones interactivas: integración en VQA Studio para mostrar respuestas a preguntas sobre imágenes en entornos controlados de demo.
- Extracción de atributos visuales en pipelines de anotación: clasificar preguntas de tipo "¿de qué color...?", "¿cuántos...?" dentro del vocabulario de 5.000 respuestas.
- Comparación de modelos: referencia frente a alternativas como ViLT (68,42) en el mismo protocolo de evaluación.
- Validación académica de metodologías: reproducir las dos ejecuciones documentadas del toolkit oficial para comprobar consistencia de la puntuación (74,22).

## Benchmarks y rendimiento

| Evaluación (validación pública VQA v2) | Valor |
|---|---|
| Puntuación con protocolo oficial | 74,22 |
| Preguntas totales de validación | 214.354 |
| Precisión dura (interna) | 0,6667 |
| Puntuación VQA interna | 0,7546 |
| Muestras cubiertas por el vocabulario (interna) | 210.834 |
| Fallback ViLT (referencia) | 68,42 |

Los resultados proceden de dos ejecuciones coincidentes del mismo checkpoint de época 9 con el toolkit oficial, no de réplicas independientes ni de la leaderboard de test oculto.

## Requisitos de hardware

- Tamaño del repositorio: 0,9 GB, lo que permite cargar los pesos en GPUs de consumo.
- VRAM estimada: no disponible de forma explícita; por el tamaño de pesos (0,9 GB) es viable en GPUs consumer con 8 GB o más, aunque la memoria de activaciones para imágenes de 480×480 no está documentada.
- GPUs recomendadas: no disponible; por tamaño, cabe en RTX 3090, RTX 4090 o superiores, y presumiblemente en GPUs de gama media.
- Opciones de despliegue: inferencia nativa del proyecto `multimodal-vqa` con extras `.[beit3]`; no se asume compatibilidad con el `pipeline` de Transformers. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Puntuación VQA v2 (validación) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BEiT-3 Base A VQA v2 (este) | no disponible | no disponible (vocabulario de 5.000 respuestas) | 74,22 | other (MIT para código) | Hugging Face, repo 0,9 GB |
| ViLT (fallback del proyecto) | no disponible | no disponible | 68,42 | no disponible | referencia interna del proyecto |
| Otros modelos VQA | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo generativo de texto libre: solo puede responder con las 5.000 respuestas del vocabulario de entrenamiento.
- Solo soporta inglés; no hay capacidades multilingües documentadas.
- Los resultados son de validación pública con dos ejecuciones del mismo checkpoint; no son réplicas independientes ni puntuaciones de test oculto.
- La licencia es "other": MIT se aplica al código del proyecto y a la implementación de Microsoft según documentación, no automáticamente a dependencias, checkpoints o datasets. Las anotaciones de VQA v2 y las imágenes COCO mantienen sus propios términos.
- Uso únicamente para investigación y demostración; no apto para decisiones críticas de seguridad.
- No se asume compatibilidad con el `pipeline` estándar de Transformers; debe usarse la inferencia nativa del proyecto con `best.pt` y `beit3.spm` juntos.
- Riesgo de sesgos y alucinación no documentado en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/TingshuoDong/beit3-base-vqa-v2
- Repositorio del proyecto: https://github.com/dongtingshuo/multimodal-vqa
- Model card del proyecto: https://github.com/dongtingshuo/multimodal-vqa/blob/main/MODEL_CARD.md
- Release de pesos: https://github.com/dongtingshuo/multimodal-vqa/releases/tag/beit3-a-v1
- CI GitHub: https://github.com/dongtingshuo/multimodal-vqa/actions/workflows/ci.yml
- Validación de documentación: https://github.com/dongtingshuo/multimodal-vqa/actions/workflows/docs.yml
