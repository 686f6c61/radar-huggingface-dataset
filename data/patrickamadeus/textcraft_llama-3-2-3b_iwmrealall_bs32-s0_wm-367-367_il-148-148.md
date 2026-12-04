# patrickamadeus/textcraft_Llama-3.2-3B_IWMrealall_bs32-s0_WM.367.367_IL.148.148

## Resumen

El modelo `textcraft_Llama-3.2-3B_IWMrealall_bs32-s0_WM.367.367_IL.148.148` es un ajuste fino (fine-tune) del modelo base `meta-llama/Llama-3.2-3B-Instruct` de Meta, publicado por el usuario de Hugging Face `patrickamadeus`. Se trata de un checkpoint intermedio o final de un proceso de entrenamiento, concretamente los pesos correspondientes al paso 148 de un schedule de 148 pasos, sin incluir el estado del optimizador. El nombre del repositorio sugiere un entrenamiento orientado a tareas de "textcraft" (posiblemente generación creativa o manipulación de texto) con un batch size de 32 y una semilla (seed) 0.

El modelo conserva la arquitectura y el tamaño del Llama 3.2 3B Instruct original: un transformer decoder-only de aproximadamente 3.600 millones de parámetros, con una ventana de contexto de 128.000 tokens (según las especificaciones oficiales de Llama 3.2). Al estar basado en la versión Instruct, hereda las capacidades de instrucción, diálogo y uso de herramientas del modelo original, aunque el ajuste fino específico puede haber modificado su comportamiento en dominios concretos.

La relevancia de este modelo es limitada y experimental: cuenta con cero descargas y cero "likes" en el momento de la consulta, y la model card es extremadamente escueta, sin información sobre datos de entrenamiento, hiperparámetros detallados ni evaluación. Está pensado para investigadores que quieran reproducir o analizar el efecto de un ajuste fino corto (148 pasos) sobre Llama 3.2 3B Instruct, más que para uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128.000 tokens (heredada de Llama 3.2 3B Instruct; no confirmada en la model card) |
| Tipos de cuantizacion | No disponible (solo se publican pesos en safetensors; se pueden aplicar cuantizaciones estándar como GGUF, AWQ, GPTQ, pero no están publicadas) |
| Idiomas soportados | No disponibles (se heredan los de Llama 3.2: principalmente inglés, con soporte oficial para alemán, francés, italiano, portugués, hindi, español y tailandés) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct: un transformer decoder-only con normalización RMSNorm, activación SwiGLU, atención con RoPE (Rotary Position Embeddings) y grouped-query attention (GQA). El modelo original fue entrenado por Meta con una combinación de datos públicos, datos sintéticos y datos anotados por humanos, seguido de un proceso de alineación con RLHF (rejection sampling, DPO y SFT). No se dispone de información sobre la composición exacta del dataset de Llama 3.2 3B en la información proporcionada.

En cuanto al ajuste fino específico de este repositorio, la model card indica únicamente que se trata de los pesos en el paso 148 de un schedule de 148 pasos, con un batch size de 32 y semilla 0. No se especifica la tasa de aprendizaje, la composición del dataset de ajuste fino, ni si se utilizó RLHF, DPO o simple SFT. El nombre "textcraft" sugiere un entrenamiento orientado a tareas de generación o edición de texto, pero no hay documentación que lo confirme. Tampoco se indica si se congelaron capas o se entrenó el modelo completo; el tamaño del repo (7,2 GB) es coherente con pesos completos en fp16/bf16.

## Capacidades

- Generación de texto y razonamiento: hereda las capacidades del Llama 3.2 3B Instruct, incluyendo respuesta a instrucciones, resumen, traducción y razonamiento de sentido común.
- Generación de código: el modelo base tiene capacidad para generar y explicar código en lenguajes populares, aunque con limitaciones propias de un modelo de 3B.
- Matemáticas básicas: resolución de problemas aritméticos y algebraicos sencillos, con precisión limitada en problemas complejos.
- Tool calling / function calling: Llama 3.2 3B Instruct soporta llamadas a herramientas mediante formato de plantilla oficial; se desconoce si el ajuste fino preserva esta capacidad.
- Agentes y razonamiento multi-paso: capacidad limitada por el tamaño del modelo; puede encadenar pasos simples pero no es fiable en tareas agénticas complejas.
- Multilingüismo: soporte oficial para ocho idiomas (inglés, alemán, francés, italiano, portugués, hindi, español, tailandés), con calidad variable.
- Capacidades especiales: no se documentan modos de "thinking", visión ni audio en este ajuste fino. No se confirma que el ajuste fino añada capacidades nuevas.

## Casos de uso

