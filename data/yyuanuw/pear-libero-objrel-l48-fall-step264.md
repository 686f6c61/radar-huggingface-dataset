# yyuanuw/PEAR-LIBERO-objrel-L48-Fall-step264

## Resumen
PEAR-LIBERO-objrel-L48-Fall-step264 es un checkpoint de investigación de robótica publicado por el usuario yyuanuw, derivado mediante fine-tuning completo de mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only. El modelo parte de una arquitectura Qwen3.5 (etiquetada como qwen3_5 en el Hub) con 27.356.728.560 parámetros en pesos completos (aproximadamente 27,36 mil millones), orientada a tareas de robótica sobre el benchmark LIBERO.

El checkpoint corresponde al paso 264 (final de la época 3) de una curva de aprendizaje, con el identificador L48-Fall-step264, y se entrenó con SFT offline a partir de 12.719 rollouts propios (2.815 exitosos), sin datos de LIBERO-Plus ni PRO. La propuesta PEAR (off-policy negatives mediante aprendizaje de observación de relaciones entre objetos) busca mejorar el control robótico aprovechando negativos generados fuera de política.

Su relevancia es acotada: es un punto intermedio de una curva de entrenamiento, con 0 descargas y 0 likes en el momento de la consulta, pensado para investigación y análisis comparativo de checkpoints, no para despliegue en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.5 (tag qwen3_5), fine-tune completo en bf16 |
| Parametros totales | 27.356.728.560 (aprox. 27,36 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16/safetensors) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura de su base, mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only, que a su vez se apoya en Qwen3.5 con aproximadamente 27,36 B de parámetros. El checkpoint se obtuvo mediante fine-tuning completo en precisión bf16, sin indicios de adaptadores LoRA ni de arquitecturas híbridas o MoE.

El entrenamiento consistió en SFT offline con tasa de aprendizaje 1,67e-6, tamaño de lote 32 y semilla 1234, sobre 12.719 rollouts propios de los cuales 2.815 fueron exitosos. El autor indica explícitamente que no se emplearon datos de LIBERO-Plus ni PRO. El identificador L48-Fall-step264 señala que se trata del paso 264, al final de la época 3, de una curva de aprendizaje dentro de la línea PEAR (off-policy negatives mediante aprendizaje de observación de relaciones entre objetos). No se detallan innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades
- Control robótico sobre tareas del benchmark LIBERO, con observación de relaciones entre objetos (objrel) como señal de entrenamiento.
- Aprendizaje de política a partir de rollouts propios, incluyendo negativos off-policy generados mediante la metodología PEAR.
- Generación de acciones/observaciones propias de un pipeline de robótica (pipeline declarado: robotics).
- Capacidades de lenguaje, razonamiento o código heredadas de la base Qwen3.5: no disponible en la información proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso
- Investigación en aprendizaje por refuerzo y SFT para robótica: el checkpoint sirve como punto intermedio de una curva de aprendizaje para analizar cómo evoluciona el rendimiento entre pasos (step 88 frente a step 264) en tareas LIBERO.
- Evaluación de negativos off-policy: permite estudiar el efecto de la metodología PEAR (negativos generados fuera de política mediante observación de relaciones entre objetos) sobre la política final.
- Reproducción de experimentos: con semilla 1234, lr 1,67e-6 y lote 32 documentados, es un punto de referencia para replicar el pipeline de SFT sobre 12.719 rollouts.
- Análisis de curvas de aprendizaje: al ser el final de la época 3, se usa para comparar la convergencia frente a checkpoints posteriores o anteriores de la misma serie.
- Estudio de generalización fuera de distribución: al excluir LIBERO-Plus y PRO del entrenamiento, es útil para medir transferencia a variantes no vistas del benchmark.
- Base para fine-tuning posterior: al ser un fine-tune completo en bf16 sobre Qwen3.8-27B-PEAR-LIBERO_only, puede servir como inicialización para nuevas rondas de entrenamiento robótico.
- Auditoría de checkpoints de investigación: útil para equipos que documentan trazabilidad de experimentos (paso, época, datos, hiperparámetros) en robótica con modelos de lenguaje.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explícita; con 27,36 B de parámetros en bf16 (16 bits por parámetro) se requieren aproximadamente 54,7 GB solo para pesos, coherente con el tamaño del repo (54,7 GB).
- GPU recomendadas: no disponible en la información proporcionada; por tamaño de pesos, un despliegue en bf16 completo exige GPUs de clase A100/H100 de 80 GB o configuraciones multi-GPU.
- Cabe en GPU de consumo: no en bf16 completo; requeriría cuantización (no se publican cuantizaciones oficiales) para acercarse a GPUs de 24 GB como la RTX 4090.
- Opciones de despliegue: no disponible; al ser safetensors de un modelo tipo Qwen3.5, sería compatible con frameworks estándar (vLLM, TGI, llama.cpp) siempre que se convierta o cuantice, pero no se documenta soporte.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yyuanuw/PEAR-LIBERO-objrel-L48-Fall-step264 | 27,36 B | no disponible | no disponible | no disponible | Hugging Face (0 descargas, 0 likes) |
| mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only (base) | ~27 B (según nombre) | no disponible | no disponible | no disponible | Hugging Face (modelo base declarado) |
| Qwen3.5 (familia base) | no disponible | no disponible | no disponible | no disponible | no disponible en la información |

No se dispone de datos de rendimiento ni de licencia para establecer una comparativa cuantitativa con alternativas de la misma categoría (robótica sobre LIBERO o modelos Qwen3.5 de tamaño similar).

## Limitaciones y advertencias
- Es un checkpoint de investigación intermedio (paso 264, final de la época 3), no un modelo final optimizado; su rendimiento puede ser inferior al de checkpoints posteriores de la misma serie.
- Licencia no disponible: no se puede confirmar el uso comercial ni las restricciones de redistribución.
- Idiomas no disponibles: no se documenta cobertura multilingüe.
- Riesgo de alucinación y sesgos: no evaluados en la información proporcionada; al ser un fine-tune sobre datos de rollouts propios (12.719, 2.815 exitosos), la proporción de ejemplos negativos puede sesgar el comportamiento hacia políticas conservadoras.
- Entrenado sin datos de LIBERO-Plus ni PRO: el rendimiento en esas variantes puede degradarse.
- Longitud de contexto no documentada: no se puede garantizar el manejo de secuencias largas en tareas robóticas con historial extenso.
- Tamaño del repo (54,7 GB) y 27,36 B de parámetros implican requisitos de hardware elevados para inferencia en bf16.
- Sin métricas publicadas ni descargas/likes: no hay evidencia externa de validación por la comunidad.

## Enlaces
- Hugging Face: https://huggingface.co/yyuanuw/PEAR-LIBERO-objrel-L48-Fall-step264
- Modelo base: https://huggingface.co/mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only
