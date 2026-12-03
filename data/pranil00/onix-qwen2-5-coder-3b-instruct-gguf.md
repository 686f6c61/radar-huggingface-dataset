# pranil00/ONIX-Qwen2.5-Coder-3B-Instruct-GGUF

## Resumen

ONIX-Qwen2.5-Coder-3B-Instruct-GGUF es una cuantización en formato GGUF (concretamente Q5_K_M) del modelo Qwen2.5-Coder-3B-Instruct, desarrollado originalmente por el equipo Qwen de Alibaba Cloud. Esta versión la publica el usuario pranil00 bajo la etiqueta "ONIX Community", y su aportación consiste en generar los pesos cuantizados funcionales a partir del modelo base, según indica la propia model card, sobre hardware Apple Silicon con Metal.

El modelo base es un transformer decoder-only de 3.085.938.688 parámetros (aproximadamente 3,09 mil millones), especializado en generación de código y conversación, y distribuido con licencia Apache 2.0. Esta variante GGUF pesa 2,07 GB en disco y está pensada para ejecutarse en local con herramientas como llama.cpp u Ollama, lo que la hace accesible en equipos de consumo sin GPU dedicada de gama alta.

Su relevancia práctica es la de un modelo pequeño de código que cabe en memoria de portátiles y estaciones de trabajo modestas, con licencia permisiva para uso comercial. No aporta innovaciones arquitectónicas respecto al original: es una conversión de pesos para facilitar el despliegue local.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen2.5-Coder-3B-Instruct) |
| Parámetros totales | 3.085.938.688 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el modelo base Qwen2.5-Coder-3B-Instruct soporta contexto largo, pero no se confirma en esta ficha) |
| Tipos de cuantización | Q5_K_M (única incluida en el repo) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |
| Tamaño del repo | 2,2 GB |
| Tamaño de pesos GGUF | 2,07 GB |
| Modelo base | Qwen/Qwen2.5-Coder-3B-Instruct |
| Librería | gguf |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

La arquitectura corresponde íntegramente al modelo base Qwen2.5-Coder-3B-Instruct: un transformer decoder-only de unos 3,09 mil millones de parámetros, entrenado por el equipo Qwen para tareas de generación de código y conversación. Esta publicación no entrena ni modifica el modelo; solo aplica cuantización de pesos en formato GGUF con el método Q5_K_M, que reduce la precisión de los tensores a 5 bits con una mezcla de cuantización por bloques (la variante K_M de llama.cpp).

La model card indica que la conversión se realizó con llama.cpp sobre Apple Silicon con Metal y que se verificó la autenticidad de la conversión de tensores. No se proporcionan detalles sobre el dataset de entrenamiento original, el número de tokens, ni si hubo fases de RLHF o DPO; esa información pertenece a la model card del modelo base y no se incluye en la información disponible.

## Capacidades

- Generación de texto y código: hereda las capacidades del modelo base Qwen2.5-Coder-3B-Instruct para completar, explicar y refactorizar código.
- Conversación multi-turno: el pipeline declarado es text-generation con etiqueta conversational.
- Razonamiento sobre código y tareas de programación de complejidad moderada, limitado por el tamaño de 3B parámetros.
- Compatibilidad con endpoints: la etiqueta endpoints_compatible sugiere uso en infraestructuras de inferencia compatibles.
- Ejecución local: formato GGUF listo para llama.cpp y Ollama.
- Tool calling y function calling: no confirmado en la información disponible para esta variante; depende de las capacidades del modelo base.
- Capacidades multimodales (visión, audio): no disponibles.
- Modo thinking explícito: no disponible.

## Casos de uso

