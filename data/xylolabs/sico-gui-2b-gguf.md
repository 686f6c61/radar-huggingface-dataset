# Xylolabs/Sico-GUI-2B-GGUF

## Resumen

Sico-GUI-2B-GGUF es la versión cuantizada en formato GGUF del modelo multimodal Sico-GUI-2B de Microsoft Research, un agente de interfaz gráfica (GUI) especializado en Android. El modelo original, desarrollado por el equipo Sico de Microsoft, observa la pantalla del teléfono mediante capturas de imagen y emite acciones estructuradas (tap, type, scroll, navigate, answer) para completar tareas de forma autónoma. Esta versión GGUF, publicada por Xylolabs, permite ejecutar el modelo en llama.cpp con cuantizaciones que van desde Q2_K (0,81 GB) hasta Q8_0 (2,01 GB), incluyendo los proyectores multimodales mmproj en BF16 y Q8_0.

El modelo base se construye sobre Qwen3.5-2B mediante un proceso de co-evolución datos-modelo en siete rondas, en el que las trayectorias de interacción del agente alimentan la siguiente generación de datos de entrenamiento. Con 1.881.825.088 parámetros y una ventana de contexto de 262.144 tokens, está diseñado específicamente para control de dispositivos Android, no como un modelo de propósito general. La relevancia actual reside en que demuestra que un modelo de solo 2B parámetros puede actuar como agente GUI competente cuando se entrena con datos de interacción reales y se cuantiza para despliegue en hardware modesto.

