# Xylolabs/Qwen3.5-4B-Base-MLX-6bit

## Resumen

Qwen3.5-4B-Base-MLX-6bit es una cuantización a 6 bits del modelo base Qwen/Qwen3.5-4B-Base, publicada por Xylolabs y optimizada para el framework MLX de Apple Silicon. El modelo original, desarrollado por el equipo Qwen de Alibaba, es un modelo de lenguaje causal de 4.205.751.296 parámetros (4B) que combina una arquitectura híbrida de atención lineal Gated DeltaNet con atención clásica, orientado a tareas de generación de texto, razonamiento, código y agentes.

La relevancia de esta ficha concreta reside en su proceso de cuantización: Xylolabs aplica una técnica propia de Full-Hessian Block-OBS combinada con GPTQ intra-bloque para producir pesos de 6 bits que preservan la calidad del modelo BF16 de referencia con una divergencia KL muy baja (0.002718 en WikiText-2) y una concordancia top-1 del 96,88%. El resultado ocupa 3,418 GB, lo que permite ejecutar un modelo de 4B en equipos con memoria unificada modesta.

El modelo base Qwen3.5-4B-Base es un modelo preentrenado (no instruido) pensado para fine-tuning, experimentos de aprendizaje en contexto y desarrollo de investigación. Esta cuantización hereda esa naturaleza base: no es un modelo de chat listo para producción sin ajuste adicional, aunque conserva los tokens de control necesarios para aplicar plantillas de chat y LoRA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: Gated DeltaNet (atención lineal) + Gated Attention, con FFN; incluye codificador de visión en el modelo base |
| Parametros totales | 4.205.751.296 (4B) |
| Parametros activos | no disponible (el modelo base no se describe como MoE en la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6-bit affine con group_size=64 (esta ficha); el autor publica también variantes 4-bit y 8-bit |
| Idiomas soportados | no disponible en esta ficha; el modelo base declara cobertura de 201 idiomas y dialectos |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), librería mlx |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-4B-Base emplea una arquitectura híbrida con un layout de 32 capas organizado como 8 bloques de (3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN)). La dimensión oculta es de 2560, con un FFN de dimensión intermedia 9216 y un vocabulario de 248320 tokens (con padding) atado a la salida LM. Gated DeltaNet usa 32 cabezas de atención lineal para V y 16 para QK con dimensión de cabeza 128, mientras que Gated Attention emplea 16 cabezas para Q y 4 para KV con dimensión 256 y RoPE de 64 dimensiones. El modelo base incluye además un codificador de visión y fue entrenado con fusión temprana multimodal, RL a gran escala y cobertura de 201 idiomas.

Esta ficha concreta es una cuantización post-entrenamiento: Xylolabs aplica Full-Hessian 2-pass OBS con reconstrucción por bloques y GPTQ intra-bloque sobre los pesos BF16 del modelo base. Las proyecciones de atención (q, k, v, o), las capas de atención lineal y las proyecciones MLP (gate, up, down) se cuantizan a 6 bits affine con group_size=64; los pesos de normalización y los parámetros GatedDeltaNet (A_log, dt_bias, conv1d) se mantienen en BF16/FP32. La evaluación se realizó contra la referencia exacta en PyTorch BF16, con control de auto-KL nulo y verificación de completación con decodificación greedy en mlx-lm (7/7 correctas).

## Capacidades

- Generación de texto causal en modo base: el modelo no está instruido, por lo que requiere prompts de completación o fine-tuning para tareas conversacionales.
- Razonamiento, código y matemáticas heredados del modelo base Qwen3.5-4B-Base, aunque sin garantía de rendimiento instruido.
- Capacidades multimodales del modelo base (codificador de visión con fusión temprana), si bien la cuantización se centra en el modelo de lenguaje.
- Soporte de tokens de control (`<|im_start|>`, `<|im_end|>`) para aplicar plantillas de chat y LoRA-style PEFT.
- Capacidades multilingües del modelo base (201 idiomas y dialectos declarados).
- Compatibilidad con MLX para inferencia en Apple Silicon; el modelo base es compatible con Transformers, vLLM y SGLang.
- No se documenta en esta ficha soporte explícito de tool calling, agentes o modo thinking; el modelo base menciona entrenamiento RL en entornos multi-agente, pero no se detallan capacidades concretas.

## Casos de uso

