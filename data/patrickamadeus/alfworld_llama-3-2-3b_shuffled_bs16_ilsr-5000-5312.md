# patrickamadeus/alfworld_Llama-3.2-3B_Shuffled_bs16_ILSR.5000.5312

## Resumen

alfworld_Llama-3.2-3B_Shuffled_bs16_ILSR.5000.5312 es un ajuste fino completo (full fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. El modelo está especializado en ALFWorld, un entorno de tareas domésticas en lenguaje natural construido sobre TextWorld, donde un agente debe navegar por una casa, localizar y manipular objetos mediante comandos textuales. No se trata de un modelo de propósito general, sino de un checkpoint de investigación orientado a agentes que resuelven tareas secuenciales de manipulación.

El nombre del repositorio codifica la receta de entrenamiento: benchmark ALFWorld, modelo base Llama-3.2-3B, variante "Shuffled", batch efectivo de 16 filas, y una etapa de entrenamiento etiquetada ILSR (expert + reflection rows) que se detuvo en el paso 5.000 de un total de 5.312. Los pesos corresponden únicamente al estado del modelo, sin el estado del optimizador, por lo que no es posible reanudar el entrenamiento tal cual.

La relevancia de esta ficha es acotada: se trata de un artefacto de investigación con cero descargas y cero likes en el momento de la consulta, sin pipeline declarado y sin información sobre idiomas soportados. Su interés reside en documentar una receta concreta de ajuste fino para agentes en ALFWorld y el resultado reportado por el autor (85,2 % de éxito en el split seen), más que en su uso como modelo de producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo |
| Parámetros totales | 3.606.752.256 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima de entrenamiento) |
| Tipos de cuantización | no disponible (solo se publican pesos safetensors en bf16) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de meta-llama/Llama-3.2-3B-Instruct, un transformer decoder-only de 3.606.752.256 parámetros, y se somete a un ajuste fino completo (no LoRA) con LlamaFactory SFT. La configuración de entrenamiento declarada es: learning rate 1e-5, schedule coseno con un 3 % de warmup por etapa, precisión bf16, optimizador paged AdamW de 8 bits, longitud máxima de 4.096 tokens y semilla 0. El batch efectivo es de 16 filas por paso, donde un paso equivale a una actualización del optimizador.

La etapa 1, etiquetada ILSR, combina dos fuentes de datos mezcladas y barajadas: 21.335 filas expertas publicadas (osunlp/early-experience, alfworld/expert_sft.jsonl) y 21.147 filas de reflexión generadas por Qwen3.8-27B-FP8 a partir de las alternativas propias del modelo base y de resultados reales, barajadas entre estados y filtradas con el propio modelo base. En total, 42.482 filas, lo que equivale a 1,88 épocas sobre el conjunto. El checkpoint publicado corresponde al paso 5.000 de un schedule de 5.312 pasos, es decir, un snapshot tomado a mitad de schedule y no el modelo final. No se documenta el uso de RLHF ni DPO; el entrenamiento es supervisado (SFT).

La innovación metodológica destacable es la incorporación de filas de reflexión generadas por un modelo mayor (Qwen3.8-27B-FP8) mezcladas con filas expertas, una técnica de destilación de razonamiento orientada a mejorar la toma de decisiones del agente en ALFWorld. No se mencionan técnicas de decodificación especulativa ni atención lineal.

## Capacidades

- Generación de texto y razonamiento secuencial orientado a agentes en entornos textuales.
- Ejecución de tareas de manipulación doméstica en ALFWorld: navegar entre habitaciones, localizar objetos, cogerlos, calentarlos, enfriarlos, limpiarlos o colocarlos en receptáculos.
- Seguimiento de instrucciones multi-paso con observaciones del entorno en cada turno.
- Formato de interacción de agente (acción-observación) heredado del ajuste sobre ALFWorld.
- Capacidades de instrucción general heredadas del modelo base Llama-3.2-3B-Instruct, aunque no se documenta su preservación tras el ajuste.
- Soporte de tool calling / function calling: no disponible de forma explícita en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponibles.
- Modo thinking explícito: no disponible.

## Casos de uso

