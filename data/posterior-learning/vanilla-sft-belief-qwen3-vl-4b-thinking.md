# posterior-learning/vanilla-sft-belief-qwen3-vl-4b-thinking

## Resumen

vanilla-sft-belief-qwen3-vl-4b-thinking es un ajuste fino supervisado (SFT) del modelo multimodal Qwen3-VL-4B-Thinking de Alibaba Qwen, publicado por el grupo de investigación posterior-learning (vinculado al proyecto RLVB y al laboratorio DECLARE de Soujanya Poria). El modelo resultante es un checkpoint "merged": el adaptador LoRA del entrenamiento se ha fusionado en los pesos base, de modo que se obtiene un modelo estándar de transformers que no requiere cargar el adaptador por separado.

El objetivo del entrenamiento es enseñar al agente a razonar sobre sus propias creencias ("belief") antes de actuar, en el contexto de tareas con múltiples turnos. Forma parte del paper "Lazy Agents Answer Against Their Own Beliefs: Reinforcement Learning with Verifiable Beliefs Teaches Them to Act on What They Believe" (arXiv:2611.32884), que estudia por qué los agentes tienden a responder en contra de lo que creen saber y cómo corregirlo. Este checkpoint concreto es la línea base de SFT "vanilla" sobre la que se comparan las variantes con RL.

Con 4.437.815.808 parámetros (~4,4 B) y arquitectura Qwen3-VL, hereda la ventana de contexto y las capacidades de visión del modelo base, pero su especialización es el razonamiento de creencias en formato de turno de dos líneas (línea de belief + línea de acción). Es un modelo de investigación, no un producto listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3-VL (visión-lenguaje), base Qwen3-VL-4B-Thinking |
| Parametros totales | 4.437.815.808 (~4,4 B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del base Qwen3-VL-4B-Thinking; no confirmada en la información) |
| Tipos de cuantizacion | no disponible (pesos en bf16; no se documentan cuantizaciones publicadas) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (transformers); repo de 8,9 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-VL-4B-Thinking, un transformer multimodal de ~4,4 B parámetros que procesa imagen y texto (pipeline image-text-to-text) y que en su variante "Thinking" genera razonamiento explícito antes de la respuesta. Sobre esta base se aplicó un adaptador LoRA con rango r=16 y lora_alpha=32 (escala 2,0), entrenado con SFT supervisado en el suite `vanilla_sft_turn_belief_qwen3vl_4b_thinking_suite`: 50 pasos sobre 32 partidas, learning rate 1e-5, con una función de pérdida que combina una línea de "belief" y una línea de "acción" por turno, enmascarando el pensamiento y el token de cierre (CLOSE), y con temperatura 1,0 para los pensamientos del modelo base. El entrenamiento se ejecutó el 14 de noviembre de 2026 en las GPUs 3, 4, 5 y 6 de un servidor identificado como Server11.

La fusión se realizó con la regla estándar W ← W + (lora_alpha / r) · B @ A calculada en fp32 y almacenada en bf16, aplicada a 252 módulos LoRA; el resto de tensores (461) quedan byte-idénticos al modelo base, y el total de bytes de tensores coincide con el base (8.875.631.616). Los ficheros de configuración, tokenizer, plantilla de chat, configuración del procesador y generación son los del modelo base, sin cambios. El autor advierte que, al fusionar en bf16, las salidas pueden diferir ligeramente de la combinación base + adaptador en tiempo de ejecución.

## Capacidades

- Generación de texto y razonamiento multimodal (imagen + texto) heredados de Qwen3-VL-4B-Thinking.
- Modo "thinking": produce razonamiento explícito antes de la respuesta, con etiquetas think.
- Razonamiento sobre creencias: el entrenamiento enseña al modelo a emitir una línea de belief y una línea de acción por turno.
- Conversación multi-turno (pipeline conversational).
- Comprensión de imágenes y respuesta a preguntas sobre ellas (image-text-to-text).
- Compatible con endpoints (tag endpoints_compatible) y con la librería transformers.
- Tool calling / function calling: no documentado en la información disponible.
- Capacidades de agente multi-paso: parcialmente cubiertas por el diseño de turnos belief/acción, pero no documentadas como API de agentes.
- Idiomas: no disponibles.

