# ttakano398/sa-moe-xacle2027

## Resumen

SA-MoE es un sistema de estimación de alineación audio-texto desarrollado por ttakano398 para el XACLE Challenge 2027. El modelo combina seis expertos mediante un módulo de gating adaptativo a la puntuación (score-adaptive gating) que ajusta los pesos de cada experto en función de una puntuación de alineación preliminar. El objetivo es predecir la coherencia semántica entre un clip de audio y una descripción textual, una tarea central en evaluación de sistemas audio-lenguaje.

El sistema se distribuye como un conjunto de checkpoints de los sistemas presentados al reto, no como un modelo único monolítico. Incluye variantes como SA-MoE, DistSA-MoE (destilado), DistQwen3 y la combinación SA-MoE con DistQwen3, que obtiene los mejores resultados. Además, SA-MoE actúa como profesor para mejorar los expertos de modelo audio-lenguaje (ALM) mediante destilación de conocimiento MoE con pseudo-etiquetado de pares audio-texto externos.

La relevancia del modelo es acotada: se trata de un artefacto de competición con licencias mixtas y mayoritariamente no comerciales, orientado a investigadores que trabajan en evaluación de alineación audio-texto. El repositorio ocupa 1,0 GB y el idioma declarado es inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (seis expertos) con módulo de gating adaptativo a la puntuación (score-adaptive gating) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (sistema MoE con seis expertos, sin datos de activación) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos distribuidos en safetensors y JSON de gating) |
| Idiomas soportados | inglés (en) |
| Licencia | mixta: CC BY-NC 4.0 (gating y expertos AuroLA, FineLAP, KRR), NVIDIA OneWay Noncommercial (af3.safetensors), Apache-2.0 (qwen3.safetensors) |
| Formato de pesos | safetensors y JSON (gate.json) |

## Arquitectura y entrenamiento

SA-MoE es un sistema de mezcla de expertos compuesto por seis expertos. Un módulo de gating adaptativo a la puntuación ajusta los pesos de los expertos según una puntuación de alineación preliminar, de modo que la combinación de expertos depende de la estimación inicial de coherencia audio-texto. El sistema integra expertos de modelo audio-lenguaje (ALM) junto con componentes como AuroLA, FineLAP, KRR y af3, y en la variante DistQwen3 incorpora un experto basado en Qwen3.

El entrenamiento incluye una fase de destilación de conocimiento MoE en la que SA-MoE actúa como profesor para mejorar los expertos ALM, empleando pseudo-etiquetado de pares audio-texto externos. La variante DistSA-MoE se obtiene por destilación del sistema SA-MoE. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO. El componente M2D-CLAP no se redistribuye por restricciones de licencia y debe reentrenarse mediante el script `prepare.py` para los sistemas con gating.

## Capacidades

- Estimación de alineación audio-texto: predice una puntuación de coherencia entre un clip de audio y una descripción textual.
- Procesamiento de audio y texto conjuntamente (pipeline audio-text).
- Combinación dinámica de expertos mediante gating adaptativo a la puntuación.
- Destilación de conocimiento MoE con pseudo-etiquetado de pares audio-texto externos.
- Evaluación con métricas de correlación (SRCC, LCC, KTAU) y error cuadrático medio (MSE).
- Interfaz de inferencia programática mediante `XACLEModel.from_pretrained` y `model.predict`.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés.
- Modo thinking, visión o audio generativo: no disponible.

## Casos de uso

