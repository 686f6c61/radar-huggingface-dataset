# Xylolabs/Sico-GUI-2B-MLX-4bit

## Resumen

Sico-GUI-2B-MLX-4bit es una cuantización de 4 bits en formato MLX del modelo multimodal microsoft/Sico-GUI-2B, publicada por Xylolabs para su uso con las librerías `mlx-lm` y `mlx-vlm` en hardware Apple Silicon. El modelo original lo desarrolla Microsoft Research dentro del proyecto Sico, y está diseñado específicamente como agente de interfaz gráfica (GUI agent) para Android: recibe capturas de pantalla junto con la tarea del usuario y emite acciones estructuradas (tap, type, scroll, navigate, answer) para completar tareas de extremo a extremo.

El modelo base es un transformer decoder-only multimodal (imagen + texto → texto) de 2B parámetros, afinado a partir de Qwen3.5-2B mediante siete rondas de un proceso de co-evolución datos-modelo. La ventana de contexto es de 262.144 tokens, lo que permite mantener el historial completo de interacciones con la pantalla. La relevancia de esta ficha concreta radica en que ofrece una versión cuantizada a 4 bits (1,88 GB) ejecutable en Macs con `mlx-lm`, manteniendo una fidelidad alta respecto al modelo BF16.

La cuantización se ha realizado con el método OBS, dejando el codificador visual en BF16. Según las métricas publicadas por el autor, la versión 4-bit alcanza un 88,77 % de acuerdo top-1 en WikiText-2 y un 89,16 % en held-out text frente al modelo BF16, con una divergencia KL de 0,044 y 0,045 respectivamente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only multimodal (imagen + texto → texto) |
| Parámetros totales | 2B |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantización | 4-bit (esta versión); existen variantes 3-bit, 6-bit y 8-bit del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), codificador visual en BF16 |

## Arquitectura y entrenamiento

El modelo base Sico-GUI-2B es un transformer decoder-only multimodal que procesa tres tipos de entrada: la tarea del usuario en texto, la captura de pantalla actual y resúmenes de los pasos previos. La salida se compone de un bloque de razonamiento y resumen del paso, seguido de un bloque de tool call con una acción JSON etiquetada en XML. El modelo se afinó desde Qwen3.5-2B a lo largo de siete rondas de co-evolución datos-modelo, un bucle cerrado en el que las trayectorias de interacción del modelo alimentan la generación de nuevas tareas y datos de entrenamiento. El entrenamiento se realizó con 8 × NVIDIA H20 durante 3,2 días en total.

La cuantización de esta ficha, realizada por Xylolabs con el método OBS, aplica 4 bits a los pesos del modelo de lenguaje mientras mantiene el codificador visual en BF16. El resultado es un artefacto de 1,88 GB compatible con `mlx-lm` y `mlx-vlm`, pensado para inferencia en Apple Silicon. La model card no detalla la composición exacta del dataset de entrenamiento ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Comprensión de capturas de pantalla de Android y razonamiento sobre el estado de la interfaz.
- Emisión de acciones estructuradas en JSON: tap, type, scroll, navigate y answer.
- Planificación multi-paso: mantiene resúmenes de pasos anteriores para tareas de varios turnos.
- Tool calling / function calling mediante bloques de acción etiquetados en XML.
- Razonamiento explícito antes de cada acción (bloque de razonamiento y resumen del paso).
- Gestión de contexto largo (262.144 tokens) para historiales extensos de interacción.
- Capacidades multilingües: no disponible.
- Modo thinking: no disponible de forma explícita más allá del bloque de razonamiento integrado.

## Casos de uso

- Automatización de tareas en Android: el modelo observa la pantalla y ejecuta secuencias de taps y escritura para completar flujos como reservar un vuelo o enviar un mensaje, aprovechando su contexto de 262.144 tokens para mantener el estado de la tarea.
- Testing de aplicaciones móviles: se puede integrar en pipelines de pruebas para recorrer la interfaz de una app de forma autónoma y detectar flujos rotos, emitiendo acciones estructuradas verificables.
- Asistencia a usuarios con accesibilidad: el modelo puede interpretar la pantalla y ejecutar acciones en nombre del usuario, útil en escenarios de manos libres o discapacidad motriz.
- Automatización de tareas repetitivas en dispositivos: por ejemplo, rellenar formularios o navegar menús de configuración, con el modelo decidiendo cada paso a partir de la captura actual.
- Investigación en agentes GUI: sirve como modelo de referencia de 2B para experimentos de co-evolución datos-modelo y evaluación en AndroidWorld, ejecutable en local con MLX.
- Prototipado en Mac: gracias a la cuantización 4-bit (1,88 GB) y a `mlx-lm`, se puede desarrollar y depurar agentes GUI en un portátil Apple Silicon sin GPU dedicada.
- Generación de datos sintéticos de interacción: las trayectorias producidas por el modelo pueden servir para entrenar o evaluar otros agentes de GUI.

