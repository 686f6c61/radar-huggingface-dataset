# yyuanuw/PEAR-LIBERO-negatives-outcome-conditioned-epoch3

## Resumen

PEAR-LIBERO-negatives-outcome-conditioned-epoch3 es un checkpoint de investigación publicado por el usuario yyuanuw en Hugging Face, derivado de un ajuste fino completo (full fine-tune) del modelo mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only. Se trata de un modelo de la familia Qwen3.5 (etiqueta `qwen3_5`) con 27.356.728.560 parámetros, orientado al pipeline de robótica y entrenado sobre el conjunto de tareas LIBERO. El checkpoint corresponde a la época 3 de un total de 4 de un entrenamiento de SFT offline.

La propuesta técnica del modelo es el aprendizaje de negativos off-policy mediante observación de relaciones entre objetos (PEAR, object-relation observation learning) aplicado a LIBERO. El ajuste se realizó en bf16 con una tasa de aprendizaje de 1,67e-6, batch de 32 y semilla 1234, sobre 12.719 rollouts propios de los cuales 2.815 fueron éxitos. El autor indica explícitamente que no se incluyeron datos de LIBERO-Plus ni de PRO en el entrenamiento.

Su relevancia es acotada: se trata de un artefacto de investigación con 0 descargas y 0 likes en el momento de la consulta, sin licencia ni idiomas declarados, y sin model card detallada más allá de los metadatos de entrenamiento. Es útil como referencia para quienes investigan condicionamiento por resultado en políticas robóticas, pero no debe considerarse un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta de familia `qwen3_5`; se infiere transformer, sin confirmar) |
| Parametros totales | 27.356.728.560 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16 segun la model card) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo. Los metadatos del Hub lo etiquetan con la familia `qwen3_5` y el pipeline `robotics`, y el modelo base es mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only, del que hereda la estructura. El tamaño de pesos completos declarado es de 27.356.728.560 parámetros y el repositorio ocupa 54,7 GB, coherente con pesos en bf16. No se dispone de información sobre número de capas, dimensiones de atención, tipo de atención ni si emplea mezcla de expertos.

El entrenamiento consistió en un ajuste fino completo en bf16 mediante SFT offline, con tasa de aprendizaje 1,67e-6, batch de 32 y semilla 1234, sobre 12.719 rollouts propios de los que 2.815 fueron exitosos. El autor señala que no se usaron datos de LIBERO-Plus ni de PRO. La innovación declarada es el uso de negativos off-policy condicionados por resultado mediante aprendizaje de observación de relaciones entre objetos (PEAR). No se documenta el uso de RLHF, DPO ni técnicas de decodificación especulativa.

## Capacidades

- El pipeline declarado es robótica, aplicado al benchmark LIBERO; no se documentan capacidades de propósito general.
- Condicionamiento por resultado (outcome-conditioned): el checkpoint está entrenado para distinguir rollouts exitosos de fallidos, según la descripción del autor.
- Aprendizaje de relaciones entre objetos (object-relation observation learning) como mecanismo para explotar negativos off-policy.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles.
- No se documentan modos especiales (thinking, visión, audio) ni etiquetas think en la model card.

## Casos de uso

- Investigación en aprendizaje por imitación con negativos: el checkpoint sirve para estudiar cómo los rollouts fallidos condicionados por resultado mejoran la política en tareas LIBERO, comparando la época 3 frente a las épocas 1 y 4 del mismo entrenamiento.
- Evaluación de condicionamiento por resultado: permite medir la tasa de éxito en LIBERO de una política entrenada con 2.815 éxitos y 9.904 fallos, y analizar el efecto de la proporción de negativos.
- Reproducción de experimentos PEAR: con semilla 1234, lr 1,67e-6 y batch 32 documentados, es un punto de partida para replicar el ajuste fino sobre el modelo base mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only.
- Estudio de generalización fuera de distribución: al excluirse LIBERO-Plus y PRO del entrenamiento, el checkpoint es adecuado para medir transferencia a esas variantes sin contaminación de datos.
- Análisis de relaciones entre objetos: el mecanismo de observación de relaciones puede evaluarse en tareas de manipulación que requieren razonamiento sobre la disposición de objetos.
- Referencia para ajuste fino de modelos de 27B en robótica: los hiperparámetros publicados sirven como línea base para experimentos de SFT offline en bf16 con repositorios de ~55 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: alrededor de 55 GB solo para pesos (27,36B parámetros × 2 bytes), más overhead de activaciones y KV cache; no se dispone de cifras oficiales.
- En cuantización de 8 bits el peso rondaría los 27 GB y en 4 bits unos 14 GB, pero el autor no publica versiones cuantizadas ni confirma compatibilidad.
- GPU recomendadas: no disponibles en la documentación; por tamaño, un ajuste en bf16 requiere GPUs de clase A100 80GB, H100 80GB o varias GPUs consumer agregadas.
- GPU consumer: no cabe en una RTX 4090 (24 GB) en bf16 sin cuantización agresiva; no hay datos de que el checkpoint se haya probado en consumer.
- Opciones de despliegue: no documentadas. Al ser un checkpoint de robótica con pipeline específico, no se confirma soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PEAR-LIBERO-negatives-outcome-conditioned-epoch3 | 27,36B | no disponible | no disponible | no disponible | Hugging Face, 0 descargas |
| mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only (modelo base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Alternativas de robótica LIBERO | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de licencia de los modelos comparables en la información proporcionada, por lo que la comparativa se limita a la relación de derivación respecto al modelo base.

## Limitaciones y advertencias

- Checkpoint de investigación: el autor lo etiqueta como "Research checkpoint", no como modelo listo para producción.
- Es una época intermedia (3 de 4), por lo que no representa el estado final del entrenamiento.
- Licencia no disponible: no se puede asumir uso comercial ni redistribución sin consultar al autor y al modelo base.
- Idiomas no declarados; no hay evidencia de capacidades multilingües.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento en LIBERO ni en otras tareas.
- Entrenado solo con rollouts propios (12.719, de los cuales 2.815 éxitos); posible sesgo hacia la distribución de esas trayectorias y hacia el entorno LIBERO.
- Exclusión explícita de LIBERO-Plus y PRO en entrenamiento: el comportamiento en esas variantes es desconocido.
- Riesgo de alucinación y sesgos: no evaluados ni documentados.
- 0 descargas y 0 likes: sin validación comunitaria ni informes de terceros.
- El repositorio ocupa 54,7 GB, lo que implica requisitos de almacenamiento y transferencia considerables.

## Enlaces

- Hugging Face: https://huggingface.co/yyuanuw/PEAR-LIBERO-negatives-outcome-conditioned-epoch3
- Modelo base: https://huggingface.co/mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only
