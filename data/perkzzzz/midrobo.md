# perkzzzz/MidRobo

## Resumen

MidRobo es un modelo vision-language de tipo image-text-to-text desarrollado por un consorcio académico liderado por SenseTime Research y la Universidad de Tsinghua, junto con varias universidades chinas e investigadores independientes. Se distribuye bajo el identificador de Hugging Face `perkzzzz/MidRobo` y es un fine-tuning del modelo base Qwen/Qwen3.8-27B, con 27.781.427.952 parámetros de peso completo.

El modelo está diseñado para agentes de código encarnado (embodied coding agents), es decir, sistemas que controlan robots generando código Python ejecutable como política de control (code-as-policy), en lugar de depender de decodificadores VLA específicos de hardware. Su propuesta central es un "mid-training" encarnado construido exclusivamente con datos públicos de código abierto, sin teleoperación propietaria: normaliza 50 morfologías de robot a partir de un pool de aproximadamente 80.000 millones de tokens y produce un corpus verificado de 4.450 millones de tokens más un conjunto de 370 millones para cosine annealing sin repetición.

Es relevante ahora porque aborda la brecha de distribución entre el preentrenamiento multimodal general (sin interacción física con robots) y el post-entrenamiento específico de cada tarea, ofreciendo además un modo de razonamiento conmutable mediante etiquetas think.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), derivada de Qwen3.8-27B |
| Parametros totales | 27.781.427.952 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Otra: mitnc-1.0 (archivo LICENSE en el repositorio) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B, un transformer multimodal de 27.781 millones de parámetros en formato safetensors, y se somete a una fase intermedia de entrenamiento ("mid-training") orientada a robótica. El corpus de entrenamiento se construye enteramente con datos públicos de código abierto: se normalizan 50 morfologías de robot desde un pool de aproximadamente 80.000 millones de tokens, se proyectan a marcos de coordenadas canónicos en 3D con cabeceras estructuradas [EmbodimentSpec], y se aplican compilación determinista de bucles, reglas físicas, auditorías ciegas independientes con un VLM y rebalanceo morfológico. El resultado es un corpus verificado de 4.450 millones de tokens organizado en cuatro pilares (E, R, U y C) más un conjunto de 370 millones de tokens para cosine annealing sin repetición.

La representación de la política es Python ejecutable sin código repetitivo: se elimina el boilerplate de envoltorio para reducir el coste en tokens y se pliegan movimientos suaves en espacio libre dentro de bucles Python estándar (CaP Block), manteniendo retroalimentación visual turno a turno (Step) cerca del contacto y en recuperaciones. Según la model card, la compactación en tres pistas reduce un 52,2% de frames/turnos y un 57,1% de tokens durante el cosine annealing. El modelo admite razonamiento conmutable mediante etiquetas think ("[Thinking: on/off]"), entrenado con state-aware thinking dropout que conserva las etiquetas think en los turnos de planificación inicial, error y reflexión mientras las elimina parcialmente en el resto. No se dispone de datos sobre la composición exacta del dataset por dominio ni sobre si se emplearon RLHF o DPO.

## Capacidades

- Generación de código Python ejecutable como política de control robótico (code-as-policy), con bloques de bucle compactados y retroalimentación visual turno a turno.
- Razonamiento visual multimodal (image-text-to-text): el modelo consume imágenes y produce texto y código.
- Modo de razonamiento conmutable con etiquetas think (on/off), con conservación de las etiquetas think en planificación inicial, errores y reflexión.
- Soporte de agentes y razonamiento multi-paso, orientado a tareas encarnadas con recuperación de errores.
- Normalización across 50 morfologías de robot mediante cabeceras estructuradas [EmbodimentSpec] y marcos de coordenadas 3D canónicos.
- Capacidades multilingües limitadas a inglés (en) y chino (zh).
- Compatibilidad con endpoints de inferencia (`endpoints_compatible` según los tags del Hub).
- Capacidad de fine-tuning posterior al mid-training (tags `finetune` del modelo base).

## Casos de uso

- Control de brazos robóticos mediante código generado: el modelo produce scripts Python con bucles compactados y fases de retroalimentación visual, adecuado porque el CaP Block reduce la longitud de la política y mantiene la granularidad visual cerca del contacto.
- Investigación en agentes encarnados: permite partir de un modelo ya alineado con marcos de coordenadas 3D canónicos y con cabeceras [EmbodimentSpec], acortando la brecha entre preentrenamiento general y post-entrenamiento de cada robot.
- Recuperación de errores en maniobras de agarre: la conservación de etiquetas think en turnos de error y reflexión facilita la planificación correctiva cuando el modelo detecta un fallo visual.
- Prototipado de políticas hardware-agnósticas: al ser el código la interfaz de control, el mismo modelo puede adaptarse a distintas morfologías sin decodificadores VLA específicos.
- Generación de datos sintéticos verificables: el pipeline de compilación de bucles y auditorías ciegas con VLM descrito puede reutilizarse para filtrar datos de entrenamiento robótico.
- Investigación multilingüe en robótica para mercados chinos y anglófonos: el soporte de inglés y chino cubre documentación y prompts en ambos idiomas.
- Evaluación comparada de mid-training: el conjunto de 370 millones de tokens para cosine annealing sin repetición sirve de base reproducible para experimentos de ajuste fino.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 27.781 millones de parámetros en safetensors, el repositorio ocupa 55,6 GB, por lo que en precisión completa se requiere aproximadamente 55 GB o más de memoria.
- GPU recomendadas: no especificadas por el autor; por tamaño, serían necesarias GPU de clase A100/H100 con 80 GB o configuraciones multi-GPU para precisión completa.
- Cabe en GPU de consumo: no disponible; sin cuantizaciones publicadas no se puede confirmar viabilidad en RTX 4090 o similares.
- Opciones de despliegue: transformers (librería declarada) y endpoints compatibles según los tags del Hub; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MidRobo | 27,78B | No disponible | No disponible | mitnc-1.0 (otra) | Hugging Face (78 descargas, 22 likes) |
| Qwen/Qwen3.8-27B (base) | 27,78B (derivado del mismo tamaño) | No disponible | No disponible | No disponible | Hugging Face |

No se dispone de información sobre otros modelos comparables de la misma categoría (agentes encarnados con code-as-policy) en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible.
- Riesgo de alucinación: inherente a modelos generativos de 27,78B parámetros; la model card no aporta tasas de error.
- Limitaciones de contexto o idioma: el contexto máximo no está publicado; el soporte lingüístico se limita a inglés y chino.
- Restricciones de licencia: la licencia es `mitnc-1.0` ("other"), por lo que conviene revisar el archivo LICENSE del repositorio antes de un uso comercial.
- Advertencia de producción: las etiquetas think deben gestionarse en el pipeline de inferencia; la model card indica que el entrenamiento aplica thinking dropout, por lo que el comportamiento en modo on/off puede variar según el turno.
- Dependencia del modelo base: los pesos derivan de Qwen/Qwen3.8-27B, por lo que sus términos pueden condicionar el uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/perkzzzz/MidRobo
- Página del proyecto: https://humyushi.github.io/MidRobo/
- Repositorio GitHub: https://github.com/HumyuShi/MidRobo
- Paper en arXiv: https://arxiv.org/abs/2612.43021
