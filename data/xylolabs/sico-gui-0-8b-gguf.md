# Xylolabs/Sico-GUI-0.8B-GGUF

## Resumen

Sico-GUI-0.8B-GGUF es la versión cuantizada en formato GGUF del modelo multimodal Sico-GUI-0.8B, desarrollado por Microsoft Sico y convertido por Xylolabs. Se trata de un agente de interfaz gráfica (GUI agent) especializado en Android que observa la pantalla del teléfono mediante capturas y actúa en nombre del usuario emitiendo acciones estructuradas como tap, type, scroll, navigate o answer. El modelo parte de Qwen3.5-0.8B y se ha afinado a lo largo de siete rondas de co-evolución dato-modelo, una metodología de bucle cerrado en la que las interacciones del modelo generan nuevos datos de entrenamiento que a su vez refinan el modelo.

La relevancia de esta publicación reside en dos factores. Por un lado, el modelo original es un agente multimodal pequeño (0,8B parámetros) con una ventana de contexto de 262.144 tokens, lo que lo hace viable para despliegue en entornos con recursos limitados. Por otro, esta versión GGUF incluye cuantizaciones desde Q2_K hasta Q8_0 con métricas de divergencia KL medidas contra la referencia BF16 en GPU completa, además de los proyectores multimodales mmproj en BF16 y Q8_0, lo que permite ejecutar el modelo en runtimes de inferencia locales compatibles con GGUF.

