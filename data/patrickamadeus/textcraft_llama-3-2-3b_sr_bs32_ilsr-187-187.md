# patrickamadeus/textcraft_Llama-3.2-3B_SR_bs32_ILSR.187.187

## Resumen

textcraft_Llama-3.2-3B_SR_bs32_ILSR.187.187 es un ajuste fino completo (full fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. El modelo está entrenado para la tarea TextCraft, un entorno de crafting basado en texto en el que el agente debe combinar objetos siguiendo recetas para alcanzar un objetivo. El nombre codifica la receta de entrenamiento: benchmark textcraft, modelo Llama-3.2-3B, variante SR (self-reflection con filas de experiencia temprana), batch efectivo de 32 filas y una única etapa ILSR completada en 187 pasos (1 época sobre 5.967 filas).

La relevancia de esta ficha es acotada: se trata de un experimento de investigación sobre aprendizaje por auto-reflexión y experiencia temprana, no de un modelo de propósito general. El autor indica explícitamente que TextCraft no aparece en el paper de referencia y que la configuración es propia. Con 32 descargas y 0 likes, es un artefacto de laboratorio pensado para reproducir o comparar recetas de ajuste fino sobre un modelo base pequeño.

El modelo conserva la arquitectura y el tamaño del base (3.212.749.824 parámetros según los pesos en safetensors, 12,9 GB de repositorio) y hereda la licencia Llama 3.2. No se documentan idiomas soportados ni pipeline de Hugging Face.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama-3.2-3B-Instruct) |
| Parámetros totales | 3.212.749.824 |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens (longitud máxima de entrenamiento); contexto nativo del base no especificado en la información disponible |
| Tipos de cuantización | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo de meta-llama/Llama-3.2-3B-Instruct, un transformer decoder-only denso de aproximadamente 3.200 millones de parámetros. No se introduce ninguna modificación arquitectónica: se reutilizan los pesos del base y se actualizan todos los parámetros durante el SFT.

El entrenamiento se realizó con LlamaFactory en modo SFT, full fine-tune, con learning rate 5e-6, scheduler coseno con 3% de warmup por etapa, precisión bf16, AdamW paginado de 8 bits, longitud máxima de 4.096 tokens y semilla 0. La etapa ILSR combina 2.992 filas de experto de un solo paso con 2.975 filas de reflexión liberadas, barajadas conjuntamente (5.967 filas en total), durante 187 pasos de optimización con batch efectivo de 32 filas, lo que equivale a 1,00 época. Los datos provienen del dataset osunlp/early-experience. La variante SR (self-reflection) indica que el entrenamiento mezcla filas de experto con filas de reflexión generadas por el propio modelo, una técnica de experiencia temprana para mejorar la toma de decisiones multi-paso.

## Capacidades

- Generación de texto y razonamiento multi-paso en el entorno TextCraft (selección de acciones de crafting a partir de un estado textual).
- Toma de decisiones secuenciales orientada a objetivos dentro de un juego de crafting basado en texto.
- Aprendizaje por auto-reflexión: el ajuste incorpora filas de reflexión, lo que orienta al modelo a razonar sobre sus propios pasos previos.
- Herencia de las capacidades del base Llama-3.2-3B-Instruct: generación de texto, razonamiento básico, código y matemáticas elementales, aunque no se han evaluado en este ajuste.
- Soporte de tool calling y function calling: no documentado en la información disponible.
- Capacidades de agente general y multi-step reasoning fuera de TextCraft: no documentadas.
- Capacidades multilingües: no documentadas.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Investigación en aprendizaje por refuerzo y auto-reflexión: sirve como checkpoint de referencia para comparar recetas de SFT con filas de experto frente a filas de reflexión en entornos de crafting textual.
- Reproducción de experimentos de experiencia temprana: el nombre codifica la receta completa (benchmark, batch, etapa, pasos), lo que facilita replicar el entrenamiento sobre osunlp/early-experience.
- Evaluación de agentes en entornos simbólicos: permite medir la tasa de éxito en TextCraft (52,4 reportado por el autor) frente a otras variantes del mismo base.
- Baseline para ajustes finos sobre Llama-3.2-3B: al ser un full fine-tune con hiperparámetros documentados, sirve como punto de partida para experimentos posteriores con el mismo dataset.
- Estudio de la brecha entre éxito y reflexión: el autor reporta éxito 52,4 e IL 43,5, lo que permite analizar la correlación entre ambas métricas en tareas de planificación.
- Docencia y formación: ejemplo práctico de cómo se documenta una receta de entrenamiento mediante convención de nombres y de cómo se mezclan datos de experto y de reflexión en SFT.