## Benchmarks y rendimiento

La model card no incluye resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) para esta cuantización. Sí publica métricas de fidelidad de la cuantización frente al modelo BF16, medidas en NVIDIA H200 con `mlx-lm`:

| Cuantización | Tamaño | WikiText-2 KL | top-1 | Chat KL | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs 4-bit | 1,88 GB | 0,044413 | 88,77 % | 0,064657 | 0,045332 | 89,16 % |
| Xylolabs MLX 3-bit | 1,75 GB | 0,135475 | 81,45 % | 0,194375 | 0,135396 | 81,19 % |
| Xylolabs MLX 6-bit | 2,19 GB | 0,005921 | 95,31 % | 0,006376 | 0,006089 | 95,29 % |
| Xylolabs MLX 8-bit | 2,66 GB | 0,001369 | 97,77 % | 0,001343 | 0,001313 | 97,94 % |

Para el modelo base, la model card incluye la tasa de éxito en AndroidWorld (116 tareas):

| Modelo | Qwen3.5 (Base) | Sico-GUI | Δ |
|---|---:|---:|---:|
| Sico-GUI-0.8B | 12,4 | 29,0 | +16,7 |

Los resultados de AndroidWorld para Sico-GUI-2B no están disponibles en la información proporcionada.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 1,9 GB para los pesos en 4-bit, más overhead de activaciones y del codificador visual en BF16.
- GPU recomendadas: no aplica de forma nativa; esta versión está pensada para Apple Silicon mediante MLX. Para el modelo BF16 original se usaron NVIDIA H20 en entrenamiento y H200 en las mediciones de cuantización.
- Cabe en GPU de consumo: sí, en términos de memoria; no obstante, el formato MLX requiere hardware Apple (M1/M2/M3/M4) para su ejecución óptima.
- Opciones de despliegue: `mlx-lm` y `mlx-vlm`. No se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI para este artefacto concreto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| Sico-GUI-2B-MLX-4bit (esta ficha) | 2B | 262.144 | MLX 4-bit | MIT | Hugging Face |
| Sico-GUI-2B (original) | 2B | 262.144 | BF16 | MIT | Hugging Face |
| Sico-GUI-0.8B | 0,8B | no disponible | BF16 | MIT | Hugging Face |
| Sico-GUI-4B | 4B | no disponible | BF16 | MIT | Hugging Face |
| Sico-GUI-9B | 9B | no disponible | BF16 | MIT | Hugging Face |

No se dispone de datos de benchmarks comparativos entre estas variantes más allá de la tasa de éxito en AndroidWorld de Sico-GUI-0.8B (29,0 %) y de las métricas de fidelidad de cuantización mostradas arriba.

## Limitaciones y advertencias

- El modelo está especializado en GUI de Android; su rendimiento fuera de ese dominio (texto general, código, matemáticas) no está documentado y probablemente sea limitado.
- Los sesgos conocidos no se detallan en la model card.
- Riesgo de alucinación en la interpretación de capturas de pantalla y en la generación de acciones, especialmente en interfaces no vistas durante el entrenamiento.
- La cuantización 4-bit introduce una degradación medible: 88,77 % de acuerdo top-1 en WikiText-2 frente a BF16, con divergencia KL de 0,044. Para tareas sensibles a la precisión puede ser preferible la variante 6-bit u 8-bit.
- El formato MLX limita el despliegue a hardware Apple Silicon; no es directamente portable a CUDA sin conversión.
- La licencia MIT permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-2B del que deriva.
- No se especifican los idiomas soportados, lo que supone un riesgo para despliegues multilingües.
- El recuento de parámetros figura como no verificado en la información de Hugging Face.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Sico-GUI-2B-MLX-4bit
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-2B
- Variante 3-bit: https://huggingface.co/Xylolabs/Sico-GUI-2B-MLX-3bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Sico-GUI-2B-MLX-6bit
- Variante 8-bit: https://huggingface.co/Xylolabs/Sico-GUI-2B-MLX-8bit
- Colección Sico-GUI: https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- Repositorio GitHub de Sico: https://github.com/microsoft/Sico
- Paper Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Harness de evolución: https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- Publicación de Microsoft Research: https://www.microsoft.com/en-us/research/publication/agentic-evolution-from-self-improving-agents-to-co-evolving-human-ai-systems/
- AndroidWorld: https://github.com/google-research/android_world
- Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
