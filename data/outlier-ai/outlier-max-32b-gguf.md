# Outlier-Ai/Outlier-Max-32B-GGUF

## Resumen

Outlier-Max-32B-GGUF es una cuantización en formato GGUF del modelo Qwen2.5-32B-Instruct, publicada por Outlier-Ai. Se trata de un artefacto de investigación que la propia model card describe como obsoleto ("superseded") y no recomendado para producción: el autor indica explícitamente que este repositorio precede a la línea Outlier v1.8 y se conserva únicamente por reproducibilidad e interés histórico. No es un modelo entrenado desde cero, sino una conversión a GGUF del checkpoint instruct de Qwen2.5, orientada a inferencia local en CPU y GPU de consumo mediante llama.cpp, Ollama, LM Studio o Jan.

El modelo hereda la arquitectura y las capacidades del Qwen2.5-32B-Instruct original: un transformer denso de aproximadamente 32.700 millones de parámetros, con soporte multilingüe (15 idiomas declarados), capacidad de function calling y una ventana de contexto amplia. La contribución de Outlier-Ai se limita a la cuantización y empaquetado en variantes de 4, 5 y 8 bits, con un tamaño de repositorio de 43,1 GB que sugiere la inclusión de varios niveles de cuantización.

Su relevancia actual es limitada: la model card recomienda migrar a los modelos de la línea v1.8 (Nano 4B, Core 27B, Vision 35B-A3B), y el propio autor advierte que los números publicados provienen de experimentos internos y no de pruebas de release. Resulta útil como referencia para quienes necesiten reproducir resultados antiguos o comparar cuantizaciones de Qwen2.5-32B en entornos locales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen2.5-32B-Instruct) |
| Parámetros totales | 32.763.876.352 (~32,7 B) |
| Parámetros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el modelo base Qwen2.5-32B-Instruct soporta 32.768 tokens nativos, ampliables; no confirmado en esta ficha) |
| Tipos de cuantización | 4-bit, 5-bit, 8-bit (GGUF) |
| Idiomas soportados | en, zh, fr, es, pt, de, it, ru, ja, ko, ar, vi, th, nl, pl |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

Este repositorio no incluye entrenamiento propio: es una cuantización del checkpoint Qwen2.5-32B-Instruct, un transformer denso de tipo decoder-only con atención causal estándar. Outlier-Ai aplica cuantización post-entrenamiento a 4, 5 y 8 bits en formato GGUF, lo que permite ejecutar el modelo con llama.cpp y herramientas compatibles (Ollama, LM Studio, Jan) tanto en CPU como en GPU. No se documentan en la información disponible detalles sobre el dataset de calibración, el método exacto de cuantización (por ejemplo, si se empleó imatrix o cuantización selectiva por capas) ni los parámetros de conversión.

La model card advierte que el artefacto puede contener "adaptadores, superposiciones o variantes de cuantización experimentales" que no llegaron al producto final, y que cualquier afirmación técnica de revisiones anteriores debe considerarse provisional. Los detalles de entrenamiento del modelo base (composición del corpus, número de tokens, fases de RLHF/DPO) corresponden a Qwen2.5-32B-Instruct y no se reproducen en esta información.

## Capacidades

- Generación de texto conversacional e instructiva, heredada de Qwen2.5-32B-Instruct.
- Razonamiento y conocimiento general en 15 idiomas declarados (incluido el español).
- Soporte de function calling / tool calling, según los tags del repositorio.
- Capacidad de seguir instrucciones multi-turno en formato chat.
- Ejecución local offline en CPU y GPU de consumo gracias al formato GGUF.
- Compatibilidad con endpoints y herramientas de inferencia local (llama.cpp, Ollama, LM Studio, Jan).
- No se declaran capacidades de visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Reproducción de resultados históricos: investigadores que necesiten replicar experimentos realizados con esta versión concreta de la cuantización pueden descargar el repositorio y ejecutarlo con la misma configuración de llama.cpp.
- Inferencia local en estaciones de trabajo sin GPU dedicada: las variantes de 4 bits permiten ejecutar un modelo de ~32 B en CPU con RAM suficiente, útil para prototipos y pruebas offline.
- Asistente de chat privado en escritorio: integrado en LM Studio o Jan, el modelo puede gestionar conversaciones multi-turno sin enviar datos a la nube, adecuado para entornos con requisitos de privacidad.
- Evaluación comparativa de cuantizaciones: sirve como referencia para medir la degradación de calidad entre 4, 5 y 8 bits sobre el mismo checkpoint base.
- Generación de texto y resumen en varios idiomas: al cubrir 15 idiomas, puede emplearse en tareas de resumen o redacción multilingüe en entornos locales.
- Automatización con function calling en pipelines internos: los tags indican soporte de tool calling, lo que permite integrarlo en flujos de agentes sencillos ejecutados en local.
- Docencia y formación: útil para demostrar el funcionamiento de la cuantización GGUF y el despliegue de LLM en hardware de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que los números de sus experimentos internos no corresponden a pruebas de release y no los reproduce en el repositorio.

