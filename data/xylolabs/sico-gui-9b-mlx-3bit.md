# Xylolabs/Sico-GUI-9B-MLX-3bit

## Resumen

Sico-GUI-9B-MLX-3bit es una cuantización en 3 bits (formato MLX) del modelo multimodal Sico-GUI-9B de Microsoft Research, un agente GUI para Android que observa la pantalla mediante capturas y emite acciones estructuradas (tap, type, scroll, navigate, answer) para completar tareas de extremo a extremo. El modelo original deriva de Qwen3.5-9B, tiene 9B parámetros y una ventana de contexto de 262.144 tokens; esta versión ha sido convertida y cuantizada por Xylolabs con el método OBS para ejecutarse con `mlx-lm` y `mlx-vlm` en hardware Apple Silicon, manteniendo el codificador visual en BF16.

La relevancia de esta ficha radica en dos aspectos: por un lado, Sico-GUI-9B forma parte de la familia Sico (0,8B, 2B, 4B y 9B), entrenada mediante un bucle de coevolución datos-modelo en siete rondas sobre 8 × NVIDIA H20 durante 4,5 días; por otro, esta variante cuantizada reduce el peso del repositorio a 5,9 GB, lo que permite desplegar un agente GUI multimodal de 9B en equipos con memoria unificada moderada, a costa de una degradación medible frente a BF16 (KL media de 0,0848 en WikiText-2 y 86,85 % de acuerdo top-1).

