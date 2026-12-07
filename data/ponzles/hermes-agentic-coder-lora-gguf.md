# ponzles/Hermes-Agentic-Coder-LoRA-GGUF

## Resumen

Hermes-Agentic-Coder-LoRA-GGUF es un modelo de lenguaje publicado por el usuario ponzles en Hugging Face, distribuido en formato GGUF y orientado a tareas de programacion agentica, ingenieria de software y uso de terminal. No se trata de un modelo entrenado desde cero, sino de una fusion (merge) de LoRAs y adaptadores sobre una base Qwen de la familia Qwen3.8, combinando pesos de varios modelos derivados como DaisyRose-27B, ThinkingCap-Qwen3.8-27B, Swift-1.5-Qwen3.8-27b, Qwen3.8-27b-Terse-Coder-LoRA y el super-adapter de harness-hub. La model card lo etiqueta como image-text-to-text, lo que sugiere capacidades multimodales heredadas de la base.

El modelo se presenta como un "harness adapter" pensado para integrarse en entornos de agentes y flujos de codigo, con enfasis en eficiencia de tokens y contexto largo. Su licencia es Apache 2.0 y el repositorio ocupa 9,6 GB, con mas de mil descargas y tres likes en el momento de la consulta. La fecha de creacion indicada es noviembre de 2026 y la ultima actualizacion, diciembre de 2026.

Un dato relevante y potencialmente contradictorio: el campo de parametros reales en safetensors indica 1.400.733.696 parametros (aproximadamente 1,4 mil millones), mientras que la nomenclatura de los modelos base sugiere 27B. Esta discrepancia debe tenerse en cuenta al evaluar el modelo, ya que podria tratarse de un error de metadatos o de una publicacion parcial. No se dispone de informacion sobre idiomas soportados ni de resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.8 (merge de LoRAs y adaptadores); detalles no disponibles |
| Parametros totales | 1.400.733.696 segun safetensors; la nomenclatura de los modelos base sugiere 27B (dato contradictorio, no confirmado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (la etiqueta long-context sugiere ventana extendida, sin cifra concreta) |
| Tipos de cuantizacion | GGUF (niveles concretos no especificados) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 9,6 GB); safetensors referenciado en metadatos |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo es el resultado de una fusion de multiples modelos derivados de Qwen3.8-27B: DaisyRose-27B, ThinkingCap-Qwen3.8-27B, Swift-1.5-Qwen3.8-27b, Qwen3.8-27b-Terse-Coder-LoRA y el super-adapter de harness-hub. El campo base_model_relation es "merge", lo que confirma que se trata de una combinacion de pesos y no de un entrenamiento desde cero. La etiqueta harness-adapter sugiere que parte del entrenamiento se orienta a la integracion con arneses de agentes (harnesses), es decir, entornos que orquestan llamadas a herramientas y ejecucion de comandos.

No se especifican en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se detalla si la arquitectura incorpora innovaciones como atencion lineal o decodificacion especulativa. Las etiquetas "long-context" y "token-efficiency" apuntan a un diseno orientado a conversaciones y tareas largas con bajo consumo de tokens, pero no se aportan cifras que lo cuantifiquen.

## Capacidades

