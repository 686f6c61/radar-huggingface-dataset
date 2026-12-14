# Xylolabs/Sico-GUI-9B-MLX-8bit

## Resumen

Sico-GUI-9B-MLX-8bit es una cuantización en 8 bits del modelo multimodal Sico-GUI-9B de Microsoft Research, publicada por Xylolabs para su uso con la librería MLX de Apple (mlx-lm y mlx-vlm). El modelo original es un agente de interfaz gráfica (GUI agent) para Android que observa la pantalla del dispositivo mediante capturas de pantalla y ejecuta acciones estructuradas —tap, type, scroll, navigate, answer— para completar tareas de extremo a extremo. Esta versión cuantizada conserva el codificador visual en BF16 y aplica cuantización de 8 bits con OBS al resto de los pesos, con una degradación mínima respecto al modelo BF16 original.

El modelo base se construye sobre Qwen3.5-9B mediante un proceso de "co-evolución datos-modelo" en siete rondas, en el que las trayectorias generadas por el agente alimentan la siguiente iteración de datos de entrenamiento. Con 9.000 millones de parámetros y una ventana de contexto de 262.144 tokens, está diseñado específicamente para el dominio de automatización de dispositivos Android, no como un modelo de propósito general.

Esta ficha se centra en la variante MLX-8bit, relevante para desarrolladores que quieran ejecutar el agente en hardware Apple Silicon con una fidelidad cercana al modelo original (KL de 0,001109 en WikiText-2 y 98,39 % de acuerdo top-1 frente a BF16) ocupando 10,43 GB en disco.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only multimodal (imagen + texto → texto), basado en Qwen3.5-9B |
| Parametros totales | 9B (modelo base); recuento del repo sin verificar |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | 8 bits (OBS) sobre pesos del LM; codificador visual en BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), librería mlx |
| Tamano del repo | 10,4 GB |
| Pipeline | image-text-to-text |
| Modelo base | microsoft/Sico-GUI-9B (relación: quantized) |
| Desarrollador de la cuantización | Xylolabs |
| Desarrollador del modelo original | Microsoft Sico (Microsoft Research) |
| Fecha de publicación | 5 de diciembre de 2026 (repo); modelo base 4 de diciembre de 2026 |

## Arquitectura y entrenamiento

El modelo original Sico-GUI-9B es un LM multimodal decoder-only que procesa como entrada la tarea del usuario en texto, la captura de pantalla actual y resúmenes de pasos previos, y emite como salida un bloque de razonamiento y resumen del paso seguido de un bloque de tool-call con una acción JSON etiquetada en XML. Deriva de Qwen3.5-9B y se entrena mediante un bucle de co-evolución datos-modelo: en cada ronda, un modelo más fuerte explora el entorno, produce trayectorias que enriquecen el State Machine Graph (SMG) de cada aplicación, y de ahí se generan tareas de corrección y cobertura junto con datos sintéticos de capacidad para la siguiente ronda. Se completaron siete rondas de entrenamiento entre octubre y noviembre de 2026, con un cómputo total de 8 × NVIDIA H20 durante 4,5 días.

La variante MLX-8bit aplica cuantización de 8 bits con el método OBS (Optimal Brain Surgeon) a los pesos del modelo de lenguaje, manteniendo el codificador visual en BF16 para preservar la calidad de la representación de imágenes. Según la model card, se midió la fidelidad frente al modelo BF16 en WikiText-2, datos de chat y texto reservado, obteniendo divergencias KL muy bajas y un acuerdo top-1 superior al 98 %. No se detalla la composición exacta del dataset de entrenamiento ni el uso de RLHF/DPO en la información disponible.

## Capacidades

- Percepción visual de capturas de pantalla de Android para interpretar el estado de la interfaz.
- Generación de acciones estructuradas de GUI: tap, type, scroll, navigate y answer, emitidas como JSON etiquetado en XML.
- Razonamiento multi-paso con bloque de razonamiento explícito y resumen del paso antes de cada acción.
- Tool calling / function calling mediante el bloque de tool-call estructurado.
- Operación como agente autónomo de extremo a extremo en tareas de dispositivo Android.
- Comprensión de la tarea del usuario en texto y del historial resumido de pasos previos.
- Ventana de contexto larga (262.144 tokens) para mantener el estado de tareas prolongadas.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Automatización de pruebas de aplicaciones Android: el agente puede ejecutar flujos de usuario reales sobre capturas de pantalla, sirviendo como runner de pruebas end-to-end guiado por objetivos en lenguaje natural.
- Asistente de accesibilidad en el dispositivo: interpretar la pantalla y ejecutar acciones por el usuario (rellenar formularios, navegar menús) para personas con dificultades motoras.
- Automatización de tareas repetitivas en apps: el modelo puede completar secuencias como configurar ajustes, gestionar notificaciones o realizar compras guiadas, emitiendo acciones estructuradas paso a paso.
- Agente de soporte remoto: dado un objetivo descrito por el usuario, el modelo inspecciona la pantalla y propone o ejecuta los pasos necesarios, con el bloque de razonamiento como traza auditable.
- Investigación en agentes GUI: la ventana de 262.144 tokens y la salida estructurada lo hacen adecuado para experimentos de razonamiento multi-paso y evaluación en AndroidWorld.
- Generación de datos de trayectorias: al ejecutar tareas y registrar acciones, puede alimentar pipelines de co-evolución datos-modelo similares a los del proyecto Sico.
- Despliegue local en Apple Silicon: la variante MLX-8bit permite ejecutar el agente en un Mac con memoria unificada suficiente, sin depender de GPUs NVIDIA.

## Benchmarks y rendimiento

Fidelidad de la cuantización frente al modelo BF16 (medida en NVIDIA H200 con mlx-lm):

