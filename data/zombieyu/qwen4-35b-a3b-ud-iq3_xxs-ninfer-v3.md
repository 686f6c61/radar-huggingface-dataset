# ZombieYU/Qwen4-35B-A3B-UD-IQ3_XXS-ninfer-v3

## Resumen

Qwen4-35B-A3B-UD-IQ3_XXS-ninfer-v3 es una conversión de formato del modelo Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) con 35 mil millones de parámetros totales y 3 mil millones activos por token, originalmente publicado por el equipo Qwen y distribuido en formato GGUF por Unsloth. El autor ZombieYU ha convertido la cuantización IQ3_XXS al formato propietario Ninfer v3, un contenedor optimizado para el motor de inferencia Ninfer que incluye el codificador visual y soporte para decodificación especulativa mediante MTP (multi-token prediction).

El modelo resuelve el problema de desplegar un modelo multimodal de gran contexto en hardware de consumo: con la cuantización IQ3_XXS el repositorio ocupa 29,6 GB, lo que permite ejecutarlo en una única GPU RTX 3090 manteniendo una ventana de contexto de 262.144 tokens. La relevancia de esta ficha radica en que documenta un artefacto de nicho (formato Ninfer, no compatible con llama.cpp, vLLM ni Ollama) que ejemplifica las prácticas de conversión y cuantización agresiva de la comunidad.

La licencia declarada es Apache 2.0, heredada del modelo base, y la pipeline es image-text-to-text, lo que confirma capacidades de visión. No se dispone de información sobre los idiomas soportados ni de resultados de benchmarks publicados por el autor de esta conversión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), multimodal con codificador visual y MTP |
| Parametros totales | 35 mil millones (35B) |
| Parametros activos | 3 mil millones (3B) por token |
| Longitud de contexto | 262.144 tokens (configurado en la prueba del autor) |
| Tipos de cuantizacion | IQ3_XXS (formato GGUF de origen, convertido a Ninfer v3) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Ninfer v3 (.ninfer), con tabla n-gram separada para decodificación especulativa |
| Tamano del repositorio | 29,6 GB |
| Tipo de KV cache | rk4v4-e8 (cuantización de KV cache en 4 bits) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer con mezcla de expertos (MoE) de 35B parámetros totales y 3B activos por token, lo que sitúa al modelo en la categoría de MoE disperso de gran eficiencia computacional: solo una fracción de los parámetros se activa en cada paso de inferencia, reduciendo el coste de cómputo frente a un modelo denso equivalente. El modelo base incluye un codificador visual (pipeline image-text-to-text), lo que lo convierte en un modelo multimodal capaz de procesar imágenes además de texto.

El artefacto documentado aquí no es un modelo entrenado desde cero, sino una conversión de formato: el autor tomó la cuantización IQ3_XXS del GGUF de Unsloth y la reempaquetó en el contenedor Ninfer v3, añadiendo el codificador visual y soporte para MTP (multi-token prediction). La decodificación especulativa se implementa mediante una tabla n-gram separada (`ngram-table`) y un borrador de 3 tokens (`--draft-tokens 3`), técnica que acelera la generación al proponer varios tokens candidatos por paso y verificarlos en paralelo. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO, ya que la model card no los detalla.

## Capacidades

- Generación de texto y razonamiento multi-turno con ventana de contexto de hasta 262.144 tokens.
- Procesamiento de imágenes (image-text-to-text): el codificador visual está incluido en el paquete Ninfer v3.
- Decodificación especulativa mediante MTP con borrador de 3 tokens, que acelera la generación.
- Cuantización de KV cache en 4 bits (rk4v4-e8) para reducir el consumo de memoria durante la inferencia.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking: la model card no menciona etiquetas think ni modo de razonamiento explícito.

## Casos de uso

- **Análisis de documentos largos con imágenes**: gracias a su contexto de 262.144 tokens y su codificador visual, el modelo puede procesar informes extensos con gráficos, tablas o diagramas en una sola pasada, útil para auditoría documental o extracción de datos de PDFs escaneados.
- **Atención al cliente multimodal**: el modelo puede gestionar conversaciones multi-turno donde el usuario adjunta capturas de pantalla o fotos de productos, manteniendo el hilo gracias a su ventana de contexto amplia.
- **Asistente de código en local**: con 35B parámetros totales y solo 3B activos, la inferencia es viable en una RTX 3090, permitiendo desplegar un asistente de programación en estación de trabajo sin depender de la nube.
- **Procesamiento de imágenes médicas o técnicas (revisión asistida)**: el codificador visual permite describir y clasificar imágenes técnicas; adecuado para preetiquetado en pipelines de revisión humana, nunca como sustituto del diagnóstico profesional.
- **Generación de resúmenes de reuniones con capturas**: combinando transcripciones largas y capturas de pizarra, el modelo puede producir actas estructuradas en una sola llamada gracias al contexto de 262K tokens.
- **Investigación y experimentación con formatos de cuantización**: el artefacto sirve como caso de estudio para quienes evalúan el impacto de IQ3_XXS y la decodificación especulativa MTP en calidad y velocidad, comparándolo con el GGUF original de Unsloth.
- **Prototipado de agentes con herramientas**: si el modelo base soporta function calling (no confirmado en esta ficha), podría integrarse en flujos de automatización con llamadas a APIs; conviene verificarlo antes de producción.

