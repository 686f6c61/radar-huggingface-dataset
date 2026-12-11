# richmondsin/Qwen3-VL-8B-Thinking-GRPO-Action-Only

## Resumen

Qwen3-VL-8B-Thinking-GRPO-Action-Only es un ajuste fino del modelo multimodal Qwen3-VL-8B-Thinking de Alibaba Qwen, publicado por el usuario richmondsin en Hugging Face. Se trata de un modelo completo (no un adaptador suelto) en el que se ha fusionado un adaptador LoRA entrenado mediante GRPO (Group Relative Policy Optimization), una técnica de aprendizaje por refuerzo. El sufijo "Action-Only" sugiere que el ajuste se ha orientado a la generación de acciones o comandos estructurados, aunque la model card no detalla el conjunto de datos ni la tarea concreta.

El modelo parte de la arquitectura Qwen3-VL, un transformer multimodal capaz de procesar imágenes y texto (pipeline image-text-to-text), con aproximadamente 8.767 millones de parámetros en pesos safetensors y un repositorio de 17,5 GB. Conserva la capacidad de razonamiento extendido ("thinking") del modelo base, si bien el ajuste GRPO puede haber modificado el comportamiento de generación.

Es relevante por su carácter experimental: muestra cómo aplicar RL con GRPO sobre un modelo visión-lenguaje de 8B y publicar el resultado fusionado listo para inferencia. No obstante, la documentación es mínima y no se aportan datos de entrenamiento, licencia ni evaluación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3-VL), derivada de Qwen/Qwen3-VL-8B-Thinking |
| Parámetros totales | 8.767.123.696 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen3-VL del modelo base Qwen/Qwen3-VL-8B-Thinking, un transformer multimodal para entrada imagen-texto y salida de texto. Sobre esa base se aplicó un adaptador LoRA con r=16, lora_alpha=32 y 252 módulos LoRA, entrenado mediante GRPO (aprendizaje por refuerzo con optimización de política relativa de grupo). El adaptador se fusionó en los pesos completos con la regla W ← W + (lora_alpha / r) · B @ A (escala 2), calculada en fp32 y almacenada en bf16. El hash sha256 del adaptador es d8161698fb186c834392c42c41de5adbbd4a4807afe11925ea45a727b5f9b302.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas adicionales de SFT o DPO. Tampoco se detalla la función de recompensa empleada en GRPO ni el dominio de las "acciones" a las que alude el nombre.

## Capacidades

- Generación de texto e imagen-texto: procesa entradas multimodales y produce respuestas textuales.
- Razonamiento extendido: el modelo base incluye modo "thinking" (etiquetas think), potencialmente alterado por el ajuste GRPO.
- Generación de acciones estructuradas: el sufijo "Action-Only" indica un ajuste orientado a emitir acciones o comandos, aunque no se documenta el formato exacto.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado explícitamente.
- Capacidades multilingües: no disponible.
- Capacidades especiales (visión, audio): visión heredada del modelo base; audio no disponible.

## Casos de uso

- Automatización de agentes visuales: el modelo podría emplearse para interpretar capturas de pantalla o imágenes de interfaz y emitir acciones estructuradas (clic, escritura, navegación), dado su ajuste orientado a acciones.
- Prototipado de robótica o control: generación de comandos de acción a partir de observaciones visuales en entornos simulados, aprovechando la fusión imagen-texto.
- Investigación en RL para modelos multimodales: servir como referencia reproducible de un pipeline GRPO + LoRA fusionado sobre Qwen3-VL-8B.
- Asistentes que requieren razonamiento visual: análisis de documentos escaneados o gráficos con salida textual razonada.
- Evaluación comparativa de ajustes GRPO: base para experimentos que midan el efecto del RL sobre el comportamiento del modelo original.
- Generación de instrucciones paso a paso desde imágenes: descripción de procedimientos o secuencias de acciones a partir de una imagen de entrada.

En todos los casos, la falta de documentación sobre el dataset y la evaluación obliga a validar el comportamiento antes de un uso en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 17,5 GB solo para pesos, más memoria para el contexto y las activaciones (en torno a 20-24 GB en total para secuencias moderadas).
- GPU recomendadas: A100 40/80 GB, H100, L40S para despliegue en bf16; RTX 4090 (24 GB) puede ser ajustada para contextos cortos.
- Cuantización a 8 bits o 4 bits (GPTQ/AWQ/GGUF) reduciría los requisitos a unos 9 GB y 5 GB respectivamente, aunque no se publican versiones cuantizadas.
- Consumer GPU: posible en RTX 4090/3090 con cuantización; en GPUs de 16 GB requeriría cuantización agresiva.
- Opciones de despliegue: transformers (soporte nativo declarado), vLLM y TGI si soportan la arquitectura qwen3_vl; llama.cpp/Ollama solo si se generan pesos GGUF (no disponibles).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| richmondsin/Qwen3-VL-8B-Thinking-GRPO-Action-Only | 8,77B | no disponible | no disponible | Hugging Face (98 descargas) |
| Qwen/Qwen3-VL-8B-Thinking (base) | ~8B | no disponible | no disponible | Hugging Face (oficial) |
| Otros ajustes GRPO sobre Qwen3-VL | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Documentación mínima: no se detallan dataset, función de recompensa ni evaluación, lo que impide conocer el alcance real del ajuste.
- Licencia no especificada: no se puede confirmar el uso comercial; debe verificarse la licencia del modelo base Qwen3-VL-8B-Thinking.
- Riesgo de alucinación inherente a los modelos de lenguaje, potencialmente acentuado por el ajuste RL si la recompensa priorizó formatos sobre veracidad.
- Idiomas soportados no documentados.
- Longitud de contexto no confirmada para esta variante.
- El ajuste "Action-Only" puede degradar capacidades generales de conversación o razonamiento del modelo base.
- Sesgos: no documentados; se heredan los del modelo base y los del dataset de RL, desconocido.
- Uso en producción desaconsejado sin validación previa y sin claridad sobre licencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/richmondsin/Qwen3-VL-8B-Thinking-GRPO-Action-Only
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Thinking