| Cuantización | Tamano | WikiText-2 KL | top-1 | Chat KL | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs 8bit | 10,43 GB | 0,001109 | 98,39 % | 0,001074 | 0,000842 | 98,60 % |
| Xylolabs MLX 6-bit | 8,19 GB | 0,003467 | 97,21 % | 0,002962 | 0,003047 | 97,55 % |
| Xylolabs MLX 4-bit | 6,57 GB | 0,027531 | 92,18 % | 0,026796 | 0,026708 | 92,83 % |
| Xylolabs MLX 3-bit | 5,89 GB | 0,084763 | 86,85 % | 0,089093 | 0,080437 | 87,86 % |

Rendimiento de tarea en AndroidWorld (116 tareas, tasa de éxito en %; media de tres ejecuciones del checkpoint final):

| Modelo | Qwen3.5 (Base) | Sico-GUI | Δ |
|---|---:|---:|---:|
| Sico-GUI-0.8B | 12,4 | 29,0 | +16,7 |

Los resultados de AndroidWorld para las variantes 2B, 4B y 9B no están incluidos en la información proporcionada.

## Requisitos de hardware

- VRAM/memoria estimada: el repo ocupa 10,4 GB; en MLX sobre Apple Silicon se necesita memoria unificada suficiente para cargar los pesos más el codificador visual en BF16 y el contexto, por lo que se recomienda un mínimo de 16 GB de memoria unificada y 24-32 GB para contextos largos.
- GPU recomendadas: el formato es MLX, orientado a Apple Silicon (series M1/M2/M3/M4); la model card reporta mediciones en NVIDIA H200 con mlx-lm, pero el despliegue natural es en Mac.
- Cabe en GPU de consumo: en el ecosistema Apple, sí en equipos con 16 GB o más de memoria unificada; en GPUs NVIDIA de consumo no es el formato objetivo (habría que reconvertir a GGUF u otro runtime).
- Opciones de despliegue: mlx-lm y mlx-vlm (comando `mlx_lm.generate --model Xylolabs/Sico-GUI-9B-MLX-8bit`); para otras plataformas se requeriría conversión a GGUF (llama.cpp/Ollama) o a formatos de vLLM/TGI, no disponibles directamente en este repo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---:|---:|---|---|---|
| Sico-GUI-9B-MLX-8bit (esta ficha) | 9B | 262.144 | MLX safetensors 8-bit | MIT | Cuantización de Xylolabs; agente GUI Android |
| microsoft/Sico-GUI-9B | 9B | 262.144 | safetensors BF16 | MIT | Modelo original de Microsoft; referencia de calidad |
| Xylolabs/Sico-GUI-9B-MLX-4bit | 9B | 262.144 | MLX safetensors 4-bit | MIT | 6,57 GB; top-1 92,83 % frente a BF16 |
| Xylolabs/Sico-GUI-9B-MLX-6bit | 9B | 262.144 | MLX safetensors 6-bit | MIT | 8,19 GB; top-1 97,55 % frente a BF16 |

No se dispone de datos de benchmarks de tarea (AndroidWorld) para las variantes 2B, 4B y 9B en la información proporcionada, por lo que la comparación de rendimiento entre tamaños de la familia Sico-GUI queda incompleta.

## Limitaciones y advertencias

- Dominio restringido: el modelo está especializado en automatización de GUI Android; su rendimiento fuera de ese dominio no está caracterizado.
- Riesgo de alucinación de acciones: al emitir acciones estructuradas sobre una interfaz real, una acción incorrecta puede tener efectos no deseados en el dispositivo; se recomienda supervisión y confirmación en operaciones sensibles.
- Idiomas soportados no declarados: no hay información sobre cobertura multilingüe, lo que limita su uso en entornos no anglófonos sin validación previa.
- Formato MLX: no es directamente desplegable en vLLM, TGI o llama.cpp sin conversión; el ecosistema objetivo es Apple Silicon.
- Recuento de parámetros sin verificar en el repo: el tamaño de 9B procede del modelo base, no de una verificación del recuento de pesos de esta cuantización.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones del modelo base microsoft/Sico-GUI-9B y de Qwen3.5-9B, de los que deriva.
- La cuantización introduce una degradación pequeña pero no nula (KL de 0,001109 en WikiText-2); para aplicaciones con requisitos estrictos de fidelidad, considerar el modelo BF16.
- No se han publicado datos de latencia ni throughput para esta variante.

## Enlaces

- Hugging Face (esta cuantización): https://huggingface.co/Xylolabs/Sico-GUI-9B-MLX-8bit
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-9B
- Cuantización MLX 3-bit: https://huggingface.co/Xylolabs/Sico-GUI-9B-MLX-3bit
- Cuantización MLX 4-bit: https://huggingface.co/Xylolabs/Sico-GUI-9B-MLX-4bit
- Cuantización MLX 6-bit: https://huggingface.co/Xylolabs/Sico-GUI-9B-MLX-6bit
- Colección Sico-GUI en Hugging Face: https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- Paper Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Repositorio GitHub del proyecto Sico: https://github.com/microsoft/Sico
- Harness de evolución (sico-gui): https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- Publicación de Microsoft Research sobre agentic evolution: https://www.microsoft.com/en-us/research/publication/agentic-evolution-from-self-improving-agents-to-co-evolving-human-ai-systems/
- AndroidWorld (benchmark): https://github.com/google-research/android_world
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio de Xylolabs (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- Familia Sico-GUI 0.8B: https://huggingface.co/microsoft/Sico-GUI-0.8B
- Familia Sico-GUI 2B: https://huggingface.co/microsoft/Sico-GUI-2B
- Familia Sico-GUI 4B: https://huggingface.co/microsoft/Sico-GUI-4B