## Benchmarks y rendimiento

El autor reporta únicamente métricas de inferencia en su equipo de prueba (Windows 10, RTX 3090, contexto de 262.144 tokens):

| Metrica | Valor reportado |
|---|---|
| Prefill | ~3.700 tokens/s |
| Decodificacion | ~90 tokens/s |
| Contexto probado | 262.144 tokens |
| Concurrencia maxima | 2 |
| GPU | RTX 3090 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. No se inventan cifras.

## Requisitos de hardware

- **VRAM estimada**: el repositorio ocupa 29,6 GB en disco; con cuantización IQ3_XXS y KV cache en 4 bits, el modelo cabe en una GPU de 24 GB (RTX 3090) según la prueba del autor, aunque el margen es ajustado y depende de la longitud de contexto efectiva.
- **GPU recomendadas**: RTX 3090 (validada por el autor), RTX 4090 (24 GB, mayor ancho de banda), A100 40/80 GB y H100 para despliegues con concurrencia alta o contexto completo.
- **Consumer GPU**: sí, en RTX 3090 y RTX 4090; en GPUs de 16 GB o menos no cabría sin offloading a RAM/CPU, lo que degradaría gravemente el throughput.
- **Opciones de despliegue**: exclusivamente el motor Ninfer (`ninfer-serve`), distribuido en el repositorio [Ninfer-all](https://github.com/iamwavecut/ninfer-all). No es compatible con llama.cpp, vLLM, TGI ni Ollama, ya que el formato .ninfer es propietario.
- **Latencia y throughput**: ~3.700 tokens/s de prefill y ~90 tokens/s de decodificación en RTX 3090 con contexto de 262K y decodificación especulativa MTP activada.
- **Comando de inferencia**: `ninfer-serve models/Qwen4-35B-A3B-UD-IQ3_XXS-ninfer-v3.ninfer --ngram-table models/Qwen4-35B-A3B-ngram-table-IQ3_XXS-ninfer-v3.ninfer --host 0.0.0.0 --port 1234 --model-id Qwen4 --max-concurrency 2 --max-context 262144 --kv-capacity 262144 --kv-dtype rk4v4-e8 --spec mtp --draft-tokens 3 --vision`

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Formato | Licencia | Despliegue |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-UD-IQ3_XXS-ninfer-v3 | 35B | 3B | 262.144 | Ninfer v3 | Apache 2.0 | Ninfer |
| unsloth/Qwen4-35B-A3B-GGUF (base) | 35B | 3B | no disponible | GGUF | Apache 2.0 | llama.cpp, Ollama, etc. |
| Modelos MoE densos de ~30-40B (referencia generica) | ~30-40B | todos | variable | safetensors/GGUF | variable | variable |

La comparación directa más relevante es con el GGUF original de Unsloth, del que este artefacto deriva: misma arquitectura y parámetros, pero distinto contenedor y motor de inferencia. El formato Ninfer ofrece decodificación especulativa MTP integrada y cuantización de KV cache en 4 bits, mientras que el GGUF es compatible con el ecosistema estándar (llama.cpp, Ollama). No se dispone de datos de benchmarks para comparar calidad entre ambos.

## Limitaciones y advertencias

- **Formato propietario**: el archivo .ninfer solo funciona con el motor Ninfer; no es portable a llama.cpp, vLLM, TGI ni Ollama, lo que limita su integración en infraestructuras estándar.
- **Cuantización agresiva**: IQ3_XXS es una cuantización de 3 bits con pérdida de calidad respecto al modelo en precisión completa; puede degradar el razonamiento complejo y la fidelidad en tareas de código o matemáticas.
- **Riesgo de alucinación**: inherente a los modelos generativos, especialmente con cuantización de baja precisión y contextos muy largos donde la atención se diluye.
- **Idiomas no documentados**: se desconoce qué idiomas soporta con calidad; no se debe asumir cobertura multilingüe sin verificación.
- **Repositorio sin tracción**: 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validación comunitaria y mayor riesgo de artefactos defectuosos.
- **Hardware ajustado**: la prueba se realizó en RTX 3090 con contexto máximo; en GPUs con menos VRAM o con concurrencia superior a 2 el rendimiento puede degradarse o fallar.
- **Licencia Apache 2.0**: permite uso comercial, pero conviene verificar que el modelo base Qwen4 y la conversión respeten las condiciones de atribución del autor original.
- **Sin benchmarks de calidad**: no hay evidencia publicada de rendimiento en tareas estándar, por lo que no se recomienda para producción sin evaluación propia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ZombieYU/Qwen4-35B-A3B-UD-IQ3_XXS-ninfer-v3
- Modelo base GGUF: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Motor de inferencia Ninfer: https://github.com/iamwavecut/ninfer-all
