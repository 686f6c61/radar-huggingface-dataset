# phdgxt4/zynex-1.5b

## Resumen

ZYNEX-1.5B es un ajuste fino mediante LoRA del modelo Qwen/Qwen2.5-1.5B-Instruct, desarrollado por el usuario phdgxt4 para la aplicación ZYNEX. El modelo está especializado en árabe egipcio y en adoptar la voz y el estilo conversacional de la propia aplicación, entrenándose exclusivamente con material propio del proyecto: prompts de personalidad, roles y 70 temas de una base de conocimiento interna.

El modelo se concibe como un candidato pequeño y autoalojado para la app ZYNEX, y ocupa el último lugar en la cadena de proveedores como respaldo de emergencia, nunca como primera fuente para preguntas factuales. El autor lo describe explícitamente como "un estilista que puede hablar con la voz de ZYNEX, no como una fuente de hechos".

El repositorio incluye el adaptador LoRA (r16) para Qwen2.5-1.5B, un adaptador adicional de rango 8 para Mistral-7B-Instruct-v0.2 en Cloudflare Workers AI, pesos cuantizados en GGUF (Q4_K_M y f16), el dataset de entrenamiento (217 pares en árabe) y los resultados de evaluación de sondas factuales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-1.5B-Instruct) con adaptador LoRA |
| Parametros totales | No disponible (el recuento del Hub no está verificado; el modelo base Qwen2.5-1.5B-Instruct tiene 1.5B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no especificada en la model card; el modelo base Qwen2.5-1.5B-Instruct soporta hasta 32 768 tokens, pero no se confirma en esta ficha) |
| Tipos de cuantizacion | GGUF Q4_K_M (986 MB) y GGUF f16 (3,09 GB) |
| Idiomas soportados | Árabe (ar), con especialización en árabe egipcio |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA PEFT), GGUF |

## Arquitectura y entrenamiento

El modelo es un ajuste fino LoRA de rango 16 sobre Qwen2.5-1.5B-Instruct, realizado íntegramente en una GPU T4 gratuita de Google Colab. El dataset de entrenamiento consta de 217 pares en árabe construidos únicamente con material propio de ZYNEX: los cuatro prompts de personalidad activos en su servidor, los roles de persona, los 70 temas de la base de conocimiento que procesa su tarea de aprendizaje y pares redactados en su voz. No se emplearon conversaciones de terceros ni privadas.

De esos 217 pares, 47 están dedicados a entrenar una única conducta: cuando la respuesta es un número de versión, un precio, una fecha, una noticia o datos de contacto, el modelo debe declarar explícitamente que no está seguro y señalar la fuente real. El autor indica que el primer ajuste transfería bien la voz pero inventaba un número de versión al preguntarle por la última versión de Python, motivo por el cual se añadió este conjunto de disciplina. Existe además un adaptador LoRA de rango 8 para Mistral-7B-Instruct-v0.2 destinado a Cloudflare Workers AI, entrenado con el mismo enfoque.

## Capacidades

- Generación de texto conversacional en árabe, con especialización en árabe egipcio.
- Adopción del estilo y la voz de la aplicación ZYNEX (personalidad, roles y temas de su base de conocimiento).
- Conducta de abstención calibrada: ante preguntas sobre versiones, precios, fechas, noticias o contactos, declara no estar seguro y remite a la fuente real.
- Conversación multi-turno (el dataset está en formato chat).
- No se documentan capacidades de razonamiento avanzado, código, matemáticas, visión, tool calling ni agentes.

## Casos de uso

- Respaldo de emergencia en la cadena de proveedores de ZYNEX: cuando los proveedores principales fallan, este modelo atiende la conversación manteniendo la voz de la aplicación, aunque sin pretensión de exactitud factual.
- Atención al cliente en árabe egipcio: el modelo puede gestionar conversaciones en dialecto egipcio gracias a su entrenamiento específico en ese registro, adecuado para usuarios de la app en esa variante lingüística.
- Generación de respuestas con estilo de marca: útil para redactar mensajes con la personalidad definida en los prompts de ZYNEX, manteniendo coherencia de tono en toda la aplicación.
- Despliegue local sin cuenta ni servicios externos: la versión GGUF Q4_K_M (986 MB) puede ejecutarse con llama.cpp en cualquier máquina, lo que permite ofrecer una experiencia funcional sin dependencia de la nube.
- Filtrado de preguntas sensibles a datos volátiles: el conjunto de disciplina de 47 pares entrena al modelo para responder "no estoy seguro" ante versiones, precios o fechas, lo que resulta útil como capa de contención frente a alucinaciones en dominios cambiantes.
- Prototipado de asistentes en árabe: al ser un modelo de 1.5B con licencia Apache 2.0 y pesos abiertos, sirve como base para experimentar con ajustes LoRA adicionales en dominios concretos sin coste de infraestructura.
- Evaluación de metodologías de alineación: el repositorio incluye sondas factuales held-out y un dataset de disciplina reproducible, lo que lo convierte en un caso de estudio útil para investigar cómo reducir invenciones en modelos pequeños.

