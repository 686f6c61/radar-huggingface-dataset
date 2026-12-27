# yyuanuw/PEAR-LIBERO-negatives-naive-tail-step16

## Resumen

PEAR-LIBERO-negatives-naive-tail-step16 es un checkpoint de investigación de robótica publicado por el usuario yyuanuw, obtenido mediante fine-tuning completo en bf16 del modelo mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only, un modelo de 27.356.728.560 parámetros (~27,36 B) construido sobre la familia Qwen y orientado a políticas robóticas en el entorno LIBERO. El experimento explora una variante concreta de entrenamiento: el uso directo de fallos mediante RS y un mecanismo «naive push-down» con negative NLL sobre tokens de fallo, en la forma estándar de un solo optimizador.

El checkpoint corresponde al paso 16 de un entrenamiento que se prolongó deliberadamente más allá de su punto de colapso registrado, con el objetivo de documentar dicho colapso: la cross-entropy de los tokens de éxito se dispara hasta 5,9 en el paso 18, 11,5 en el paso 20 y aproximadamente 55 en el paso 25. El propio autor advierte de que no es una política utilizable más allá del paso 16. Se trata, por tanto, de un artefacto de investigación para estudiar dinámicas de entrenamiento con negativos off-policy, no de un modelo listo para producción.

Su relevancia es limitada pero específica: documenta empíricamente cómo el aprendizaje con negativos naive puede degradar la señal de éxito en SFT offline sobre modelos grandes de robótica, un fenómeno útil para quienes diseñan métodos de aprendizaje a partir de fallos en dominios de manipulación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Qwen (tag `qwen3_5`); detalles internos no disponibles |
| Parametros totales | 27.356.728.560 (~27,36 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only |
| Pipeline | robotics |
| Tamano del repositorio | 54,7 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo base mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only, de 27,36 B de parámetros y etiquetado con el tag `qwen3_5`, lo que apunta a un transformer de la familia Qwen adaptado por el laboratorio MIT HAN Lab al benchmark LIBERO de manipulación robótica. No se dispone de información detallada sobre el número de capas, cabezas de atención, dimensión oculta ni mecanismos de atención específicos.

El entrenamiento de este checkpoint es un fine-tuning completo en bf16 con SFT offline, tasa de aprendizaje 1.67e-6, batch de 32 y semilla 1234, sobre 12.719 rollouts propios de los cuales 2.815 son éxitos. No se incluyeron datos de LIBERO-Plus ni de PRO en el entrenamiento. La innovación metodológica es el uso directo de fallos: RS junto con un «naive push-down» (negative NLL) sobre los tokens de fallo, en formulación de un solo optimizador. El checkpoint se reanudó desde el paso 15 (serie previa en yyuanuw/PEAR-LIBERO-negatives-naive-step15) y se continuó más allá del colapso registrado para documentarlo.

## Capacidades

- Política robótica para el benchmark LIBERO: generación de acciones en tareas de manipulación del entorno LIBERO.
- Aprendizaje a partir de negativos off-policy: el checkpoint está diseñado para estudiar el efecto de penalizar tokens de fallo durante el SFT.
- Documentación de colapso: sirve como referencia empírica de la degradación de la cross-entropy de éxito (5,9 en el paso 18, 11,5 en el paso 20, ~55 en el paso 25).
- Capacidades de lenguaje general, razonamiento, código o matemáticas: no disponibles como capacidad verificada en este checkpoint; el modelo está orientado a robótica.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Estudio de dinámicas de colapso en SFT con negativos: el checkpoint permite reproducir y analizar cómo el negative NLL sobre tokens de fallo degrada la señal de éxito a partir del paso 16, útil para investigadores que diseñan funciones de pérdida en aprendizaje a partir de fallos.
- Investigación en aprendizaje robótico off-policy: sirve como punto de partida para comparar variantes de PEAR sobre LIBERO con y sin penalización de fallos, usando la serie de pasos 1-15 como línea base.
- Análisis de estabilidad de fine-tuning completo en modelos de ~27 B: los datos de lr, batch, semilla y número de rollouts permiten reproducir el régimen de entrenamiento en bf16 y medir sensibilidad al hiperparámetro.
- Reproducibilidad de experimentos de robótica: al publicarse los pesos en safetensors y documentarse el dataset (12.719 rollouts, 2.815 éxitos), se puede auditar el efecto de la composición éxito/fallo en la política resultante.
- Referencia negativa en benchmarks de manipulación: puede emplearse como ejemplo de política no utilizable más allá del paso 16 para calibrar métricas de detección temprana de colapso.
- Docencia y formación en fine-tuning de modelos grandes: ilustra de forma concreta el fenómeno de explosión de la cross-entropy en tokens de éxito durante el entrenamiento con negativos naive.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta métricas de entrenamiento: cross-entropy de tokens de éxito de 5,9 en el paso 18, 11,5 en el paso 20 y aproximadamente 55 en el paso 25, y advierte de que el modelo no es una política utilizable más allá del paso 16.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 54,7 GB de pesos, por lo que se necesita al menos una GPU con 80 GB (A100 80GB, H100 80GB) para cargar el modelo completo en bf16.
- Cuantización: no se han publicado versiones cuantizadas; en teoría, una cuantización a 8 bits reduciría los pesos a ~27 GB y a 4 bits a ~14 GB, pero no hay artefactos disponibles en el repositorio.
- GPU consumer: no cabe en GPUs consumer de 24 GB (RTX 4090) en bf16; requeriría cuantización agresiva no publicada.
- Opciones de despliegue: no disponibles de forma específica; al ser un checkpoint de robótica en safetensors, el despliegue dependería del stack del modelo base (no documentado en la información proporcionada).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PEAR-LIBERO-negatives-naive-tail-step16 | 27,36 B | no disponible | Política robótica LIBERO, negativos naive | no disponible | Hugging Face (0 descargas) |
| mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only | ~27 B (según base) | no disponible | Política robótica LIBERO (PEAR) | no disponible | Hugging Face (modelo base) |
| yyuanuw/PEAR-LIBERO-negatives-naive-step15 | ~27 B (según base) | no disponible | Serie previa, pasos 1-15 | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos checkpoints en la información proporcionada.

## Limitaciones y advertencias

- El propio autor declara que el checkpoint no es una política utilizable más allá del paso 16; la cross-entropy de éxito explota (5,9 en el paso 18, 11,5 en el paso 20, ~55 en el paso 25).
- Es un checkpoint de investigación, no un modelo de producción.
- Licencia no disponible: no se puede asumir uso comercial permitido.
- Idiomas soportados no disponibles.
- Longitud de contexto no disponible.
- No se han publicado benchmarks de evaluación en LIBERO ni en otras tareas.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible.
- El entrenamiento excluye LIBERO-Plus y PRO, por lo que la generalización fuera de la distribución de LIBERO no está caracterizada.
- El repositorio tiene 0 descargas y 0 likes, sin evidencia de validación por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/yyuanuw/PEAR-LIBERO-negatives-naive-tail-step16
- Modelo base: https://huggingface.co/mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only
- Serie previa (pasos 1-15): https://huggingface.co/yyuanuw/PEAR-LIBERO-negatives-naive-step15
