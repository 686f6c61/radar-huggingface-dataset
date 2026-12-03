# ponzles/Agentic-Harness-3D-Coder-GGUF

## Resumen

Agentic-Harness-3D-Coder-GGUF es una cuantización GGUF publicada por el usuario ponzles a partir de un modelo fusionado (merge) de 27.320.697.856 parámetros construido sobre Qwen/Qwen3.8-27B. El modelo resultante combina ocho linajes distintos —entre ellos adaptadores LoRA de código terso, un adaptador "super" orientado a agentes, variantes de razonamiento tipo thinking y un LoRA específico de generación 3D— para especializarse en codificación agéntica aplicada a gráficos 3D, Blender, Three.js y GLSL. Su pipeline declarado es image-text-to-text, lo que indica capacidades multimodales de entrada de imagen.

La relevancia del modelo reside en su enfoque vertical: no es un asistente generalista, sino un "harness" de codificación 3D pensado para integrarse en flujos de trabajo agénticos con contexto largo, decodificación especulativa y compatibilidad con llama.cpp y LM Studio. El repositorio GGUF ocupa 957,2 GB, lo que refleja que contiene múltiples niveles de cuantización y, presumiblemente, los tensores completos junto a variantes comprimidas.

La licencia es Apache 2.0 y el modelo declara compatibilidad con endpoints, si bien los detalles sobre idiomas soportados no están disponibles en la información proporcionada. Con 48.137 descargas y solo 2 likes en el momento de la consulta, se trata de un artefacto de nicho con tracción de uso pero escasa validación comunitaria explícita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), basado en Qwen3.8-27B; detalles de atención no disponibles |
| Parametros totales | 27.320.697.856 |
| Parametros activos | no disponible (no se declara MoE) |
| Longitud de contexto | no disponible (etiqueta "long-context" sin cifra concreta) |
| Tipos de cuantizacion | GGUF cuantizado con imatrix; niveles concretos no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo con safetensors base de 27,3B parámetros) |

## Arquitectura y entrenamiento

El modelo es el resultado de una fusión (merge) de ocho linajes: Qwen/Qwen3.8-27B como base, RadixArk/DaisyRose-27B, harness-hub/Qwen3.8-27B-super-adapter, bottlecapai/ThinkingCap-Qwen3.8-27B, ukisai/Swift-1.5-Qwen3.8-27b, Shockem/Qwen3.8-27b-Terse-Coder-LoRA, syaikhipin/Qwen3.8-27B-3D-Coder y 3dcodeverse/3dcodeverse-qwen3.8-27b-lora. La relación declarada es `merge`, lo que implica una combinación de pesos y no un simple apilamiento de adaptadores. La arquitectura subyacente es la de Qwen3.8-27B, un transformer multimodal con pipeline image-text-to-text, aunque no se detallan en la información disponible ni el número de tokens de entrenamiento, ni la composición del dataset, ni si hubo RLHF/DPO.

Las innovaciones técnicas declaradas en las etiquetas incluyen decodificación especulativa (speculative-decoding), un componente denominado "dflash", un "harness-adapter", una plantilla de chat propia ("qwen-sharp") y cuantización con imatrix. No se especifica en la información proporcionada el mecanismo exacto de atención, el tipo de positional encoding ni la estrategia de fusión empleada. La presencia de la etiqueta "long-context" sugiere una ventana extendida, pero sin cifra concreta no es posible confirmarla.

## Capacidades