- Investigación en agentes para ALFWorld: el modelo sirve como política de referencia para experimentos de aprendizaje por imitación y destilación de reflexión en tareas domésticas textuales, dado que su receta y su checkpoint están documentados.
- Reproducción de experimentos de SFT con LlamaFactory: la configuración declarada (lr, schedule, batch, precisión, optimizador) permite replicar el pipeline sobre el mismo dataset y comparar curvas de éxito.
- Estudio de mezcla de datos expertos y de reflexión: las 42.482 filas combinadas (21.335 expertas + 21.147 de reflexión) permiten analizar el efecto de la destilación de razonamiento en un modelo de 3B.
- Evaluación de agentes en entornos TextWorld: el modelo puede integrarse en harnesses de evaluación tipo verl-agent para medir éxito en el split seen con 128 episodios y 50 pasos.
- Línea base para comparativas de ajuste fino: al ser un checkpoint intermedio (paso 5.000 de 5.312), resulta útil para estudiar la evolución del rendimiento a lo largo del schedule.
- Docencia y experimentación con modelos pequeños: sus 3,6B parámetros permiten ejecutarlo en hardware modesto para prácticas de agentes y SFT.

## Benchmarks y rendimiento

| Benchmark | Resultado | Condiciones |
|---|---|---|
| ALFWorld (split seen) | 85,2 % de éxito | 128 episodios, seeds 1000+, 50 pasos, temperatura 0,4; pesos en la actualización 5.000 de 5.312 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 7,2 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda un mínimo de 10-12 GB para contexto moderado.
- VRAM estimada en cuantización de 8 bits: aproximadamente 4 GB de pesos; en 4 bits, alrededor de 2 GB, aunque no se publican versiones GGUF oficiales.
- GPU recomendadas: A100, H100 o L40S para inferencia en bf16 con throughput alto; RTX 4090, RTX 3090 o RTX 4080 para uso en bf16 con contexto corto.
- Cabe en GPU de consumo: sí, en tarjetas con 12 GB o más en bf16 (RTX 3060 12 GB, RTX 4070, RTX 4090) y en tarjetas de 8 GB si se cuantiza.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama previa conversión a GGUF, y transformers con PyTorch. No se publican artefactos GGUF en el repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alfworld_Llama-3.2-3B_Shuffled_bs16_ILSR.5000.5312 | 3,6B | 4.096 | ALFWorld (agentes) | llama3.2 | Hugging Face, 0 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128K | Propósito general | llama3.2 | Hugging Face, ampliamente usado |
| Qwen2.5-3B-Instruct | 3,1B | 32K | Propósito general | Apache 2.0 | Hugging Face, ampliamente usado |

La comparación con alternativas especializadas en ALFWorld no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint intermedio: los pesos corresponden al paso 5.000 de 5.312, por lo que no representan el modelo final del schedule.
- Sin estado del optimizador: no es posible reanudar el entrenamiento desde este checkpoint tal cual.
- Dominio muy restringido: el ajuste está orientado a ALFWorld; su rendimiento en tareas generales de instrucción puede haberse degradado respecto al modelo base.
- Idiomas no documentados: no se declara qué idiomas soporta tras el ajuste.
- Riesgo de alucinación: como todo modelo generativo, puede producir acciones inválidas o inexistentes en el entorno; en ALFWorld esto se traduce en fallos de episodio.
- Licencia llama3.2: impone restricciones de uso comercial y obligaciones de atribución; conviene revisar los términos completos antes de cualquier despliegue en producción.
- Cero tracción comunitaria: 0 descargas y 0 likes en el momento de la consulta, sin validación externa del resultado reportado.
- Sin pipeline declarado: no se especifica la tarea de Hugging Face, lo que complica el uso directo con `pipeline()`.
- Repositorio de 7,2 GB: incluye pesos en bf16; no se ofrecen cuantizaciones oficiales.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_Shuffled_bs16_ILSR.5000.5312
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset experto referenciado: osunlp/early-experience (alfworld/expert_sft.jsonl)
- ALFWorld (TextWorld household tasks): no disponible en la información proporcionada
- LlamaFactory: no disponible en la información proporcionada
- verl-agent: no disponible en la información proporcionada
