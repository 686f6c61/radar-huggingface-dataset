# Xylolabs/Sico-GUI-2B-MLX-3bit

## Resumen

Sico-GUI-2B-MLX-3bit es la versión cuantizada a 3 bits en formato MLX del modelo multimodal Sico-GUI-2B desarrollado por Microsoft Research dentro del proyecto Sico. El modelo original es un agente de interfaz gráfica (GUI agent) para Android que observa la pantalla del teléfono mediante capturas y ejecuta acciones estructuradas —tap, type, scroll, navigate, answer— para completar tareas de usuario de extremo a extremo. Esta variante concreta la publica Xylolabs y está pensada para ejecutarse con las librerías `mlx-lm` y `mlx-vlm` en hardware Apple Silicon.

El modelo base parte de Qwen3.5-2B, un transformer decoder-only multimodal (imagen + texto a texto) de 2.000 millones de parámetros con una ventana de contexto de 262.144 tokens. Se ha afinado durante siete rondas de un proceso de co-evolución datos-modelo propio de Microsoft, en el que las trayectorias de interacción generadas por el modelo alimentan la siguiente iteración de datos de entrenamiento. El resultado es un agente especializado en automatización de tareas móviles, no un modelo de chat generalista.

La relevancia de esta ficha reside en que ofrece una alternativa de bajo peso (1,75 GB) para desplegar un agente GUI en local sobre Mac, manteniendo el codificador visual en BF16 mientras el resto de pesos se cuantizan a 3 bits con cuantización OBS. Es un caso de uso muy específico —automatización Android— pero con implicaciones prácticas claras para testeo de aplicaciones, accesibilidad y pipelines de QA móvil.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only multimodal (imagen + texto a texto), basado en Qwen3.5-2B |
| Parámetros totales | 2B (modelo base); recuento del repo sin verificar |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantización | 3 bits (MLX, cuantización OBS); codificador visual en BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX) |
| Tamaño del repo | 1,8 GB |
| Librería | mlx |
| Pipeline | image-text-to-text |
| Modelo base | microsoft/Sico-GUI-2B |
| Fecha de publicación | 4 de diciembre de 2026 (base); 5 de diciembre de 2026 (cuantización) |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only multimodal que combina un codificador visual con el backbone de lenguaje de Qwen3.5-2B. Recibe como entrada la tarea del usuario en texto, la captura de pantalla actual y resúmenes de los pasos previos, y produce como salida un bloque de razonamiento seguido de un bloque de llamada a herramienta con una acción JSON etiquetada en XML. Esta variante MLX mantiene el codificador visual en BF16 y cuantiza el resto a 3 bits mediante cuantización OBS (Optimal Brain Surgeon), un método que minimiza el error de reconstrucción capa a capa en lugar de aplicar redondeo uniforme.

El entrenamiento del modelo base se realizó entre octubre y diciembre de 2026 sobre 8 GPUs NVIDIA H20 durante 3,2 días en total, distribuidos en siete rondas. Cada ronda acopla dos procesos: por un lado, un modelo más fuerte explora y genera trayectorias que enriquecen el State Machine Graph (SMG) de cada aplicación; por otro, esas trayectorias se convierten en tareas de corrección y cobertura, además de datos de capacidad sintéticos para la siguiente ronda. No se especifica en la información disponible el número exacto de tokens de entrenamiento ni la composición detallada del dataset, ni si se aplicó RLHF o DPO.

## Capacidades

