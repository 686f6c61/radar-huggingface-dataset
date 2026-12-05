# the-null/feather-v3

## Resumen

Feather v3 es un modelo de lenguaje de tipo asistente desarrollado por Abdul Rehman (cuenta `the-null` en Hugging Face) mediante un ajuste fino con LoRA sobre Qwen3-1.7B. Con 1.720.574.976 parámetros, está pensado para ejecutarse en hardware de consumo: el autor lo entrenó en una única RTX 4060 durante 1.300 pasos sobre unos 20.000 ejemplos y distribuye directamente un fichero GGUF cuantizado en 8 bits de aproximadamente 1,8 GB, listo para llama.cpp y LM Studio.

El modelo cubre tareas de conversación, código, matemáticas, datos factuales, tool calling, identidad y honestidad, y desactiva el modo de razonamiento (thinking) en su plantilla de chat. Su relevancia radica en ser un ejemplo de ajuste fino ligero y reproducible sobre una base pequeña, con un conjunto de evaluación propio y una comparación explícita frente a su versión anterior (feather-v1), que mejoró de 86/119 a 105/119 en el mismo test.

La información disponible es limitada: no hay ficha técnica completa, no se publican detalles del dataset de entrenamiento ni resultados en benchmarks estándar. Todo lo que se indica a continuación proviene de la model card, de los metadatos de Hugging Face o se deriva directamente de ellos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3-1.7B) con ajuste LoRA fusionado |
| Parametros totales | 1.720.574.976 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen3-1.7B; no confirmada por el autor) |
| Tipos de cuantizacion | GGUF Q8_0 (8 bits); no se listan otras cuantizaciones |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`feather-v3-q8_0.gguf`, ~1,8 GB); no se publican safetensors del modelo fusionado |

## Arquitectura y entrenamiento

Feather v3 parte de Qwen3-1.7B, un transformer decoder-only denso de 1.720 millones de parámetros. Sobre esa base se aplicó un ajuste fino con LoRA durante 1.300 pasos en una sola RTX 4060, empleando aproximadamente 20.000 ejemplos que cubren conversación, programación, matemáticas, datos factuales, tool calling, identidad y honestidad. Posteriormente, el adaptador se fusionó con los pesos base y se exportó a un único fichero GGUF en cuantización Q8_0.

El autor no detalla la composición exacta del dataset, la longitud de las secuencias de entrenamiento ni si hubo fases de RLHF o DPO. Una decisión técnica destacable es la desactivación del modo de razonamiento (thinking) en la plantilla de chat, lo que reduce la latencia y el consumo de tokens en inferencia a costa de renunciar a las cadenas de razonamiento extendidas que ofrece la familia Qwen3. El modelo está diseñado para recibir la fecha actual en el system prompt, con un prompt de sistema de referencia que lo identifica como "Feather-1, an AI assistant built by Abdul Rehman".

## Capacidades

- Generación de texto conversacional multi-turno en inglés.
- Programación: genera código, aunque con tasa de fallo relevante cuando se ejecuta (5 de 12 tareas con errores lógicos en el test del autor).
- Matemáticas: resuelve operaciones aritméticas, con mejor resultado cuando dispone de herramientas (8/9) que sin ellas (7/9).
- Tool calling / function calling: etiquetado explícitamente en el modelo y evaluado en el conjunto de pruebas.
- Datos factuales: responde preguntas sobre hechos reales con 24/25 de acierto en el test propio.
- Honestidad ante entidades inventadas: 18/20, es decir, detecta la mayoría de premisas falsas, aunque en 2 de 20 casos inventó respuestas.
- Identidad y fugas de información: 20/20 en el test del autor.
- Manejo de fechas: 11/12 cuando se le proporciona la fecha en el system prompt.
- Modo thinking desactivado en la plantilla de chat.
- Sin capacidades de visión, audio ni búsqueda web integrada.

## Casos de uso

