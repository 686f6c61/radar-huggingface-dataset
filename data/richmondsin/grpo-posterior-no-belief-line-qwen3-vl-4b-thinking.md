# richmondsin/grpo-posterior-no-belief-line-qwen3-vl-4b-thinking

## Resumen

El modelo `grpo-posterior-no-belief-line-qwen3-vl-4b-thinking` es un ajuste fino del modelo multimodal Qwen3-VL-4B-Thinking, desarrollado por Richmond Sin Jing Xuan y colaboradores (Declare Lab, con Peilin Feng, Wenbin Wang y Soujanya Poria) en el marco del trabajo "Lazy Agents Answer Against Their Own Beliefs: Reinforcement Learning with Verifiable Beliefs Teaches Them to Act on What They Believe" (arXiv:2611.32884). Se trata de un experimento de ablation dentro de una línea de investigación sobre aprendizaje por refuerzo con creencias verificables (RLVB) aplicado a agentes que razonan sobre información visual y textual.

El modelo parte de la arquitectura Qwen3-VL de 4B parámetros en su variante Thinking, que incorpora etiquetas think para razonamiento explícito antes de responder, y le aplica un adaptador LoRA de rango 16 que posteriormente se fusiona en los pesos base en bf16. Concretamente, esta variante corresponde a la condición de ablation sin línea de creencia ("no belief line"), sin puntuación de creencia, con agrupación de fases (phase_set 1200, set_keep 800) y actualización 50, entrenada con GRPO.

Su relevancia es fundamentalmente investigadora: permite reproducir y comparar el efecto de distintas configuraciones de RLVB sobre el comportamiento de un agente multimodal de 4B parámetros. No está pensado como modelo de producción, sino como artefacto de investigación para estudiar cómo el refuerzo con creencias verificables modifica la tendencia de los agentes a actuar según lo que creen frente a lo que responden superficialmente.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3-VL), visión-lenguaje con modo thinking |
| Parametros totales | 4.437.815.808 (4,44B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en bf16; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (transformers) |
| Modelo base | Qwen/Qwen3-VL-4B-Thinking |
| Tipo de ajuste | LoRA fusionado (r=16, alpha=32, escala 2.0) |
| Módulos fusionados | 252 |
| Tamaño del repo | 8,9 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-VL-4B-Thinking, un transformer multimodal que procesa entradas de imagen y texto y genera respuestas con razonamiento explícito mediante etiquetas think. Sobre esta base se entrenó un adaptador LoRA de rango 16 y alpha 32, que se fusionó posteriormente en los pesos del modelo mediante la regla W ← W + (lora_alpha / r) · B @ A, con escala 2.0, calculada en fp32 y almacenada en bf16. Según el informe de fusión del autor, 252 módulos fueron modificados y el resto de tensores (461) permanecen byte-idénticos al modelo base, con un total de bytes de tensores de 8.875.631.616, idéntico al base.

El entrenamiento se realizó con GRPO (Group Relative Policy Optimization) en el marco de RLVB, en la condición de ablation "no belief line": sin línea de creencia, sin puntuación de creencia, con agrupación de fases (phase_set 1200, set_keep 800), turno de una línea y actualización 50. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas adicionales de RLHF o DPO más allá del propio GRPO. La innovación técnica principal es el uso de recompensas basadas en creencias verificables para enseñar al agente a actuar según lo que cree, y esta variante sirve como control experimental sin esa señal.

## Capacidades

- Generación de texto y razonamiento multimodal: procesa imágenes y texto y produce respuestas con cadena de razonamiento explícita (etiquetas think) antes de la respuesta final.
- Comprensión de imágenes: al heredar Qwen3-VL, puede describir, responder preguntas y razonar sobre contenido visual.
- Razonamiento multi-paso: el modo Thinking permite descomponer problemas en pasos intermedios.
- Soporte de tool calling y function calling: heredado del modelo base Qwen3-VL, aunque no se documenta explícitamente en esta ficha.
- Capacidades de agente: el modelo está entrenado en el marco de agentes RLVB, orientado a actuar según creencias verificables.
- Capacidades multilingües: no documentadas específicamente para esta variante; se heredan las del base, pero no se detallan.
- Modo thinking: sí, forma parte del nombre y del comportamiento del modelo base.

## Casos de uso

- Investigación en aprendizaje por refuerzo: reproducir la ablation "no belief line" y compararla con otras variantes RLVB para medir el efecto de la señal de creencia en el comportamiento del agente.
- Evaluación de agentes multimodales: usar el modelo como baseline en experimentos que midan la coherencia entre lo que el agente cree y lo que responde en tareas visuales.
- Análisis de razonamiento visual: estudiar las cadenas de pensamiento generadas en tareas de image-text-to-text para identificar sesgos o atajos.
- Prototipado de asistentes visuales: desplegar un asistente que responda preguntas sobre imágenes con razonamiento explícito, aprovechando el modo thinking.
- Benchmarking de técnicas de fusión LoRA: el modelo incluye un informe de fusión verificable que sirve para estudiar la fidelidad de la fusión en bf16 frente a base + adaptador en tiempo de ejecución.
- Docencia y divulgación: ejemplo práctico de cómo se construye y publica una variante de ablation de un modelo multimodal con GRPO.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 9 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica se recomienda al menos 16-24 GB para contexto moderado.
- VRAM estimada en cuantización de 8 bits: alrededor de 5-6 GB de pesos; en 4 bits, alrededor de 3 GB, aunque no se han publicado cuantizaciones oficiales.
- GPU recomendadas: A100, H100 o L40S para inferencia en bf16 con contexto largo; RTX 4090 (24 GB) para bf16 con contexto moderado.
- GPU de consumo: cabe en RTX 4090 y potencialmente en RTX 3090 (24 GB) en bf16; en GPUs de 12-16 GB requeriría cuantización, no publicada oficialmente.
- Opciones de despliegue: transformers (librería indicada en la model card); vLLM, TGI, llama.cpp u Ollama no están confirmados para esta variante concreta.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| grpo-posterior-no-belief-line-qwen3-vl-4b-thinking | 4,44B | no disponible | imagen-texto | no disponible | Hugging Face (58 descargas) |
| Qwen/Qwen3-VL-4B-Thinking | ~4B | no disponible | imagen-texto | no disponible | Hugging Face (modelo base) |
| Otras variantes RLVB del mismo autor | no disponible | no disponible | imagen-texto | no disponible | Hugging Face (no detalladas) |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo de investigación y ablation, no un modelo de producción; su rendimiento no está validado con benchmarks públicos.
- La licencia no está disponible, lo que impide confirmar si se permite uso comercial.
- Al ser una fusión LoRA en bf16, las salidas pueden diferir ligeramente de las del base más el adaptador en tiempo de ejecución.
- Riesgo de alucinación inherente a los modelos generativos multimodales, no cuantificado en esta variante.
- No se documentan sesgos conocidos, idiomas soportados ni limitaciones de contexto específicas.
- El nombre y la configuración ("no belief line") indican que se trata de una condición de control sin señal de creencia, por lo que su comportamiento puede diferir del de las variantes completas del método RLVB.
- Solo 58 descargas y 2 likes en el momento de la consulta: ecosistema muy reducido, sin validación comunitaria.
- No se han publicado cuantizaciones oficiales, lo que limita el despliegue en hardware de consumo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/richmondsin/grpo-posterior-no-belief-line-qwen3-vl-4b-thinking
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Thinking
- Paper (arXiv): https://arxiv.org/abs/2611.32884
- Página del proyecto RLVB: https://declare-lab.github.io/RLVB/