- Comprensión de capturas de pantalla de Android y razonamiento sobre el estado de la interfaz.
- Emisión de acciones estructuradas: tap, type, scroll, navigate y answer.
- Generación de un bloque de razonamiento y resumen de paso antes de cada acción, lo que facilita la depuración de trayectorias.
- Llamada a herramientas mediante JSON etiquetado en XML, integrable en bucles de agente.
- Razonamiento multi-paso con memoria de pasos previos resumida en el contexto.
- Ventana de contexto de 262.144 tokens, adecuada para tareas largas con muchas interacciones acumuladas.
- Capacidad multimodal imagen-texto a texto (no se documenta soporte de audio ni vídeo).
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- **Automatización de pruebas de aplicaciones Android**: el modelo puede ejecutar flujos de navegación definidos por el equipo de QA sobre un emulador o dispositivo real, emitiendo taps y scrolls a partir de capturas, y reduciendo el mantenimiento de scripts de UI frágiles.
- **Asistencia de accesibilidad**: integrado en una app de asistencia, el agente interpreta la pantalla y ejecuta acciones en nombre de usuarios con dificultades motoras, traduciendo instrucciones en lenguaje natural a gestos concretos.
- **Automatización de tareas repetitivas en el móvil**: configuración de ajustes, gestión de notificaciones o rellenado de formularios en apps corporativas, donde el agente observa el estado y encadena acciones hasta completar el objetivo.
- **Generación de datos de entrenamiento para agentes**: al ejecutarse en local sobre Mac, sirve para generar trayectorias sintéticas de interacción que alimenten pipelines de investigación en agentes GUI.
- **Evaluación de robustez de interfaces**: el modelo puede usarse como "usuario sintético" que recorre pantallas y detecta puntos de fricción en el diseño de flujos de onboarding o checkout.
- **Prototipado rápido en local**: gracias a su tamaño de 1,75 GB y al soporte de `mlx-lm`/`mlx-vlm`, un desarrollador puede validar ideas de agente GUI en un Mac sin depender de GPUs en la nube.
- **Integración en pipelines de CI/CD móvil**: combinado con AndroidWorld u otros harness de evaluación, permite medir la tasa de éxito de tareas de extremo a extremo en cada build.

## Benchmarks y rendimiento

La model card de la cuantización reporta métricas de fidelidad frente al modelo BF16, medidas en NVIDIA H200 con `mlx-lm` sobre WikiText-2, chat y texto retenido. No se reportan resultados de tareas GUI (AndroidWorld) para esta variante cuantizada.

| Cuantización | Tamaño | WikiText-2 KL | Top-1 | Chat KL | Held-out KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 3-bit | 1,75 GB | 0,135475 | 81,45 % | 0,194375 | 0,135396 | 81,19 % |
| Xylolabs MLX 4-bit | 1,88 GB | 0,044413 | 88,77 % | 0,064657 | 0,045332 | 89,16 % |
| Xylolabs MLX 6-bit | 2,19 GB | 0,005921 | 95,31 % | 0,006376 | 0,006089 | 95,29 % |
| Xylolabs MLX 8-bit | 2,66 GB | 0,001369 | 97,77 % | 0,001343 | 0,001313 | 97,94 % |

Para el modelo base, la model card incluye resultados parciales en AndroidWorld (116 tareas). El único dato completo visible es el de Sico-GUI-0.8B (Qwen3.5 base: 12,4 %; Sico-GUI: 29,0 %; Δ +16,7). No se proporcionan cifras de AndroidWorld para Sico-GUI-2B en la información disponible.

## Requisitos de hardware

- **VRAM/ memoria unificada estimada**: el repo pesa 1,8 GB, por lo que la inferencia requiere del orden de 2-3 GB de memoria unificada, incluyendo overhead de runtime y KV cache para contextos moderados.
- **Hardware objetivo**: Apple Silicon (M1/M2/M3/M4 y superiores) con `mlx-lm` y `mlx-vlm`. La model card indica que las mediciones de fidelidad se hicieron en NVIDIA H200, pero el formato MLX está pensado para Mac.
- **GPU consumer**: cabe holgadamente en cualquier Mac con 8 GB o más de memoria unificada. No está pensado para GPUs NVIDIA/AMD convencionales sin conversión previa.
- **Opciones de despliegue**: `mlx_lm.generate` para texto y `mlx-vlm` para inferencia multimodal; también puede integrarse en scripts Python que usen la API de MLX. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este formato.
- **Latencia y throughput**: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Sico-GUI-2B-MLX-3bit (esta ficha) | 2B | 262.144 | Agente GUI Android | MIT | Hugging Face (MLX) |
| microsoft/Sico-GUI-2B (BF16) | 2B | 262.144 | Agente GUI Android | MIT | Hugging Face |
| microsoft/Sico-GUI-4B | 4B | no disponible | Agente GUI Android | MIT | Hugging Face |
| microsoft/Sico-GUI-0.8B | 0,8B | no disponible | Agente GUI Android | MIT | Hugging Face |

