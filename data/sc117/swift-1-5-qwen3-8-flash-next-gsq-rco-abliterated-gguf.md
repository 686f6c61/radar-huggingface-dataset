# SC117/Swift-1.5-Qwen3.8-Flash-Next-GSQ-RCO-abliterated-GGUF

## Resumen

Swift-1.5-Qwen3.8-Flash-Next-GSQ-RCO-abliterated-GGUF es una cuantización GGUF de una variante "abliterated" (sin dirección de rechazo) del modelo Swift 1.5 de UkisAI, que a su vez es un derivado de Qwen3.8-Flash-Next orientado a la eficiencia de razonamiento. Lo publica el usuario SC117 en Hugging Face y está pensado para su uso con llama.cpp y entornos compatibles con GGUF. El modelo parte de una arquitectura de mezcla de expertos (MoE) con 176.943.899.520 parámetros totales y una ventana de contexto larga, según las etiquetas del repositorio.

La innovación principal de esta ficha no es el entrenamiento, sino el método de cuantización y modificación: se han transplantado 144 tensores a lo largo de las 48 capas del modelo mediante un intercambio a nivel de byte, sustituyendo únicamente los tensores que escriben en el flujo residual por los de una versión abliterated ya existente. Según la model card, cada valor y escala GSQ se mantiene intacto, el tamaño del archivo varía menos del 0,2 % y se conserva la eficiencia de razonamiento de Swift 1.5 (un 34,8 % por debajo del modelo base en tokens de pensamiento).

El resultado es un modelo orientado a generación de texto y razonamiento, con capacidades de imagen-texto según el pipeline declarado, disponible en cuatro niveles de cuantización (Q2_0, IQ2_XS, IQ3_XXS e IQ3_S) que ocupan entre 61,9 GB y 77,8 GB. Su licencia es la Swift Open License 1.0, de tipo "other", y los idiomas declarados son inglés y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), transformer; derivada de Qwen3.8-Flash-Next |
| Parametros totales | 176.943.899.520 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (etiquetado como long-context) |
| Tipos de cuantizacion | Q2_0, IQ2_XS, IQ3_XXS, IQ3_S (GSQ learned quantization) |
| Idiomas soportados | en, zh |
| Licencia | swift-open-license-1.0 (other) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo subyacente es una mezcla de expertos basada en Qwen3.8-Flash-Next, con 48 capas y aproximadamente 177.000 millones de parámetros totales. Sobre esa base, UkisAI aplicó un post-entrenamiento orientado a la eficiencia de razonamiento (anti-overthinking) que reduce el número de tokens de pensamiento en tareas de código en torno al 52 % respecto al modelo original, y una asignación de presupuesto de razonamiento denominada RCO. La cuantización GSQ aprende valores y escalas por tensor en lugar de aplicar un esquema fijo.

La contribución de SC117 consiste en un transplante de tensores a nivel de byte: se sustituyen 144 tensores (los que escriben en el flujo residual) por los correspondientes de una versión abliterated ya publicada, capa por capa, dejando intactos el resto de tensores cuantizados y sus escalas. Cada tensor resultante se verifica con blake2b. No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de texto conversacional y razonamiento multi-paso, con etiquetas think y modo de razonamiento eficiente en tokens.
- Generación y análisis de código, con reducción del número de tokens de pensamiento en benchmarks de programación.
- Procesamiento de imagen y texto (pipeline image-text-to-text declarado).
- Soporte de contexto largo, según las etiquetas del repositorio.
- Capacidades multilingües limitadas a inglés y chino.
- Modelo "uncensored" / abliterated: se ha eliminado la dirección de rechazo, orientado a red-teaming y usos sin filtros de rechazo.
- Compatibilidad con endpoints y con llama.cpp.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.

## Casos de uso