- Investigación sobre ajuste fino: el modelo sirve como caso de estudio para analizar el efecto de 148 pasos de entrenamiento con batch size 32 sobre Llama 3.2 3B Instruct, comparando los pesos resultantes con el checkpoint original.
- Generación de texto creativo controlado: si el ajuste "textcraft" está orientado a manipulación de texto, podría emplearse para tareas de reescritura, parafraseo o generación de variantes estilísticas, aunque sin evaluación publicada no hay garantía de calidad.
- Prototipado rápido en local: al ser un modelo de 3B, se puede ejecutar en una GPU de consumo (por ejemplo, RTX 3060 de 12 GB en fp16, o RTX 4090 en cuantización de 8 bits) para experimentar con prompts y comparar comportamientos.
- Educación e investigación académica: útil para estudiar cómo afecta un ajuste fino corto a las capacidades de instrucción, sin necesidad de grandes recursos de cómputo.
- Generación de código en entornos de bajo riesgo: para autocompletar fragmentos de código o generar scripts sencillos en un entorno de desarrollo local, asumiendo las limitaciones de un modelo de 3B.
- Análisis de sesgos y alineación: al ser un checkpoint intermedio, permite estudiar cómo evoluciona el comportamiento del modelo a lo largo del entrenamiento (aunque solo se publica el paso 148).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de evaluación (MMLU, HumanEval, GSM8K, etc.) ni comparaciones con el modelo base. No se dispone de datos de latencia ni throughput medidos para este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 7,2 GB solo para los pesos, más overhead de activaciones y caché KV; se recomiendan al menos 10-12 GB de VRAM para contexto corto y 16 GB o más para contextos largos.
- VRAM estimada en cuantización de 8 bits: alrededor de 4 GB para pesos, más overhead; cabe en GPUs de 8 GB.
- VRAM estimada en cuantización de 4 bits (GGUF Q4_K_M): alrededor de 2,5 GB para pesos; cabe en GPUs de 6 GB o incluso en CPU con llama.cpp.
- GPU recomendadas: NVIDIA RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 24 GB para fp16; A100 40 GB o H100 para despliegues con contexto largo y batch grande.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB (fp16 con contexto moderado) y en GPUs de 8 GB con cuantización de 8 bits o 4 bits.
- Opciones de despliegue: vLLM, TGI (Text Generation Inference), llama.cpp, Ollama, Transformers con accelerate. Al ser safetensors, requiere conversión a GGUF para llama.cpp/Ollama.
- Latencia y throughput estimados: no disponibles. Como referencia orientativa para un modelo de 3B en fp16 sobre RTX 4090, se pueden esperar decenas de tokens por segundo, pero no hay medición publicada para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `patrickamadeus/textcraft_Llama-3.2-3B_IWMrealall_bs32-s0_WM.367.367_IL.148.148` | 3,6 B | 128k (heredado) | llama3.2 | Hugging Face (0 descargas) | Checkpoint de ajuste fino sin evaluación publicada |
| `meta-llama/Llama-3.2-3B-Instruct` | 3,2 B | 128k | llama3.2 | Hugging Face (oficial) | Modelo base, con evaluación oficial y alineación RLHF |
| `Qwen/Qwen2.5-3B-Instruct` | 3,1 B | 32k | Apache 2.0 | Hugging Face | Alternativa con licencia permisiva y buen rendimiento en código |
| `google/gemma-2-2b-it` | 2,6 B | 8k | Gemma | Hugging Face | Modelo más pequeño, contexto más corto, licencia con restricciones |

No se dispone de datos de rendimiento comparativo para el modelo objeto de esta ficha, por lo que la comparación se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- Sesgos conocidos: hereda los sesgos de Llama 3.2 3B Instruct, que pueden incluir sesgos de género, raza, religión y orientación política presentes en los datos de entrenamiento de Meta. No se ha realizado una evaluación de sesgos específica para este ajuste fino.
- Riesgo de alucinación: alto, especialmente en tareas de razonamiento complejo, datos factuales y matemáticas, dado el tamaño reducido del modelo (3B) y la falta de evaluación del ajuste fino.
- Limitaciones de contexto e idioma: aunque el modelo base soporta 128k tokens, no se confirma que el ajuste fino preserve esta capacidad; el rendimiento multilingüe puede degradarse respecto al original, especialmente en idiomas distintos del inglés.
- Restricciones de licencia: la licencia llama3.2 impone condiciones de uso comercial (límite de 700 millones de usuarios mensuales para productos comerciales, obligación de atribución "Built with Llama", restricciones de uso aceptable). Es necesario revisar los términos completos antes de un uso en producción.
- Caveats para producción: el modelo tiene cero descargas y ninguna validación comunitaria; no hay garantía de calidad, estabilidad ni reproducibilidad. La model card no documenta hiperparámetros, dataset ni evaluación, lo que impide auditar el ajuste. No se recomienda su uso en producción sin una evaluación exhaustiva previa.
- Checkpoint intermedio: al ser el paso 148 de 148, podría ser el estado final del entrenamiento, pero no se especifica si hubo early stopping o si el schedule se completó. La ausencia del estado del optimizador impide reanudar el entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/textcraft_Llama-3.2-3B_IWMrealall_bs32-s0_WM.367.367_IL.148.148
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- Documentación de Llama 3.2 (Meta): https://ai.meta.com/blog/llama-3-2-connect-2024-vision-edge-mobile-devices/