El pipeline declarado es `image-text-to-text` y la licencia es MIT, lo que facilita su integración en productos comerciales siempre que se respeten las condiciones de la licencia del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LM multimodal decoder-only (imagen + texto → texto), basado en Qwen3.5-9B |
| Parametros totales | 9B (según model card del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | 3 bits (MLX, cuantización OBS); el codificador visual permanece en BF16. Existen variantes 4, 6 y 8 bits del mismo autor |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (formato MLX), repositorio de 5,9 GB |

## Arquitectura y entrenamiento

El modelo base Sico-GUI-9B es un LM multimodal decoder-only fine-tuneado a partir de Qwen3.5-9B. Recibe como entrada una tarea de usuario en texto, la captura de pantalla actual y resúmenes de los pasos previos, y produce un bloque de razonamiento y resumen del paso seguido de un bloque de llamada a herramienta con una acción JSON etiquetada en XML. El entrenamiento se realizó entre octubre y noviembre de 2026 sobre 8 × NVIDIA H20 durante 4,5 días repartidos en siete rondas, mediante un esquema de coevolución datos-modelo: en cada ronda, un modelo más fuerte explora trayectorias que enriquecen el State Machine Graph (SMG) de cada aplicación, generando nuevas tareas y datos de corrección y cobertura para la siguiente ronda.

Esta variante concreta es una cuantización a 3 bits realizada por Xylolabs con el método OBS (Optimal Brain Surgeries / quantización basada en segundas derivadas) sobre el checkpoint `39b3cf47132f` de `microsoft/Sico-GUI-9B`, orientada a `mlx-lm` y `mlx-vlm`. El codificador visual se mantiene en BF16 para preservar la calidad de la representación de la captura de pantalla, mientras que el resto de pesos se comprime a 3 bits. La evaluación de la cuantización se midió en una NVIDIA H200 con `mlx-lm` frente a BF16 en WikiText-2, chat y texto reservado (held-out).

## Capacidades

- Comprensión de capturas de pantalla de Android y emisión de acciones GUI estructuradas: tap, type, scroll, navigate y answer.
- Razonamiento multi-paso con bloque de razonamiento explícito y resumen del paso antes de cada acción.
- Llamada a herramientas (tool calling) mediante bloques JSON etiquetados en XML.
- Ejecución de tareas de extremo a extremo como agente autónomo sobre interfaz gráfica.
- Procesamiento conjunto de imagen y texto (pipeline `image-text-to-text`).
- Ventana de contexto larga (262.144 tokens) para mantener el historial de pasos y resúmenes.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de pensamiento (thinking): el modelo genera un bloque de razonamiento antes de la acción, aunque la información no detalla etiquetas específicas.

## Casos de uso

- Automatización de pruebas de aplicaciones Android: el modelo puede recibir la captura de pantalla de un emulador y emitir la secuencia de taps y escrituras necesaria para recorrer un flujo de usuario, integrándose en pipelines de QA que sustituyen scripts frágiles basados en coordenadas fijas.
- Asistentes de accesibilidad en dispositivos móviles: dado que observa la pantalla y traduce la intención del usuario en acciones concretas, puede servir como capa de control para personas con dificultades motoras que prefieran dictar tareas en lugar de manipular la interfaz.
- Agentes de automatización de tareas administrativas en apps: completar formularios, navegar entre pantallas y responder diálogos en aplicaciones empresariales instaladas en Android, aprovechando la ventana de 262.144 tokens para conservar el contexto de pasos anteriores.
- Investigación en agentes GUI: el modelo y su familia (0,8B a 9B) permiten reproducir el bucle de coevolución datos-modelo del paper de Sico y comparar estrategias de entrenamiento sobre AndroidWorld.
- Despliegue local en Apple Silicon: la cuantización MLX de 3 bits (5,9 GB) permite ejecutar el agente en un Mac con memoria unificada moderada mediante `mlx-lm` o `mlx-vlm`, útil para prototipos y demos sin GPU dedicada.
- Evaluación de cuantización: esta ficha y sus variantes 4/6/8 bits sirven como referencia para medir el compromiso entre tamaño y fidelidad (KL y acuerdo top-1) al comprimir modelos multimodales.
- Generación de datos sintéticos de interacción: las trayectorias emitidas por el modelo pueden alimentar el SMG de cada aplicación y generar tareas de cobertura para futuras rondas de entrenamiento.

## Benchmarks y rendimiento

La model card proporciona métricas de fidelidad de la cuantización frente a BF16 (medidas en NVIDIA H200 con `mlx-lm`), no benchmarks de tareas GUI. No se han publicado resultados de benchmarks de tareas (AndroidWorld u otros) en la información disponible para esta variante cuantizada.

| Cuantización | Tamaño | WikiText-2 KL | Top-1 | Chat KL | Held-out KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs 3-bit | 5,89 GB | 0,084763 | 86,85 % | 0,089093 | 0,080437 | 87,86 % |
| Xylolabs MLX 4-bit | 6,57 GB | 0,027531 | 92,18 % | 0,026796 | 0,026708 | 92,83 % |
| Xylolabs MLX 6-bit | 8,19 GB | 0,003467 | 97,21 % | 0,002962 | 0,003047 | 97,55 % |
| Xylolabs MLX 8-bit | 10,43 GB | 0,001109 | 98,39 % | 0,001074 | 0,000842 | 98,60 % |

La columna Ans7 aparece vacía ("-") en todos los casos. El modelo base Sico-GUI-9B se evalúa en AndroidWorld (116 tareas) con la tasa de éxito como métrica, pero los valores concretos no están incluidos en la información proporcionada.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: alrededor de 5,9 GB de pesos en 3 bits más el codificador visual en BF16 y el overhead de activaciones y KV cache; se recomienda al menos 8-10 GB de memoria unificada o VRAM.
- GPU recomendadas: el formato MLX está orientado a Apple Silicon (series M1/M2/M3/M4 con memoria unificada); la evaluación de fidelidad se realizó en NVIDIA H200 con `mlx-lm`, aunque el despliegue típico es en Mac.
- Compatibilidad con GPU de consumo: cabe en Mac con 16 GB o más de memoria unificada; en GPUs NVIDIA de consumo no es el formato nativo (requeriría conversión a GGUF/AWQ/GPTQ).
- Opciones de despliegue: `mlx-lm` y `mlx-vlm` (comando de ejemplo en la model card: `mlx_lm.generate --model Xylolabs/Sico-GUI-9B-MLX-3bit --prompt "Hello"`). No se documentan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Sico-GUI-9B-MLX-3bit | 9B | 262.144 | MLX 3-bit (safetensors) | MIT | Cuantización OBS, codificador visual BF16, 5,89 GB |
| Xylolabs/Sico-GUI-9B-MLX-4bit | 9B | 262.144 | MLX 4-bit | MIT | 6,57 GB, top-1 92,18 % |
| Xylolabs/Sico-GUI-9B-MLX-8bit | 9B | 262.144 | MLX 8-bit | MIT | 10,43 GB, top-1 98,39 % |
| microsoft/Sico-GUI-9B | 9B | 262.144 | safetensors (BF16) | MIT | Modelo base original de Microsoft Research |
| microsoft/Sico-GUI-4B | 4B | No disponible | No disponible | MIT | Variante menor de la misma familia |

No se dispone de datos de benchmarks de tareas para comparar directamente con otros agentes GUI (por ejemplo, modelos de la misma categoría en AndroidWorld), por lo que la comparativa se limita a variantes de cuantización y tamaños de la propia familia Sico.

## Limitaciones y advertencias

- La cuantización a 3 bits degrada la fidelidad frente a BF16: KL de 0,0848 en WikiText-2 y 86,85 % de acuerdo top-1, frente a 98,39 % en 8 bits. Para tareas sensibles a precisión se recomienda la variante 4, 6 u 8 bits.
- El modelo está especializado en GUI de Android; su uso fuera de ese dominio (texto general, otras plataformas) no está validado en la información disponible.
- Riesgo de alucinación en la identificación de elementos de la interfaz y en la emisión de acciones JSON: el agente actúa sobre la pantalla real, por lo que un error puede tener consecuencias en el dispositivo.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Idiomas soportados: no disponibles; la model card no detalla cobertura lingüística.
- Restricciones de licencia: MIT permite uso comercial, pero conviene verificar las condiciones del modelo base `microsoft/Sico-GUI-9B` y de Qwen3.5-9B.
- El formato MLX limita el despliegue a entornos Apple Silicon o a herramientas compatibles; no hay pesos GGUF ni AWQ publicados para esta variante.
- La información de evaluación de tareas GUI (AndroidWorld) no está incluida en la ficha; no debe asumirse un rendimiento concreto sin consultar la documentación del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Sico-GUI-9B-MLX-3bit
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-9B
- Variante 4-bit: https://huggingface.co/Xylolabs/Sico-GUI-9B-MLX-4bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Sico-GUI-9B-MLX-6bit
- Variante 8-bit: https://huggingface.co/Xylolabs/Sico-GUI-9B-MLX-8bit
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/sico-gui-9b-mlx-3bit/
- Repositorio mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
- Repositorio Sico (Microsoft): https://github.com/microsoft/Sico
- Paper Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Colección Sico-GUI en Hugging Face: https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- Harness de Sico-GUI: https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- Publicación Microsoft Research: https://www.microsoft.com/en-us/research/publication/agentic-evolution-from-self-improving-agents-to-co-evolving-human-ai-systems/
- AndroidWorld: https://github.com/google-research/android_world
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
