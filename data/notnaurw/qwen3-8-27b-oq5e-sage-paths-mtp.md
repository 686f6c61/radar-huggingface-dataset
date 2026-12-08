# notnaurw/Qwen3.8-27B-oQ5e-SAGE-PATHS-mtp

## Resumen

Qwen3.8-27B-oQ5e-SAGE-PATHS-mtp es una cuantización de 5 bits en formato MLX del modelo Qwen/Qwen3.8-27B, publicada por el usuario notnaurw. No se trata de un modelo entrenado desde cero, sino de un checkpoint derivado cuyo objetivo es preservar el comportamiento del modelo base en cargas de trabajo agénticas de solo texto (uso de herramientas, terminal, razonamiento multi-paso) reduciendo el espacio de almacenamiento. La innovación principal es la eliminación de la torre de visión del modelo original y la reinversión del presupuesto de almacenamiento recuperado en mayor precisión para determinados tensores del modelo de texto.

El checkpoint emplea una mezcla de precisiones guiada por sensibilidad (denominada SAGE-PATHS: Pruned Activation-guided Tensor Headroom Scale) y conserva en bf16 el módulo MTP (multi-token prediction), lo que permite servir el modelo con decodificación especulativa en oMLX. El resultado es un artefacto de 21 GB con 27.320.697.856 parámetros, pensado para ejecutarse en Apple Silicon mediante la librería MLX.

Es relevante porque demuestra una estrategia de cuantización orientada a un caso de uso concreto: si un agente de texto nunca invoca la visión, eliminar esa capacidad libera espacio que puede destinarse a preservar con mayor fidelidad el comportamiento del modelo base en tareas de código y terminal, en lugar de reducir simplemente el tamaño del fichero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5/Qwen3.8), con torre de visión eliminada en este checkpoint y módulo MTP conservado en bf16 |
| Parametros totales | 27.320.697.856 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (la model card menciona evaluación en contexto largo, sin cifra) |
| Tipos de cuantizacion | 5 bits mixto (oQ5e), con tensores seleccionados en mayor precisión y MTP en bf16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B es un transformer denso de aproximadamente 27.300 millones de parámetros que, en su versión original, incluye una torre de visión de unos 0,92 GB en bf16. Este checkpoint no reentrena el modelo: parte de los pesos del base y aplica una cuantización de 5 bits con asignación de precisión variable. La peculiaridad de SAGE-PATHS es que elimina por completo la torre de visión y reinvierte el presupuesto de almacenamiento liberado en tensores del modelo de texto seleccionados por su sensibilidad.

La selección de precisiones se guía por mediciones contra el modelo base en bf16 sobre un corpus agéntico orientado a SWE (ingeniería de software) y terminal, con evaluación adicional en contexto largo. El módulo MTP (multi-token prediction) se mantiene en bf16 para habilitar decodificación especulativa al servir el modelo con Lightning MTP en oMLX. No se dispone de datos sobre el número de tokens de entrenamiento del modelo base, la composición de su dataset ni si se aplicaron técnicas de RLHF o DPO, ya que la model card del checkpoint no los reproduce.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno.
- Razonamiento agéntico orientado a tareas de ingeniería de software y uso de terminal.
- Evaluado específicamente en cargas de trabajo agénticas de solo texto y en contexto largo.
- Compatible con decodificación especulativa mediante MTP en bf16 al servirse con oMLX.
- Capacidad de visión eliminada deliberadamente: no acepta entrada de imágenes.
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible, aunque el enfoque agéntico del checkpoint lo sugiere.
- Capacidades multilingües: no disponible.

## Casos de uso

- Agentes de codificación en local sobre Apple Silicon: el checkpoint está pensado para flujos de trabajo con terminal y edición de código, y su cuantización preserva el comportamiento del base en un corpus orientado a SWE, lo que lo hace adecuado para asistentes de programación que operan íntegramente en el equipo del desarrollador.
- Automatización de tareas de línea de comandos: al conservar el comportamiento del modelo base en interacciones con terminal, puede emplearse para generar y depurar comandos de shell en pipelines de desarrollo.
- Razonamiento multi-paso con contexto largo: la evaluación en contexto largo del checkpoint permite usarlo en tareas que requieren mantener el hilo sobre documentos extensos o historiales de conversación amplios, siempre que se confirme la ventana efectiva del modelo base.
- Despliegue con decodificación especulativa: al mantener el MTP en bf16, puede servirse con Lightning MTP en oMLX para reducir la latencia de generación en entornos de investigación que miden throughput.
- Prototipado de agentes de solo texto: al eliminar la torre de visión, el checkpoint ocupa menos espacio y simplifica el despliegue en escenarios donde la entrada es exclusivamente textual.
- Investigación en cuantización: sirve como referencia para estudiar cómo la eliminación de una modalidad y la reinversión de presupuesto de precisión afectan a la fidelidad respecto al modelo base en tareas concretas.
- Evaluación comparativa de estrategias de cuantización: útil para contrastar SAGE-PATHS frente a SAGE-ARCS y otras variantes sobre las mismas cargas agénticas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica comparaciones cualitativas frente a SAGE-ARCS (mejor seguimiento del modelo base en tareas agénticas de texto y contexto largo con menor tamaño total), pero no incluye cifras de MMLU, HumanEval, GSM8K ni métricas equivalentes.

## Requisitos de hardware

- VRAM/unified memory estimada: el repositorio ocupa 21 GB en disco; en Apple Silicon se necesita al menos esa cantidad de memoria unificada más el margen para el contexto y el runtime de MLX, por lo que se recomienda un equipo con 32 GB o más.
- GPU recomendadas: Apple Silicon con MLX (serie M). No está pensado para GPU NVIDIA, ya que el formato es MLX y la librería declarada es mlx.
- Cabe en GPU de consumo: sí, en equipos Apple con memoria unificada suficiente (M1/M2/M3/M4 Pro, Max o Ultra con 32 GB o más).
- Opciones de despliegue: oMLX (con Lightning MTP habilitado para aprovechar el módulo MTP en bf16). No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-oQ5e-SAGE-PATHS-mtp (este) | 27,3 B | no disponible | 5 bits MLX, solo texto | apache-2.0 | Hugging Face, 31 descargas |
| Qwen/Qwen3.8-27B (base) | 27,3 B | no disponible | bf16 completo, con visión | apache-2.0 | Hugging Face |
| Variantes SAGE-ARCS del mismo autor | no disponible | no disponible | mixta | apache-2.0 | Hugging Face |

La comparación cuantitativa de rendimiento entre estas variantes no está disponible en la información proporcionada.

## Limitaciones y advertencias

- No acepta imágenes: la torre de visión fue eliminada, por lo que cualquier caso de uso multimodal queda descartado.
- Es un checkpoint cuantizado, no un modelo nuevo: hereda los sesgos y riesgos de alucinación del modelo base Qwen3.8-27B, que no se detallan en la información disponible.
- Dependencia de MLX y Apple Silicon: no es portable a otros runtimes sin conversión adicional.
- El MTP en bf16 requiere servirse con Lightning MTP en oMLX para aprovechar la decodificación especulativa; otros servidores no lo explotarán.
- Idiomas soportados y longitud de contexto no documentados en la model card del checkpoint.
- Licencia apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.8-27B antes de desplegarlo en producción.
- Comunidad reducida (31 descargas, 1 like): poca validación externa del comportamiento real frente al base.

## Enlaces

- Hugging Face: https://huggingface.co/notnaurw/Qwen3.8-27B-oQ5e-SAGE-PATHS-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio oMLX: https://github.com/jundot/omlx