## Casos de uso

- Investigación en razonamiento de agentes: sirve como línea base SFT para comparar con variantes entrenadas con RL (RLVB) y medir si el agente actúa conforme a sus creencias.
- Experimentos de coherencia belief-acción: permite estudiar en un entorno controlado si la línea de belief predice la acción elegida en tareas de múltiples turnos.
- Evaluación de SFT con LoRA fusionado: útil para reproducir el pipeline de merge (r=16, alpha=32) y verificar la equivalencia numérica con base + adaptador.
- Prototipado de asistentes multimodales con razonamiento explícito: al heredar Qwen3-VL, puede responder preguntas sobre imágenes con trazas de pensamiento, útil en demos de investigación.
- Generación de datos sintéticos de razonamiento: el formato belief + acción por turno puede usarse para producir trayectorias etiquetadas en experimentos de destilación.
- Estudio de alineación y "laziness" en agentes: el paper asociado analiza por qué los agentes responden en contra de sus creencias; este checkpoint es el punto de partida experimental.
- Fine-tuning posterior: al ser un modelo transformers estándar con pesos safetensors, se puede reentrenar o adaptar con nuevos LoRA para tareas específicas de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: ~8,9 GB solo de pesos, más overhead de activaciones y KV cache; en la práctica se recomienda al menos 12-16 GB para contextos moderados.
- En cuantización de 8 bits: ~4,5 GB de pesos; en 4 bits: ~2,3 GB (estimaciones teóricas, no publicadas por el autor).
- GPU recomendadas: A100 40/80 GB, H100, L40S para despliegue con contexto largo; RTX 4090 (24 GB) y RTX 3090 (24 GB) suficientes para bf16 en contextos cortos.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 en bf16; en GPUs de 8-12 GB probablemente requiera cuantización.
- Opciones de despliegue: transformers (librería declarada), endpoints compatibles; vLLM, llama.cpp, Ollama o TGI no están confirmados para esta arquitectura en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vanilla-sft-belief-qwen3-vl-4b-thinking | ~4,4 B | no disponible | imagen-texto | no disponible | Hugging Face (88 descargas) |
| Qwen/Qwen3-VL-4B-Thinking (base) | ~4,4 B | no disponible en esta ficha | imagen-texto | según Qwen (no confirmada aquí) | Hugging Face |
| Qwen3-VL-8B-Thinking | ~8 B | no disponible en esta ficha | imagen-texto | según Qwen | Hugging Face |
| Modelos de razonamiento de ~4 B (p. ej. variantes Qwen3) | ~4 B | variable | texto | variable | Hugging Face |

La comparación cuantitativa de rendimiento no está disponible: el autor no publica benchmarks en la model card.

## Limitaciones y advertencias

- Modelo de investigación: no hay licencia declarada, por lo que el uso comercial no está autorizado explícitamente y debe consultarse con el autor.
- Idiomas soportados no documentados; el comportamiento multilingüe heredado del base no está verificado.
- Riesgo de alucinación inherente a los modelos de ~4 B y al modo thinking; no se han publicado evaluaciones de fidelidad.
- La fusión en bf16 puede producir diferencias numéricas respecto a base + adaptador en tiempo de ejecución.
- Entrenamiento muy corto (50 pasos, 32 partidas): el ajuste es limitado y puede no generalizar fuera del suite de entrenamiento.
- Especialización estrecha en el formato belief + acción de dos líneas; fuera de ese formato el comportamiento puede degradarse.
- No se documentan salvaguardas, filtros de seguridad ni evaluaciones de sesgo.
- El contexto máximo no está confirmado en la información disponible; no asumir el del base sin verificarlo.
- Fecha de creación futura (2026) en los metadatos: verificar la procedencia y reproducibilidad del checkpoint antes de usarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/posterior-learning/vanilla-sft-belief-qwen3-vl-4b-thinking
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Thinking
- Paper (arXiv): https://arxiv.org/abs/2611.32884
- Página del proyecto RLVB: https://declare-lab.github.io/RLVB/