- Fine-tuning en Apple Silicon: el tamaño de 3,418 GB y el formato MLX permiten ajustar el modelo con LoRA en un Mac con memoria unificada de 16-32 GB, usando los tokens de control para aplicar plantillas de chat sin reentrenar embeddings.
- Experimentos de aprendizaje en contexto: al ser un modelo base, es adecuado para estudiar cómo el contexto largo y los ejemplos afectan a la generación, con la ventaja de una cuantización que preserva el 96,88% de concordancia top-1 con BF16.
- Investigación sobre cuantización: la ficha publica métricas KL y top-1 frente a BF16, lo que permite reproducir y comparar técnicas de cuantización (4-bit, 6-bit, 8-bit) en un modelo de 4B.
- Generación de texto en local para prototipos: con mlx_lm.generate se puede desplegar en un Mac para pruebas de completación y generación de borradores sin depender de la nube.
- Evaluación de técnicas de compresión: sirve como referencia para medir el impacto de Full-Hessian Block-OBS + GPTQ en modelos híbridos con atención lineal, un caso poco documentado.
- Docencia y divulgación: el modelo permite demostrar en un portátil Apple el funcionamiento de un transformer híbrido con Gated DeltaNet y atención clásica, sin necesidad de GPU dedicada.
- Base para pipelines de investigación multimodal: aunque esta ficha cuantiza el modelo de lenguaje, el modelo base incluye visión y puede servir para experimentos que combinen texto e imagen tras el ajuste adecuado.

## Benchmarks y rendimiento

Los datos disponibles corresponden a métricas de fidelidad de cuantización frente a la referencia BF16, no a benchmarks de tareas (MMLU, HumanEval, GSM8K). Se presentan a continuación:

| Variante | Tamano (GB) | WikiText-2 KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 6-bit | 3,418 | 0,002718 | 96,88% | 0,002808 | 96,92% | 7/7 |
| Xylolabs MLX 8-bit | 4,470 | 0,000744 | 97,96% | 0,000733 | 98,17% | no disponible |
| Xylolabs MLX 4-bit | 2,367 | 0,033138 | 89,56% | 0,035189 | 89,90% | 7/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 3,418 GB de pesos en 6 bits; con overhead de ejecución en MLX se recomienda al menos 6-8 GB de memoria unificada.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) por el uso de MLX; el modelo base es compatible con A100, H100 y RTX 4090 mediante Transformers, vLLM o SGLang, pero esta ficha está empaquetada para MLX.
- Cabe en GPU consumer: sí, en cualquier Mac con memoria unificada de 8 GB o superior; en el ecosistema NVIDIA requeriría conversión a otro formato.
- Opciones de despliegue: mlx_lm (generate), MLX; para el modelo base, Transformers, vLLM y SGLang.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-4B-Base-MLX-6bit | 4B | no disponible | apache-2.0 | MLX safetensors | Cuantización 6-bit, KL 0,002718 |
| Xylolabs/Qwen3.5-4B-Base-MLX-8bit | 4B | no disponible | apache-2.0 | MLX safetensors | Cuantización 8-bit, KL 0,000744, 4,470 GB |
| Xylolabs/Qwen3.5-4B-Base-MLX-4bit | 4B | no disponible | apache-2.0 | MLX safetensors | Cuantización 4-bit, KL 0,033138, 2,367 GB |
| Qwen/Qwen3.5-4B-Base | 4B | no disponible | apache-2.0 | safetensors (Transformers) | Modelo base BF16 de referencia |

No se dispone de datos de benchmarks de tareas para comparar con modelos de otros autores de la misma categoría.

## Limitaciones y advertencias

- Es un modelo base, no instruido: no está diseñado para interacción directa ni para responder instrucciones sin fine-tuning o plantilla de chat.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones específicas de factualidad para esta cuantización.
- La cuantización a 6 bits introduce una divergencia KL de 0,002718 frente a BF16, con un 3,12% de desacuerdo top-1 en WikiText-2; en tareas sensibles a la precisión puede ser insuficiente.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la información disponible.
- La licencia apache-2.0 permite uso comercial, pero se debe verificar la licencia y condiciones del modelo base Qwen3.5-4B-Base y de los datos de entrenamiento.
- El formato MLX limita el despliegue a Apple Silicon; para otros entornos es necesario convertir los pesos o usar el modelo base.
- No se dispone de información sobre longitud de contexto, idiomas exactos soportados por esta cuantización ni latencia en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-4B-Base-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Variante 8-bit: https://huggingface.co/Xylolabs/Qwen3.5-4B-Base-MLX-8bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Qwen3.5-4B-Base-MLX-4bit
- Repositorio de la técnica de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
