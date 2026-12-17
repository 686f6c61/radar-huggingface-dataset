# offgrid-ai/turboguela-0.8b

## Resumen

Turbogüela 0.8B es un modelo de lenguaje de 752 millones de parámetros desarrollado por Offgrid AI (Asturias, España) a partir de Qwen3.5-0.8B. Está diseñado específicamente para ejecutarse en dispositivos móviles de forma totalmente offline, sin conexión a la nube, y se distribuye con pesos fusionados en formatos GGUF (Q4_K_M) y MLX 4-bit, además de adaptadores de tarea independientes.

El modelo se ha destilado desde un profesor de mayor tamaño sobre datos específicos de tareas (agentes con tool calling, construcción de flujos de trabajo, resumen de documentos y Q&A sobre documentos propios) con un bucle de entrenamiento keep/discard que descarta ejemplos de baja calidad. Su propuesta de valor es un modelo de 0.8B que mantiene la velocidad del modelo base (68-69 tok/s en MLX 4-bit sobre M1, 310 tok/s en GPU de escritorio con llama.cpp) mientras mejora tareas concretas sin degradar el chat general.

Es relevante ahora porque cubre el nicho de asistentes privados en móvil: sin cuenta, sin cloud y sin suscripción, con soporte multilingüe en diez idiomas y compatibilidad con endpoints estándar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-0.8B; no se detalla la arquitectura interna) |
| Parámetros totales | 752.393.024 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF Q4_K_M, MLX 4-bit |
| Idiomas soportados | en, es, de, fr, pt, it, tr, ru, ja, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF, MLX |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-0.8B y se ha obtenido mediante destilación desde un profesor de mayor tamaño hacia el estudiante de 0.8B, sobre datos específicos de tareas: agentes (tool use y razonamiento multi-paso), generación de flujos de trabajo a partir de una instrucción, resumen de textos reales y respuesta a preguntas sobre documentos. Cada ejemplo de entrenamiento pasó comprobaciones automáticas antes de ser aceptado, descartando las respuestas erróneas del profesor.

El entrenamiento siguió un bucle keep/discard: cada cambio se evalúa sobre un conjunto fijo con dos semillas y un umbral de ruido, y solo se conservan las mejoras reales. Se mezclaron datos de conversación para preservar la calidad de chat general. Los adaptadores de tarea (clasificador, resumen, extractor) se distribuyen por separado y, según el autor, cuestan aproximadamente un 30 % de velocidad cuando están cargados, mientras que los pesos fusionados mantienen la velocidad del modelo base.

## Capacidades

- Generación de texto y chat conversacional multi-turno.
- Agentes con tool calling y razonamiento multi-paso (el autor reporta 106 sobre 148 tareas reales frente a 85 del base).
- Construcción de flujos de trabajo a partir de una instrucción en lenguaje natural.
- Resumen de textos reales en diez idiomas.
- Respuesta a preguntas sobre documentos propios (RAG) con extracción de respuestas.
- Capacidad multilingüe en inglés, español, alemán, francés, portugués, italiano, turco, ruso, japonés y chino.
- Ejecución offline en dispositivos móviles mediante MLX y llama.cpp.
- No incluye visión: el autor indica que la parte de visión del modelo base no se incluye.

## Casos de uso

- Asistente personal offline en móvil: integrado en la app Offgrid AI, responde y resume documentos sin salir del dispositivo, sin cuenta ni conexión, gracias a los formatos MLX 4-bit y GGUF Q4_K_M.
- Atención al cliente o asistente de soporte en local: gestiona conversaciones multi-turno y tareas de resumen en diez idiomas sin depender de una API externa.
- Agentes en el borde con tool calling: ejecuta flujos multi-paso (consultas a herramientas, encadenamiento de acciones) con 0.8B de parámetros, apto para entornos con poca memoria.
- RAG sobre documentación propia: responde preguntas sobre PDFs y documentos del usuario con el adaptador extractor, útil para bases de conocimiento privadas.
- Resumen de textos largos en varios idiomas: el adaptador resumen obtiene 20 sobre 31 tareas frente a 12 del base, adecuado para boletines, correos o informes.
- Automatización de flujos sencillos: convierte una instrucción en un flujo de trabajo (29 sobre 30 tareas frente a 24 del base), útil para asistentes de productividad.
- Cálculo y aritmética en contexto conversacional: el ejemplo del autor muestra que resuelve un cálculo porcentual en 12 tokens frente a 105 del base con resultado erróneo.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre conjuntos congelados que el modelo no vio durante el desarrollo:

