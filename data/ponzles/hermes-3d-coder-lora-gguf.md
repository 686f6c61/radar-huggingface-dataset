# ponzles/Hermes-3D-Coder-LoRA-GGUF

## Resumen

Hermes-3D-Coder-LoRA-GGUF es una distribución en formato GGUF de un modelo resultante de la fusión de pesos (merge) de ocho modelos derivados de la familia Qwen3.8-27B. Lo publica el usuario ponzles en Hugging Face bajo licencia Apache 2.0. El modelo está orientado a la generación de código para gráficos 3D y entornos de autoría como Blender, Three.js y shaders GLSL, además de tareas generales de ingeniería de software y flujos agénticos. El pipeline declarado es image-text-to-text, lo que indica soporte de entrada multimodal.

La relevancia actual del modelo radica en su especialización vertical: combina adaptadores LoRA de distintos autores (3dcodeverse, Shockem, bottlecapai, harness-hub, ukisai, RadixArk y syaikhipin) sobre una base Qwen3.8-27B, lo que da lugar a un modelo orientado a la generación de escenas y código 3D con capacidad de razonamiento agéntico. La distribución en GGUF facilita su ejecución en llama.cpp y LM Studio, reduciendo la barrera de entrada frente a los pesos completos.

No obstante, existe una discrepancia importante entre el tamaño declarado en el nombre (27B) y el recuento real de parámetros en safetensors (933.822.464, aproximadamente 0,93 mil millones), así como un tamaño de repositorio de 7,7 GB. Esta inconsistencia debe tenerse en cuenta al planificar el despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.8-27B, con fusión de adaptadores LoRA) |
| Parametros totales | 933.822.464 segun safetensors; el nombre del modelo indica 27B (discrepancia no resuelta) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la etiqueta long-context sugiere contexto extendido, sin cifra publicada) |
| Tipos de cuantizacion | GGUF (niveles concretos no especificados en la informacion disponible) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 7,7 GB); existen pesos safetensors en los modelos base |

## Arquitectura y entrenamiento

El modelo se construye mediante la fusión de pesos de ocho modelos derivados de Qwen3.8-27B: RadixArk/DaisyRose-27B, harness-hub/Qwen3.8-27B-super-adapter, bottlecapai/ThinkingCap-Qwen3.8-27B, ukisai/Swift-1.5-Qwen3.8-27b, Shockem/Qwen3.8-27b-Terse-Coder-LoRA, syaikhipin/Qwen3.8-27B-3D-Coder y 3dcodeverse/3dcodeverse-qwen3.8-27b-lora. La relación declarada es `merge`, es decir, no se trata de un entrenamiento desde cero sino de una combinación de adaptadores y pesos ya entrenados.

La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO. Las etiquetas del modelo apuntan a especialización en generación 3D (Blender, Three.js, GLSL), código agéntico, ingeniería de software y contexto largo. La etiqueta `harness-adapter` sugiere la inclusión de un adaptador orientado a entornos de ejecución agéntica. No se dispone de detalles técnicos sobre innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Generación de código en el ámbito 3D: scripts para Blender, escenas Three.js y shaders GLSL.
- Generación y razonamiento de código general dentro del dominio de ingeniería de software.
- Flujos agénticos y de codificación agéntica (etiquetas `agentic` y `agentic-coding`).
- Procesamiento de entrada multimodal image-text-to-text (pipeline declarado).
- Contexto largo (etiqueta `long-context`), sin cifra concreta publicada.
- Compatibilidad con llama.cpp y LM Studio para inferencia local en formato GGUF.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Generación de scripts para Blender: el modelo puede producir código Python que cree geometría, materiales y animaciones dentro de Blender, aprovechando su especialización en el dominio 3D.
- Creación de escenas Three.js: útil para generar código de escenas interactivas en la web, con objetos, luces y cámaras, orientado a prototipado rápido.
- Desarrollo de shaders GLSL: generación y depuración de shaders para efectos visuales en tiempo real, adecuado por su etiqueta específica `glsl`.
- Asistencia en pipelines de ingeniería de software: generación de código y refactorización en entornos de desarrollo, apoyada por las etiquetas de software-engineering y coding.
- Automatización agéntica de tareas de código: integración en flujos multi-paso donde el modelo planifica y ejecuta acciones sobre un repositorio, gracias a su orientación agéntica.
- Prototipado local en estaciones de trabajo: al distribuirse en GGUF, puede ejecutarse en llama.cpp o LM Studio para pruebas sin infraestructura en la nube.
- Experimentación con entradas imagen-texto: generación de descripciones o código a partir de imágenes en el contexto de assets 3D.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión. El recuento real de safetensors (aproximadamente 0,93 mil millones de parámetros) sugeriría un modelo ligero, mientras que el nombre (27B) implicaría requisitos mucho mayores. El tamaño del repositorio GGUF es de 7,7 GB.
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; dependerá del tamaño real de los pesos y del nivel de cuantización elegido.
- Opciones de despliegue: llama.cpp y LM Studio (declarados en las etiquetas); vLLM, TGI y Ollama no se mencionan explícitamente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones verificadas suficientes para establecer una comparativa fiable con modelos alternativos. La información disponible no permite confirmar parámetros, contexto ni benchmarks comparables.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Hermes-3D-Coder-LoRA-GGUF | 933.822.464 (safetensors) / 27B (nombre) | no disponible | Apache 2.0 | GGUF en Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Discrepancia crítica entre el tamaño indicado en el nombre (27B) y el recuento real de parámetros en safetensors (aproximadamente 0,93 mil millones); debe verificarse antes de cualquier despliegue en producción.
- Ausencia de información sobre sesgos conocidos, composición del dataset y proceso de alineación.
- Riesgo de alucinación inherente a los modelos de lenguaje, sin evaluación publicada que lo cuantifique.
- No se especifican los idiomas soportados ni el alcance real del contexto largo.
- Al ser una fusión de múltiples adaptadores, el comportamiento puede ser heterogéneo y menos predecible que el de un modelo entrenado de forma monolítica.
- La licencia Apache 2.0 permite uso comercial, pero deben revisarse las licencias de los modelos base y adaptadores fusionados, que podrían imponer condiciones adicionales.
- No hay benchmarks publicados que respalden las capacidades declaradas en las etiquetas.

## Enlaces

- Hugging Face: https://huggingface.co/ponzles/Hermes-3D-Coder-LoRA-GGUF
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen3.8-27B
- Adaptador 3dcodeverse: https://huggingface.co/3dcodeverse/3dcodeverse-qwen3.8-27b-lora
- Adaptador Shockem: https://huggingface.co/Shockem/Qwen3.8-27b-Terse-Coder-LoRA
- Adaptador bottlecapai: https://huggingface.co/bottlecapai/ThinkingCap-Qwen3.8-27B
- Adaptador harness-hub: https://huggingface.co/harness-hub/Qwen3.8-27B-super-adapter
- Adaptador ukisai: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27b
- Adaptador RadixArk: https://huggingface.co/RadixArk/DaisyRose-27B
- Adaptador syaikhipin: https://huggingface.co/syaikhipin/Qwen3.8-27B-3D-Coder
