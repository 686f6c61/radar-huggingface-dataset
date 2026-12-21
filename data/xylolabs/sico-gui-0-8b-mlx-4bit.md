# Xylolabs/Sico-GUI-0.8B-MLX-4bit

## Resumen

Sico-GUI-0.8B-MLX-4bit es una cuantización en 4 bits, en formato MLX, del modelo multimodal Sico-GUI-0.8B de Microsoft Sico, un agente GUI especializado en Android que observa la pantalla mediante capturas y emite acciones estructuradas (tap, type, scroll, navigate, answer) para completar tareas de extremo a extremo. La conversión y cuantización la firma Xylolabs, que aplica cuantización OBS y mantiene el codificador visual en BF16, con el objetivo de ejecutar el modelo en hardware de Apple mediante `mlx-lm` y `mlx-vlm`.

El modelo base deriva de Qwen3.5-0.8B y se ha entrenado con un bucle de co-evolución datos-modelo en siete rondas, lo que le permite operar con una ventana de contexto de 262.144 tokens, suficiente para mantener el historial completo de pasos de una sesión de interacción con el dispositivo. El repositorio pesa 0,7 GB y se distribuye bajo licencia MIT, lo que facilita su integración en prototipos y productos propios.

Su relevancia actual radica en que demuestra que un agente GUI de menos de mil millones de parámetros puede ejecutarse en un portátil con Apple Silicon, sin GPU dedicada, manteniendo una fidelidad alta respecto al modelo en BF16: la cuantización de 4 bits reporta una KL de 0,063494 en WikiText-2 y un 86,38 % de acuerdo top-1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LM multimodal decoder-only (imagen + texto a texto), familia Qwen3.5 |
| Parametros totales | 0,8B (según model card del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | 4 bits (OBS), codificador visual en BF16; el autor publica también variantes de 3, 6 y 8 bits |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only multimodal de la familia Qwen3.5, con un codificador visual que procesa las capturas de pantalla y un decodificador de texto que genera la respuesta. La entrada combina la tarea del usuario en texto, la captura actual y resúmenes de los pasos previos; la salida consta de un bloque de razonamiento y resumen del paso, seguido de un bloque de llamada a herramienta con una acción JSON etiquetada en XML.

El entrenamiento del modelo base se realizó entre septiembre y noviembre de 2026 sobre 8 GPU NVIDIA H20, con un total de 1,5 días repartidos en siete rondas de co-evolución datos-modelo. En cada ronda, un modelo más fuerte explora el entorno, genera trayectorias que enriquecen el State Machine Graph (SMG) de cada aplicación y producen nuevas tareas y datos de corrección y cobertura para la ronda siguiente. No se especifica en la información disponible el número de tokens de entrenamiento ni si se emplearon técnicas de RLHF o DPO.

La cuantización de Xylolabs aplica OBS (optimal brain surgeon) sobre los pesos del decodificador y mantiene el codificador visual en BF16. El autor compara la fidelidad de las distintas cuantizaciones frente al modelo BF16 en WikiText-2, chat y texto reservado.

## Capacidades

- Comprensión de capturas de pantalla de Android y razonamiento sobre el estado de la interfaz.
- Generación de acciones estructuradas de GUI: tap, type, scroll, navigate y answer, emitidas como JSON etiquetado en XML.
- Planificación multi-paso con historial de la sesión, gracias a la ventana de 262.144 tokens.
- Bloque de razonamiento explícito antes de cada acción (etiquetas think en el formato de salida).
- Llamada a herramientas mediante bloques de tool-call con acción JSON.
- Operación como agente autónomo de extremo a extremo en tareas de Android.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Automatización de pruebas de aplicaciones Android: el modelo puede ejecutar flujos de usuario sobre un emulador o dispositivo real, interpretando capturas y emitiendo taps y escrituras, y su ventana de 262.144 tokens permite conservar el historial completo de una prueba larga sin truncar el contexto.
- Asistentes de accesibilidad para móvil: un agente local que traduce instrucciones en lenguaje natural en acciones sobre la pantalla, ejecutándose en un Mac con Apple Silicon mediante MLX y sin enviar capturas a la nube.
- RPA móvil en empresa: automatización de tareas repetitivas (relleno de formularios, consulta de pedidos, navegación entre pantallas) con un modelo de 0,7 GB desplegable en portátiles de los empleados.
- Investigación en agentes GUI: el modelo sirve como política base ligera para generar trayectorias y alimentar bucles de co-evolución datos-modelo, replicando el método del proyecto Sico con un coste de inferencia bajo.
- Evaluación comparativa de cuantizaciones: al existir variantes de 3, 4, 6 y 8 bits con métricas de KL y acuerdo top-1 publicadas, el repositorio es útil para estudiar el compromiso entre tamaño y fidelidad en modelos multimodales pequeños.
- Demo interactiva en local: con `mlx_lm.generate` o `mlx-vlm` se puede montar una demostración de agente sobre capturas de pantalla en un Mac, sin dependencias de CUDA ni servicios externos.
- Prototipado de flujos de atención al cliente en apps móviles: el modelo puede responder preguntas (acción answer) dentro de una conversación guiada por pantallas, manteniendo el contexto de los pasos anteriores.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad de la cuantización frente al modelo BF16, medidas con `mlx-lm` en una NVIDIA H200 sobre WikiText-2, chat y texto reservado:

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs 4-bit | 0,70 GB | 0,063494 | 86,38 % | 0,086914 | 0,066821 | 86,71 % |
| Xylolabs 3-bit | 0,66 GB | 0,179535 | 78,05 % | 0,247400 | 0,187169 | 78,07 % |
| Xylolabs 6-bit | 0,81 GB | 0,007760 | 94,52 % | 0,009385 | 0,009140 | 94,66 % |
| Xylolabs 8-bit | 1,00 GB | 0,001632 | 97,57 % | 0,001728 | 0,001879 | 97,46 % |

La model card del modelo base menciona evaluaciones de tasa de éxito en AndroidWorld (116 tareas), pero los valores numéricos no están incluidos en la información proporcionada. Tampoco se han publicado en la información disponible resultados de benchmarks estándar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,7 GB de pesos en 4 bits, más el codificador visual en BF16 y las cachés de KV; el consumo real de memoria unificada en Apple Silicon no está cuantificado en la información disponible.
- GPU recomendadas: el formato MLX está orientado a Apple Silicon (series M1, M2, M3 y M4). El autor midió la fidelidad de la cuantización en una NVIDIA H200, pero la ejecución con `mlx-lm` y `mlx-vlm` está pensada para hardware de Apple.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con memoria unificada; no se indica compatibilidad con GPU NVIDIA o AMD de consumo.
- Opciones de despliegue: `mlx-lm` y `mlx-vlm` (según la model card y el repositorio Neywa-Labs/mlx-vlm). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---:|---:|---|---|---|
| Xylolabs/Sico-GUI-0.8B-MLX-4bit | 0,8B | 262.144 | MLX 4-bit (safetensors) | MIT | Cuantización OBS del modelo de Microsoft; codificador visual en BF16 |
| microsoft/Sico-GUI-0.8B | 0,8B | 262.144 | safetensors (BF16) | MIT | Modelo base de Microsoft Sico para agentes GUI en Android |
| microsoft/Sico-GUI-2B | 2B | no disponible | safetensors | MIT | Misma familia, mayor tamaño |
| microsoft/Sico-GUI-4B | 4B | no disponible | safetensors | MIT | Misma familia, mayor tamaño |
| microsoft/Sico-GUI-9B | 9B | no disponible | safetensors | MIT | Misma familia, mayor tamaño |

No se dispone en la información proporcionada de comparativas de rendimiento con modelos de otros desarrolladores.

## Limitaciones y advertencias

- El modelo está especializado en GUI de Android; su uso fuera de ese dominio (texto general, código, visión genérica) no está validado y probablemente sea limitado.
- Riesgo de alucinación en la interpretación de capturas y en la generación de acciones: una acción mal formada o un tap en coordenadas incorrectas puede dejar la aplicación en un estado no deseado.
- La cuantización de 4 bits introduce una degradación medible frente a BF16 (KL de 0,063494 en WikiText-2 y acuerdo top-1 del 86,38 %); para tareas sensibles a la precisión conviene evaluar las variantes de 6 u 8 bits.
- El formato MLX limita el despliegue a entornos Apple; no es directamente utilizable en servidores con GPU NVIDIA sin reconvertir los pesos.
- No se especifican los idiomas soportados ni el comportamiento multilingüe.
- No se detallan sesgos conocidos ni datos de composición del dataset de entrenamiento.
- Aunque la licencia es MIT, el modelo deriva de Qwen3.5-0.8B y de Sico-GUI-0.8B; conviene revisar las condiciones de los modelos base antes de un uso comercial.
- El recuento de parámetros del repositorio figura como no verificado y no debe usarse para inferir tamaño de pesos o VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Sico-GUI-0.8B-MLX-4bit
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-0.8B
- Variante 3-bit: https://huggingface.co/Xylolabs/Sico-GUI-0.8B-MLX-3bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Sico-GUI-0.8B-MLX-6bit
- Variante 8-bit: https://huggingface.co/Xylolabs/Sico-GUI-0.8B-MLX-8bit
- Guía de ejecución del Model Zoo: https://modelzoo.xylolabs.com/m/sico-gui-0.8b-mlx-4bit/
- Repositorio mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
- Paper Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Colección Sico-GUI en Hugging Face: https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- Código del harness Sico-GUI: https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- Repositorio Sico: https://github.com/microsoft/Sico
- Publicación de Microsoft Research: https://www.microsoft.com/en-us/research/publication/agentic-evolution-from-self-improving-agents-to-co-evolving-human-ai-systems/
- Familia Sico-GUI-2B: https://huggingface.co/microsoft/Sico-GUI-2B
- Familia Sico-GUI-4B: https://huggingface.co/microsoft/Sico-GUI-4B
- Familia Sico-GUI-9B: https://huggingface.co/microsoft/Sico-GUI-9B
- Modelo base Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
- AndroidWorld: https://github.com/google-research/android_world