| Tarea | Base 0.8B | Turbogüela (fusionado) | Adaptador de tarea |
|---|---|---|---|
| Agentes (tool use, multi-paso), 148 tareas | 85 | 106 (+25 %) | 107 (`clasificador`) |
| Construir flujo de trabajo desde una frase, 30 tareas | 24 | 29 | 28 (`clasificador`) |
| Resúmenes de textos reales, 31 tareas, 10 idiomas | 12 | 15 | 20 (`resumen`) |
| Respuestas desde documentos propios, 40 tareas | 33 | 35 | 35 (`extractor`) |
| Chat general, 60 tareas | 39 | 40 (sin regresión) | 36-38 (con adaptador) |

Velocidad reportada por el autor: 68 vs 69 tok/s en un M1 con MLX 4-bit a batería, y 310 vs 309 tok/s en GPU de escritorio con llama.cpp (fusionado frente a base). Los adaptadores cuestan alrededor de un 30 % de velocidad mientras están cargados.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 752 millones de parámetros en 4-bit el peso ocupa aproximadamente 0,4 GB, más overhead de contexto y runtime.
- GPU recomendadas: no disponible; el autor reporta pruebas en Apple M1 (MLX 4-bit) y GPU de escritorio (llama.cpp).
- Cabe en GPU de consumo: sí, por tamaño (menos de 1 GB en 4-bit), aunque no se especifican modelos concretos.
- Opciones de despliegue: llama.cpp (GGUF Q4_K_M), MLX (Apple Silicon, 4-bit), app Offgrid AI en iOS y Android, y endpoints compatibles.
- Latencia y throughput: 68-69 tok/s en M1 con MLX 4-bit a batería; 310-309 tok/s en GPU de escritorio con llama.cpp.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Turbogüela 0.8B | 752 M | no disponible | Apache 2.0 | Hugging Face (GGUF, MLX, safetensors) | Destilado para agentes, RAG y resumen; 10 idiomas |
| Qwen3.5-0.8B (base) | 0.8 B | no disponible | Apache 2.0 | Hugging Face | Modelo base; puntuaciones inferiores en las tareas del autor |
| Alternativas de 0.8B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- Es un modelo de 0.8B: bueno en tareas acotadas, no sustituye a un modelo grande en razonamiento abierto.
- Las puntuaciones publicadas proceden de conjuntos de tareas propios del autor; el rendimiento puede variar en tareas muy distintas.
- Solo texto: no incluye la parte de visión del modelo base.
- Riesgo de alucinación inherente a modelos pequeños, especialmente en preguntas abiertas o fuera de las tareas entrenadas.
- Sesgos conocidos: no se detallan en la información disponible.
- Longitud de contexto: no disponible; conviene validar el comportamiento en contextos largos antes de usarlo en producción.
- Licencia Apache 2.0: permite uso comercial con las obligaciones de atribución y aviso correspondientes.
- Los adaptadores de tarea reducen la velocidad aproximadamente un 30 % mientras están cargados.
- El autor recomienda instrucciones de tarea cortas y claras, similares a las que enviaría una app.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/offgrid-ai/turboguela-0.8b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- App Offgrid AI en App Store: https://apps.apple.com/app/id6819405146
- App Offgrid AI en Google Play: https://play.google.com/store/apps/details?id=es.offgridai.app
