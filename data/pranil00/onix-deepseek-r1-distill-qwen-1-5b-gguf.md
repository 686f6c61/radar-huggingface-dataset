# pranil00/ONIX-DeepSeek-R1-Distill-Qwen-1.5B-GGUF

## Resumen

ONIX-DeepSeek-R1-Distill-Qwen-1.5B-GGUF es una cuantización en formato GGUF del modelo DeepSeek-R1-Distill-Qwen-1.5B, publicada por el usuario pranil00 bajo la etiqueta "ONIX Community". El modelo original es un destilado de DeepSeek-R1 sobre la arquitectura Qwen2.5-1.5B, desarrollado por DeepSeek para trasladar capacidades de razonamiento encadenado a un tamaño reducido. Esta versión concreta aplica cuantización Q5_K_M mediante llama.cpp, generando un archivo de aproximadamente 1,20 GB.

El interés de esta ficha reside en que ofrece un modelo de razonamiento de 1.500 millones de parámetros en un formato listo para ejecutarse en hardware de consumo, con integración directa en Ollama y llama.cpp. Es relevante para desarrolladores que necesitan desplegar razonamiento local en entornos con poca VRAM o incluso en CPU, sin depender de servicios en la nube.

Se trata de una conversión de pesos sin fine-tuning adicional ni modificaciones arquitectónicas: el valor añadido es exclusivamente la cuantización y el empaquetado. La licencia Apache 2.0 del modelo base se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con destilación de razonamiento de DeepSeek-R1 |
| Parametros totales | 1.777.088.000 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q5_K_M (esta publicacion); el modelo base admite otras cuantizaciones GGUF |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base DeepSeek-R1-Distill-Qwen-1.5B es un transformer decoder-only de tipo denso construido sobre la arquitectura Qwen2.5, con 1.777 millones de parámetros. DeepSeek lo generó mediante destilación a partir de DeepSeek-R1, transfiriendo el comportamiento de razonamiento encadenado (generación de trazas de pensamiento antes de la respuesta final) a un modelo de menor tamaño. El resultado conserva el modo de razonamiento del modelo profesor, con la salida estructurada mediante etiquetas think.

Esta publicación concreta no aporta información sobre el proceso de entrenamiento del modelo original (número de tokens, composición del dataset, uso de RLHF o DPO), por lo que esos datos no están disponibles en la información proporcionada. La contribución de pranil00 se limita a la conversión a GGUF con cuantización Q5_K_M, verificada según la model card mediante conversión de tensores con llama.cpp, y realizada en Apple Silicon con Metal.

## Capacidades

- Generación de texto conversacional y de respuesta a instrucciones.
- Razonamiento encadenado mediante etiquetas think, heredado de DeepSeek-R1.
- Resolución de problemas matemáticos y de lógica paso a paso.
- Generación y explicación de código en lenguajes habituales.
- Ejecución local en CPU y GPU de gama baja gracias al formato GGUF y al tamaño reducido.
- Integración directa con Ollama y llama.cpp mediante línea de comandos.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponibles.
- Cobertura multilingüe: no disponible en la información proporcionada.

## Casos de uso

- Razonamiento local en equipos sin GPU dedicada: con 1,20 GB en Q5_K_M, el modelo puede ejecutarse en CPU con llama.cpp para tareas de razonamiento y respuesta a preguntas sin conexión a servicios externos.
- Asistente de código en el editor: integrado mediante Ollama, sirve para autocompletar, explicar fragmentos y generar pruebas unitarias en un flujo de desarrollo local, con latencia aceptable en portátiles.
- Prototipado rápido de aplicaciones de razonamiento: permite validar pipelines de cadena de pensamiento (etiquetas think) antes de escalar a modelos mayores, con un coste de infraestructura mínimo.
- Educación y tutoría automatizada: resuelve problemas matemáticos mostrando el razonamiento intermedio, útil en herramientas de aprendizaje que necesitan explicar el proceso y no solo la respuesta.
- Procesamiento por lotes en entornos con recursos limitados: al ocupar poco más de 1 GB, permite ejecutar varias instancias en paralelo en un único servidor modesto para clasificación o extracción de información.
- Despliegue en dispositivos edge o embebidos: su tamaño reducido facilita la inferencia en Raspberry Pi de gama alta o mini-PC, útil para asistentes offline en entornos sin conectividad.
- Evaluación comparativa de cuantizaciones: sirve como referencia para medir la pérdida de calidad de Q5_K_M frente a los pesos originales en tareas de razonamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,5-2 GB para el archivo Q5_K_M (1,20 GB) más el overhead de contexto y caché KV; en CPU, unos 2 GB de RAM.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM (GTX 1650, RTX 3050, RTX 4060); también funciona en Apple Silicon vía Metal.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna e incluso en iGPU con memoria compartida suficiente.
- Opciones de despliegue: Ollama (`ollama run pranil00/ONIX-DeepSeek-R1-Distill-Qwen-1.5B-GGUF`), llama.cpp (`llama-cli`), y otros runners compatibles con GGUF.
- Latencia y throughput: no disponibles en la información proporcionada; dependerá del hardware y de la longitud de la cadena de razonamiento generada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| ONIX-DeepSeek-R1-Distill-Qwen-1.5B-GGUF (esta ficha) | 1,78 B | no disponible | GGUF Q5_K_M | Apache 2.0 | Cuantización comunitaria del destilado |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B | 1,78 B | no disponible | safetensors | Apache 2.0 | Modelo original sin cuantizar |
| Qwen2.5-1.5B-Instruct | 1,5 B | 32.768 tokens (según documentación de Qwen) | safetensors, GGUF | Apache 2.0 | Base arquitectónica sin destilación de razonamiento |
| DeepSeek-R1-Distill-Qwen-7B | 7,6 B | no disponible | safetensors, GGUF | Apache 2.0 | Versión mayor del mismo linaje, más exigente en hardware |

La comparación de rendimiento entre estos modelos no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Al ser un destilado de 1,5 B, la calidad de razonamiento es inferior a la de modelos mayores del mismo linaje; puede producir cadenas de pensamiento plausibles pero incorrectas.
- Riesgo de alucinación inherente a los modelos de lenguaje de pequeño tamaño, especialmente en tareas de conocimiento factual.
- La generación de trazas de razonamiento (etiquetas think) incrementa el número de tokens de salida y, por tanto, la latencia percibida.
- No hay información sobre sesgos específicos ni sobre la composición del dataset de entrenamiento en la información proporcionada.
- Cobertura de idiomas no confirmada; el rendimiento en castellano puede ser inferior al de modelos entrenados explícitamente para ello.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base original.
- Publicación comunitaria sin proceso de revisión formal; conviene validar la integridad de los pesos antes de usarlos en producción.
- Longitud de contexto no confirmada en esta publicación; si se requiere contexto largo, consultar la model card del modelo base.

## Enlaces

- Hugging Face (esta publicación): https://huggingface.co/pranil00/ONIX-DeepSeek-R1-Distill-Qwen-1.5B-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
