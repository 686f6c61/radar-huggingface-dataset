# pranil00/ONIX-Qwen2.5-32B-Instruct-GGUF

## Resumen

ONIX-Qwen2.5-32B-Instruct-GGUF es una cuantización en formato GGUF (Q4_K_M) del modelo Qwen2.5-32B-Instruct, publicada por el usuario pranil00 bajo la etiqueta "ONIX Community". No se trata de un modelo entrenado desde cero, sino de una conversión de pesos del modelo base de Alibaba Qwen a un formato optimizado para inferencia en CPU y GPU de consumo mediante llama.cpp y Ollama. El repositorio ocupa 19,9 GB y los pesos cuantizados declarados son de 18,49 GB.

El modelo subyacente, Qwen2.5-32B-Instruct, es un transformer denso de 32.763.876.352 parámetros con capacidades de generación de texto, razonamiento, código y matemáticas, además de soporte multilingüe y tool calling. Esta ficha describe principalmente la versión cuantizada, por lo que muchos detalles de entrenamiento y benchmarks corresponden al modelo base y no están documentados en la model card del repositorio.

La relevancia de esta publicación es práctica: permite ejecutar un modelo de 32B en hardware con menos VRAM de la que requeriría el modelo en precisión completa (bf16), a costa de una pérdida de calidad no cuantificada por el autor. La licencia Apache 2.0 del modelo base se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen2.5-32B-Instruct) |
| Parametros totales | 32.763.876.352 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la model card (el modelo base Qwen2.5-32B-Instruct soporta hasta 131.072 tokens, dato no confirmado en este repo) |
| Tipos de cuantizacion | Q4_K_M (unico publicado en este repo) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base Qwen2.5-32B-Instruct: un transformer denso de aproximadamente 32,8 mil millones de parámetros. La model card de este repositorio no aporta detalles sobre el entrenamiento original (número de tokens, composición del dataset, etapas de RLHF o DPO), por lo que esa información debe consultarse en la documentación oficial de Qwen.

La aportación de este repositorio es exclusivamente la conversión y cuantización a Q4_K_M. El autor indica que los pesos fueron cuantizados en Apple Silicon con Metal y verificados mediante llama.cpp ("Verified authentic tensor conversion via llama.cpp"). No se documentan métricas de perplejidad ni comparaciones de calidad frente al modelo en bf16, ni se especifica la versión exacta de llama.cpp utilizada.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del modelo Instruct base.
- Razonamiento, matemáticas y generación de código (capacidades del modelo Qwen2.5-32B-Instruct).
- Soporte de tool calling / function calling según las capacidades del modelo base (no verificado en esta cuantización).
- Capacidades multilingües del modelo base (idiomas no listados en este repositorio).
- Ejecución local en CPU y GPU mediante llama.cpp y Ollama.
- No se documentan modos especiales (thinking, visión, audio) en este repositorio.

## Casos de uso

- Inferencia local en estaciones de trabajo: cargar el GGUF Q4_K_M con llama.cpp u Ollama para disponer de un modelo de 32B en máquinas sin GPUs de datacenter, gracias a los 18,49 GB de pesos.
- Asistente de código en el editor: integrar el modelo vía Ollama para autocompletado y explicación de código en un flujo de desarrollo local sin enviar datos a la nube.
- Prototipado de agentes: usar el soporte de tool calling del modelo base para construir pipelines de agentes en local antes de escalar a infraestructura con el modelo en precisión completa.
- Procesamiento por lotes de documentos: generar resúmenes y extracciones sobre corpus de texto en servidores CPU, aprovechando el formato GGUF.
- Evaluación comparativa de cuantizaciones: usar este Q4_K_M como referencia frente a otras cuantizaciones del mismo modelo base para medir la degradación de calidad en tareas concretas.
- Despliegue en entornos con restricciones de red o privacidad: al ejecutarse localmente, permite trabajar con datos sensibles sin conexión externa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni comparaciones de perplejidad entre la versión Q4_K_M y el modelo base.

## Requisitos de hardware

- VRAM/RAM estimada: los pesos Q4_K_M ocupan 18,49 GB; se recomienda al menos 20-24 GB de memoria unificada o VRAM para cargar el modelo con margen para el contexto KV cache.
- GPU recomendadas: RTX 3090/4090 (24 GB) pueden alojar los pesos; A100 40/80 GB y H100 para mayor margen de contexto y throughput.
- GPU de consumo: sí cabe en RTX 3090 y RTX 4090 (24 GB); en GPUs de 16 GB requeriría offloading parcial a CPU.
- Despliegue: llama.cpp (llama-cli), Ollama (`ollama run pranil00/ONIX-Qwen2.5-32B-Instruct-GGUF`); otros runners compatibles con GGUF no documentados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ONIX-Qwen2.5-32B-Instruct-GGUF (este) | 32,8B | no disponible | GGUF Q4_K_M | apache-2.0 | Hugging Face, 511 descargas |
| Qwen/Qwen2.5-32B-Instruct | 32,8B | 131.072 (modelo base) | safetensors | apache-2.0 | Hugging Face oficial |
| Otras cuantizaciones GGUF de Qwen2.5-32B-Instruct | 32,8B | según conversión | GGUF (varios) | apache-2.0 | Hugging Face (múltiples autores) |

No se dispone de datos de rendimiento comparativo entre estas opciones en la información proporcionada.

## Limitaciones y advertencias

- No hay métricas publicadas de degradación de calidad por la cuantización Q4_K_M; el comportamiento puede diferir del modelo en bf16 en tareas sensibles.
- La model card no documenta idiomas soportados ni longitud de contexto efectiva de esta conversión.
- Riesgo de alucinación inherente al modelo base, no evaluado en esta cuantización.
- El autor es un usuario individual (pranil00) bajo la etiqueta "ONIX Community"; no es una publicación oficial de Qwen. La verificación de autenticidad de los tensores es una afirmación del autor, no auditada de forma independiente.
- Licencia Apache 2.0 heredada del modelo base, que permite uso comercial; conviene verificar los términos del modelo Qwen2.5-32B-Instruct original.
- Solo se publica una cuantización (Q4_K_M); no hay variantes Q5, Q8 ni bf16 en este repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/pranil00/ONIX-Qwen2.5-32B-Instruct-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-32B-Instruct
