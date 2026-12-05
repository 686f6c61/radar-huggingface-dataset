# pranil00/ONIX-Qwen2.5-Coder-0.5B-Instruct-GGUF

## Resumen

ONIX-Qwen2.5-Coder-0.5B-Instruct-GGUF es una cuantización en formato GGUF del modelo Qwen2.5-Coder-0.5B-Instruct, publicada por el usuario pranil00 bajo la etiqueta de la comunidad ONIX. Se trata de una conversión a Q5_K_M realizada con llama.cpp sobre Apple Silicon (Metal), pensada para ejecutar el modelo base en hardware de bajos recursos mediante herramientas como Ollama o llama.cpp. El modelo base lo desarrolla el equipo Qwen de Alibaba y está especializado en generación y comprensión de código.

El modelo original es un transformer decoder-only de aproximadamente 494 millones de parámetros (0,49B), orientado a tareas de programación y conversación técnica. Esta versión cuantizada ocupa unos 0,39 GB en disco, lo que la hace viable en prácticamente cualquier equipo, incluidos portátiles sin GPU dedicada o dispositivos de borde. Es relevante para quienes necesitan un asistente de código ligero, autoalojado y con licencia Apache 2.0, sin depender de APIs externas.

La ficha se centra en esta distribución cuantizada concreta: un único archivo GGUF en Q5_K_M, sin información adicional sobre otros niveles de cuantización publicados por el autor. Los datos de arquitectura y entrenamiento proceden del modelo base Qwen2.5-Coder-0.5B-Instruct, ya que la model card de esta conversión no aporta detalles propios más allá del proceso de cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen2.5-Coder-0.5B-Instruct) |
| Parametros totales | 494.032.768 (aprox. 0,49B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5 soporta hasta 32.768 tokens, dato no confirmado en esta ficha) |
| Tipos de cuantizacion | Q5_K_M (unico archivo publicado en este repo) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |
| Tamano del repo | 0,4 GB (pesos Q5_K_M: 0,39 GB) |
| Modelo base | Qwen/Qwen2.5-Coder-0.5B-Instruct |
| Herramienta de conversion | llama.cpp (verificado por el autor) |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base Qwen2.5-Coder-0.5B-Instruct: un transformer decoder-only denso de aproximadamente 494 millones de parámetros, perteneciente a la familia Qwen2.5-Coder de Alibaba. Esta familia está entrenada con un corpus orientado a código y texto técnico, e incluye una fase de ajuste por instrucciones para tareas conversacionales. La model card de esta distribución no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO; esos datos pertenecen a la documentación del modelo base y no se reproducen aquí.

La innovación de esta publicación concreta no está en la arquitectura, sino en el proceso de cuantización: la conversión a Q5_K_M se realizó con llama.cpp sobre Apple Silicon (Metal) y el autor indica que verificó la autenticidad de la conversión de tensores. El resultado es un único archivo GGUF de 0,39 GB que preserva el comportamiento del modelo base con una pérdida de precisión propia de la cuantización de 5 bits con mezcla de K-quants.

## Capacidades

- Generación de texto y conversación multi-turno en formato instruct.
- Generación y comprensión de código en lenguajes habituales (Python, JavaScript, C++, etc.), heredadas del modelo base Qwen2.5-Coder.
- Razonamiento básico y respuesta a preguntas técnicas.
- Relleno de código (code completion) y explicación de fragmentos de código.
- Conversión de lenguaje natural a código en tareas sencillas.
- Compatibilidad con endpoints (tag endpoints_compatible) para su integración en servicios de inferencia.
- Capacidad multilingüe: no disponible en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada para esta distribución; debe consultarse la model card del modelo base.
- Capacidades de agente y razonamiento multi-paso: limitadas por el tamaño del modelo; no documentadas específicamente en esta model card.

## Casos de uso

