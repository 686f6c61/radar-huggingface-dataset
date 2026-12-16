# ronke21/rlcl-Qwen2.5-7B-Instruct-asdiv-s123

## Resumen

`rlcl-Qwen2.5-7B-Instruct-asdiv-s123` es un modelo de lenguaje de 7.615 millones de parámetros derivado de Qwen2.5-7B-Instruct, publicado por el usuario ronke21 en Hugging Face. Se trata de un ajuste fino mediante LoRA ya fusionado en los pesos (`lora-merged`), orientado a experimentos de *reinforcement learning* con olvido controlado (*continual learning* / *forgetting*), según indican las etiquetas del repositorio (`rlcl`, `forgetting`).

El modelo mantiene la arquitectura Qwen2 de su base y se distribuye en formato `safetensors` bajo la librería `transformers`, con soporte para `text-generation-inference` y endpoints compatibles. El repositorio ocupa 15,2 GB y el acceso está restringido (gated), por lo que es necesario aceptar las condiciones en Hugging Face antes de descargarlo.

Su relevancia es limitada y de carácter experimental: no cuenta con descargas ni *likes*, no publica licencia ni idiomas declarados, y no hay información sobre datos de entrenamiento, benchmarks o configuración de cuantización. Debe tratarse como un artefacto de investigación reproducible más que como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen2, decoder-only) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (la base Qwen2.5-7B-Instruct soporta hasta 131.072 tokens, pero este fine-tune no lo declara) |
| Tipos de cuantizacion | No disponible (solo pesos safetensors en el repositorio) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen2.5-7B-Instruct |
| Tamano del repositorio | 15,2 GB |
| Libreria / runtime | transformers, text-generation-inference, endpoints compatibles |
| Acceso | Restringido (gated) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-7B-Instruct, un transformer decoder-only denso de 7.615 millones de parámetros con atención completa y RoPE. Sobre esa base se ha aplicado un ajuste fino con LoRA que posteriormente se ha fusionado en los pesos (`lora-merged`), de modo que la inferencia no requiere adaptadores adicionales.

Las etiquetas `rlcl` y `forgetting` sugieren un entrenamiento de tipo *reinforcement learning* orientado a estudiar el olvido catastrófico o la retención de capacidades durante el ajuste continuo. El sufijo `asdiv-s123` apunta a un experimento sobre el conjunto ASDiv (aritmética de problemas verbales) con una semilla concreta (123). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni hiperparámetros del LoRA.

## Capacidades

- Generación de texto conversacional en formato instruct, heredada de Qwen2.5-7B-Instruct.
- Razonamiento y resolución de problemas matemáticos verbales, presumiblemente reforzados por el ajuste sobre ASDiv.
- Soporte de tool calling y function calling: no confirmado en este fine-tune; la base Qwen2.5-7B-Instruct lo soporta, pero el ajuste podría degradarlo.
- Capacidades de agente y razonamiento multi-paso: no confirmadas tras el ajuste.
- Multilingüismo: no disponible; la base soporta más de 29 idiomas, pero este modelo no declara idiomas.
- Modo *thinking*: no disponible.
- Visión y audio: no soportados (modelo exclusivamente de texto).

## Casos de uso

- Investigación sobre olvido catastrófico: el modelo sirve como punto de comparación frente a Qwen2.5-7B-Instruct para medir cuánto se degradan capacidades generales tras un ajuste LoRA específico en tareas aritméticas.
- Reproducción de experimentos de RL continual: con la semilla `s123` y el dataset ASDiv identificables, permite replicar resultados de retención y transferencia.
- Evaluación de técnicas de fusión de adaptadores: al estar el LoRA fusionado, se puede comparar el efecto de la fusión frente al adaptador sin fusionar en la misma tarea.
- Banco de pruebas de robustez matemática: útil para analizar si el ajuste mejora el rendimiento en problemas verbales aritméticos a costa de otras habilidades.
- Estudio de degradación de tool calling: permite cuantificar si el ajuste rompe el soporte de llamadas a funciones de la base.
- Docencia y formación en ajuste fino: ejemplo práctico y pequeño (15,2 GB) para ilustrar pipelines LoRA + merge + evaluación en modelos de 7B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en fp16/bf16: aproximadamente 15,2 GB solo para pesos, más memoria para KV cache y activaciones; en la práctica se recomienda entre 18 y 24 GB.
- En cuantización de 8 bits: alrededor de 8 GB de pesos, con picos de 10-12 GB.
- En cuantización de 4 bits (si se genera con herramientas externas como llama.cpp o bitsandbytes): alrededor de 4-5 GB de pesos, con picos de 6-8 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S o A6000 para inferencia en fp16 con contexto largo; RTX 4090 (24 GB) suficiente para fp16 con contexto moderado.
- GPU de consumo: cabe en RTX 4090, RTX 3090 y, en cuantización de 4 bits, en GPUs de 8-12 GB como RTX 4070 o RTX 3060 12 GB.
- Opciones de despliegue: `transformers`, `text-generation-inference` (TGI), endpoints compatibles de Hugging Face; vLLM, llama.cpp u Ollama requerirían conversión previa a sus formatos, no incluida en el repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rlcl-Qwen2.5-7B-Instruct-asdiv-s123 | 7,6 B | No disponible (base: 131.072) | No publicado | No disponible | Gated, 0 descargas |
| Qwen/Qwen2.5-7B-Instruct | 7,6 B | 131.072 tokens | Publicado por Qwen (MMLU, HumanEval, GSM8K, etc.) | Apache 2.0 (según ficha de Qwen) | Abierto, muy usado |
| Meta-Llama-3.1-8B-Instruct | 8,0 B | 131.072 tokens | Publicado por Meta | Llama 3.1 Community License | Abierto con registro |
| Mistral-7B-Instruct-v0.3 | 7,2 B | 32.768 tokens | Publicado por Mistral | Apache 2.0 | Abierto |

La comparativa directa con alternativas de la misma categoría no está disponible en la información proporcionada; los datos de los modelos de referencia proceden de sus fichas públicas y se incluyen solo como orientación.

## Limitaciones y advertencias

- Licencia no disponible: no se puede asumir uso comercial sin consultar al autor.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que dificulta la reproducibilidad y la integración en pipelines automáticos.
- Sin benchmarks publicados: no hay evidencia cuantitativa de que el ajuste mejore ASDiv ni de cuánto degrada otras capacidades.
- Riesgo de olvido catastrófico: el propio etiquetado (`forgetting`) indica que el ajuste puede haber erosionado habilidades generales de la base.
- Idiomas no declarados: no se garantiza el multilingüismo de Qwen2.5-7B-Instruct tras el ajuste.
- Tool calling y modo agente no verificados: pueden haberse degradado con el LoRA.
- Sesgos: no hay información sobre evaluación de sesgos; hereda los de Qwen2.5-7B-Instruct y los del dataset ASDiv.
- Riesgo de alucinación: no evaluado; los modelos de 7B ajustados en tareas estrechas suelen generalizar peor fuera de dominio.
- Sin cuantizaciones oficiales: usar el modelo en 4 u 8 bits requiere generarlas externamente y validar su calidad.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso comunitario ni de mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/ronke21/rlcl-Qwen2.5-7B-Instruct-asdiv-s123
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
