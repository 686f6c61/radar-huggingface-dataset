# Xylolabs/Qwen3.6-35B-A3B-MLX-8bit

## Resumen

Qwen3.6-35B-A3B-MLX-8bit es una conversión y cuantización a 8 bits del modelo Qwen/Qwen3.6-35B-A3B, publicada por Xylolabs para su uso con la librería MLX de Apple en equipos con silicio de la compañía. El modelo base es un transformer de tipo mezcla de expertos (MoE) con 34.660.608.768 parámetros totales y 3B activos por token (de ahí el sufijo A3B), orientado a generación de texto y conversación. Esta versión concreta es solo texto: se han eliminado la torre de visión y la capa MTP del modelo original.

La relevancia de esta ficha radica en que permite ejecutar un MoE de ~35B parámetros en Macs con memoria unificada, algo imposible con los pesos en BF16. La cuantización a 8 bits ocupa 36,83 GB y mantiene una divergencia KL media de 0,004650 frente a BF16 en WikiText-2, con un 97,48 % de coincidencia top-1, lo que la hace prácticamente indistinguible del original en la mayoría de tareas.

El contexto máximo soportado es de 256K tokens en configuraciones de 48 GB o más de memoria unificada, y de 203K en configuraciones de 36 GB. La licencia es Apache 2.0, lo que facilita su uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen3_5_moe) |
| Parámetros totales | 34.660.608.768 |
| Parámetros activos | 3B (según nomenclatura A3B) |
| Longitud de contexto | 256K tokens (203K en configuraciones de 36 GB) |
| Tipos de cuantización | 8 bits (esta versión); existe también versión 4 bits (20,72 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base Qwen3.6-35B-A3B emplea una arquitectura de mezcla de expertos con 35B parámetros totales y 3B activos por token, lo que reduce el coste computacional por token a costa de un mayor uso de memoria. Esta conversión concreta ha sido realizada por Xylolabs: se han convertido los pesos a MLX y cuantizado a 8 bits, eliminando la torre de visión y la capa MTP (multi-token prediction) del modelo original, por lo que la variante es exclusivamente de texto.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO en el modelo base, ya que la model card de esta conversión no los detalla. La innovación técnica destacable de esta ficha es la propia cuantización: según las métricas publicadas, la divergencia KL media frente a BF16 es de 0,004650 en WikiText-2, 0,005061 en chat y 0,006632 en texto reservado, con coincidencias top-1 del 97,48 %, 98,30 % y 97,31 % respectivamente. En una prueba de 7 preguntas, el modelo cuantizado acierta 6 frente a 7 del BF16.

## Capacidades

- Generación de texto y conversación multi-turno.
- Razonamiento con modo de pensamiento activado por defecto (etiquetas think); se puede desactivar con `enable_thinking: false` en la configuración de plantilla de chat.
- Generación de código y matemáticas (capacidades heredadas del modelo base Qwen3.6, aunque no se detallan en la model card).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Sin soporte de visión en esta conversión (torre de visión eliminada).
- Sin capa MTP, por lo que no se beneficia de decodificación especulativa basada en multi-token prediction.
- Soporte de tool calling y function calling: no confirmado en la información disponible.

## Casos de uso

- Asistente conversacional local en Mac: con 36,83 GB de pesos y contexto de 256K, se puede desplegar un asistente multi-turno con memoria larga en un Mac Studio con 64 GB o más de memoria unificada, sin depender de la nube.
- Procesamiento de documentos extensos: la ventana de 256K tokens permite analizar contratos, informes o bases de código completas en una sola pasada, resumiendo o extrayendo información estructurada.
- Generación de código en entornos macOS: integrable en flujos de trabajo de desarrollo mediante `mlx_lm.generate`, útil para autocompletado, explicación de fragmentos y generación de tests en equipos Apple.
- Razonamiento paso a paso con modo think: adecuado para tareas de análisis que requieren cadena de pensamiento explícita, como depuración lógica o resolución de problemas matemáticos, activando el modo por defecto.
- Prototipado de investigación en MLX: sirve como base para experimentos de cuantización y evaluación de MoE en hardware Apple, gracias a las métricas de fidelidad publicadas frente a BF16.
- Chatbot de atención al cliente en local: al no requerir conexión externa, permite desplegar asistentes con datos sensibles en infraestructura propia, cumpliendo requisitos de privacidad.
- Evaluación comparativa de cuantizaciones: la existencia de una versión 4 bits (20,72 GB) permite comparar calidad frente a consumo de memoria en el mismo hardware.

## Benchmarks y rendimiento

| Métrica | MLX 8-bit | BF16 (referencia) |
|---|---|---|
| Tamaño | 36,83 GB | no disponible |
| WikiText-2 KL | 0,004650 | 0 (referencia) |
| WikiText-2 top-1 | 97,48 % | 100 % |
| Chat KL | 0,005061 | 0 (referencia) |
| Chat top-1 | 98,30 % | 100 % |
| Held-out KL | 0,006632 | 0 (referencia) |
| Held-out top-1 | 97,31 % | 100 % |
| Prueba de 7 preguntas | 6/7 | 7/7 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las métricas anteriores miden fidelidad de la cuantización, no capacidad absoluta del modelo.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 36,83 GB para los pesos en 8 bits; se recomienda al menos 48 GB de memoria unificada para contexto de 256K, y 36 GB para contexto de 203K.
- Hardware recomendado según la model card: Mac Studio M5 Max (32 o 40 núcleos GPU) con 36, 48, 64 o 128 GB; Mac Studio M5 Ultra con 96, 256 o 512 GB.
- No cabe en GPUs de consumo con menos de 24 GB de VRAM; requiere hardware Apple con memoria unificada o GPUs profesionales con suficiente VRAM si se convierte a otro formato.
- Opciones de despliegue: `mlx-lm` versión 0.32.2 o superior (comandos `mlx_lm.generate` y `mlx_lm.chat`). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato MLX.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.6-35B-A3B-MLX-8bit | 34,66B (3B activos) | 256K | 8 bits MLX | Apache 2.0 | Hugging Face |
| Xylolabs/Qwen3.6-35B-A3B-MLX-4bit | 34,66B (3B activos) | 256K | 4 bits MLX (20,72 GB) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.6-35B-A3B (base) | 34,66B (3B activos) | no disponible | BF16 | Apache 2.0 | Hugging Face |

La comparativa se limita a las variantes del mismo modelo base, ya que la información proporcionada no incluye datos de modelos competidores de otros autores.

## Limitaciones y advertencias

- Solo texto: la torre de visión ha sido eliminada, por lo que no procesa imágenes.
- Sin capa MTP: no se beneficia de decodificación especulativa basada en multi-token prediction del modelo original.
- La cuantización a 8 bits introduce una pérdida medible de fidelidad (KL de 0,004650 en WikiText-2 y 6/7 en la prueba de preguntas frente a 7/7 en BF16).
- El modo de pensamiento está activado por defecto; en producción puede aumentar la latencia y el consumo de tokens si no se desactiva explícitamente.
- Idiomas soportados no documentados en esta ficha; se desconoce el comportamiento en castellano.
- Riesgo de alucinación inherente a los modelos generativos; no se han publicado evaluaciones específicas de sesgo o alucinación en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero se debe conservar el aviso de licencia y el NOTICE incluidos en el repositorio.
- Requiere hardware Apple con memoria unificada; no es desplegable en GPUs convencionales sin reconversión de formato.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Repositorio MLX: https://github.com/ml-explore/mlx
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-MLX-8bit/blob/main/BENCHMARKS.md
- Versión 4 bits: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-MLX-4bit
- Repositorio de herramientas de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
