# yyuanuw/PEAR-LIBERO-negatives-outcome-conditioned-epoch2

## Resumen

PEAR-LIBERO-negatives-outcome-conditioned-epoch2 es un checkpoint de investigación de robótica publicado por el usuario yyuanuw en Hugging Face. Se trata de un ajuste fino completo (full fine-tune) en precisión bf16 del modelo base mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only, orientado a la manipulación robótica en el conjunto de tareas LIBERO mediante el método PEAR (aprendizaje de relaciones entre objetos a partir de observaciones, con negativos off-policy). El modelo pertenece a la familia Qwen3.5 (tag `qwen3_5`) y cuenta con 27.356.728.560 parámetros totales según los metadatos del Hub.

El checkpoint corresponde a la época 2 de 4 de un entrenamiento de SFT offline con learning rate 1.67e-6, batch size 32 y semilla 1234, realizado sobre 12.719 rollouts propios (de los cuales 2.815 son éxitos). No se emplearon datos de LIBERO-Plus ni de PRO durante el entrenamiento. El pipeline declarado es `robotics` y el repositorio ocupa 54,7 GB.

Su relevancia es acotada: se trata de un artefacto de investigación intermedio (epoch 2 de 4) con 0 descargas y 0 likes en el momento de la consulta, sin model card extensa ni resultados de benchmarks publicados. Resulta útil como referencia para quienes replican experimentos de PEAR sobre LIBERO, pero no está pensado como modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Qwen3.5 (tag `qwen3_5`); detalles internos no disponibles |
| Parametros totales | 27.356.728.560 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint en bf16; el repo contiene safetensors) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only |
| Pipeline | robotics |
| Tamano del repositorio | 54,7 GB |

## Arquitectura y entrenamiento

El modelo es un full fine-tune en bf16 del checkpoint mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only, que a su vez deriva de la familia Qwen3.5 con aproximadamente 27.356 millones de parámetros. La model card no detalla la arquitectura interna (número de capas, dimensión de atención, tipo de atención, etc.), por lo que estos datos deben considerarse no disponibles.

El entrenamiento consistió en SFT offline con learning rate 1.67e-6, batch size 32 y semilla 1234, sobre 12.719 rollouts propios de los que 2.815 fueron éxitos. El método PEAR se describe como aprendizaje de relaciones entre objetos a partir de observaciones, con negativos off-policy, aplicado al benchmark LIBERO. El checkpoint publicado es la época 2 de 4, lo que lo sitúa como un estado intermedio del proceso de entrenamiento. No se emplearon datos de LIBERO-Plus ni de PRO en el entrenamiento. No se menciona RLHF, DPO ni innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.).

## Capacidades

- Manipulación robótica en tareas del benchmark LIBERO, con condicionamiento por resultado (outcome-conditioned) y uso de negativos off-policy.
- Aprendizaje de relaciones entre objetos a partir de observaciones (PEAR).
- Generación de texto y razonamiento heredados del modelo base Qwen3.5, aunque la model card no detalla capacidades específicas.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Investigación en manipulación robótica con LIBERO: el modelo sirve como checkpoint intermedio para reproducir o continuar experimentos de PEAR sobre LIBERO, comparando el rendimiento de la época 2 frente a las épocas 1, 3 y 4.
- Estudio de negativos off-policy: permite analizar cómo el condicionamiento por resultado y el uso de rollouts fallidos (9.904 de los 12.719 rollouts no son éxitos) afectan al aprendizaje de políticas de manipulación.
- Aprendizaje de relaciones entre objetos: útil para experimentos que evalúan si el modelo captura relaciones espaciales y funcionales entre objetos en escenas de LIBERO.
- Línea base para ablaciones de datos: al haberse entrenado sin LIBERO-Plus ni PRO, sirve como referencia limpia para medir el efecto de añadir esos conjuntos en experimentos posteriores.
- Evaluación de checkpoints intermedios: al ser la época 2 de 4, permite estudiar la dinámica de convergencia y el sobreajuste durante el SFT offline.
- Reproducción de experimentos: con semilla 1234, learning rate 1.67e-6 y batch 32 documentados, facilita la replicación de resultados en entornos de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa, un modelo de 27.356 millones de parámetros en bf16 requiere del orden de 54,7 GB solo para los pesos, lo que exige GPUs de gama alta o cuantización.
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño, cabría esperar A100 80 GB, H100 80 GB o configuraciones multi-GPU; no se confirma en la documentación.
- ¿Cabe en consumer GPU?: no disponible. En bf16 no cabría en GPUs de consumo típicas (24 GB o menos) sin cuantización; no se documentan opciones de cuantización.
- Opciones de despliegue: no disponible en la información proporcionada (no se mencionan vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yyuanuw/PEAR-LIBERO-negatives-outcome-conditioned-epoch2 | 27.356.728.560 | no disponible | no disponible | no disponible | Hugging Face (0 descargas, 0 likes) |
| mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only (modelo base) | ~27B (heredado) | no disponible | no disponible | no disponible | Hugging Face |
| Épocas 1, 3 y 4 del mismo entrenamiento | ~27B | no disponible | no disponible | no disponible | no disponible en la información |

No se dispone de datos de rendimiento ni de licencia para establecer una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Checkpoint intermedio: es la época 2 de 4, por lo que no representa el estado final del entrenamiento.
- Artefacto de investigación: 0 descargas y 0 likes; sin model card extensa ni validación externa documentada.
- Licencia no disponible: no se especifica la licencia, lo que impide confirmar si el uso comercial está permitido.
- Idiomas no disponibles: no se documentan los idiomas soportados.
- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no evaluado en la información proporcionada.
- Limitaciones de contexto: la longitud de contexto no está documentada.
- Entrenado sin LIBERO-Plus ni PRO: el rendimiento en esos conjuntos no está cubierto por los datos de entrenamiento.
- Tamaño del repositorio (54,7 GB): requiere almacenamiento y ancho de banda considerables para su descarga y despliegue.
- Uso en producción: no recomendado sin evaluación adicional, dado que se trata de un checkpoint de investigación sin benchmarks publicados.

## Enlaces

- Hugging Face: https://huggingface.co/yyuanuw/PEAR-LIBERO-negatives-outcome-conditioned-epoch2
- Modelo base: https://huggingface.co/mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only
