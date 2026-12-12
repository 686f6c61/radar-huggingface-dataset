# ponzles/Agentic-Harness-Coder-GGUF

## Resumen

Agentic-Harness-Coder-GGUF es una distribución cuantizada en formato GGUF de un modelo de lenguaje de 27.320.697.856 parámetros (unos 27,3 mil millones), construido por el usuario ponzles a partir de la fusión de varios modelos derivados de Qwen3.8-27B. El modelo está orientado a tareas de ingeniería de software agéntica: generación de código, uso de terminal, razonamiento multi-paso y manejo de contexto largo, con soporte multimodal de imagen y texto (pipeline image-text-to-text).

La relevancia del modelo radica en su empaquetado: se publica directamente en GGUF con cuantizaciones generadas mediante imatrix, lo que facilita su ejecución en llama.cpp y LM Studio, e incorpora soporte declarado para decodificación especulativa (dflash) y una plantilla de chat adaptada al "harness" agéntico. Es, por tanto, una opción pensada para desarrolladores que quieran desplegar localmente un asistente de código con capacidades de agente sin depender de infraestructura en la nube.

El repositorio, de 1095,6 GB, acumula 88.186 descargas desde su creación el 27 de noviembre de 2026, aunque solo cuenta con 2 likes, lo que sugiere un uso instrumental más que una adopción comunitaria amplia. La licencia es Apache 2.0 y el modelo base principal es Qwen/Qwen3.8-27B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.8-27B; detalles de la fusión no disponibles) |
| Parametros totales | 27.320.697.856 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (la model card etiqueta "long-context" sin cifra) |
| Tipos de cuantizacion | GGUF cuantizado con imatrix (niveles concretos no disponibles) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo también con safetensors según metadatos de parámetros) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de su origen: se trata de una fusión (base_model_relation: merge) de seis modelos derivados de Qwen3.8-27B, entre ellos RadixArk/DaisyRose-27B, harness-hub/Qwen3.8-27B-super-adapter, bottlecapai/ThinkingCap-Qwen3.8-27B, ukisai/Swift-1.5-Qwen3.8-27b y Shockem/Qwen3.8-27b-Terse-Coder-LoRA. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

Las innovaciones declaradas en las etiquetas incluyen eficiencia de tokens (token-efficiency), soporte de decodificación especulativa (speculative-decoding, dflash), un adaptador de harness (harness-adapter) y una plantilla de chat propia (chat-template, qwen-sharp). No se aportan detalles técnicos sobre cómo se implementan estas capacidades ni sobre la metodología exacta de la fusión.

## Capacidades

- Generación de código y tareas de ingeniería de software, con etiquetas específicas de coding y software-engineering.
- Razonamiento agéntico multi-paso y uso de terminal (agentic, agentic-coding, terminal).
- Manejo de contexto largo (long-context), aunque sin cifra publicada.
- Capacidades multimodales de imagen y texto (pipeline image-text-to-text, etiqueta vision).
- Eficiencia de tokens declarada (token-efficiency).
- Soporte de decodificación especulativa (speculative-decoding, dflash).
- Conversacional (conversational) con plantilla de chat adaptada (chat-template, qwen-sharp).
- Compatibilidad con endpoints (endpoints_compatible) y despliegue en llama.cpp y LM Studio.
- Soporte de tool calling / function calling: no disponible de forma explícita en la información.

## Casos de uso

- Asistente de código en local: el modelo puede integrarse en editores o terminales mediante llama.cpp o LM Studio para autocompletar y generar funciones, aprovechando su orientación a coding y su formato GGUF listo para ejecución local.
- Automatización de tareas de terminal: gracias a sus etiquetas agentic y terminal, puede encadenar comandos y razonar sobre la salida para resolver tareas de administración de sistemas o scripts de build.
- Revisión de código en pipelines de CI/CD: su naturaleza conversacional y de contexto largo permite analizar diffs extensos y generar comentarios de revisión dentro de un flujo automatizado.
- Análisis de capturas de pantalla o diagramas: al ser image-text-to-text, puede interpretar imágenes junto a texto, por ejemplo para documentar interfaces o extraer información de diagramas de arquitectura.
- Asistente de documentación técnica: con contexto largo puede procesar ficheros README y bases de código extensas para generar o actualizar documentación.
- Prototipado de agentes de software: el adaptador de harness y la plantilla de chat permiten construir agentes que planifican y ejecutan pasos de desarrollo con eficiencia de tokens.
- Despliegue en estaciones de trabajo con GPU de consumo: al distribuirse en GGUF cuantizado, es viable ejecutarlo en hardware local sin servidores dedicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Para un modelo de 27,3 mil millones de parámetros, las cuantizaciones GGUF típicas requerirían aproximadamente entre 16 y 20 GB en Q4 y más de 30 GB en Q8, aunque estas cifras son estimaciones generales y no datos publicados por el autor.
- GPU recomendadas: no disponibles en la información. Por tamaño, cabría esperar viabilidad en GPUs de 24 GB o más (RTX 4090, A100, H100) según cuantización, pero no se confirma.
- Cabe en GPU de consumo: probable en cuantizaciones bajas con GPUs de 24 GB, no confirmado por el autor.
- Opciones de despliegue: llama.cpp y LM Studio (explícitos en las etiquetas); vLLM, Ollama y TGI no se mencionan.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Agentic-Harness-Coder-GGUF | 27,3 B | no disponible | Apache 2.0 | GGUF | Fusión agéntica de código con visión |
| Qwen3.8-27B (base) | 27 B aprox. | no disponible | no disponible | safetensors | Modelo base del que deriva |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de benchmarks ni de modelos comparables verificados |

No se dispone de datos de rendimiento que permitan una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- No se han publicado datos de benchmarks, por lo que el rendimiento real en tareas de código y agentes no está verificado de forma independiente.
- Al ser una fusión de múltiples modelos, el comportamiento puede ser menos predecible que el de un modelo entrenado de forma monolítica; no se documenta la metodología de fusión.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se indica ninguna mitigación específica.
- Idiomas soportados no disponibles: no se confirma el soporte de castellano ni de otros idiomas distintos del inglés.
- Longitud de contexto no cuantificada pese a la etiqueta long-context.
- El repositorio es muy grande (1095,6 GB), lo que implica costes de almacenamiento y descarga considerables.
- Solo 2 likes frente a 88.186 descargas: adopción comunitaria limitada y poca validación por parte de usuarios.
- Licencia Apache 2.0 permite uso comercial, pero al derivar de Qwen3.8-27B conviene verificar las condiciones de los modelos base intermedios.
- No se confirma soporte explícito de tool calling, pese a la orientación agéntica.

## Enlaces

- Hugging Face: https://huggingface.co/ponzles/Agentic-Harness-Coder-GGUF
- Modelo base principal: https://huggingface.co/Qwen/Qwen3.8-27B
- RadixArk/DaisyRose-27B: https://huggingface.co/RadixArk/DaisyRose-27B
- harness-hub/Qwen3.8-27B-super-adapter: https://huggingface.co/harness-hub/Qwen3.8-27B-super-adapter
- bottlecapai/ThinkingCap-Qwen3.8-27B: https://huggingface.co/bottlecapai/ThinkingCap-Qwen3.8-27B
- ukisai/Swift-1.5-Qwen3.8-27b: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27b
- Shockem/Qwen3.8-27b-Terse-Coder-LoRA: https://huggingface.co/Shockem/Qwen3.8-27b-Terse-Coder-LoRA
