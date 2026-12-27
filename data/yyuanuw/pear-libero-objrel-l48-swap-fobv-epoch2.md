# yyuanuw/PEAR-LIBERO-objrel-L48-swap-Fobv-epoch2

## Resumen

PEAR-LIBERO-objrel-L48-swap-Fobv-epoch2 es un checkpoint de investigación de robótica publicado por el usuario `yyuanuw`, derivado mediante un ajuste fino completo (full fine-tune) del modelo base `mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only`. Se trata de un modelo de 27.356.728.560 parámetros almacenado en safetensors (54,7 GB en el repositorio) y etiquetado en el Hub con el pipeline `robotics`, la arquitectura `qwen3_5` y la familia de tareas LIBERO y PEAR.

El checkpoint implementa una variante concreta de un experimento de aprendizaje de observaciones: combina una pérdida de acción tipo RS sobre todos los episodios exitosos con una cabeza de predicción de relaciones entre objetos situada en la capa 48, entrenada sobre un subconjunto de 12.578 filas de eventos de fallo. En concreto, la variante Fobv selecciona las filas que el modelo de relaciones entre objetos consideró "obvias" (rango de sorpresa condicional <= 0,3), emparejadas por bin de tamaño y suite con la variante Fsur.

Su relevancia es acotada pero específica: documenta un paso intermedio de un estudio sobre negativos off-policy obtenidos mediante aprendizaje de observación de relaciones entre objetos aplicado a LIBERO con el método PEAR. No es un modelo listo para producción ni cuenta con model card pública más allá de la descripción del experimento; su interés reside en la reproducibilidad de la línea de investigación y en la evaluación comparativa frente a su checkpoint gemelo (`PEAR-LIBERO-objrel-L48-swap-Fsur-epoch2`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 (según tag del Hub); transformer ajustado para robótica con cabeza de predicción de relaciones entre objetos en la capa 48 |
| Parametros totales | 27.356.728.560 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el checkpoint se publica en bf16) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only`, un Qwen de 27B adaptado al dominio LIBERO con el método PEAR. Sobre esa base se realiza un ajuste fino completo en bf16 con SFT offline, tasa de aprendizaje de 1,67e-6, tamaño de lote de 32 y semilla 1234, empleando 12.719 rollouts propios de los cuales 2.815 son episodios exitosos. No se utilizan datos de LIBERO-Plus ni de PRO durante el entrenamiento.

La innovación del checkpoint es la combinación de dos señales de entrenamiento: una pérdida de acción RS aplicada a todos los episodios exitosos y una cabeza adicional de predicción de relaciones entre objetos en la capa 48, entrenada únicamente sobre 12.578 filas de eventos de fallo. La variante Fobv corresponde a las filas que el modelo de relaciones entre objetos marcó como obvias (rango de sorpresa condicional <= 0,3), emparejadas por bin de tamaño y suite con la variante Fsur. El checkpoint corresponde a la época 2 del experimento y tiene como pareja a `PEAR-LIBERO-objrel-L48-swap-Fsur-epoch2`.

## Capacidades

- Control robótico en el entorno de simulación LIBERO mediante predicción de acciones.
- Predicción de relaciones entre objetos a través de la cabeza especializada en la capa 48.
- Aprendizaje de observaciones para generar negativos off-policy en el marco PEAR.
- Generación de texto y razonamiento subyacentes heredados del modelo base Qwen3.5, sin documentación específica en la model card.
- Soporte de tool calling, function calling, agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo de razonamiento, visión, audio): no disponibles.

## Casos de uso

- Evaluación comparativa de checkpoints de investigación: confrontar Fobv frente a Fsur en las mismas tareas LIBERO para medir el efecto de filtrar eventos de fallo "obvios" frente a eventos "sorprendentes" en el aprendizaje de negativos off-policy.
- Reproducción de experimentos PEAR en LIBERO: el checkpoint sirve como punto de partida para reanudar o auditar la época 2 del ajuste, dado que se documentan hiperparámetros exactos (lr, batch, seed, número de rollouts).
- Estudio de cabezas auxiliares de relaciones entre objetos: analizar cómo la predicción de relaciones a nivel de capa 48 contribuye a la generalización en tareas de manipulación dentro de LIBERO.
- Investigación en negativos off-policy: emplear las filas etiquetadas por rango de sorpresa condicional para diseñar estrategias de selección de datos de fallo más eficaces.
- Análisis de datos de rollouts: los 12.719 rollouts y las 12.578 filas de eventos de fallo asociados permiten estudiar la distribución de éxitos y fallos en tareas LIBERO.
- Referencia para ablaciones de emparejamiento: el emparejamiento por bin de tamaño y suite entre Fobv y Fsur facilita diseñar experimentos controlados sobre el sesgo de selección de negativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 27,36B parámetros en bf16 se requieren aproximadamente 55 GB solo para pesos, más overhead de activaciones y KV cache.
- GPU recomendadas: A100 80GB, H100 80GB o varias GPUs en paralelo; una RTX 4090 (24 GB) no puede cargar el modelo en bf16 completo.
- Cabida en GPU de consumo: no en cuantización bf16; requeriría cuantización a 4 bits (no publicada en el repositorio) para aproximarse a 16-18 GB, lo que podría encajar en RTX 4090 o RTX 3090 con margen ajustado.
- Opciones de despliegue: vLLM o TGI para inferencia en GPU con bf16; llama.cpp o Ollama implicarían conversión a GGUF no documentada en la model card.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| yyuanuw/PEAR-LIBERO-objrel-L48-swap-Fobv-epoch2 | 27,36B | no disponible | no disponible | Hugging Face, checkpoint de investigación |
| yyuanuw/PEAR-LIBERO-objrel-L48-swap-Fsur-epoch2 (checkpoint gemelo) | no disponible | no disponible | no disponible | Hugging Face |
| mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only (modelo base) | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos comparativos de rendimiento (benchmarks) entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint de investigación sin model card completa: no se documentan tareas evaluadas, métricas ni resultados.
- Licencia no disponible: no se puede confirmar el uso comercial permitido.
- Idiomas soportados no disponibles, por lo que no se garantiza el comportamiento multilingüe.
- Riesgo de alucinación heredado del modelo base Qwen3.5, sin evaluación específica publicada.
- Modelo diseñado para el dominio LIBERO; su generalización a otros entornos robóticos no está documentada.
- Sin datos de LIBERO-Plus ni PRO en entrenamiento, lo que limita su alcance a las tareas originales de LIBERO.
- Ausencia de cuantizaciones publicadas: el despliegue en hardware de consumo requiere conversión manual a GGUF u otro formato.
- Solo 0 descargas y 0 likes en el Hub: no existe evidencia comunitaria de validación del checkpoint.
- El repositorio pesa 54,7 GB en bf16, lo que exige almacenamiento y ancho de banda considerables para su descarga.

## Enlaces

- Hugging Face: https://huggingface.co/yyuanuw/PEAR-LIBERO-objrel-L48-swap-Fobv-epoch2
- Modelo base: https://huggingface.co/mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only
