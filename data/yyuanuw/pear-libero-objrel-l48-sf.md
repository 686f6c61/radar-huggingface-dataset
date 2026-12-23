# yyuanuw/PEAR-LIBERO-objrel-L48-SF

## Resumen

PEAR-LIBERO-objrel-L48-SF es un checkpoint de investigación de robótica desarrollado por el usuario yyuanuw, obtenido mediante fine-tuning completo (bf16) del modelo base mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only. Se enmarca en la línea PEAR (aprendizaje de observación para negativos off-policy) aplicada al benchmark LIBERO, y añade una cabeza de predicción de relaciones entre objetos sobre la capa 48, con pérdida RS action loss y supervisión tanto en episodios exitosos como fallidos. El entrenamiento es SFT offline sobre 12.719 rollouts propios (2.815 exitosos), sin datos de LIBERO-Plus/PRO.

El modelo hereda la arquitectura Qwen3.5 (etiqueta qwen3_5 en el Hub) con aproximadamente 27.356 millones de parámetros en pesos completos, y se publica en formato safetensors con un tamaño de repositorio de 54,7 GB. Es un checkpoint de investigación (epoch 4) orientado a manipulación robótica y predicción de relaciones objeto-objeto, no un modelo de propósito general.

Su relevancia es acotada: se trata de un experimento reproducible de la línea PEAR sobre LIBERO, útil para investigadores que estudian el uso de negativos off-policy y cabezas auxiliares de relación de objetos en políticas robóticas basadas en modelos de lenguaje. No dispone de descargas ni likes, y la licencia y los idiomas no están declarados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (tag qwen3_5), transformer; cabeza auxiliar de predicción de relaciones entre objetos en capa 48 |
| Parametros totales | 27.356.728.560 (~27,36 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint publicado en bf16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (tamaño de repo: 54,7 GB) |

## Arquitectura y entrenamiento

El modelo parte de mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only, un backbone Qwen3.5 de ~27,36 mil millones de parámetros. Sobre él se realiza un fine-tuning completo en bf16 con una cabeza adicional de predicción de relaciones objeto-objeto aplicada en la capa 48 (de ahí el sufijo L48-SF), entrenada con una pérdida RS action loss y supervisión tanto en episodios exitosos como fallidos. Esta combinación busca aprovechar negativos off-policy mediante el aprendizaje de la observación de relaciones entre objetos, en la línea del método PEAR.

El entrenamiento es SFT offline con learning rate 1,67e-6, batch size 32, semilla 1234 y 4 epochs, sobre 12.719 rollouts propios de los cuales 2.815 son exitosos. No se emplearon datos de LIBERO-Plus ni de LIBERO-PRO durante el entrenamiento. No se dispone de información sobre el número total de tokens, la composición detallada del dataset ni sobre el uso de RLHF o DPO.

## Capacidades

- Generación de acciones robóticas en el benchmark LIBERO (manipulación).
- Predicción de relaciones entre objetos mediante la cabeza auxiliar de la capa 48.
- Aprendizaje de observación con negativos off-policy (episodios fallidos supervisados).
- Hereda las capacidades del backbone Qwen3.5 subyacente, aunque no se documentan en la model card.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Investigación en aprendizaje robótico off-policy: el checkpoint permite reproducir y extender experimentos PEAR sobre LIBERO usando los 12.719 rollouts y la supervisión de fallos documentada.
- Evaluación de cabezas auxiliares de relación de objetos: útil para medir si la predicción de relaciones en la capa 48 mejora la política frente a checkpoints sin esa cabeza.
- Ablaciones sobre datos de entrenamiento: al no incluir LIBERO-Plus/PRO, sirve como referencia limpia para comparar contra variantes entrenadas con esos conjuntos.
- Estudio de SFT con negativos supervisados: permite analizar el efecto de incluir episodios fallidos en la pérdida de acciones y de relaciones.
- Reproducción de experimentos con hiperparámetros fijos (lr 1,67e-6, batch 32, semilla 1234, epoch 4) para validar resultados de la línea PEAR.
- Base para fine-tuning posterior en tareas de manipulación específicas, partiendo de un backbone Qwen3.5 de 27B ya adaptado a LIBERO.
- Análisis de representaciones internas: la supervisión en la capa 48 facilita inspeccionar cómo se codifican relaciones objeto-objeto en el modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al publicarse en bf16 con ~27,36 mil millones de parámetros, se requieren aproximadamente 54-55 GB de VRAM solo para los pesos; con cuantización a 8 bits bajaría a ~27-28 GB y a 4 bits a ~14-15 GB, aunque no se ofrecen checkpoints cuantizados.
- GPU recomendadas: A100 80 GB, H100 80 GB o H200 para bf16 sin cuantizar; A6000 48 GB o L40S 48 GB quedan justos en bf16.
- GPU de consumo: no cabe en RTX 4090 (24 GB) en bf16; requeriría cuantización a 4 bits (~14-15 GB) para encajar, no disponible en el repo.
- Opciones de despliegue: vLLM o TGI para servido en GPU de 80 GB; llama.cpp u Ollama solo tras conversión y cuantización propia del checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| PEAR-LIBERO-objrel-L48-SF | ~27,36B | no disponible | no disponible | Hugging Face (0 descargas) | Checkpoint de investigación con cabeza de relación de objetos en capa 48 |
| mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only | ~27B (base) | no disponible | no disponible | Hugging Face | Modelo base del que deriva; sin la cabeza L48-SF |
| Otros checkpoints PEAR-LIBERO | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la información proporcionada |

## Limitaciones y advertencias

- Es un checkpoint de investigación (epoch 4); no está validado para uso en producción.
- Licencia no declarada: no se puede asumir uso comercial permitido.
- Idiomas y contexto no documentados; no se recomienda su uso fuera de tareas robóticas LIBERO.
- Riesgo de sobreajuste a los 12.719 rollouts propios y a la distribución de LIBERO; no se entrenó con LIBERO-Plus/PRO, por lo que la generalización a esas variantes es incierta.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación en generación de texto libre: no evaluado; el modelo está orientado a acciones y relaciones, no a diálogo.
- Cero descargas y cero likes en el Hub: sin validación externa de la comunidad.
- Requiere hardware de gama alta (80 GB en bf16) o cuantización propia no incluida en el repositorio.
- Tamaño de repo de 54,7 GB: descarga e infraestructura considerables para un experimento.

## Enlaces

- Hugging Face: https://huggingface.co/yyuanuw/PEAR-LIBERO-objrel-L48-SF
- Modelo base: https://huggingface.co/mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la información proporcionada.