- Autocompletado de código en el editor: al pesar 2,07 GB en Q5_K_M, puede ejecutarse en local con llama.cpp y ofrecer sugerencias de código sin enviar datos a la nube, útil en entornos con requisitos de privacidad.
- Asistente de programación en portátiles: cabe en memoria RAM de equipos de consumo (8-16 GB) y permite un asistente conversacional de código sin GPU dedicada.
- Generación de tests unitarios: el modelo base está orientado a código, por lo que puede generar casos de prueba a partir de funciones existentes en pipelines de desarrollo.
- Documentación técnica automática: generar docstrings y comentarios para bases de código existentes en tareas de mantenimiento.
- Prototipado rápido en CI/CD: integrado vía llama.cpp u Ollama en scripts de validación o generación de fragmentos de código en entornos controlados.
- Educación y aprendizaje: entorno local para practicar programación con un asistente que explica fragmentos de código, sin coste de API y con licencia Apache 2.0 para uso comercial.
- Despliegue en dispositivos con recursos limitados: servidores pequeños o Raspberry Pi de gama alta con suficiente RAM pueden alojar el modelo para tareas de generación de código de baja latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card de esta variante GGUF no incluye métricas de MMLU, HumanEval, GSM8K ni comparaciones con otros modelos. Cualquier dato de rendimiento del modelo base debería consultarse en la model card oficial de Qwen/Qwen2.5-Coder-3B-Instruct, que no forma parte de la información proporcionada.

## Requisitos de hardware

- VRAM/RAM estimada: los pesos Q5_K_M ocupan 2,07 GB; con overhead de contexto y caché KV, se recomienda al menos 4-6 GB de memoria disponible.
- GPU recomendadas: cualquier GPU con 6 GB o más de VRAM (RTX 3060, RTX 4060, RTX 4090, A100, H100); también funciona en CPU.
- GPU de consumo: sí, cabe en GPU de consumo con 6 GB o más de VRAM; también en CPU con 8 GB de RAM.
- Opciones de despliegue: llama.cpp (llama-cli), Ollama (ollama run pranil00/ONIX-Qwen2.5-Coder-3B-Instruct-GGUF), y cualquier runtime compatible con GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ONIX-Qwen2.5-Coder-3B-Instruct-GGUF (esta ficha) | 3,09B | no disponible | GGUF Q5_K_M | Apache 2.0 | Hugging Face, 328 descargas |
| Qwen/Qwen2.5-Coder-3B-Instruct (base) | 3,09B | no disponible en esta ficha | safetensors | Apache 2.0 | Hugging Face (oficial) |
| Otras cuantizaciones GGUF del mismo base | 3,09B | no disponible | GGUF (varias) | Apache 2.0 | Hugging Face (comunidad) |

No se dispone de datos de benchmarks para comparar el rendimiento relativo con alternativas de la misma categoría.

## Limitaciones y advertencias

- Es una cuantización de comunidad, no oficial: la publicación la realiza el usuario pranil00, no el equipo Qwen; conviene verificar la integridad de los pesos antes de usarla en producción.
- La cuantización Q5_K_M introduce una pérdida de precisión respecto al modelo base en FP16/BF16; el impacto exacto en calidad no está documentado en la información disponible.
- Modelo de 3B parámetros: capacidad limitada para razonamiento complejo, código de gran escala o tareas que requieran contexto muy largo.
- Riesgo de alucinación inherente a los modelos de lenguaje, especialmente en código que parezca plausible pero no sea correcto; se recomienda validación humana.
- Idiomas soportados no documentados en esta variante; el comportamiento multilingüe depende del modelo base.
- Solo se ofrece Q5_K_M: no hay otras cuantizaciones (Q4, Q8, etc.) en este repositorio.
- Licencia Apache 2.0: permite uso comercial, pero se debe conservar el aviso de licencia y atribuir correctamente al modelo base Qwen.
- Fecha de creación del repositorio: 2026-11-28, según los metadatos de Hugging Face.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/pranil00/ONIX-Qwen2.5-Coder-3B-Instruct-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct
- llama.cpp (runtime GGUF): https://github.com/ggerganov/llama.cpp
- Ollama: https://ollama.com
