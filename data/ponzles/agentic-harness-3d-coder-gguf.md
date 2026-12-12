# ponzles/Agentic-Harness-3D-Coder-GGUF

## Resumen

Agentic-Harness-3D-Coder es un modelo de lenguaje de 27.320.697.856 parametros (aproximadamente 27,3 mil millones) publicado por el usuario ponzles en Hugging Face bajo licencia Apache 2.0. Se trata de un merge de ocho modelos y adaptadores derivados de la familia Qwen3.8-27B, orientado especificamente a la generacion de codigo agentico y a la creacion de contenido 3D (Blender, Three.js, GLSL). El modelo se distribuye en formato GGUF cuantizado con imatrix, lo que lo hace desplegable en llama.cpp y LM Studio.

El modelo resuelve el problema de disponer de un asistente de codigo especializado en pipelines 3D y en flujos de trabajo agenticos de multiples pasos, manteniendo ademas capacidad multimodal (pipeline image-text-to-text) y vision. Su relevancia actual radica en la combinacion de contexto largo, soporte de tool calling y decodificacion especulativa (etiquetas dflash), caracteristicas que lo posicionan para entornos de desarrollo asistido y generacion de escenas 3D a partir de descripciones o imagenes.

La ficha se basa exclusivamente en los metadatos y la model card disponibles; no se han publicado resultados de benchmarks ni una descripcion detallada del dataset de entrenamiento en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.8-27B); multimodal image-text-to-text; no se especifica si es densa o MoE |
| Parametros totales | 27.320.697.856 (aprox. 27,3 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la model card menciona "long-context" sin cifra) |
| Tipos de cuantizacion | GGUF cuantizado con imatrix (niveles concretos no disponibles) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 1095,7 GB con multiples cuantizaciones) |

## Arquitectura y entrenamiento

El modelo es un merge de ocho componentes: Qwen/Qwen3.8-27B como base, junto con RadixArk/DaisyRose-27B, harness-hub/Qwen3.8-27B-super-adapter, bottlecapai/ThinkingCap-Qwen3.8-27B, ukisai/Swift-1.5-Qwen3.8-27b, Shockem/Qwen3.8-27b-Terse-Coder-LoRA, syaikhipin/Qwen3.8-27B-3D-Coder y 3dcodeverse/3dcodeverse-qwen3.8-27b-lora. La relacion declarada es `merge`, es decir, los pesos resultan de la fusion de los modelos y adaptadores citados, no de un entrenamiento desde cero. La arquitectura subyacente es la de Qwen3.8-27B, un transformer multimodal con pipeline image-text-to-text.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card menciona innovaciones tecnicas como decodificacion especulativa (etiquetas dflash), un adaptador de harness, plantilla de chat propia y la etiqueta "qwen-sharp". Tampoco se detalla la innovacion de atencion ni la configuracion exacta de la ventana de contexto.

## Capacidades