- Generacion de texto y codigo orientada a ingenieria de software.
- Modo agentico: etiquetas agentic y agentic-coding indican soporte para razonamiento multi-paso y ejecucion de tareas.
- Uso de terminal: la etiqueta terminal sugiere capacidad para interpretar y generar comandos de shell.
- Integracion como harness adapter: pensado para conectarse a arneses de agentes y orquestadores.
- Eficiencia de tokens: etiqueta token-efficiency, orientada a reducir el consumo en contextos largos.
- Contexto largo: etiqueta long-context, aunque sin cifra concreta disponible.
- Capacidades multimodales: pipeline image-text-to-text, lo que implica entrada de imagen y texto.
- Compatibilidad con llama.cpp y LM Studio para inferencia local.
- Soporte de tool calling / function calling: no confirmado explicitamente en la informacion disponible.
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistente de codigo en terminal: el modelo puede generar e interpretar comandos de shell y integrarse en flujos de trabajo de linea de comandos, aprovechando su orientacion a terminal y eficiencia de tokens.
- Agente de ingenieria de software: con las etiquetas agentic y harness-adapter, puede actuar como nucleo de un agente que planifica tareas, edita archivos y ejecuta pruebas dentro de un arnes.
- Revision de codigo automatizada: su enfoque en eficiencia de tokens permite procesar diffs y fragmentos largos de codigo con menor coste por iteracion.
- Integracion en LM Studio o llama.cpp: al distribuirse en GGUF, puede desplegarse en estaciones de trabajo locales para tareas de desarrollo sin depender de la nube.
- Automatizacion de tareas de mantenimiento: generacion de scripts, migraciones y refactorizaciones guiadas por el agente en pipelines de CI/CD, siempre que se valide la salida.
- Prototipado multimodal: al declararse image-text-to-text, podria emplearse para tareas que combinen capturas de pantalla o diagramas con instrucciones de codigo, aunque esta capacidad no esta documentada en detalle.
- Educacion y asistencia a desarrolladores noveles: explicacion de comandos y errores en terminal dentro de un entorno controlado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precision. El repo GGUF ocupa 9,6 GB, lo que sugiere que las cuantizaciones mas bajas podrian caber en GPUs de 12-16 GB, pero no se confirma el tamano real del modelo.
- GPU recomendadas: no disponibles. Si el modelo efectivo fuese de 27B, requeriria GPUs de 24 GB o superiores (RTX 4090, A100, H100) segun cuantizacion; si fuese de 1,4B, cabria en GPUs consumer modestas. La discrepancia de parametros impide una recomendacion firme.
- Cabe en GPU consumer: probablemente si en cuantizaciones GGUF bajas, pero sin confirmacion.
- Opciones de despliegue: llama.cpp y LM Studio (segun las etiquetas); vLLM y TGI no se mencionan.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Hermes-Agentic-Coder-LoRA-GGUF | 1,4B segun safetensors (27B segun nomenclatura, no confirmado) | no disponible | Apache 2.0 | GGUF | Merge de LoRAs sobre Qwen3.8; orientado a agentes y terminal |
| Qwen3.8-27B (base) | 27B | no disponible | no disponible | safetensors | Modelo base del que derivan los adaptadores |
| ThinkingCap-Qwen3.8-27B | 27B | no disponible | no disponible | no disponible | Uno de los modelos fusionados, orientado a razonamiento |
| Swift-1.5-Qwen3.8-27b | 27B | no disponible | no disponible | no disponible | Otro de los modelos fusionados |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Discrepancia critica en el numero de parametros: safetensors indica 1,4B mientras que la nomenclatura de los modelos base sugiere 27B. Verificar antes de usar en produccion.
- No hay informacion sobre sesgos conocidos ni sobre la composicion del dataset de entrenamiento.
- Riesgo de alucinacion inherente a los modelos de lenguaje, agravado por la falta de benchmarks publicados.
- La longitud de contexto no esta cuantificada pese a la etiqueta long-context.
- Idiomas soportados no disponibles; no se garantiza un rendimiento adecuado en castellano.
- Aunque la licencia es Apache 2.0, al ser un merge de multiples modelos, conviene revisar las licencias de cada componente base antes de uso comercial.
- El modelo es una fusion no oficial; no hay garantia de soporte ni mantenimiento por parte de los autores originales de Qwen.
- La capacidad multimodal (image-text-to-text) no esta documentada en detalle y podria no funcionar segun lo esperado.
- El soporte de tool calling no esta confirmado explicitamente.

## Enlaces

- Hugging Face: https://huggingface.co/ponzles/Hermes-Agentic-Coder-LoRA-GGUF
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen3.8-27B
- DaisyRose-27B: https://huggingface.co/RadixArk/DaisyRose-27B
- ThinkingCap-Qwen3.8-27B: https://huggingface.co/bottlecapai/ThinkingCap-Qwen3.8-27B
- Swift-1.5-Qwen3.8-27b: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27b
- Qwen3.8-27b-Terse-Coder-LoRA: https://huggingface.co/Shockem/Qwen3.8-27b-Terse-Coder-LoRA
- Super-adapter de harness-hub: https://huggingface.co/harness-hub/Qwen3.8-27B-super-adapter
