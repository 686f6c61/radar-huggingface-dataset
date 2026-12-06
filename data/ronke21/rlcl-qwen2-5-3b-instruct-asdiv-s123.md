# ronke21/rlcl-Qwen2.5-3B-Instruct-asdiv-s123

## Resumen

El modelo `rlcl-Qwen2.5-3B-Instruct-asdiv-s123` es un ajuste fino (fine-tune) del modelo Qwen2.5-3B-Instruct, publicado por el usuario ronke21 en Hugging Face. Se trata de un modelo de generación de texto con arquitectura transformer densa de 3.085.938.688 parámetros, derivado directamente del Qwen2.5-3B-Instruct de Alibaba. El sufijo del nombre y la etiqueta `rlcl` apuntan a un experimento de investigación sobre olvido catastrófico (catastrophic forgetting) mediante técnicas de regularización tipo RLCL, con los pesos LoRA ya fusionados en el modelo base (`lora-merged`).

El modelo mantiene el formato conversacional del Qwen2.5-Instruct original, lo que lo hace utilizable con plantillas de chat estándar de la familia Qwen2.5. El repositorio ocupa 6,2 GB y está publicado en formato safetensors, con soporte para transformers y text-generation-inference. El acceso está restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargarlo.

La relevancia de esta ficha es doble: por un lado, documenta un checkpoint de investigación de bajo perfil (88 descargas, 0 likes) que conviene tratar con cautela en producción; por otro, sirve como referencia del ecosistema de fine-tunes derivados de Qwen2.5-3B-Instruct, un modelo base muy popular por su equilibrio entre tamaño y capacidades. No se dispone de información publicada sobre licencia, idiomas soportados ni benchmarks específicos de este checkpoint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen2), decoder-only |
| Parametros totales | 3.085.938.688 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el base Qwen2.5-3B-Instruct soporta 32.768 tokens, heredable salvo modificacion) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada; al ser safetensors en FP16/BF16, admite cuantizacion posterior con herramientas estandar (GGUF, AWQ, GPTQ) |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen2.5-3B-Instruct |
| Tecnica de ajuste | LoRA fusionado (`lora-merged`), tag `rlcl`, tag `forgetting` |
| Acceso | Restringido (gated) |
| Tamano del repositorio | 6,2 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Qwen2.5-3B-Instruct: un transformer decoder-only denso con atención por ventana deslizante combinada con atención completa, normalización RMSNorm y activación SwiGLU, en la línea de la familia Qwen2. El checkpoint aquí documentado no modifica la arquitectura; los pesos resultan de fusionar los adaptadores LoRA entrenados sobre el modelo base en los pesos originales, de ahí la etiqueta `lora-merged`.

El entrenamiento se enmarca en la etiqueta `rlcl` y `forgetting`, lo que sugiere un experimento orientado a mitigar el olvido catastrófico durante el ajuste fino, probablemente mediante regularización de la representación o del gradiente (RLCL podría corresponder a una variante de regularización contrastiva o de capas). No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF o DPO adicionales más allá de las ya presentes en el modelo base. El sufijo `asdiv-s123` podría indicar un experimento con el dataset ASDiv (problemas aritméticos de enunciado) y una semilla 123, pero esta interpretación no está confirmada por la información disponible.

## Capacidades

- Generación de texto conversacional multi-turno, heredada de Qwen2.5-3B-Instruct.
- Razonamiento aritmético y resolución de problemas de enunciado (posible foco del ajuste, si el sufijo `asdiv` lo confirma, aunque no verificado).
- Generación de código y matemáticas a nivel de modelo de 3B.
- Soporte de tool calling / function calling heredado del formato de chat Qwen2.5.
- Capacidades multilingües del modelo base (no verificadas en este checkpoint).
- Modo conversacional con plantilla de chat estándar de Qwen.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido (thinking mode).

## Casos de uso

