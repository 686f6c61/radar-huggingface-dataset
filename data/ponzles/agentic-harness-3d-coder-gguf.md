# ponzles/Agentic-Harness-3D-Coder-GGUF

## Resumen

Agentic-Harness-3D-Coder-GGUF es una cuantización en formato GGUF de un modelo de fusión (merge) construido sobre Qwen3.8-27B, publicado por el usuario ponzles en Hugging Face. El modelo está orientado a generación de código agéntico con especial énfasis en gráficos 3D, combinando capacidades de codificación general (software engineering) con generación de escenas y shaders para herramientas como Blender, Three.js y GLSL. El pipeline declarado es image-text-to-text, lo que indica soporte de entrada multimodal con visión.

El modelo resulta de la fusión de al menos ocho checkpoints derivados de la familia Qwen3.8-27B, incluyendo LoRAs y adaptadores especializados en codificación tersa, razonamiento (ThinkingCap), adaptadores "harness" y un modelo específico de 3D Coder. Esta técnica de merge acumula capacidades de distintos fine-tunes sobre la misma base, algo habitual en la comunidad open source para obtener modelos "todo en uno". El resultado se distribuye cuantizado con imatrix y optimizado para llama.cpp y LM Studio.

Con 27.320 millones de parámetros y licencia Apache 2.0, el modelo apunta a desarrolladores que necesitan un asistente de código local capaz de manejar tareas de generación 3D y agentes multi-paso sin depender de APIs propietarias. El repositorio acumula más de 91.000 descargas, lo que sugiere una adopción considerable pese a contar con solo 3 likes.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3.8-27B); multimodal image-text-to-text |
| Parámetros totales | 27.320.697.856 (27,32 mil millones) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (etiqueta "long-context" en la model card, sin cifra concreta) |
| Tipos de cuantización | GGUF con imatrix (niveles concretos no especificados en la información disponible) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 1095,7 GB, incluye múltiples cuantizaciones) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer denso de 27.320 millones de parámetros heredado de Qwen3.8-27B, con capacidad multimodal (image-text-to-text) y ventana de contexto larga según la etiqueta "long-context". El modelo distribuido no es un entrenamiento desde cero, sino una fusión (merge) de ocho checkpoints: Qwen/Qwen3.8-27B como base, junto con RadixArk/DaisyRose-27B, harness-hub/Qwen3.8-27B-super-adapter, bottlecapai/ThinkingCap-Qwen3.8-27B, ukisai/Swift-1.5-Qwen3.8-27b, Shockem/Qwen3.8-27b-Terse-Coder-LoRA, syaikhipin/Qwen3.8-27B-3D-Coder y 3dcodeverse/3dcodeverse-qwen3.8-27b-lora.

La model card menciona innovaciones de inferencia como decodificación especulativa (etiqueta "speculative-decoding" y "dflash"), un adaptador "harness" para agentes, plantilla de chat propia ("qwen-sharp") y compatibilidad con llama.cpp y LM Studio. No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO en los modelos base fusionados.

## Capacidades

- Generación de código en múltiples lenguajes, con orientación explícita a ingeniería de software.
- Generación de código 3D: escenas para Blender, Three.js y shaders GLSL.
- Razonamiento agéntico multi-paso (etiquetas "agentic" y "agentic-coding").
- Entrada multimodal de imagen y texto (pipeline image-text-to-text), útil para interpretar referencias visuales al generar escenas 3D.
- Soporte de contexto largo (etiqueta "long-context", sin cifra confirmada).
- Modo conversacional con plantilla de chat propia.
- Compatibilidad con tool calling / function calling: no confirmado explícitamente en la información disponible.
- Capacidades multilingües: no disponible.
- Decodificación especulativa para acelerar inferencia.

## Casos de uso

