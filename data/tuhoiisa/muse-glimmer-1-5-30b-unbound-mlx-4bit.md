# tuhoiisa/Muse-Glimmer-1.5-30B-Unbound-MLX-4bit

## Resumen

Muse-Glimmer-1.5-30B-Unbound-MLX-4bit es una conversion cuantizada en 4 bits para Apple Silicon del modelo multimodal nokeepai/Muse-Glimmer-1.5-30B-Unbound, realizada por el usuario tuhoiisa con la herramienta mlx-vlm. El modelo original es un modelo de imagen-texto a texto (pipeline image-text-to-text) de 30.000 millones de parametros, orientado a tareas de vision, video, agentic, programacion y conversacion, y distribuido bajo licencia Apache 2.0.

La relevancia de esta ficha radica en que permite ejecutar un modelo multimodal de 30B en equipos Apple Silicon con memoria unificada de 24 GB o superior, algo inviable con los pesos en BF16. La cuantizacion 4-bit se aplica solo al modelo de lenguaje (cuantizacion afin con group_size=64), mientras que el codificador de vision y el proyector se mantienen en BF16 dentro del propio checkpoint, sin necesidad de archivo mmproj separado. El repositorio ocupa 19,5 GB y se distribuye en 4 shards de safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal imagen-texto a texto; arquitectura interna del transformer no detallada en la model card) |
| Parametros totales | 30B (segun el nombre del modelo; recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit affine (group_size=64) para el modelo de lenguaje; vision encoder y proyector en BF16 |
| Idiomas soportados | ingles y multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 4 shards, ~18,2 GiB |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base (tipo de transformer, atencion, numero de capas o cabezas) ni sobre el proceso de entrenamiento (tokens, composicion del dataset, RLHF/DPO). La model card de esta conversion solo documenta el proceso de cuantizacion: el modelo de lenguaje se cuantiza a 4 bits con cuantizacion afin y group_size=64, mientras que el codificador de vision y el proyector permanecen en BF16 embebidos en el checkpoint. La conversion se realizo con mlx-vlm para Apple Silicon.

El modelo base pertenece a la familia Muse-Glimmer 1.5 en su variante Unbound, que segun las etiquetas de la model card esta orientada a uso sin censura (uncensored) y a tareas de vision, video, agentic, programacion y roleplay. No se ha publicado informacion adicional sobre innovaciones tecnicas como decodificacion especulativa, atencion lineal o modos de razonamiento extendido.

## Capacidades

- Generacion de texto multimodal: procesa imagenes y texto de entrada para producir respuestas textuales (pipeline image-text-to-text).
- Vision: descripcion y analisis de imagenes mediante el codificador de vision en BF16.
- Video: etiquetado como capacidad de video en la model card, aunque sin detalles de implementacion.
- Agentic y multi-step reasoning: etiquetado como modelo agentico.
- Programacion: etiquetado como modelo orientado a coding.
- Conversacion y roleplay: etiquetado para conversacion y roleplay (rp).
- Multilingue: soporte de ingles y otros idiomas (multilingual), sin lista detallada.
- Tool calling / function calling: no disponible (no se menciona en la informacion proporcionada).
- Modo thinking o etiquetas think: no disponible (no se menciona en la informacion proporcionada).

## Casos de uso

- Analisis de imagenes en local en Mac: el modelo puede recibir una imagen y un prompt de texto mediante mlx_vlm.generate para describir, resumir o extraer informacion de la imagen, ejecutandose integramente en Apple Silicon con 24 GB o mas de memoria unificada.
- Asistente de programacion multimodal: con la etiqueta de coding y la capacidad de vision, puede analizar capturas de pantalla de errores o diagramas de arquitectura y generar codigo o explicaciones, integrándose en flujos de trabajo de desarrollo en local.
- Prototipado de agentes en local: la etiqueta agentic sugiere su uso en bucles de razonamiento multi-paso; en ausencia de datos de tool calling, su uso como agente requeriria validacion previa del soporte real de llamadas a herramientas.
- Roleplay y conversacion creativa: la variante Unbound esta orientada a conversacion sin censura, adecuada para proyectos de escritura creativa o personajes conversacionales en local.
- Procesamiento de video: la etiqueta de video indica capacidad potencial para tareas sobre fotogramas o clips, aunque no se documenta el formato de entrada admitido.
- Evaluacion de modelos cuantizados: util para investigadores que quieran comparar el impacto de la cuantizacion 4-bit MLX frente al modelo base en BF16 en tareas de vision y lenguaje.
- Despliegue via LM Studio u oMLX: el modelo se puede buscar directamente en LM Studio (backend MLX) u oMLX para uso interactivo sin escribir codigo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Memoria unificada recomendada: 24 GB o superior; 32 GB o mas recomendado para contextos largos, segun la model card.
- Tamano en disco: ~18,2 GiB en 4 shards de safetensors (repositorio de 19,5 GB).
- Plataforma: exclusivamente Apple Silicon (formato MLX); no es ejecutable en GPU NVIDIA ni en CPU x86 con las herramientas indicadas.
- Codificador de vision: BF16 embebido en el checkpoint, sin archivo mmproj separado.
- Opciones de despliegue: mlx-vlm (CLI y libreria Python), LM Studio (backend MLX) y oMLX.
- Latencia y throughput: no disponibles.
- GPU recomendadas: no aplica en el sentido de GPU dedicada; requiere un Mac con Apple Silicon y memoria unificada suficiente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Unbound-MLX-4bit (esta ficha) | 30B (sin verificar) | no disponible | MLX 4-bit safetensors | Apache 2.0 | Hugging Face |
| nokeepai/Muse-Glimmer-1.5-30B-Unbound (base) | 30B (sin verificar) | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Otras alternativas multimodales de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la informacion proporcionada, por lo que la comparativa se limita al modelo base del que deriva esta cuantizacion.

## Limitaciones y advertencias

- La cuantizacion 4-bit del modelo de lenguaje puede degradar la calidad respecto al modelo base en BF16; no se han publicado evaluaciones comparativas.
- La variante Unbound esta etiquetada como uncensored, lo que implica ausencia o reduccion de filtros de seguridad; requiere supervision en entornos de produccion y puede generar contenido inapropiado.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no hay datos especificos del modelo.
- Longitud de contexto no documentada; no se puede garantizar el rendimiento en conversaciones o documentos largos.
- Soporte multilingue declarado pero sin lista de idiomas ni evaluaciones; el ingles es el idioma principal.
- Compatibilidad limitada a Apple Silicon (MLX); no es directamente utilizable en infraestructura con GPU NVIDIA.
- No se documenta soporte de tool calling ni de modo de razonamiento extendido; validar antes de usar en pipelines agenticos.
- El recuento de parametros de 30B proviene del nombre del modelo y no ha sido verificado.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y la variante uncensored deben revisarse por separado para cumplimiento normativo.

## Enlaces

- Hugging Face (esta cuantizacion): https://huggingface.co/tuhoiisa/Muse-Glimmer-1.5-30B-Unbound-MLX-4bit
- Modelo base: https://huggingface.co/nokeepai/Muse-Glimmer-1.5-30B-Unbound
- Apoyo al autor de la conversion: https://buymeacoffee.com/tuhoiisa
