# ponzles/Qwen4-35B-A3B-hermes-adapted-xhigh-Q6_K_XL-GGUF

## Resumen

Qwen4-35B-A3B-hermes-adapted-xhigh-Q6_K_XL-GGUF es una cuantización GGUF en formato Q6_K_XL del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario ponzles. Se trata de un modelo de arquitectura Mixture of Experts (MoE) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, adaptado mediante técnicas de reinforcement learning (GRPO y async-GRPO) y un "harness adapter" orientado a eficiencia de tokens y uso agéntico.

El modelo está pensado para ejecutarse en llama.cpp y LM Studio, lo que facilita su despliegue local en hardware de consumo o servidores modestos. La cuantización Q6_K_XL reduce el peso del repositorio a unos 30,5 GB, manteniendo una precisión cercana a la de los pesos originales en bf16. La licencia Apache 2.0 permite uso comercial sin restricciones significativas.

Su relevancia actual radica en combinar un modelo MoE de razonamiento y agentes con una cuantización de alta calidad y un formato ampliamente soportado, lo que lo hace accesible para desarrolladores que necesitan capacidades de razonamiento multi-paso sin requerir infraestructura de GPU de datacenter.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer |
| Parámetros totales | 35B (según nombre del modelo) |
| Parámetros activos | 3B (según nombre del modelo, notación A3B) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q6_K_XL (GGUF) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |
| Tamaño del repositorio | 30,5 GB |
| Modelo base | Qwen/Qwen4-35B-A3B |
| Relación con modelo base | Merge |

## Arquitectura y entrenamiento

El modelo se basa en Qwen4-35B-A3B, un transformer con arquitectura Mixture of Experts que activa aproximadamente 3.000 millones de parámetros de un total de 35.000 millones por token procesado. Esta configuración permite un rendimiento cercano al de un modelo denso de mayor tamaño con un coste computacional de inferencia mucho menor.

Según las etiquetas de la model card, el modelo ha sido adaptado mediante técnicas de reinforcement learning, específicamente GRPO (Group Relative Policy Optimization) y async-GRPO, junto con un "harness adapter" orientado a eficiencia de tokens y uso agéntico. También se menciona el término "xhigh" en el nombre, que sugiere un nivel de esfuerzo de razonamiento elevado, aunque no se detallan los datos de entrenamiento, el número de tokens utilizados ni la composición del dataset. No se dispone de información sobre si hubo fases de SFT, DPO o RLHF adicionales más allá de las etiquetas citadas.

## Capacidades

- Generación de texto con razonamiento multi-paso, indicado por las etiquetas "reasoning" y "agent".
- Soporte para uso agéntico y adaptación a harness de agentes ("harness-adapter").
- Eficiencia de tokens optimizada ("token-efficiency"), orientada a reducir el consumo de tokens en tareas de razonamiento.
- Capacidades de razonamiento reforzadas mediante RL (GRPO y async-GRPO).
- Ejecución local mediante llama.cpp y LM Studio.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible explícitamente en la información.
- Capacidades de visión o audio: no disponibles.
- Modo de pensamiento (thinking mode): no confirmado explícitamente; las etiquetas "reasoning" y "xhigh" sugieren razonamiento extendido, pero no se detalla.

## Casos de uso

- Asistentes de razonamiento local: el modelo puede ejecutarse en llama.cpp o LM Studio para tareas de razonamiento multi-paso en entornos sin conexión o con requisitos de privacidad, aprovechando su arquitectura MoE para mantener latencia baja con solo 3B parámetros activos.
- Agentes autónomos con eficiencia de tokens: gracias a su adaptación "harness-adapter" y "token-efficiency", es adecuado para pipelines de agentes que necesitan reducir el coste por tarea en llamadas a APIs o en ejecución local.
- Generación de código asistida: el modelo puede integrarse en editores o pipelines de CI/CD para sugerencias de código y revisión automatizada, aunque no se confirma soporte explícito de tool calling.
- Automatización de tareas de análisis y resumen: con su capacidad de razonamiento, puede procesar documentos y generar resúmenes estructurados en entornos locales.
- Prototipado de aplicaciones de IA generativa: al estar en formato GGUF y con licencia Apache 2.0, es adecuado para pruebas de concepto y desarrollo rápido sin costes de licencia.
- Despliegue en hardware de consumo: la cuantización Q6_K_XL permite ejecutar el modelo en GPUs de consumo con suficiente VRAM, facilitando la experimentación en estaciones de trabajo locales.
- Investigación en RL y adaptación de modelos: el modelo sirve como referencia para estudiar el efecto de GRPO y async-GRPO en modelos MoE de razonamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con cuantización Q6_K_XL y un tamaño de repositorio de 30,5 GB, se estima un requisito de VRAM de aproximadamente 32-36 GB para cargar el modelo completo en GPU, aunque no se dispone de datos oficiales.
- GPU recomendadas: no disponibles en la información proporcionada. Por el tamaño, serían necesarias GPUs con al menos 32 GB de VRAM (por ejemplo, A100 40GB, RTX A6000, o configuraciones multi-GPU).
- Cabe en GPU de consumo: no cabe en GPUs de consumo típicas (RTX 4090 con 24 GB) en una sola unidad con esta cuantización; requeriría offloading a RAM o cuantizaciones más agresivas no disponibles en este repositorio.
- Opciones de despliegue: llama.cpp y LM Studio (según las etiquetas). No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información suficiente para comparar con modelos similares en la información proporcionada. El modelo base Qwen/Qwen4-35B-A3B sería el comparable más directo, pero no se han facilitado datos de rendimiento ni especificaciones detalladas de ese modelo base en esta ficha.

| Modelo | Parámetros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Qwen4-35B-A3B-hermes-adapted-xhigh-Q6_K_XL-GGUF | 35B totales / 3B activos | No disponible | Apache 2.0 | GGUF (Q6_K_XL) |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no se han publicado evaluaciones específicas; como todo modelo generativo, existe riesgo de alucinación, especialmente en tareas de razonamiento prolongado.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están documentados en la información disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución, siempre que se mantenga el aviso de licencia y atribución.
- Caveats para producción: la cuantización Q6_K_XL puede introducir pequeñas pérdidas de precisión respecto a los pesos originales; no se han publicado evaluaciones comparativas. El modelo es una adaptación comunitaria (no oficial de Qwen) y no cuenta con validación extensa. El tamaño del repositorio (30,5 GB) requiere hardware con VRAM significativa o estrategias de offloading.
- No se dispone de información sobre el proceso de entrenamiento detallado, lo que dificulta evaluar la reproducibilidad y la calidad de la adaptación.

## Enlaces

- Hugging Face: https://huggingface.co/ponzles/Qwen4-35B-A3B-hermes-adapted-xhigh-Q6_K_XL-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
