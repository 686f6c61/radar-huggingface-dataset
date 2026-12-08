# raymerjacque/Electra-Meso-Q4_K_L-GGUF

## Resumen

Electra-Meso es un ajuste fino del modelo base thinkingmachines/Inkling-2-Mini, desarrollado y mantenido por MakuluLinux para su sistema operativo AI-OS (nombre en clave Rift). El modelo parte de una arquitectura transformer con mezcla de expertos (MoE) de 26,4 mil millones de parámetros totales, de los cuales 3,4 mil millones están activos, y un diseño "looped" con 5,4 mil millones de parámetros efectivos. El ajuste se ha orientado a habilidades de escritorio de AI-OS Rift, prompts de identidad y marca, flujos de tool calling y ejemplos de Linux y programación.

La relevancia de esta ficha es doble. Por un lado, documenta un caso concreto de especialización de un modelo MoE para integrarse en un entorno de escritorio Linux con asistente integrado. Por otro, la distribución se realiza exclusivamente en formato GGUF con cuantización Q4_K_L, lo que lo orienta a inferencia local en CPU o GPU de gama media mediante llama.cpp y ecosistemas compatibles.

La información pública disponible es muy limitada: no hay datos de benchmarks, idiomas declarados, pipeline ni detalles sobre el dataset de ajuste más allá de la descripción cualitativa de la model card. Esta ficha refleja únicamente lo declarado por el autor y marca explícitamente como "no disponible" todo aquello que no se ha publicado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) y diseño "looped" (según model card) |
| Parámetros totales | 26,4 mil millones |
| Parámetros activos | 3,4 mil millones (5,4 mil millones efectivos por el diseño looped) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q4_K_L (única publicada en este repositorio) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base thinkingmachines/Inkling-2-Mini: un transformer con mezcla de expertos de 26,4 mil millones de parámetros totales y 3,4 mil millones activos por token, con un mecanismo "looped" que eleva los parámetros efectivos a 5,4 mil millones. La model card no detalla el número de capas, la configuración de expertos, la dimensionalidad de las cabezas de atención ni la longitud de contexto nativa del base.

El ajuste fino se realizó sobre cuatro ejes declarados: habilidades de escritorio de AI-OS Rift, prompts de identidad y marca, flujos de tool calling y ejemplos de Linux y programación. No se especifica el volumen de tokens de ajuste, la composición exacta del dataset, ni si se emplearon técnicas de RLHF, DPO o instrucción supervisada. Tampoco se documenta el proceso de cuantización más allá del resultado final en Q4_K_L.

## Capacidades

- Generación de texto y razonamiento general heredados del modelo base Inkling-2-Mini.
- Tool calling y function calling, reforzados durante el ajuste fino según la model card.
- Flujos de trabajo orientados a agentes de escritorio en Linux (AI-OS Rift).
- Asistencia en programación y ejemplos de Linux, incluidos en el dataset de ajuste.
- Respuestas alineadas con la identidad y marca de MakuluLinux y AI-OS.
- Capacidades multilingües: no disponibles en la información publicada.
- Modo thinking, visión o audio: no disponibles en la información publicada.

## Casos de uso

- Asistente de escritorio integrado en AI-OS Rift: el ajuste específico sobre habilidades de escritorio permite gestionar tareas del sistema operativo mediante tool calling, con respuestas alineadas con la identidad del producto.
- Automatización de tareas en Linux: el modelo puede interpretar instrucciones en lenguaje natural y traducirlas en comandos o secuencias de acciones sobre el sistema, apoyándose en los ejemplos de Linux del ajuste.
- Generación y explicación de código en entornos de desarrollo: útil para autocompletar, revisar o documentar scripts, aunque sin benchmarks publicados que confirmen su calidad frente a modelos de código especializados.
- Integración en pipelines de CI/CD como asistente de revisión: su soporte de tool calling permite conectarlo a herramientas externas para consultar logs, abrir issues o proponer parches.
- Despliegue local en estaciones de trabajo: al distribuirse en GGUF Q4_K_L, puede ejecutarse con llama.cpp u Ollama en equipos sin GPU dedicada de gama alta, lo que facilita prototipos y uso personal.
- Personalización de marca y atención al usuario: los prompts de identidad incluidos en el ajuste permiten mantener un tono y una voz consistentes en asistentes de soporte o documentación de producto.
- Experimentación con modelos MoE de tamaño medio: sirve como referencia para estudiar el comportamiento de un MoE de 26,4B totales y 3,4B activos cuantizado a 4 bits en tareas de agente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con cuantización Q4_K_L sobre 26,4 mil millones de parámetros, el peso de los tensores ronda los 14-16 GB, por lo que se recomienda un mínimo de 16 GB de VRAM o de memoria unificada para cargar el modelo completo en GPU.
- GPU recomendadas: A100 40 GB, H100, RTX 4090 (24 GB) o RTX 3090 (24 GB) para inferencia cómoda en GPU. En GPUs de 16 GB puede requerir offloading parcial a CPU.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090 y, con ajustes, en GPUs de 16 GB mediante offloading parcial de capas a CPU.
- Opciones de despliegue: llama.cpp, Ollama y otros runners compatibles con GGUF. vLLM y TGI no soportan GGUF de forma nativa, por lo que requerirían conversión a otro formato.
- Latencia y throughput: no disponibles. Al ser un MoE con 3,4B parámetros activos, el coste por token es inferior al de un modelo denso de 26,4B, pero no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Electra-Meso (Q4_K_L) | 26,4B totales / 3,4B activos | no disponible | Apache-2.0 | GGUF | Ajuste para AI-OS Rift |
| thinkingmachines/Inkling-2-Mini | 26,4B totales / 3,4B activos | no disponible | Apache-2.0 | no disponible | Modelo base sin ajuste de marca |
| Alternativas MoE de tamaño medio | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la información proporcionada |

No se dispone de información suficiente para establecer una comparativa cuantitativa con otros modelos de la misma categoría.

## Limitaciones y advertencias

- Ausencia total de benchmarks publicados: no es posible evaluar su calidad frente al modelo base ni frente a alternativas.
- El ajuste fino está orientado a AI-OS Rift, lo que puede sesgar las respuestas hacia la identidad y marca de MakuluLinux en contextos donde no se desee.
- Riesgo de alucinación inherente a los modelos de lenguaje, no cuantificado en la información disponible.
- Idiomas soportados no declarados: se desconoce el rendimiento en castellano u otros idiomas distintos del inglés.
- Longitud de contexto no documentada: no se puede garantizar el comportamiento en conversaciones largas o documentos extensos.
- Solo se distribuye una cuantización Q4_K_L, lo que limita el ajuste fino entre calidad y tamaño para distintos hardware.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte documentado.
- El repositorio no registra descargas ni interacciones, por lo que no hay evidencia de validación por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/raymerjacque/Electra-Meso-Q4_K_L-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- MakuluLinux (sitio del mantenedor): no disponible en la información proporcionada
- Paper o blog técnico: no disponible en la información proporcionada