El repositorio tiene 4,6 GB de tamaño total y acumula 3.073 descargas desde su publicación el 4 de diciembre de 2026. La licencia es MIT tanto para los pesos originales como para la conversión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only multimodal (imagen + texto → texto) |
| Parametros totales | 752.393.024 (0,8B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Q2_K, IQ3_M, IQ4_XS, IQ4_NL, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (mas mmproj en BF16 y Q8_0) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only multimodal que recibe como entrada la tarea del usuario en texto, la captura de pantalla actual y resúmenes de los pasos previos, y produce como salida un bloque de razonamiento seguido de un bloque de llamada a herramienta con una acción JSON etiquetada en XML. Está afinado a partir de Qwen3.5-0.8B.

El entrenamiento se realizó entre septiembre y noviembre de 2026 sobre 8 GPUs NVIDIA H20 durante 1,5 días en total, distribuidos en siete rondas de co-evolución dato-modelo. En cada ronda, un modelo más potente explora trayectorias que enriquecen el grafo de máquina de estados (SMG) de cada aplicación, generando nuevas tareas y datos de corrección y cobertura para la siguiente iteración. La conversión a GGUF emplea una técnica de cuantización combinada Full-Hessian Block-OBS e Intra-Block GPTQ, y las métricas de precisión se midieron contra la referencia BF16 en GPU completa con un control de auto-KL de 0,000000.

## Capacidades

- Percepción visual de capturas de pantalla de Android para interpretar el estado de la interfaz.
- Generación de acciones estructuradas de GUI: tap, type, scroll, navigate y answer, emitidas como JSON etiquetado en XML.
- Razonamiento multi-paso con bloque de razonamiento y resumen de paso antes de cada acción.
- Ejecución de tareas de extremo a extremo en nombre del usuario dentro de aplicaciones Android.
- Soporte de tool calling mediante el bloque de llamada a herramienta con acción JSON.
- Gestión de contexto largo gracias a la ventana de 262.144 tokens, útil para secuencias de pasos prolongadas.
- Capacidades conversacionales (tag conversational en el repositorio).
- Compatibilidad con endpoints (tag endpoints_compatible).

## Casos de uso

- Automatización de tareas repetitivas en Android: el modelo puede encadenar taps, scrolls y entradas de texto para completar flujos como rellenar formularios o navegar menús de configuración, usando la captura de pantalla como estado observable en cada paso.
- Asistencia a usuarios con movilidad reducida: dado que emite acciones estructuradas en lugar de requerir interacción manual, puede integrarse en herramientas de accesibilidad que ejecuten las acciones en el dispositivo del usuario.
- Testing automatizado de aplicaciones Android: el agente puede recorrerse flujos de UI de extremo a extremo y verificar estados, aprovechando el contexto de 262.144 tokens para mantener el historial completo de una sesión de pruebas larga.
- Agente de atención al cliente dentro de apps: el modelo puede interpretar la pantalla actual del usuario y responder (acción answer) o guiarle mediante acciones concretas, con el bloque de razonamiento como traza auditable.
- Despliegue en dispositivos con recursos limitados: las cuantizaciones desde 0,34 GB (Q2_K) hasta 0,81 GB (Q8_0) permiten ejecutar el modelo en runtimes GGUF locales, incluyendo entornos con poca VRAM o incluso CPU.
- Investigación en co-evolución dato-modelo: el modelo y su familia (2B, 4B, 9B) sirven como referencia reproducible para estudiar cómo las trayectorias de interacción se convierten en datos de entrenamiento en dominios de GUI.
- Generación de datos sintéticos de interacción: las trayectorias que produce el agente pueden alimentar el grafo de máquina de estados de aplicaciones para generar tareas de cobertura y corrección en futuras rondas de entrenamiento.

## Benchmarks y rendimiento

Las métricas publicadas miden la fidelidad de cada cuantización respecto a la referencia BF16 en GPU completa (auto-KL de control 0,000000). No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | Held-out KL | top-1 | Ans7 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q2_K | 0,34 GB | 0,536734 | 64,08% | 0,706117 | 0,575063 | 63,85% | 4/7 |
| IQ3_M | 0,42 GB | 0,135497 | 79,42% | 0,163428 | 0,148101 | 80,64% | 5/7 |
| IQ4_XS | 0,46 GB | 0,068383 | 86,08% | 0,082904 | 0,083923 | 85,23% | 5/7 |
| IQ4_NL | 0,50 GB | 0,046938 | 88,28% | 0,056565 | 0,051812 | 87,55% | 5/7 |
| Q4_K_M | 0,51 GB | 0,043878 | 88,33% | 0,053341 | 0,047594 | 87,90% | 6/7 |
| Q5_K_M | 0,61 GB | 0,011791 | 93,52% | 0,014697 | 0,013062 | 93,79% | 5/7 |
| Q6_K | 0,66 GB | 0,005004 | 95,48% | 0,005927 | 0,005884 | 95,80% | 6/7 |
| Q8_0 | 0,81 GB | 0,002164 | 97,23% | 0,002476 | 0,002741 | 96,92% | 6/7 |

## Requisitos de hardware

- VRAM estimada para inferencia: desde aproximadamente 0,5 GB para Q2_K hasta alrededor de 1 GB para Q8_0, sumando el proyector multimodal mmproj (BF16 o Q8_0) y el overhead del runtime.
- GPU recomendadas: cualquier GPU consumer con al menos 2-4 GB de VRAM libre es suficiente; también viable en CPU por el tamaño reducido de las cuantizaciones.
- Cabe en GPU consumer: sí, en modelos como RTX 3060, RTX 4060, RTX 4090 y equivalentes, e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: llama.cpp y runtimes compatibles con GGUF que soporten el modelo base microsoft/Sico-GUI-0.8B; se requiere una versión del runtime que dé soporte explícito a dicho modelo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---:|---:|---|---|---|
| Sico-GUI-0.8B (este, GGUF) | 0,8B | 262.144 | MIT | GGUF | Agente GUI Android multimodal |
| Sico-GUI-2B | 2B | no disponible | MIT | no disponible | Misma familia, mayor tamano |
| Sico-GUI-4B | 4B | no disponible | MIT | no disponible | Misma familia, mayor tamano |
| Sico-GUI-9B | 9B | no disponible | MIT | no disponible | Misma familia, mayor tamano |

No se dispone de datos de rendimiento comparativo entre los miembros de la familia ni frente a otros agentes GUI en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado en GUI de Android; su uso fuera de ese dominio (texto general, código, matemáticas) no está validado y probablemente sea deficiente.
- No se han publicado evaluaciones de sesgos, alucinación o robustez frente a capturas de pantalla adversarias.
- La información sobre idiomas soportados no está disponible; el comportamiento multilingüe no está documentado.
- Las cuantizaciones bajas (Q2_K, IQ3_M) degradan notablemente la fidelidad: Q2_K baja a 64,08% de top-1 en WikiText-2 y solo acierta 4/7 en Ans7, por lo que no se recomienda para producción.
- La ventana de 262.144 tokens es amplia, pero el coste computacional de procesar historiales muy largos de capturas de pantalla puede ser elevado en hardware limitado.
- Aunque la licencia es MIT, el uso en producción como agente que ejecuta acciones sobre dispositivos reales requiere controles de seguridad externos (validación de acciones, límites de permisos) que el modelo no incorpora.
- El modelo emite acciones JSON etiquetadas en XML; un parseo incorrecto por parte del runtime puede provocar fallos silenciosos en la ejecución.
- No se documentan tasas de éxito en tareas reales de extremo a extremo en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Sico-GUI-0.8B-GGUF
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-0.8B
- Colección Sico-GUI en Hugging Face: https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- Paper Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Repositorio GitHub Sico: https://github.com/microsoft/Sico
- Código del harness (model-evolver/sico-gui): https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- Publicación Microsoft Research sobre agentic evolution: https://www.microsoft.com/en-us/research/publication/agentic-evolution-from-self-improving-agents-to-co-evolving-human-ai-systems/
- Repositorio de la herramienta de cuantización (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- Sico-GUI-2B: https://huggingface.co/microsoft/Sico-GUI-2B
- Sico-GUI-4B: https://huggingface.co/microsoft/Sico-GUI-4B
- Sico-GUI-9B: https://huggingface.co/microsoft/Sico-GUI-9B
- Qwen3.5-0.8B (modelo base del que parte el fine-tuning): https://huggingface.co/Qwen/Qwen3.5-0.8B