- Generación de código especializado en gráficos 3D: Blender (scripts Python), Three.js y shaders GLSL.
- Codificación agéntica: etiquetas "agentic" y "agentic-coding" indican orientación a flujos multi-paso con herramientas.
- Razonamiento con modo thinking: heredado de bottlecapai/ThinkingCap-Qwen3.8-27B.
- Entrada multimodal de imagen: pipeline image-text-to-text, útil para interpretar referencias visuales de escenas 3D.
- Contexto largo: etiqueta "long-context" sin cifra publicada.
- Decodificación especulativa: soporte declarado para acelerar la inferencia.
- Compatibilidad con llama.cpp y LM Studio: despliegue local en formato GGUF.
- Plantilla de chat propia ("qwen-sharp") y adaptador de harness para orquestación agéntica.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Generación de scripts de Blender: el modelo puede producir código Python para automatizar modelado, materiales y renderizado en Blender, aprovechando el linaje 3D-Coder y el LoRA específico de 3dcodeverse.
- Creación de escenas Three.js: generación de código JavaScript para visualización 3D en navegador, adecuado por su especialización declarada en Three.js y su contexto largo para mantener coherencia en escenas complejas.
- Escritura de shaders GLSL: producción de fragment y vertex shaders para efectos visuales, apoyada en la etiqueta GLSL y en el entrenamiento de código terso.
- Pipelines agénticos de software engineering: el modelo actúa como agente multi-paso con tool calling dentro de un harness, idóneo para tareas de refactorización o generación de código en cadena.
- Interpretación de referencias visuales: gracias a su pipeline image-text-to-text, puede recibir una imagen de una escena o un wireframe y generar el código correspondiente.
- Asistencia en IDE local: desplegado vía llama.cpp o LM Studio en formato GGUF, sirve como copiloto de código 3D sin dependencia de la nube.
- Prototipado rápido de assets 3D: generación de geometría procedural y materiales a partir de descripciones textuales o imágenes de referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; para un modelo de 27,3B parámetros en GGUF, las estimaciones orientativas serían aproximadamente 16-18 GB en Q4, 20-22 GB en Q5 y 28-30 GB en Q8, aunque no se confirman en la información proporcionada.
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño, cabría esperar A100 40/80 GB, H100 o RTX 4090 para cuantizaciones bajas, sin confirmación del autor.
- Cabe en GPU de consumo: probable en RTX 4090 (24 GB) con cuantizaciones Q4/Q5, no confirmado.
- Opciones de despliegue: llama.cpp y LM Studio (declarados); vLLM y TGI no se mencionan.
- Latencia y throughput: no disponibles; la decodificación especulativa declarada podría mejorar el throughput, pero sin cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Especialización | Disponibilidad |
|---|---|---|---|---|---|
| Agentic-Harness-3D-Coder-GGUF | 27,3B | no disponible | Apache 2.0 | Código 3D agéntico (Blender, Three.js, GLSL) | GGUF en HF |
| Qwen/Qwen3.8-27B | 27B | no disponible | no disponible | Base generalista multimodal | HF |
| syaikhipin/Qwen3.8-27B-3D-Coder | 27B | no disponible | no disponible | Código 3D | HF |
| bottlecapai/ThinkingCap-Qwen3.8-27B | 27B | no disponible | no disponible | Razonamiento con thinking | HF |

Los tres comparadores son linajes de origen del propio modelo, por lo que la comparación es de ascendencia más que de competencia directa. No se dispone de datos de benchmarks que permitan comparar rendimiento entre ellos.

## Limitaciones y advertencias

- Modelo de nicho con solo 2 likes: escasa validación comunitaria y ausencia de benchmarks publicados.
- Fusión de ocho linajes: el merge puede producir degradaciones o comportamientos impredecibles no documentados.
- Riesgo de alucinación en código 3D: sin benchmarks, no es posible cuantificar la fiabilidad de las APIs generadas (Blender, Three.js, GLSL).
- Idiomas no declarados: no se garantiza un rendimiento adecuado en castellano u otros idiomas distintos del inglés.
- Contexto largo sin cifra: la etiqueta "long-context" no viene acompañada de un número verificable.
- Tamaño del repo (957,2 GB): el despliegue requiere descarga masiva y almacenamiento considerable.
- Licencia Apache 2.0 permite uso comercial, pero al derivar de Qwen3.8-27B conviene verificar las condiciones del modelo base.
- Sin información sobre sesgos, datos de entrenamiento ni evaluación de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/ponzles/Agentic-Harness-3D-Coder-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Linaje DaisyRose: https://huggingface.co/RadixArk/DaisyRose-27B
- Linaje super-adapter: https://huggingface.co/harness-hub/Qwen3.8-27B-super-adapter
- Linaje ThinkingCap: https://huggingface.co/bottlecapai/ThinkingCap-Qwen3.8-27B
- Linaje Swift-1.5: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27b
- Linaje Terse-Coder: https://huggingface.co/Shockem/Qwen3.8-27b-Terse-Coder-LoRA
- Linaje 3D-Coder: https://huggingface.co/syaikhipin/Qwen3.8-27B-3D-Coder
- Linaje 3dcodeverse: https://huggingface.co/3dcodeverse/3dcodeverse-qwen3.8-27b-lora