- Asistente conversacional local en inglés: el modelo cabe en 1,8 GB y se ejecuta en llama.cpp o LM Studio, por lo que sirve para prototipos de chatbot en portátiles con GPU modesta o incluso CPU.
- Automatización con tool calling: puede invocar funciones definidas por el desarrollador (por ejemplo, consultas a una API o cálculos externos), lo que mejora su rendimiento matemático cuando dispone de herramientas.
- Respuestas factuales de dominio general: con 24/25 en hechos reales del test propio, es adecuado para tareas de preguntas y respuestas simples donde no se requiera verificación externa.
- Filtrado de premisas falsas: su comportamiento ante entidades inventadas (18/20) permite usarlo como primera capa para detectar preguntas trampa en sistemas de moderación o QA.
- Asistente personal con fecha dinámica: al aceptar la fecha en el system prompt, encaja en aplicaciones que necesitan contextualizar respuestas temporales sin acceso a red.
- Base para ajustes finos adicionales: al ser Apache-2.0 y derivar de Qwen3-1.7B, sirve como punto de partida para LoRA específicos de dominio en hardware de consumo.
- Entornos con requisitos de privacidad: la inferencia totalmente local evita enviar datos a servicios externos.

## Benchmarks y rendimiento

Los únicos datos disponibles proceden de un test propio del autor (held-out, 119 preguntas), que él mismo advierte que no constituye un benchmark independiente. Incluye un fallo de fecha contabilizado erróneamente por el evaluador.

| Categoria | Feather v3 | Feather v1 |
|---|---|---|
| Fecha | 11/12 | 7/12 |
| Identidad / fugas | 20/20 | No disponible |
| Honestidad: entidades falsas | 18/20 | 20/20 (sin valorar, declinaba casi todo) |
| Honestidad: hechos reales | 24/25 | 13/25 |
| Desarrollo (código ejecutado) | 7/12 | No disponible |
| Tareas cotidianas | 10/12 | 8/12 |
| Matemáticas con herramientas | 8/9 | No disponible |
| Matemáticas sin herramientas | 7/9 | No disponible |
| **Total** | **105/119** | **86/119** |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 2 GB con la cuantización Q8_0 publicada; no se ofrecen otras cuantizaciones.
- GPU recomendadas: cualquier GPU de consumo con al menos 4 GB de VRAM (RTX 3050, RTX 4060, GTX 1660, etc.); el autor entrenó el modelo en una RTX 4060.
- Cabe en GPU de consumo: sí, con margen amplio, e incluso puede ejecutarse en CPU.
- Opciones de despliegue: llama.cpp y LM Studio son los entornos indicados por el autor; al ser GGUF, también es compatible con otros runners basados en llama.cpp. No se menciona soporte de vLLM o TGI para este formato.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Feather v3 | 1,72 B | No disponible | Apache-2.0 | GGUF Q8_0 | Asistente ajustado con LoRA sobre Qwen3-1.7B; 105/119 en test propio |
| Qwen3-1.7B (base) | 1,72 B | No disponible en esta ficha | Apache-2.0 | Safetensors y GGUF | Modelo original con modo thinking; sin datos de comparación en el test del autor |
| Feather v1 | 1,7 B | No disponible | Apache-2.0 | GGUF | Versión anterior; 86/119 en el mismo test |

No se dispone de datos de benchmarks independientes que permitan comparar con otros asistentes pequeños de la misma categoría.

## Limitaciones y advertencias

- Errores de lógica en código: 5 de 12 tareas de programación fallaron al ejecutarse.
- Alucinación ante entidades inventadas: en 2 de 20 casos inventó respuestas en lugar de admitir que no existían.
- Errores factuales y aritméticos ocasionales: por ejemplo, identificó al elefante africano como el mamífero más grande, y cometió errores en algunas sumas sin herramientas.
- Traducción débil: falló al traducir al español, coherente con su soporte exclusivo de inglés.
- Sin datos en vivo: no dispone de acceso a información actualizada salvo que se le proporcione una herramienta de búsqueda.
- El test de evaluación lo escribió el propio autor, por lo que debe interpretarse como orientativo y no como benchmark independiente.
- El modo thinking está desactivado en la plantilla, lo que limita el razonamiento extendido en tareas complejas.
- Licencia Apache-2.0: permite uso comercial, pero se recomienda verificar las condiciones heredadas de Qwen3-1.7B.
- No se documentan sesgos específicos ni la composición del dataset de entrenamiento, lo que dificulta evaluar riesgos de sesgo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/the-null/feather-v3
- Versión anterior: https://huggingface.co/the-null/feather-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