- Red-teaming y evaluación de seguridad: el modelo permite generar respuestas sin la dirección de rechazo habitual, lo que lo hace útil para probar la robustez de filtros y clasificadores de contenido en pipelines de moderación.
- Investigación sobre alineación y abliteration: sirve para estudiar cómo el transplante de tensores en el flujo residual afecta al comportamiento del modelo sin alterar la cuantización, comparando con el modelo base.
- Razonamiento eficiente en producción: al conservar la reducción de tokens de pensamiento de Swift 1.5, es adecuado para tareas de razonamiento donde el coste por token importa, como clasificación compleja o resolución de problemas con presupuesto limitado.
- Asistencia de código en local: con cuantizaciones IQ3 y contexto largo, puede desplegarse en estaciones de trabajo con llama.cpp para autocompletado y revisión de código sin depender de la nube.
- Procesamiento de documentos largos en inglés o chino: la ventana de contexto larga y el pipeline image-text-to-text permiten extraer información de documentos e imágenes en flujos de digitalización.
- Experimentación con cuantización GSQ: el repositorio documenta el método de transplante y verificación por tensor, por lo que es útil como referencia para quienes investigan técnicas de cuantización aprendida y modificación de pesos GGUF.
- Despliegue en entornos con recursos limitados: la variante Q2_0 de 61,9 GB permite ejecutar un MoE de 177.000 millones de parámetros en hardware de gama alta para consumo, algo inviable con los pesos completos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente indica que la eficiencia de razonamiento se mantiene un 34,8 % por debajo del modelo base y que el tamaño de archivo varía menos del 0,2 % respecto al upstream, sin cifras de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 61,9 GB (Q2_0) y 77,8 GB (IQ3_S) solo para los pesos; hay que añadir la caché KV, que con contexto largo puede ser considerable.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU para las cuantizaciones mayores; una RTX 4090 de 24 GB no es suficiente para los pesos completos.
- Cabe en GPU de consumo: no de forma directa; requeriría descarga parcial a CPU o memoria unificada en sistemas como Apple Silicon con 96 GB o más.
- Opciones de despliegue: llama.cpp y entornos compatibles con GGUF; vLLM, TGI y Ollama no están confirmados en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Swift-1.5-Qwen3.8-Flash-Next-GSQ-RCO-abliterated (este) | 176,9 B (MoE) | no disponible (long-context) | swift-open-license-1.0 | GGUF | Abliterated, razonamiento eficiente |
| ukisai/Swift-1.5-Qwen3.8-Flash-Next-GSQ-RCO-GGUF | 176,9 B (MoE) | no disponible | swift-open-license-1.0 | GGUF | Upstream sin abliteration |
| ukisai/Swift-Qwen3.8-Flash-Next | 176,9 B (MoE) | no disponible | no disponible | no disponible | Base de UkisAI |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | no disponible | Modelo original de Qwen |

## Limitaciones y advertencias

- Al ser un modelo abliterated, se ha eliminado la dirección de rechazo; puede producir contenido sensible o inapropiado sin filtros, lo que exige moderación externa en producción.
- Riesgo de alucinación inherente a los modelos de lenguaje de gran tamaño; no se han publicado evaluaciones de fidelidad en la información disponible.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está documentado.
- La licencia swift-open-license-1.0 es de tipo "other"; es necesario revisar el texto completo antes de cualquier uso comercial.
- El transplante de tensores puede introducir degradaciones no documentadas en tareas distintas del razonamiento y el código.
- No se dispone de parámetros activos, longitud exacta de contexto ni datos de benchmarks, lo que dificulta la planificación de capacidad.
- El tamaño del repositorio (307,1 GB) y de cada cuantización exige hardware de gama alta y almacenamiento considerable.

## Enlaces

- Hugging Face: https://huggingface.co/SC117/Swift-1.5-Qwen3.8-Flash-Next-GSQ-RCO-abliterated-GGUF
- Modelo base (upstream): https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-Flash-Next-GSQ-RCO-GGUF
- Modelo base declarado: https://huggingface.co/ukisai/Swift-Qwen3.8-Flash-Next
- Licencia: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-Flash-Next-GSQ-RCO-GGUF/blob/main/LICENSE
- README en chino: https://huggingface.co/SC117/Swift-1.5-Qwen3.8-Flash-Next-GSQ-RCO-abliterated-GGUF/blob/main/README.zh-CN.md