## Requisitos de hardware

- VRAM/RAM estimada: una cuantización de 4 bits de un modelo de ~32,7 B ocupa aproximadamente 18-20 GB de pesos; la de 5 bits, en torno a 22-24 GB; la de 8 bits, alrededor de 34-36 GB. Estas cifras son estimaciones por tamaño de parámetros y no están confirmadas en la información proporcionada.
- GPU recomendadas: para 8 bits, GPU con 40-48 GB (A100 40 GB, A6000, L40S); para 4-5 bits, GPU de 24 GB (RTX 3090, RTX 4090) pueden ser suficientes para los pesos, con margen para contexto limitado.
- GPU de consumo: sí, las variantes de 4 bits caben en RTX 4090/3090 (24 GB) y, con offload parcial a CPU, en GPUs de 16 GB. La ejecución íntegra en CPU requiere del orden de 32 GB de RAM o más para 4 bits.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y cualquier runtime compatible con GGUF. No se declara soporte de vLLM o TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Estado |
|---|---|---|---|---|---|
| Outlier-Max-32B-GGUF | ~32,7 B | no disponible | GGUF (4/5/8 bits) | Apache 2.0 | Artefacto obsoleto según el autor |
| Qwen2.5-32B-Instruct (base) | ~32,7 B | 32.768 tokens nativos (no confirmado aquí) | safetensors | Apache 2.0 | Modelo original, mantenido |
| Outlier Core 27B (MLX 4-bit) | no disponible | no disponible | MLX 4-bit | no disponible | Tier por defecto actual de Outlier v1.8 |
| Outlier Vision 35B-A3B (MLX 4-bit) | ~35 B (MoE, ~3 B activos) | no disponible | MLX 4-bit | no disponible | Tier multimodal actual de Outlier v1.8 |

## Limitaciones y advertencias

- El autor declara el repositorio como obsoleto y no recomendado para producción; recomienda migrar a la línea v1.8.
- Es un artefacto de investigación que puede contener adaptadores o variantes experimentales no validadas.
- Los números de rendimiento citados por el autor provienen de experimentos internos, no de pruebas de release.
- La cuantización a 4 bits introduce degradación de calidad respecto al checkpoint original en tareas de razonamiento y código.
- Riesgo de alucinación inherente al modelo base; no se documentan mitigaciones específicas.
- No se detallan sesgos conocidos en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero el estado obsoleto del artefacto desaconseja su empleo en entornos productivos.
- El contexto máximo efectivo en las variantes GGUF puede verse reducido según la configuración de llama.cpp y la memoria disponible; no se especifica en la información.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Outlier-Ai/Outlier-Max-32B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-32B-Instruct
- Sitio del autor: https://outlier.host/
- Outlier Nano 4B: https://huggingface.co/Outlier-Ai/Outlier-Nano-4B-MLX-4bit
- Outlier Lite 9B: https://huggingface.co/Outlier-Ai/Outlier-Lite-9B-MLX-4bit
- Outlier Quick 26B: https://huggingface.co/Outlier-Ai/Outlier-Quick-26B-MLX-4bit
- Outlier Core 27B: https://huggingface.co/Outlier-Ai/Outlier-Core-27B-MLX-4bit
- Outlier Vision 35B-A3B: https://huggingface.co/Outlier-Ai/Outlier-Vision-35B-A3B-MLX-4bit
- DeepSeek-R1-Distill-Qwen-7B (Outlier): https://huggingface.co/Outlier-Ai/DeepSeek-R1-Distill-Qwen-7B-MLX-4bit
- Qwen3-Coder-30B-A3B (Outlier): https://huggingface.co/Outlier-Ai/Qwen3-Coder-30B-A3B-Instruct-MLX-4bit
