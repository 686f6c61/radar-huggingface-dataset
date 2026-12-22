# Rhine-AI/basil-1b-checkpoints

## Resumen
Basil-1B checkpoints es un repositorio de puntos de control intermedios del modelo Basil-1B, desarrollado por Rhine-AI. No contiene un modelo final, sino los pesos EMA (media móvil exponencial) de las etapas de preentrenamiento y ajuste supervisado (SFT) del modelo, en formato bf16 y con la misma estructura que el modelo publicado. El modelo emplea una arquitectura de difusión por bloques (block-diffusion), según las etiquetas del repositorio, y se entrena con el código del repositorio Basil (`src/basil_train`).

El interés de este repositorio es de investigación y reproducibilidad: permite inspeccionar la evolución del entrenamiento a lo largo de 19 pasos documentados (desde 5,10B hasta 43,73B tokens en preentrenamiento, y desde 5,12B hasta 41,31B tokens en SFT), reanudar entrenamientos exactamente desde los estados que incluyen `training-state/` o inicializar nuevas ejecuciones desde los pesos. El modelo final publicado (`Rhine-AI/basil-1b` y `Rhine-AI/basil-1b-tsd`) proviene de etapas posteriores de post-entrenamiento que no forman parte de estos checkpoints.

El repositorio ocupa 90,4 GB y se distribuye bajo licencia Apache 2.0. No se dispone de información sobre el pipeline, los idiomas soportados ni resultados de benchmarks en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion por bloques (block-diffusion), segun etiquetas del repositorio |
| Parametros totales | 1B (segun el nombre del modelo; no se detalla en la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EMA weights, bf16) |

## Arquitectura y entrenamiento
El modelo sigue una arquitectura de difusión por bloques (block-diffusion), segun las etiquetas `diffusion` y `block-diffusion` del repositorio. No se proporcionan detalles adicionales sobre el número de capas, dimensiones, mecanismo de atención ni innovaciones técnicas específicas en la información disponible.

El entrenamiento se divide en dos etapas documentadas: preentrenamiento y SFT. El preentrenamiento incluye 9 checkpoints, desde el paso 4.860 (5,10B tokens) hasta el paso 41.700 (43,73B tokens), con decaimiento de la tasa de aprendizaje que continúa desde el paso 33.940. La etapa de SFT incluye 10 checkpoints, desde el paso 4.880 (5,12B tokens) hasta el paso 39.400 (41,31B tokens), con decaimiento desde el paso 34.120. Algunos pasos incluyen el estado completo del entrenador (`training-state/`) con pesos, EMA, optimizador, planificador de LR, contador de pasos y posición del cargador de datos, lo que permite reanudar el entrenamiento de forma exacta. Los datos de preentrenamiento se reconstruyen byte a byte, mientras que la receta de SFT tiene una fuente (`violetto`) cuyas respuestas se regeneran en lugar de descargarse, por lo que los estados de SFT no reanudan sobre el mismo flujo de datos.

## Capacidades
- Generación de texto mediante inferencia con el modo `gated_of` y precisión bf16, según el ejemplo de la model card.
- Los checkpoints de preentrenamiento son modelos base: no han sido entrenados con el formato de chat.
- Los checkpoints de SFT sí han pasado por ajuste supervisado, aunque la model card no detalla capacidades específicas.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso
- Investigación sobre dinámicas de entrenamiento: los checkpoints intermedios permiten analizar cómo evolucionan los pesos y el rendimiento a lo largo de 5B a 43B tokens, lo que resulta útil para estudiar curvas de aprendizaje y estabilidad del entrenamiento.
- Reproducción exacta de experimentos: los pasos con `training-state/` (por ejemplo, `pretrain/step-33940` o `sft/step-39400`) permiten reanudar el entrenamiento desde el mismo punto con el mismo estado del optimizador y del cargador de datos, siempre que se reconstruya la receta de datos correspondiente.
- Inicialización de nuevas ejecuciones: cualquier checkpoint puede usarse como punto de partida (`init_from`) para nuevas etapas de entrenamiento con optimizador, planificador y datos nuevos, útil para experimentos de fine-tuning o continuación.
- Estudio de la transición preentrenamiento-SFT: al disponer de checkpoints de ambas etapas, se puede comparar el comportamiento de modelos base frente a modelos ajustados con instrucciones en el mismo rango de tokens.
- Evaluación de la arquitectura block-diffusion: los checkpoints permiten probar la inferencia con `basil-infer` en distintos pasos para caracterizar el rendimiento de la arquitectura a diferentes escalas de entrenamiento.
- Desarrollo de pipelines de post-entrenamiento: los checkpoints de SFT sirven como base para experimentar con etapas posteriores (RLHF, DPO u otras) sin necesidad de entrenar desde cero.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explícita; con 1B parámetros en bf16 se estima alrededor de 2 GB de pesos, aunque la model card no confirma el número exacto de parámetros ni el pico de memoria durante la inferencia.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; por el tamaño nominal de 1B parámetros, es plausible que quepa en GPU de consumo, pero no se confirma en la información proporcionada.
- Opciones de despliegue: el repositorio proporciona `basil-infer` (comando `uv run basil-infer --ckpt ... --mode gated_of --precision bf16`) y la función `load_basil_checkpoint` del paquete `basil_infer`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares
No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (difusión por bloques de aproximadamente 1B parámetros) ni datos de rendimiento para establecer una comparación.

## Limitaciones y advertencias
- Los checkpoints de preentrenamiento son modelos base y no están entrenados con el formato de chat; no deben usarse directamente como asistentes conversacionales.
- El último paso de SFT no es el modelo publicado: los modelos finales (`Rhine-AI/basil-1b` y `Rhine-AI/basil-1b-tsd`) provienen de etapas posteriores de post-entrenamiento no incluidas en este repositorio.
- Los estados de SFT con `training-state/` no reanudan exactamente sobre el mismo flujo de datos, porque la fuente `violetto` regenera respuestas en lugar de descargarlas; deben usarse como referencia o para inicializar desde los pesos.
- La reanudación exacta requiere reconstruir la receta de datos (`Rhine-AI/basil-1b-data`) y usar el mismo número de rangos de datos y workers que en las ejecuciones originales.
- No se dispone de información sobre sesgos, riesgo de alucinación, limitaciones de contexto o idioma.
- La licencia Apache 2.0 permite uso comercial, pero no se detallan restricciones adicionales sobre los datos de entrenamiento ni sobre la fuente `violetto`.
- El repositorio ocupa 90,4 GB, lo que supone un coste de almacenamiento y descarga considerable para quien quiera inspeccionar todos los pasos.

## Enlaces
- Repositorio de checkpoints: https://huggingface.co/Rhine-AI/basil-1b-checkpoints
- Modelo publicado: https://huggingface.co/Rhine-AI/basil-1b
- Modelo publicado (variante TSD): https://huggingface.co/Rhine-AI/basil-1b-tsd
- Repositorio de código: https://github.com/Rhine-AI-Lab/basil
- Repositorio de datos: https://huggingface.co/Rhine-AI/basil-1b-data
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
