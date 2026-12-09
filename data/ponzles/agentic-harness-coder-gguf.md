# ponzles/Agentic-Harness-Coder-GGUF

## Resumen

Agentic-Harness-Coder-GGUF es una distribución cuantizada en formato GGUF de un modelo de lenguaje de 27.320 millones de parámetros orientado a programación agéntica, ingeniería de software y uso en terminal. Lo publica el usuario ponzles en Hugging Face bajo licencia Apache 2.0, y no se trata de un entrenamiento desde cero, sino de un merge de seis modelos base: Qwen/Qwen3.8-27B, RadixArk/DaisyRose-27B, harness-hub/Qwen3.8-27B-super-adapter, bottlecapai/ThinkingCap-Qwen3.8-27B, ukisai/Swift-1.5-Qwen3.8-27b y Shockem/Qwen3.8-27b-Terse-Coder-LoRA. El pipeline declarado es image-text-to-text, lo que indica que conserva capacidades multimodales de visión heredadas de la familia Qwen3.8.

El modelo está empaquetado específicamente para inferencia local con llama.cpp y LM Studio, con cuantizaciones generadas mediante imatrix. Incorpora etiquetas y funcionalidades propias de la escena de modelos agénticos: adaptadores de harness, plantilla de chat personalizada, decodificación especulativa con dflash y optimización de eficiencia de tokens. Su relevancia actual reside en que ofrece un modelo de 27B con ventana de contexto larga y capacidades de tool calling en un formato consumible por hardware de consumo, algo que los pesos originales de 27B en safetensors (el repo completo ocupa 1.095,6 GB) no permiten de forma directa.

La ficha se basa exclusivamente en los metadatos y la model card publicados; el autor no detalla la composición del dataset de entrenamiento ni resultados de benchmarks, por lo que esos apartados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.8), multimodal image-text-to-text |
| Parametros totales | 27.320.697.856 (27,32 mil millones) |
| Parametros activos | no disponible (no se declara arquitectura MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (la model card menciona "long-context" como etiqueta, sin cifra) |
| Tipos de cuantizacion | GGUF cuantizado con imatrix (niveles concretos no especificados en la informacion disponible) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 1.095,6 GB; pesos base en safetensors referenciados) |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a la familia Qwen3.8 en su variante de 27B, un transformer decoder-only con capacidades multimodales de entrada de imagen y texto (pipeline image-text-to-text). El modelo publicado no es un entrenamiento original: es un merge de seis checkpoints, entre ellos un adaptador "super-adapter" de harness-hub, un LoRA de codificación tersa de Shockem, una variante ThinkingCap de bottlecapai y la propuesta Swift-1.5 de ukisai. Este tipo de merge combina pesos de modelos derivados del mismo tronco para agregar capacidades (razonamiento, código, adaptación a agentes) sin reentrenar desde cero.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO en los modelos base. La model card sí destaca innovaciones de despliegue: decodificación especulativa mediante dflash, un adaptador de harness para integración con entornos agénticos, plantilla de chat propia y optimización de eficiencia de tokens. La cuantización se realizó con imatrix, técnica que calibra los pesos cuantizados con estadísticas de activación para reducir la degradación de calidad en niveles bajos de bits.

## Capacidades

