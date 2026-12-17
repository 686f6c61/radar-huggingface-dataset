# niruai/Nanbeige4.3-3B-GGUF

## Resumen

Nanbeige4.3-3B-GGUF es una recopilación de cuantizaciones en formato GGUF del modelo base Nanbeige/Nanbeige4.3-3B, publicada por el usuario niruai (NIRU AI, laboratorio independiente de IA de India). El modelo original es un modelo compacto de pesos abiertos de aproximadamente 4.170 millones de parámetros, orientado a programación, uso de herramientas y tareas de varios pasos, con un modo de razonamiento opcional.

La relevancia de esta publicación radica en que facilita la ejecución local del modelo en hardware modesto mediante llama.cpp y herramientas compatibles (LM Studio, Ollama, llama-server). Se ofrecen cuatro variantes de cuantización (BF16, Q8_0, Q6_K y Q4_K_M) que abarcan desde los 8,3 GB del BF16 hasta los 2,6 GB del Q4_K_M, permitiendo desplegar el modelo en equipos de consumo y dispositivos edge.

No se dispone de información sobre la arquitectura interna, la longitud de contexto ni los datos de entrenamiento del modelo base en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 4.169.800.704 (según metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q4_K_M |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (convertido desde pesos originales en BF16) |

## Arquitectura y entrenamiento

No se ha proporcionado información sobre la arquitectura del modelo base (tipo de transformer, mecanismos de atención, innovaciones técnicas) ni sobre el proceso de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO). La model card del repositorio cuantizado únicamente indica que el modelo base está orientado a programación, uso de herramientas y tareas de varios pasos, y que dispone de un modo de razonamiento opcional.

Respecto al proceso de cuantización, la model card indica que los pesos originales se convirtieron primero a GGUF en BF16 (conversión sin pérdida, ya que los pesos fuente están en BF16) y después se cuantizaron con `llama-quantize`. Cada archivo fue sometido a una prueba básica con `llama-cli` antes de su publicación. No se realizó entrenamiento adicional ni evaluación exhaustiva tras la cuantización.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Programación y generación de código (según la descripción del modelo base).
- Uso de herramientas (tool use) y function calling (según la descripción del modelo base).
- Tareas de varios pasos (multi-step tasks) y razonamiento por pasos.
- Modo de razonamiento opcional ("thinking mode"), que produce respuestas más largas que el chat estándar; la model card menciona etiquetas think.
- Ejecución local en CPU y con offloading a GPU mediante llama.cpp.
- Compatibilidad con llama-cli, llama-server, LM Studio y Ollama (importación de GGUF).

## Casos de uso

- Asistencia de programación en local: el modelo puede generar y revisar código en un portátil sin conexión a internet, ejecutándose con llama.cpp o LM Studio en cuantizaciones Q4_K_M o Q6_K que caben en 8-16 GB de RAM.
- Automatización de tareas con herramientas: gracias al soporte de tool use, puede integrarse en flujos que invoquen APIs o funciones externas, por ejemplo para consultar datos o ejecutar comandos en un entorno controlado.
- Razonamiento por pasos en dispositivos edge: el modo de razonamiento opcional permite resolver problemas aritméticos o lógicos en teléfonos y equipos de bajo coste, aceptando una mayor latencia y longitud de salida a cambio de precisión.
- Chat conversacional multilingüe inglés-chino: adecuado para aplicaciones de atención al cliente o asistentes internos que deban atender usuarios en ambos idiomas.
- Prototipado rápido de agentes: al ser un modelo de 3B ejecutable en CPU, permite iterar sobre prompts y flujos de varios pasos sin coste de GPU en la nube.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse íntegramente en local con pesos abiertos bajo Apache 2.0, es apto para procesar datos sensibles sin enviarlos a servicios externos.
- Servidor de inferencia ligero: mediante llama-server puede exponerse como endpoint compatible con la API de OpenAI para pruebas de integración en pipelines de desarrollo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card del repositorio cuantizado indica explícitamente que no se realizó ninguna evaluación adicional más allá de una prueba básica de carga y generación con `llama-cli`.

## Requisitos de hardware

- VRAM/RAM estimada: aproximadamente el tamaño del archivo más 1-2 GB adicionales para la ventana de contexto. Según la model card:
  - BF16: 8,3 GB de archivo.
  - Q8_0: 4,4 GB de archivo.
  - Q6_K: 3,4 GB de archivo.
  - Q4_K_M: 2,6 GB de archivo.
- GPU recomendadas: no se especifican modelos concretos; la model card indica que funciona en CPU y que el offloading a GPU funciona si la compilación de llama.cpp lo incluye.
- Cabe en GPU de consumo: sí, en principio las cuantizaciones Q4_K_M y Q6_K deberían caber en GPUs de consumo con 8 GB o más de VRAM, aunque la model card no lo confirma con modelos concretos.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), LM Studio y Ollama mediante importación de GGUF.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-GGUF (este) | 4,17B | no disponible | Apache 2.0 | GGUF | Cuantizaciones comunitarias de Nanbeige4.3-3B |
| Nanbeige4.3-3B (original) | 4,17B | no disponible | Apache 2.0 | pesos originales (BF16) | Modelo base sin cuantizar |
| Alternativas de 3B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos en la información proporcionada |

No se dispone de información suficiente para comparar con otros modelos de la misma categoría.

## Limitaciones y advertencias

- Cuantización comunitaria: no se realizó entrenamiento adicional ni evaluación más allá de una prueba básica de carga y generación; la calidad de las cuantizaciones no está verificada con benchmarks.
- Riesgo de alucinación: no evaluado; al tratarse de un modelo de 3B, es esperable una tasa de alucinación mayor que en modelos de mayor tamaño, aunque no hay datos que lo confirmen.
- Idiomas: solo se declara soporte para inglés y chino; no hay información sobre el rendimiento en castellano.
- Longitud de contexto: no disponible; no puede planificarse su uso en escenarios que requieran ventanas largas sin verificarlo previamente.
- Modo de razonamiento: produce salidas más largas que el chat estándar, lo que aumenta la latencia y el consumo de memoria de contexto.
- Compatibilidad: si la carga falla, la model card recomienda actualizar llama.cpp.
- Licencia: Apache 2.0, permisiva para uso comercial, pero se recomienda revisar la model card del modelo base para conocer condiciones adicionales.
- Sesgos conocidos: no se han documentado en la información proporcionada.

## Enlaces

- Repositorio GGUF: https://huggingface.co/niruai/Nanbeige4.3-3B-GGUF
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