- Investigación sobre olvido catastrófico: el checkpoint sirve como referencia para reproducir y comparar experimentos de ajuste fino con regularización RLCL frente al Qwen2.5-3B-Instruct original.
- Evaluación de fine-tunes derivados de Qwen2.5-3B: útil como caso de estudio para medir la degradación o preservación de capacidades tras fusionar LoRA.
- Prototipado de asistentes conversacionales ligeros: con 3B parámetros puede desplegarse en una sola GPU consumer para pruebas de diálogo multi-turno.
- Razonamiento aritmético de enunciado: si el ajuste está orientado a ASDiv, puede emplearse en pipelines de resolución de problemas matemáticos de nivel escolar, siempre con validación humana.
- Generación de código en entornos con recursos limitados: adecuado para autocompletado o asistencia en IDE donde un modelo de 3B cabe en VRAM modesta.
- Base para experimentos de cuantización: al estar en safetensors, permite generar versiones GGUF/AWQ/GPTQ y comparar degradación en tareas específicas.
- Docencia y divulgación: ejemplo práctico de cómo se publica un fine-tune fusionado con LoRA y acceso restringido en Hugging Face.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 6,2 GB solo para pesos, más overhead de activaciones y KV cache (estimación típica de 8-10 GB en total para contexto moderado).
- VRAM estimada en cuantización de 8 bits: en torno a 3,5-4 GB.
- VRAM estimada en cuantización de 4 bits (GGUF Q4): en torno a 2-2,5 GB.
- GPU recomendadas: A100, H100, L40S para producción; RTX 4090, RTX 3090, RTX 4080 para desarrollo.
- Cabe en GPU consumer: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores, especialmente con cuantización.
- Opciones de despliegue: transformers, text-generation-inference (soportado según tags), vLLM, llama.cpp/Ollama tras conversión a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| rlcl-Qwen2.5-3B-Instruct-asdiv-s123 | 3,09B | No disponible | No disponible | Gated | Fine-tune de investigación con LoRA fusionado |
| Qwen/Qwen2.5-3B-Instruct | 3,09B | 32.768 tokens | Apache 2.0 (modelo base) | Publico | Modelo base original, referencia de calidad |
| Llama-3.2-3B-Instruct | 3,21B | 128.000 tokens | Llama 3.2 Community License | Gated | Alternativa de Meta, contexto mucho mayor |
| Phi-3.5-mini-instruct | 3,8B | 128.000 tokens | MIT | Publico | Alternativa de Microsoft, licencia permisiva |

La comparativa se basa en datos públicos de los modelos alternativos; los datos del checkpoint documentado se limitan a los parámetros y el formato. No se dispone de benchmarks que permitan comparar rendimiento real entre ellos.

## Limitaciones y advertencias

- No se dispone de información sobre licencia: no se puede garantizar uso comercial sin verificar las condiciones del modelo base (Qwen2.5-3B-Instruct es Apache 2.0, pero el fine-tune podría añadir restricciones no documentadas).
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que puede limitar la reproducibilidad y la automatización en pipelines.
- Modelo de investigación con muy baja adopción (88 descargas, 0 likes): no hay evidencia comunitaria de calidad ni de estabilidad.
- Riesgo de olvido catastrófico: el propio tag `forgetting` indica que el ajuste puede haber degradado capacidades del modelo base; conviene evaluar antes de usar en producción.
- Riesgo de alucinación inherente a modelos de 3B, especialmente en tareas de razonamiento complejo.
- Idiomas soportados no documentados: no se garantiza un rendimiento multilingüe más allá del modelo base.
- Longitud de contexto no confirmada para este checkpoint: no asumir los 32.768 tokens del base sin verificación empírica.
- Sin benchmarks publicados: no hay métricas objetivas que respalden su uso en tareas específicas.
- Fecha de creación inusual (2026) en los metadatos: conviene verificar la integridad del repositorio antes de confiar en él.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ronke21/rlcl-Qwen2.5-3B-Instruct-asdiv-s123
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Repositorio de Qwen2.5 en GitHub: https://github.com/QwenLM/Qwen2.5
- Paper de Qwen2.5: https://arxiv.org/abs/2412.15115
- Dataset ASDiv (referencia): https://huggingface.co/datasets/MU-NLPC/Calc-asdiv_a
