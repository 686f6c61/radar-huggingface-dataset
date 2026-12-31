# yyuanuw/PEAR-LIBERO-RS-ext-lr3-rerun3-epoch3

## Resumen

PEAR-LIBERO-RS-ext-lr3-rerun3-epoch3 es un checkpoint de investigación publicado en Hugging Face por el usuario `yyuanuw`. Se trata de una política PEAR (policy del tipo LIBERO) afinada mediante pérdidas de predicción de observación y rejection sampling, según indica su model card. El artefacto corresponde al run `rsext_lr3_rep3`, época 3, y está pensado para evaluarse con el arnés de PEAR en los benchmarks LIBERO-Plus/PRO con configuración `ext3500_p3k` y bajo esfuerzo de razonamiento.

El checkpoint contiene únicamente los pesos, sin estado del optimizador, lo que lo convierte en un artefacto de solo inferencia. Aunque los tags de Hugging Face apuntan a una arquitectura `qwen3_5`, el modelo no es de propósito general: es una política entrenada para tareas de manipulación robótica del tipo LIBERO, no un modelo de lenguaje conversacional. La relevancia de esta publicación es limitada por su naturaleza experimental: cero descargas, cero likes, sin licencia declarada y sin model card extendida, por lo que su utilidad se circunscribe a la reproducción de resultados del proyecto PEAR.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen3_5` (según tag del Hub); política basada en modelo de lenguaje para robótica |
| Parametros totales | 27.356.728.560 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El tag `qwen3_5` sugiere que el checkpoint se construye sobre una variante de la familia Qwen 3.5 con aproximadamente 27.356 millones de parámetros. El autor describe el artefacto como una política PEAR (LIBERO policy) afinada con pérdidas de observación-predicción y rejection sampling, dentro del run `rsext_lr3_rep3` y la época 3. No se han publicado detalles sobre la composición del dataset, el número de tokens de entrenamiento ni si se emplearon fases de RLHF o DPO.

El nombre del modelo indica un ajuste con tasa de aprendizaje 3 (`lr3`) y una repetición concreta (`rerun3`), típica de búsquedas de hiperparámetros. La evaluación prevista es `ext3500_p3k`, orientada a los benchmarks LIBERO-Plus/PRO, lo que confirma que el entrenamiento y la validación se centran en tareas de manipulación robótica en simulación. No hay información sobre innovaciones técnicas adicionales (decodificación especulativa, atención lineal, mezclas de expertos).

## Capacidades

- Ejecución de políticas robóticas en tareas LIBERO-Plus/PRO.
- Predicción de observaciones como parte del objetivo de entrenamiento (observation-prediction losses).
- Inferencia con bajo esfuerzo de razonamiento, según la recomendación del autor para el arnés PEAR.
- No se documentan capacidades de generación de texto conversacional, tool calling, agentes, visión, audio ni multilingüismo.

## Casos de uso

- Reproducción de resultados de investigación: evaluar el checkpoint con el arnés PEAR en LIBERO-Plus/PRO para verificar las cifras del run `rsext_lr3_rep3` en época 3.
- Investigación en aprendizaje por rejection sampling: comparar este checkpoint con otras épocas (epoch 1, epoch 2, epoch 4) del mismo run para analizar la evolución del rendimiento.
- Estudio de la combinación observación-predicción en políticas robóticas: servir de referencia para experimentos que comparen pérdidas auxiliares en simulación.
- Ablación de tasa de aprendizaje: al llevar `lr3` en el nombre, este checkpoint puede usarse como punto de comparación frente a runs con otras tasas de aprendizaje dentro del proyecto PEAR.
- Validación de inferencia de bajo razonamiento: comprobar si el rendimiento se mantiene bajo la configuración de bajo esfuerzo recomendada por el autor.
- Base para experimentos posteriores de afinado: al ser un checkpoint de solo pesos, puede cargarse como punto de partida para nuevos ajustes en tareas LIBERO.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 54-55 GB solo para pesos (coherente con el tamaño del repo de 54,7 GB y 27,356 mil millones de parámetros), más memoria para activaciones y estado del entorno.
- GPU recomendadas para bf16: NVIDIA H100 (80 GB) o A100 80 GB.
- En consumer GPU: no cabe en tarjetas como RTX 4090 (24 GB) a menos que se aplique cuantización agresiva; no se publican recetas de cuantización en la model card.
- Opciones de despliegue: no disponible; el autor menciona un arnés específico (PEAR harness) para la evaluación, pero no detalla servidores de inferencia (vLLM, llama.cpp, Ollama, TGI).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PEAR-LIBERO-RS-ext-lr3-rerun3-epoch3 | 27,356 M | no disponible | no disponible | no disponible | safetensors en Hub, 0 descargas |
| Otras épocas del mismo run `rsext_lr3_rep3` | no disponible | no disponible | no disponible | no disponible | no disponible en la información proporcionada |
| Otros checkpoints PEAR con tasa de aprendizaje distinta | no disponible | no disponible | no disponible | no disponible | no disponible en la información proporcionada |

No se dispone de detalles públicos sobre modelos comparables dentro del proyecto PEAR ni sobre políticas LIBERO alternativas susceptibles de comparación cuantitativa.

## Limitaciones y advertencias

- Checkpoint de investigación: no tiene garantías de calidad, estabilidad ni reproducibilidad exportadas en esta ficha.
- Licencia no declarada: no puede utilizarse en entornos comerciales sin aclaración previa por parte del autor.
- Sin model card extendida: faltan detalles sobre datos de entrenamiento, sesgos, alucinación y contexto de uso.
- Naturaleza robótica: no debe esperarse comportamientos generalistas de un LLM convencional.
- Cero métricas de rendimiento publicadas: cualquier afirmación sobre su calidad en LIBERO-Plus/PRO exige replicar la evaluación con el arnés PEAR.
- Requiere configuración específica (bajo esfuerzo de razonamiento, `ext3500_p3k`) para reproducir el protocolo de evaluación.
- Tamaño elevado (54,7 GB en el repo): dificulta su carga en entornos con recursos limitados.

## Enlaces

- Hugging Face: https://huggingface.co/yyuanuw/PEAR-LIBERO-RS-ext-lr3-rerun3-epoch3
- Paper, blog, repositorio y demo: no disponible en la información proporcionada.