- Generación de código y tareas de ingeniería de software: el modelo está etiquetado como coding, software-engineering y agentic-coding, con un LoRA específico de codificación tersa integrado en el merge.
- Uso en terminal y entornos de línea de comandos: la etiqueta terminal sugiere adaptación a flujos de trabajo de shell y automatización de operaciones.
- Razonamiento agéntico multi-paso: soporte declarado para harness y agentes, con adaptador específico para orquestación.
- Tool calling / function calling: la orientación agéntica implica soporte de llamadas a herramientas, aunque la model card no detalla el esquema exacto.
- Procesamiento multimodal de imagen y texto: el pipeline es image-text-to-text, por lo que acepta imágenes como entrada junto a texto.
- Contexto largo: etiqueta long-context presente, sin cifra concreta publicada.
- Eficiencia de tokens: optimización declarada para reducir el consumo de tokens en tareas agénticas.
- Decodificación especulativa: compatible con dflash para acelerar la generación.
- Conversación multi-turno: etiqueta conversational y plantilla de chat incluida.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Automatización de tareas de terminal: el modelo puede interpretar comandos, generar scripts de shell y encadenar operaciones de sistema en un bucle agéntico, aprovechando su adaptación específica a entornos de línea de comandos.
- Asistente de codificación en IDE o CLI: con 27B de parámetros y un LoRA de codificación integrado, es adecuado para autocompletar, refactorizar y explicar código en herramientas locales tipo LM Studio o extensiones que consuman llama.cpp.
- Agente de resolución de incidencias en repositorios: puede recibir el contexto de un issue, inspeccionar archivos y proponer parches en varios pasos, apoyándose en tool calling y en la ventana de contexto larga declarada.
- Revisión de código asistida con capturas: al aceptar entrada de imagen, puede analizar diagramas de arquitectura, capturas de errores o mockups junto al código para generar revisiones contextualizadas.
- Pipelines de CI/CD con verificación automática: integrado mediante llama.cpp o un servidor compatible con la API de OpenAI, puede generar y validar cambios antes de fusionar, con decodificación especulativa para reducir latencia.
- Documentación técnica automatizada: generación de README, docstrings y guías a partir del código fuente, tarea para la que el ajuste de eficiencia de tokens reduce el coste por documento.
- Despliegue en estación de trabajo de desarrollador: al estar en GGUF, permite ejecución local sin GPU de datacenter, útil para equipos que necesitan privacidad del código.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: para 27,32B de parámetros, en cuantización de 4 bits se requieren aproximadamente 15-18 GB de VRAM; en 8 bits, en torno a 28-30 GB; en FP16, unos 55 GB. Los niveles exactos de cuantización publicados no se detallan en la información disponible.
- GPU recomendadas: para cuantizaciones de 4 bits, una RTX 4090 (24 GB) o RTX 3090 (24 GB) son suficientes; para 8 bits se necesita una A100 40 GB, L40S o H100; para FP16, A100 80 GB o H100 80 GB.
- Compatibilidad con GPU de consumo: sí, en cuantizaciones de 4 bits o inferiores cabe en tarjetas de 16-24 GB (RTX 4060 Ti 16 GB, RTX 4080, RTX 4090). En configuraciones con offload a RAM del sistema puede ejecutarse incluso con menos VRAM, a costa de latencia.
- Opciones de despliegue: llama.cpp y LM Studio son los soportes declarados explícitamente en las etiquetas; también es compatible con servidores que acepten GGUF (por ejemplo, llama-cpp-python o servidores con API compatible con OpenAI). vLLM y TGI no están confirmados para este formato en la información disponible.
- Latencia y throughput estimados: no disponibles. La decodificación especulativa con dflash puede mejorar el throughput respecto a la decodificación estándar, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Agentic-Harness-Coder-GGUF (este) | 27,32B | no disponible | Apache 2.0 | GGUF | Merge agéntico multimodal, orientado a código y terminal |
| Qwen3.8-27B (base) | 27B aprox. | no disponible | no disponible en la informacion | safetensors | Modelo original del que deriva el merge |
| DaisyRose-27B | 27B aprox. | no disponible | no disponible en la informacion | safetensors | Uno de los seis checkpoints fusionados |
| ThinkingCap-Qwen3.8-27B | 27B aprox. | no disponible | no disponible en la informacion | safetensors | Variante orientada a razonamiento, integrada en el merge |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada, por lo que la comparativa se limita a parámetros, licencia y formato.

## Limitaciones y advertencias

- Alucinación: como todo modelo de lenguaje, puede generar código, comandos de terminal o referencias a APIs inexistentes; en contextos agénticos con ejecución real de comandos, esto supone un riesgo operativo que exige sandboxing y revisión humana.
- Sesgos: no se documentan evaluaciones de sesgo ni de seguridad en la información disponible; los sesgos de los seis modelos base pueden amplificarse o combinarse en el merge.
- Idiomas: no se especifican los idiomas soportados; el uso en castellano no está verificado y podría degradar la calidad frente al inglés.
- Contexto: la longitud exacta de la ventana no se publica; no conviene asumir cifras de la familia Qwen3.8 sin verificación empírica.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar las licencias de los seis modelos base y de los adaptadores fusionados, ya que podrían imponer condiciones adicionales no reflejadas en la ficha del repo.
- Naturaleza del merge: al combinar seis checkpoints, el comportamiento puede ser menos predecible que el de un modelo entrenado de forma monolítica; se recomienda evaluar en el dominio concreto antes de producción.
- Formato GGUF: las cuantizaciones introducen pérdida de calidad respecto a los pesos originales; los niveles más agresivos pueden afectar especialmente a tareas de razonamiento y código.
- Ejecución de comandos: la orientación a terminal hace imprescindible limitar permisos y validar las acciones del agente antes de aplicarlas en sistemas reales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ponzles/Agentic-Harness-Coder-GGUF
- Modelo base principal: https://huggingface.co/Qwen/Qwen3.8-27B
- Modelo base DaisyRose-27B: https://huggingface.co/RadixArk/DaisyRose-27B
- Modelo base super-adapter: https://huggingface.co/harness-hub/Qwen3.8-27B-super-adapter
- Modelo base ThinkingCap: https://huggingface.co/bottlecapai/ThinkingCap-Qwen3.8-27B
- Modelo base Swift-1.5: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27b
- Modelo base Terse-Coder-LoRA: https://huggingface.co/Shockem/Qwen3.8-27b-Terse-Coder-LoRA