- Evaluación de sistemas de generación audio-texto: usar el modelo para puntuar pares audio-caption y medir la calidad de sistemas de captioning o generación de audio, aprovechando sus métricas de correlación (SRCC 0,7563 en el mejor sistema).
- Filtrado de datasets audio-texto: aplicar `model.predict` sobre pares candidatos para descartar alineaciones débiles antes de entrenar otros modelos, dado que el sistema está diseñado para puntuar coherencia semántica.
- Investigación en evaluación de alineación multimodal: emplear los checkpoints como referencia o línea base en experimentos de alineación audio-lenguaje dentro del marco del XACLE Challenge.
- Destilación de modelos ALM: utilizar SA-MoE como profesor para mejorar expertos audio-lenguaje mediante pseudo-etiquetado, tal como describe la model card.
- Benchmarking de modelos de audio: comparar las puntuaciones del sistema con las de otros modelos sobre el conjunto de desarrollo del reto (3.000 pares) usando las métricas SRCC, LCC, KTAU y MSE.
- Reproducción de resultados de competición: ejecutar `scripts/infer.py` con los checkpoints publicados para reproducir las puntuaciones presentadas al XACLE Challenge 2027.

## Benchmarks y rendimiento

Resultados presentados en el conjunto de test de desarrollo del XACLE (3.000 pares):

| Modelo | SRCC | LCC | KTAU | MSE |
|---|---|---|---|---|
| SA-MoE | 0,7531 | 0,7882 | 0,5637 | 2,1339 |
| DistSA-MoE | 0,7499 | 0,7883 | 0,5603 | 1,9856 |
| DistQwen3 | 0,7297 | 0,7690 | 0,5401 | 2,2112 |
| SA-MoE (w/ DistQwen3) | 0,7563 | 0,7943 | 0,5667 | 1,9784 |

Los sistemas con gating emplean el M2D-CLAP reentrenado en el paso 3, por lo que las puntuaciones pueden variar ligeramente. No se dispone de comparación con modelos externos en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 1,0 GB, lo que sugiere que los checkpoints podrían caber en GPU de consumo, pero no se confirma en la información disponible.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; el tamaño del repositorio (1,0 GB) es compatible con GPUs de consumo, pero depende de los modelos base que se descargan aparte.
- Opciones de despliegue: scripts propios del repositorio (`scripts/infer.py`), con entornos separados `.venv-main` y `.venv-alm` (este último requiere una versión más reciente de transformers). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | SRCC (dev) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SA-MoE (w/ DistQwen3) | no disponible | no disponible | 0,7563 | mixta (no comercial en su mayoría) | Hugging Face |
| DistSA-MoE | no disponible | no disponible | 0,7499 | mixta (no comercial en su mayoría) | Hugging Face |
| DistQwen3 | no disponible | no disponible | 0,7297 | Apache-2.0 (componente qwen3) | Hugging Face |

No se dispone de datos de modelos externos comparables en la información proporcionada.

## Limitaciones y advertencias

- Licencia mayoritariamente no comercial: el gating y los expertos AuroLA, FineLAP y KRR son CC BY-NC 4.0, y af3.safetensors está bajo NVIDIA OneWay Noncommercial License; solo qwen3.safetensors es Apache-2.0. El uso comercial requiere revisión legal caso por caso.
- M2D-CLAP no se redistribuye por restricciones de licencia; los sistemas con gating requieren reentrenarlo con `scripts/prepare.py`.
- Idioma limitado al inglés; no se declara soporte multilingüe.
- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no documentado; al ser un modelo de puntuación, el riesgo se manifiesta como calibración incorrecta de las puntuaciones de alineación.
- Naturaleza de artefacto de competición: los checkpoints corresponden a envíos a un reto concreto y no a un modelo de propósito general; la cita académica figura como "TBD".
- Longitud de contexto y parámetros no documentados, lo que dificulta planificar el despliegue.
- Los modelos base se descargan en revisiones fijadas por el código, lo que puede afectar a la reproducibilidad si cambian aguas arriba.

## Enlaces

- Hugging Face: https://huggingface.co/ttakano398/sa-moe-xacle2027
- GitHub: https://github.com/ttakano398/sa-moe-xacle2027
- XACLE Challenge 2027: https://xacle.org/2027/index.html
- Licencia (README): https://huggingface.co/ttakano398/sa-moe-xacle2027/blob/main/README.md