- Generación de escenas Three.js: el modelo puede producir código JavaScript completo para montar escenas 3D interactivas en navegador, aprovechando su especialización en Three.js y su base de codificación general.
- Shaders GLSL para efectos en tiempo real: útil para escribir fragment y vertex shaders con parámetros ajustables, gracias al fine-tune específico en GLSL.
- Scripting de Blender en Python: automatización de modelado, materiales y renderizado mediante scripts generados por el modelo, adecuado por su entrenamiento en 3D Coder.
- Asistente de código agéntico en IDE: con contexto largo y capacidades multi-paso, puede resolver tareas de refactorización o corrección de bugs en repositorios extensos.
- Generación de código a partir de referencias visuales: al aceptar entrada de imagen, puede interpretar un boceto o captura y traducirlo a código 3D o de UI.
- Despliegue local en estaciones de trabajo: al estar cuantizado en GGUF, se ejecuta con llama.cpp u Ollama en equipos sin GPU de datacenter, preservando privacidad del código.
- Prototipado rápido de demos 3D: combinación de generación de código y shaders para iterar sobre prototipos visuales en estudios pequeños.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: para 27,32 mil millones de parámetros, una cuantización Q4_K_M ronda los 16-17 GB; Q5_K_M en torno a 19-20 GB; Q8_0 cerca de 29 GB; FP16 aproximadamente 55 GB. Estas cifras son estimaciones por tamaño, no datos publicados por el autor.
- GPU recomendadas: A100 40/80 GB o H100 para FP16 y cuantizaciones altas; RTX 4090 (24 GB) para Q4 y Q5; RTX 3090 (24 GB) para Q4.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 con cuantizaciones Q4-Q5; en GPUs de 16 GB solo con cuantizaciones más agresivas (Q3 o inferiores) o descarga parcial a CPU.
- Opciones de despliegue: llama.cpp, LM Studio, Ollama (por formato GGUF); vLLM y TGI requerirían los pesos originales en safetensors, no incluidos en este repo GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Agentic-Harness-3D-Coder-GGUF | 27,32 B | no disponible (long-context) | Apache 2.0 | GGUF | Merge multimodal especializado en 3D y código agéntico |
| Qwen3.8-27B (base) | 27 B aprox. | no disponible | según Qwen | safetensors/GGUF | Modelo base del merge; sin especialización 3D |
| syaikhipin/Qwen3.8-27B-3D-Coder | 27 B aprox. | no disponible | no disponible | no disponible | Uno de los componentes del merge, centrado en 3D |
| bottlecapai/ThinkingCap-Qwen3.8-27B | 27 B aprox. | no disponible | no disponible | no disponible | Componente orientado a razonamiento |

Los datos de contexto, rendimiento y disponibilidad de los modelos comparables no están confirmados en la información proporcionada; la comparativa se limita a lo declarado en las etiquetas de modelo base.

## Limitaciones y advertencias

- Al ser un merge de múltiples fine-tunes, puede heredar sesgos y comportamientos inconsistentes de cada componente; no hay evaluación publicada que lo valide.
- Riesgo de alucinación en código 3D y APIs de Blender/Three.js, especialmente en versiones recientes de estas librerías.
- No se especifican idiomas soportados; el rendimiento en castellano no está garantizado.
- La longitud de contexto no está cuantificada; la etiqueta "long-context" no confirma un valor concreto.
- El repo ocupa 1095,7 GB por incluir múltiples cuantizaciones; conviene descargar solo el archivo GGUF necesario.
- Licencia Apache 2.0 permite uso comercial, pero los modelos base fusionados pueden tener condiciones adicionales que conviene verificar.
- Solo 3 likes frente a 91.000 descargas sugiere poca validación comunitaria; tratar como experimental en producción.
- No se confirma soporte explícito de tool calling ni de function calling en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/ponzles/Agentic-Harness-3D-Coder-GGUF
- Modelo base principal: https://huggingface.co/Qwen/Qwen3.8-27B
- Componente 3D Coder: https://huggingface.co/syaikhipin/Qwen3.8-27B-3D-Coder
- Componente ThinkingCap: https://huggingface.co/bottlecapai/ThinkingCap-Qwen3.8-27B
- Componente DaisyRose: https://huggingface.co/RadixArk/DaisyRose-27B
- Componente super-adapter: https://huggingface.co/harness-hub/Qwen3.8-27B-super-adapter
- Componente Swift-1.5: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27b
- Componente Terse-Coder: https://huggingface.co/Shockem/Qwen3.8-27b-Terse-Coder-LoRA
- Componente 3dcodeverse: https://huggingface.co/3dcodeverse/3dcodeverse-qwen3.8-27b-lora