## Benchmarks y rendimiento

El autor reporta únicamente dos métricas sobre el mismo test de TextCraft:

| Métrica | Valor |
|---|---|
| Success | 52,4 |
| IL | 43,5 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estándar en la información disponible. Tampoco se aportan comparaciones numéricas con otros checkpoints de la misma familia.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 6,5-7 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, 8-10 GB para secuencias cortas.
- VRAM estimada en cuantización de 8 bits: en torno a 3,5-4 GB de pesos; en 4 bits, alrededor de 2-2,5 GB.
- GPU recomendadas: A100, H100 o L40S para despliegue en producción con contexto completo de 4.096 tokens; RTX 4090, RTX 3090 o RTX 4080 para inferencia en bf16.
- Cabe en GPU de consumo: sí, en RTX 3060 de 12 GB, RTX 4060 Ti de 16 GB, RTX 4070 y superiores en bf16; en GPUs de 8 GB requiere cuantización de 8 o 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers con accelerate. Al no publicarse GGUF, habría que convertirlo a partir de los safetensors.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| textcraft_Llama-3.2-3B_SR_bs32_ILSR.187.187 | 3,21 B | 4.096 (entrenamiento) | llama3.2 | Full fine-tune para TextCraft con auto-reflexión | Hugging Face, 32 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,21 B | 128 K (nativo) | llama3.2 | Modelo base instructivo de propósito general | Hugging Face, ampliamente disponible |
| patrickamadeus/textcraft_Llama-3.2-3B (otras variantes) | 3,21 B | 4.096 (entrenamiento) | llama3.2 | Variantes de la misma receta (distintas etapas o labels) | Hugging Face, según variante |

La comparación con el base es la más informativa: este checkpoint sacrifica parte de la generalidad del instructivo original a cambio de especializarse en TextCraft. No se dispone de datos de benchmarks del base frente a este ajuste en la información proporcionada.

## Limitaciones y advertencias

- Modelo de investigación: no está pensado para uso en producción ni para tareas generales de generación de texto.
- Especialización estrecha: el ajuste se ha realizado sobre un único entorno (TextCraft) y un dataset concreto (osunlp/early-experience); el rendimiento fuera de ese dominio no está evaluado.
- Riesgo de alucinación: al ser un ajuste fino sobre un modelo pequeño, puede generar acciones o combinaciones de crafting inválidas; el propio autor reporta un éxito del 52,4, lo que implica un 47,6% de fallos en el test.
- Idiomas: no se documentan; se asume el comportamiento del base, con predominio del inglés.
- Contexto limitado: el entrenamiento usa 4.096 tokens, muy por debajo del contexto nativo del base; no se garantiza un comportamiento correcto con secuencias más largas.
- Licencia llama3.2: impone restricciones de uso comercial y obligaciones de atribución; es necesario revisar los términos de Meta antes de cualquier despliegue.
- Falta de documentación: no hay pipeline declarado, ni idiomas, ni cuantizaciones publicadas, ni resultados de benchmarks estándar.
- Trazabilidad limitada: el autor indica que TextCraft no aparece en el paper de referencia y que la configuración es propia, por lo que no hay una validación externa de la receta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/textcraft_Llama-3.2-3B_SR_bs32_ILSR.187.187
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/osunlp/early-experience
- Perfil del autor: https://huggingface.co/patrickamadeus