La licencia MIT tanto del modelo base como de la cuantización facilita su uso comercial e integración en productos, algo poco habitual en modelos de agentes GUI de esta categoría.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LM multimodal decoder-only (imagen + texto → texto) |
| Parametros totales | 1.881.825.088 (≈2B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Q2_K, IQ3_M, IQ4_XS, IQ4_NL, Q4_K_M, Q5_K_M, Q6_K, Q8_0; proyectores mmproj en BF16 y Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only multimodal que combina un codificador de imagen con un LM de texto para procesar capturas de pantalla junto con la tarea del usuario y resúmenes de pasos previos. La salida se estructura en un bloque de razonamiento y resumen del paso, seguido de un bloque de llamada a herramienta con una acción JSON etiquetada en XML. El modelo base es Qwen3.5-2B, fine-tuneado durante siete rondas de co-evolución datos-modelo: en cada ronda, un modelo más fuerte explora trayectorias que enriquecen el State Machine Graph (SMG) de cada aplicación, generando nuevas tareas y datos de entrenamiento. El entrenamiento se realizó entre octubre y diciembre de 2026 con 8 GPUs NVIDIA H20 durante 3,2 días en total.

La cuantización GGUF fue realizada por Xylolabs con OBS/GPTQ e incluye los proyectores multimodales necesarios para el procesamiento de imágenes. El repositorio ocupa 11,6 GB en total e incluye archivos de benchmark detallados (BENCHMARKS.md) con métricas de divergencia KL frente a BF16 en WikiText-2, chat y texto reservado.

## Capacidades

- Control de interfaz gráfica de Android: emite acciones estructuradas (tap, type, scroll, navigate, answer) a partir de capturas de pantalla.
- Razonamiento multi-paso: genera un bloque de razonamiento y resumen antes de cada acción, permitiendo cadenas de decisión secuenciales.
- Procesamiento multimodal imagen-texto: interpreta capturas de pantalla junto con la tarea del usuario.
- Llamada a herramientas estructurada: salida en formato JSON etiquetado en XML, compatible con pipelines de agentes.
- Comprensión de contexto largo: ventana de 262.144 tokens que permite mantener el historial completo de interacciones y resúmenes de pasos previos.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo de razonamiento: el modelo produce un bloque de razonamiento explícito antes de la acción (etiquetas think en la model card del modelo base).

## Casos de uso

- Automatización de pruebas de aplicaciones Android: el modelo puede ejecutar flujos de prueba end-to-end sobre emuladores o dispositivos reales, interpretando la pantalla y emitiendo acciones, lo que reduce la necesidad de scripts de prueba frágiles.
- Asistentes de accesibilidad: integrado en una aplicación que traduzca instrucciones en lenguaje natural a acciones sobre la interfaz, el modelo permite a usuarios con dificultades motoras operar el teléfono mediante comandos de voz.
- Automatización de tareas repetitivas en dispositivos: configuración de ajustes, gestión de notificaciones o navegación por menús complejos, aprovechando la ventana de contexto de 262.144 tokens para mantener el estado de la tarea.
- Agentes de soporte remoto: un sistema que recibe una descripción del problema del usuario y ejecuta pasos de diagnóstico en el dispositivo, guiado por el razonamiento multi-paso del modelo.
- Investigación en agentes GUI: el formato GGUF y las cuantizaciones de bajo bit permiten experimentar con el modelo en hardware de consumo, facilitando la reproducibilidad en entornos académicos.
- Despliegue en dispositivos de borde: la cuantización Q4_K_M (1,23 GB) permite ejecutar el modelo en teléfonos de gama alta o mini-PCs con llama.cpp, habilitando agentes locales sin dependencia de la nube.
- Generación de datos sintéticos de interacción: el modelo puede generar trayectorias de ejemplo para entrenar otros agentes o para aumentar datasets de investigación en el dominio GUI.

## Benchmarks y rendimiento

La model card del repositorio GGUF proporciona métricas de fidelidad de cuantización frente a BF16, medidas en NVIDIA H200 con llama.cpp (-ngl 99):

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Chat KL | Held-out KL | Top-1 | Ans7 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q2_K | 0,81 GB | 0,357883 | 70,90% | 0,508826 | 0,342310 | 72,34% | 5/7 |
| IQ3_M | 1,04 GB | 0,084936 | 84,62% | 0,114182 | 0,086560 | 84,42% | 6/7 |
| IQ4_XS | 1,11 GB | 0,044363 | 88,95% | 0,067400 | 0,047889 | 88,94% | 6/7 |
| IQ4_NL | 1,23 GB | 0,030678 | 90,86% | 0,046868 | 0,031341 | 90,56% | 6/7 |
| Q4_K_M | 1,23 GB | 0,026833 | 91,22% | 0,042757 | 0,027232 | 91,23% | 6/7 |
| Q5_K_M | 1,49 GB | 0,008156 | 95,02% | 0,012730 | 0,007880 | 95,38% | 6/7 |
| Q6_K | 1,64 GB | 0,003654 | 96,33% | 0,005114 | 0,003739 | 96,55% | 6/7 |
| Q8_0 | 2,01 GB | 0,001676 | 97,54% | 0,002638 | 0,001901 | 97,36% | 6/7 |

No se han publicado en la información disponible resultados de benchmarks de tarea (como AndroidWorld) para esta versión cuantizada. La model card del modelo base menciona evaluación en AndroidWorld (116 tareas) con tasa de éxito, pero el dato numérico no está incluido en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 1,5 GB (Q2_K con proyector Q8_0) y 3,5 GB (Q8_0 con proyector BF16), incluyendo overhead de llama.cpp.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; para máximo rendimiento, NVIDIA H200 o A100 según las pruebas del autor. En consumer, RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090 funcionan sin problema.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU dedicada moderna (GTX 1660 6 GB en adelante) e incluso en iGPU con memoria unificada suficiente.
- Opciones de despliegue: llama.cpp (llama-server, llama-cli), Ollama (mediante importación de GGUF), y cualquier runtime compatible con GGUF y proyectores multimodales. El comando de referencia es `llama-server -hf Xylolabs/Sico-GUI-2B-GGUF:Q4_K_M --mmproj mmproj-BF16.gguf --jinja`.
- Latencia y throughput: no disponibles en la información proporcionada. El tamaño reducido del modelo sugiere latencias bajas en GPU de consumo, pero no se aportan cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---:|---|---|---|---|
| Sico-GUI-2B (base) | ≈2B | 262.144 | MIT | safetensors | Modelo original de Microsoft, requiere framework multimodal completo |
| Sico-GUI-2B-GGUF (este) | ≈2B | 262.144 | MIT | GGUF | Cuantizado para llama.cpp, incluye mmproj |
| Sico-GUI-0.8B | ≈0,8B | no disponible | MIT | safetensors | Variante más pequeña de la misma familia |
| Sico-GUI-4B | ≈4B | no disponible | MIT | safetensors | Variante más grande de la misma familia |
| Sico-GUI-9B | ≈9B | no disponible | MIT | safetensors | Variante más grande de la misma familia |

No se dispone en la información proporcionada de comparativas con modelos de agentes GUI de otros fabricantes (por ejemplo, familias de agentes Android de Google o Alibaba). Los datos de rendimiento de tarea del modelo base no están incluidos, por lo que no es posible establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- Especialización estrecha: el modelo está entrenado exclusivamente para control de GUI Android; su rendimiento en tareas de texto general, código o matemáticas no está documentado y probablemente sea limitado.
- Riesgo de alucinación de acciones: como agente que emite acciones estructuradas, puede generar taps o tipos en coordenadas incorrectas, con consecuencias reales si se ejecuta en un dispositivo sin supervisión.
- Idiomas: no se especifican los idiomas soportados; la model card no detalla la composición lingüística del entrenamiento.
- Dependencia de la calidad de la captura de pantalla: el rendimiento se degrada si las imágenes son de baja resolución, tienen ruido o contienen elementos no vistos en entrenamiento.
- Cuantizaciones agresivas: Q2_K muestra una divergencia KL alta (0,358 en WikiText-2) y solo 5/7 en Ans7; para producción se recomienda Q4_K_M o superior.
- Licencia MIT: permite uso comercial sin restricciones adicionales, pero el modelo base Qwen3.5-2B puede tener sus propias condiciones que conviene verificar.
- Fecha de publicación futura: el repositorio indica creación en diciembre de 2026; verificar la disponibilidad real y posibles actualizaciones.
- Sin datos de benchmarks de tarea para la versión GGUF: las métricas publicadas miden fidelidad de cuantización, no éxito en tareas AndroidWorld.

## Enlaces

- Repositorio Hugging Face de la cuantización: https://huggingface.co/Xylolabs/Sico-GUI-2B-GGUF
- Modelo base en Hugging Face: https://huggingface.co/microsoft/Sico-GUI-2B
- Familia Sico-GUI (colección): https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- Paper Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Repositorio GitHub del proyecto Sico: https://github.com/microsoft/Sico
- Código del harness de evolución: https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- Publicación de Microsoft Research sobre evolución agéntica: https://www.microsoft.com/en-us/research/publication/agentic-evolution-from-self-improving-agents-to-co-evolving-human-ai-systems/
- AndroidWorld (benchmark): https://github.com/google-research/android_world
- Modelo base Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