- Generacion de codigo en el contexto de ingenieria de software y codificacion agentica.
- Generacion de contenido 3D: escenas para Blender, codigo Three.js y shaders GLSL.
- Razonamiento multimodal: entrada de imagen y texto (pipeline image-text-to-text) con soporte de vision.
- Soporte de tool calling y function calling (etiqueta agentic-coding).
- Flujos agenticos de multiples pasos (agentic, harness-adapter).
- Contexto largo para conversaciones y tareas de codigo extensas.
- Decodificacion especulativa (etiquetas speculative-decoding y dflash) para acelerar la inferencia.
- Capacidades conversacionales multi-turno con plantilla de chat propia.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Generacion de escenas 3D en Blender: el modelo puede producir scripts de Python para Blender a partir de una descripcion textual o de una imagen de referencia, aprovechando su especializacion en 3D y su capacidad de vision.
- Desarrollo de visualizaciones web con Three.js: genera y depura codigo JavaScript de escenas 3D interactivas, adecuado por su entrenamiento especifico en Three.js y GLSL.
- Creacion de shaders GLSL: produce y refina shaders para efectos visuales en tiempo real, apoyandose en su especializacion en GLSL.
- Asistente de codigo agentico en IDE: integrado mediante tool calling, puede ejecutar pasos de edicion, busqueda y verificacion en pipelines de desarrollo, gracias a sus etiquetas agentic-coding y harness-adapter.
- Automatizacion de pipelines de CI/CD: el soporte de function calling permite invocar herramientas de build y test dentro de flujos automatizados.
- Analisis de imagenes tecnicas: al ser image-text-to-text, puede interpretar diagramas o capturas y traducirlos a codigo o a instrucciones de modelado 3D.
- Despliegue local en estaciones de trabajo: al distribuirse en GGUF con imatrix, puede ejecutarse en llama.cpp o LM Studio para tareas de codigo sin conexion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; para un modelo de 27,3 B en GGUF, las cuantizaciones de 4 bits suelen requerir del orden de 15-18 GB y las de 8 bits en torno a 28-30 GB, aunque estas cifras son estimaciones generales y no datos publicados por el autor.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, cabria esperar A100, H100 o RTX 4090 para cuantizaciones bajas, sin confirmacion del autor.
- Cabe en GPU de consumo: probable en cuantizaciones de 4 bits en GPUs con 16-24 GB de VRAM, si bien no se confirma en la model card.
- Opciones de despliegue: llama.cpp y LM Studio (etiquetas explicitas); vLLM, TGI y Ollama no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles; la model card menciona decodificacion especulativa (dflash) como mecanismo de aceleracion, sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Agentic-Harness-3D-Coder | 27,3 B | no disponible | Apache 2.0 | GGUF | Merge de 8 componentes; especializado en 3D y codigo agentico |
| Qwen/Qwen3.8-27B (base) | 27 B | no disponible | no disponible | no disponible | Modelo base del merge; capacidades generales multimodales |
| syaikhipin/Qwen3.8-27B-3D-Coder | 27 B | no disponible | no disponible | no disponible | Componente del merge, especializado en 3D |
| bottlecapai/ThinkingCap-Qwen3.8-27B | 27 B | no disponible | no disponible | no disponible | Componente del merge orientado a razonamiento |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Al ser un merge de multiples modelos y adaptadores, puede heredar sesgos y comportamientos inconsistentes de cualquiera de sus componentes.
- Riesgo de alucinacion en la generacion de codigo y de escenas 3D; no se han publicado evaluaciones que cuantifiquen su fiabilidad.
- Longitud de contexto no especificada, lo que impide garantizar el comportamiento en ventanas muy largas pese a la etiqueta "long-context".
- Idiomas soportados no disponibles; no se puede confirmar un rendimiento adecuado en castellano.
- Aunque la licencia es Apache 2.0, el merge combina componentes cuyas licencias individuales no se detallan; conviene verificar la compatibilidad antes de un uso comercial.
- El repositorio ocupa 1095,7 GB, lo que implica una descarga y almacenamiento considerables.
- No se han publicado benchmarks ni detalles del dataset de entrenamiento, lo que dificulta la evaluacion objetiva en produccion.
- La model card contiene principalmente estilos y metadatos; la documentacion tecnica sustantiva es escasa.

## Enlaces

- Hugging Face: https://huggingface.co/ponzles/Agentic-Harness-3D-Coder-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Componente del merge: https://huggingface.co/RadixArk/DaisyRose-27B
- Componente del merge: https://huggingface.co/harness-hub/Qwen3.8-27B-super-adapter
- Componente del merge: https://huggingface.co/bottlecapai/ThinkingCap-Qwen3.8-27B
- Componente del merge: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27b
- Componente del merge: https://huggingface.co/Shockem/Qwen3.8-27b-Terse-Coder-LoRA
- Componente del merge: https://huggingface.co/syaikhipin/Qwen3.8-27B-3D-Coder
- Componente del merge: https://huggingface.co/3dcodeverse/3dcodeverse-qwen3.8-27b-lora