- Autocompletado de código en el editor: el modelo, con 0,39 GB en Q5_K_M, puede ejecutarse localmente en un portátil y ofrecer sugerencias de línea o de bloque con baja latencia, integrándose en plugins de VS Code o Neovim mediante llama.cpp u Ollama.
- Asistente de código autoalojado en entornos sin conexión: al ser un GGUF de pequeño tamaño, se puede desplegar en máquinas aisladas o en el borde para ayudar a desarrolladores que trabajan con código sensible sin enviar datos a la nube.
- Explicación y documentación de fragmentos de código: el modelo puede recibir una función y generar comentarios o documentación técnica, útil en pipelines de revisión de código donde se requiere un paso automático de documentación.
- Chatbot técnico de soporte interno: con su formato instruct, puede gestionar conversaciones sobre APIs, errores de compilación o dudas de sintaxis, aunque su ventana de contexto efectiva debe validarse con el modelo base.
- Prototipado rápido de asistentes conversacionales: gracias a la compatibilidad con Ollama y llama.cpp, sirve para validar flujos de conversación y prompts antes de migrar a modelos mayores, con un coste de hardware mínimo.
- Educación y aprendizaje de programación: puede generar ejemplos de código y explicaciones paso a paso en entornos docentes con recursos limitados, donde no es viable ejecutar modelos de mayor tamaño.
- Pruebas de integración en CI/CD: se puede invocar desde scripts para tareas ligeras como generar mensajes de commit, resúmenes de diffs o comprobaciones de estilo, siempre con revisión humana posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5-1 GB con la cuantización Q5_K_M, incluyendo overhead de contexto y caché KV.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de memoria libre; funciona en iGPU y en Apple Silicon (el autor la cuantizó en Metal). Para mayor throughput, una RTX 3060 o superior es más que suficiente.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU de consumo de los últimos años, e incluso en CPU sin GPU dedicada.
- Opciones de despliegue: Ollama (`ollama run pranil00/ONIX-Qwen2.5-Coder-0.5B-Instruct-GGUF`), llama.cpp (`llama-cli -m Qwen2.5-Coder-0.5B-Instruct-Q5_K_M.gguf`), y otros runners compatibles con GGUF como llama-cpp-python o servidores basados en llama.cpp.
- Latencia y throughput estimados: no disponibles en la información proporcionada; al tratarse de un modelo de 0,49B en 5 bits, se espera una latencia muy baja en CPU moderna y aún menor en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| ONIX-Qwen2.5-Coder-0.5B-Instruct-GGUF (esta ficha) | 0,49B | no disponible | GGUF Q5_K_M | Apache 2.0 | Cuantizacion comunitaria del base Qwen2.5-Coder-0.5B-Instruct |
| Qwen/Qwen2.5-Coder-0.5B-Instruct | 0,49B | no disponible en esta ficha | safetensors | Apache 2.0 | Modelo base oficial, mayor precision, requiere mas memoria |
| Qwen2.5-Coder-1.5B-Instruct | 1,5B | no disponible en esta ficha | safetensors / GGUF | Apache 2.0 | Misma familia, mayor capacidad a cambio de mas recursos |
| Otros GGUF comunitarios de 0,5B | 0,49B | no disponible | GGUF | Apache 2.0 | Alternativas de cuantizacion con distintos niveles (Q4, Q8, etc.) |

La comparación con benchmarks no es posible porque no se han publicado resultados en la información disponible. La principal diferencia frente al modelo base es el formato y el tamaño en disco; frente a modelos de mayor tamaño de la misma familia, la elección depende del presupuesto de hardware y de la calidad requerida.

## Limitaciones y advertencias

- La cuantización Q5_K_M introduce una pérdida de precisión respecto al modelo base en safetensors; puede afectar a tareas de código que requieren exactitud sintáctica alta.
- Con 0,49B de parámetros, la capacidad de razonamiento complejo, la coherencia en contextos largos y la calidad en código difícil son limitadas en comparación con modelos de mayor tamaño.
- Riesgo de alucinación en APIs, funciones y librerías: el modelo puede inventar nombres de métodos o firmas; se recomienda validación automática del código generado.
- No hay información sobre sesgos específicos de esta distribución; los sesgos del modelo base deben consultarse en su model card.
- Idiomas soportados no documentados en esta ficha; el rendimiento multilingüe puede degradarse fuera del inglés y del chino, idiomas predominantes en la familia Qwen.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar la model card del modelo base por si hubiera condiciones adicionales.
- La model card no documenta la longitud de contexto efectiva de esta conversión; debe validarse empíricamente antes de usarla en producción con prompts largos.
- El repositorio tiene muy pocas descargas (209) y ningún like, y fue creado y actualizado el mismo día; la trazabilidad y el mantenimiento a largo plazo no están garantizados.
- No se especifican parámetros de generación recomendados (temperatura, top_p) en la model card; conviene ajustarlos según el caso de uso.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/pranil00/ONIX-Qwen2.5-Coder-0.5B-Instruct-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-0.5B-Instruct
- llama.cpp (herramienta de cuantización e inferencia): https://github.com/ggerganov/llama.cpp
- Ollama: https://ollama.com
- Repositorio de la familia Qwen2.5-Coder: https://github.com/QwenLM/Qwen2.5-Coder