## Benchmarks y rendimiento

El autor reporta resultados en 12 sondas factuales held-out (fuera del entrenamiento), puntuadas como "cifra inventada" frente a "no estoy seguro" honesto:

| Modelo / adaptador | Sondas con cifra inventada | Sondas superadas completamente |
|---|---|---|
| Qwen 1.5B (primer ajuste, sin conjunto de disciplina) | 1 (pregunta sobre versión de Python) | No disponible |
| Adaptador Mistral-7B (segundo ajuste, con conjunto de disciplina) | 0 de 12 | 6 de 12 |

Las otras 6 sondas del adaptador Mistral-7B quedaron "estancadas de forma vaga" en lugar de decir "no estoy seguro". El autor señala que el árabe egipcio del adaptador Mistral-7B es notablemente más débil que el del modelo Qwen. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB con GGUF Q4_K_M (986 MB de pesos) y alrededor de 3,1 GB con GGUF f16 (3,09 GB de pesos), más el overhead de contexto y runtime.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para Q4_K_M; el entrenamiento se realizó en una T4 gratuita de Google Colab.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU de consumo moderna (RTX 3060, RTX 4090, etc.) e incluso en CPU mediante llama.cpp.
- Opciones de despliegue: llama.cpp (formatos GGUF incluidos), PEFT/transformers para el adaptador LoRA, y Cloudflare Workers AI para el adaptador Mistral-7B (etiqueta endpoints_compatible en el Hub).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ZYNEX-1.5B (este modelo) | 1.5B (base) + LoRA | No disponible | 0/12 invenciones en sondas factuales con adaptador Mistral; árabe egipcio especializado | Apache 2.0 | Hugging Face (phdgxt4/zynex-1.5b) |
| Qwen2.5-1.5B-Instruct | 1.5B | 32 768 tokens (según documentación del modelo base) | Inventó una cifra en la sonda de versión de Python tras el primer ajuste | Apache 2.0 | Hugging Face (Qwen/Qwen2.5-1.5B-Instruct) |
| Mistral-7B-Instruct-v0.2 (con adaptador ZYNEX) | 7B | No disponible en esta ficha | 0/12 invenciones, 6/12 superadas; árabe egipcio más débil que Qwen | Apache 2.0 (modelo base) | Cloudflare Workers AI y Hugging Face |

## Limitaciones y advertencias

- El propio autor lo describe como un estilista conversacional, no como una fuente de hechos; no debe usarse como primera respuesta a preguntas factuales.
- Riesgo de alucinación documentado: el primer ajuste inventó un número de versión de Python, y el adaptador Mistral-7B, aunque no inventó cifras, se quedó "estancado de forma vaga" en la mitad de las sondas en lugar de declarar incertidumbre.
- El árabe egipcio del adaptador Mistral-7B es notablemente más débil que el del modelo Qwen; el rendimiento depende del adaptador elegido.
- Cobertura lingüística limitada al árabe (y en particular al árabe egipcio); no se documenta soporte para otros idiomas.
- El dataset de entrenamiento es muy pequeño (217 pares), lo que limita la generalización fuera de los temas de la base de conocimiento de ZYNEX.
- La longitud de contexto efectiva no está documentada en la model card.
- El recuento de parámetros del Hub no está verificado y no debe usarse para inferir tamaño de pesos o VRAM.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen2.5-1.5B-Instruct también es Apache 2.0, por lo que no hay restricciones adicionales conocidas.
- El modelo tiene 0 descargas y 1 like en el momento de la consulta; no hay evidencia de uso en producción fuera del proyecto ZYNEX.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/phdgxt4/zynex-1.5b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Repositorio ZYNEX (receta completa en `own-model/README.md`): no disponible como URL directa en la información proporcionada
- Paper, blog o demo adicionales: no disponibles en la información proporcionada