No se dispone de datos de benchmarks comparativos entre estas variantes en la información proporcionada, salvo el resultado parcial de AndroidWorld para la variante de 0,8B. Para alternativas fuera de la familia Sico (por ejemplo, otros agentes GUI open source) no se ha encontrado información en la búsqueda disponible.

## Limitaciones y advertencias

- **Especialización estrecha**: el modelo está afinado exclusivamente para tareas GUI en Android; su rendimiento en conversación general, código o matemáticas no está documentado y probablemente sea limitado.
- **Pérdida de fidelidad por cuantización**: la cuantización a 3 bits reduce la concordancia top-1 al 81,45 % frente al BF16, con una KL de 0,135 en WikiText-2. Para tareas GUI sensibles a errores de un solo paso, esto puede traducirse en fallos de acción.
- **Riesgo de alucinación de acciones**: como agente que emite JSON estructurado, puede generar acciones inválidas o referirse a elementos de la pantalla que no existen; se recomienda validación y reintentos en producción.
- **Dependencia de capturas de pantalla**: la calidad de la inferencia depende de la resolución y el estado visual de la captura; cambios de tema, idioma o densidad de píxeles pueden degradar el rendimiento.
- **Idiomas**: no se especifica qué idiomas soporta; asumir multilingüismo no está justificado.
- **Licencia MIT**: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.5-2B y del proyecto Sico por si hubiera términos adicionales no reflejados en la model card de la cuantización.
- **Ecosistema limitado**: al ser un formato MLX, no es directamente portable a GPUs NVIDIA sin conversión; esto restringe su uso en infraestructura de servidor convencional.
- **Sin datos de benchmarks GUI para esta variante**: no hay evidencia publicada de la tasa de éxito en AndroidWorld para la versión de 3 bits, por lo que su idoneidad en producción debe validarse empíricamente.

## Enlaces

- [Xylolabs/Sico-GUI-2B-MLX-3bit en Hugging Face](https://huggingface.co/Xylolabs/Sico-GUI-2B-MLX-3bit)
- [microsoft/Sico-GUI-2B (modelo base)](https://huggingface.co/microsoft/Sico-GUI-2B)
- [Colección Sico-GUI en Hugging Face](https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4)
- [Paper de Sico-GUI](https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf)
- [Repositorio GitHub del proyecto Sico](https://github.com/microsoft/Sico)
- [Harness de Sico-GUI](https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui)
- [Publicación de Microsoft Research sobre agentic evolution](https://www.microsoft.com/en-us/research/publication/agentic-evolution-from-self-improving-agents-to-co-evolving-human-ai-systems/)
- [AndroidWorld (benchmark)](https://github.com/google-research/android_world)
- [Qwen/Qwen3.5-2B (modelo base del backbone)](https://huggingface.co/Qwen/Qwen3.5-2B)
- [Xylolabs/Sico-GUI-2B-MLX-4bit](https://huggingface.co/Xylolabs/Sico-GUI-2B-MLX-4bit)
- [Xylolabs/Sico-GUI-2B-MLX-6bit](https://huggingface.co/Xylolabs/Sico-GUI-2B-MLX-6bit)
- [Xylolabs/Sico-GUI-2B-MLX-8bit](https://huggingface.co/Xylolabs/Sico-GUI-2B-MLX-8bit)
