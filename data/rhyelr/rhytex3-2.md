# Rhyelr/Rhytex3

## Resumen

Rhytex3 es un modelo de lenguaje conversacional de 134,5 millones de parámetros publicado por el usuario Rhyelr en Hugging Face el 27 de diciembre de 2026. Deriva de SmolLM2-135M-Instruct de Hugging Face y se distribuye en formato GGUF para su uso con Ollama, con una ventana de contexto de 8.192 tokens, licencia Apache 2.0 y soporte exclusivamente en inglés.

El modelo parte de una premisa atípica: su autor afirma haber "reparado" los pesos del modelo base mediante técnicas de programación en el espacio de pesos (weight-space programming), seguido de un ajuste fino con ejemplos de conversación, instrucciones, aritmética y problemas verbales escritos específicamente para el proyecto, y una mezcla posterior con los pesos originales. El objetivo declarado es corregir defectos de comportamiento del modelo base en tareas de instrucción y cálculo manteniendo su tamaño reducido.

Su relevancia práctica reside en que ocupa apenas 0,3 GB en el repositorio y puede ejecutarse en CPU o en GPUs muy modestas vía Ollama, lo que lo convierte en una opción para prototipado local, pruebas de plantillas de chat o entornos con recursos extremadamente limitados. Las mejoras reportadas son internas y de alcance reducido, por lo que debe evaluarse con cautela antes de cualquier uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de SmolLM2-135M-Instruct; detalles no disponibles) |
| Parametros totales | 134.515.008 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | GGUF en F16 (según model card); otras cuantizaciones no disponibles |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con plantilla de chat ChatML y token de fin de turno `<|im_end|>`) |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a SmolLM2-135M-Instruct, un transformer denso de 134,5 millones de parámetros entrenado originalmente por Hugging Face. No se dispone de información detallada sobre el número de capas, cabezas de atención ni dimensiones internas en la documentación proporcionada.

El proceso de construcción descrito por el autor consta de tres fases: primero, una modificación de los pesos mediante programación en el espacio de pesos; segundo, un ajuste fino sobre ejemplos de chat, instrucciones, aritmética y problemas verbales generados por script específicamente para el proyecto; y tercero, una mezcla (blend) de los pesos ajustados con los originales. Las respuestas de preservación usadas durante el ajuste fueron generadas por el propio modelo base. El autor indica que todos los pesos fueron modificados respecto al modelo original.

## Capacidades

- Generación de texto conversacional en inglés: saludos, agradecimientos, despedidas y expresiones de sentimiento.
- Seguimiento de instrucciones simples y multi-turno, con capacidad de recordar mensajes anteriores dentro de la conversación.
- Aritmética básica y resolución de problemas verbales simples, según las pruebas internas del autor.
- Razonamiento de corta longitud con plantilla de chat ChatML y token de parada `<|im_end|>`.
- Compatible con endpoints estándar (etiqueta `endpoints_compatible`) y ejecutable con Ollama.
- No se documenta soporte de tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Prototipado local de interfaces de chat: el GGUF se ejecuta con `ollama run rhyel/rhytex3:135M` y basta con CPU o una GPU de gama baja, por lo que sirve para validar plantillas ChatML y flujos conversacionales antes de escalar a modelos mayores.
- Pruebas unitarias de pipelines de mensajería: su tamaño de 0,3 GB y pesos F16 permiten cargarlo repetidamente en entornos de CI sin necesidad de GPU dedicada, para comprobar la integración de endpoints compatibles.
- Asistente de respuestas cortas en inglés para entornos con hardware muy limitado, como Raspberry Pi o contenedores sin acelerador.
- Educación y demostraciones sobre funcionamiento de modelos de lenguaje: las pruebas internas del autor comparan comportamiento frente al modelo base en aritmética e instrucciones, resultando útil como ejemplo didáctico de ajuste fino y blending de pesos.
- Evaluación comparativa de técnicas de reparación de pesos: el repositorio documenta una experiencia concreta de programación en el espacio de pesos que puede replicarse o contrastarse con otras aproximaciones.
- Comprobación de plantillas de chat compatibles con Ollama: el archivo incluye la plantilla ChatML y el token `<|im_end|>`, por lo que sirve para validar integraciones personalizadas con ese formato.

## Benchmarks y rendimiento

El autor publica una tabla comparativa propia frente a `smollm2:135M` en Ollama, con preguntas idénticas y respuestas greedy:

| Prueba | smollm2:135M | rhytex3:135M |
|---|---|---|
| Conversación (saludos, gracias, despedidas, sentimientos) | 11 de 16 | 14 de 16 |
| Recordar un mensaje anterior | 6 de 8 | 7 de 8 |
| Instrucciones | 3 de 10 | 8 de 10 |
| Aritmética | 2 de 16 | 15 de 16 |
| Problemas verbales | 3 de 10 | 10 de 10 |
| Hechos | 11 de 16 | 6 de 16 |
| Respuestas atascadas en repetición (sobre 18, menor es mejor) | 2 | 1 |

El propio autor advierte que estas pruebas son pequeñas, que las preguntas son cortas y que los ejemplos de entrenamiento incluyen preguntas similares a las de evaluación con redacciones distintas, lo que introduce sesgo de contaminación. No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en F16: aproximadamente 0,3 GB de pesos, más el estado de la caché KV para el contexto configurado.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM efectiva; también funciona en CPU.
- Cabe en cualquier GPU de consumo, incluida una GTX 1050 o similar, y en sistemas embebidos sin GPU dedicada.
- Opciones de despliegue: Ollama (soporte oficial según el autor con `ollama run rhyel/rhytex3:135M`), llama.cpp por tratarse de GGUF, y servidores compatibles con endpoints estándar.
- Latencia y throughput estimados: no disponibles en la documentación proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento relativo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Rhytex3 | 134,5 M | 8.192 | Mejora en aritmética, problemas verbales e instrucciones según pruebas del autor; peor en hechos | Apache 2.0 | GGUF en Hugging Face y Ollama |
| SmolLM2-135M-Instruct | 135 M | 8.192 | Modelo base original; mejor en hechos según el autor | Apache 2.0 | Hugging Face, Ollama |
| Modelos comparables adicionales | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Alucinación: el propio autor advierte de que el modelo suele inventar detalles en temas abiertos y no debe usarse como fuente factual, matemática ni de código.
- Solo inglés: el modelo no está entrenado ni validado para castellano u otros idiomas.
- Evaluación limitada: las únicas métricas publicadas provienen de pruebas internas cortas con posible contaminación por ejemplos similares en entrenamiento; no hay validación en benchmarks estándar.
- Regresión en hechos: el autor reconoce que la puntuación en hechos baja frente al modelo base (6 de 16 frente a 11 de 16), atribuido en parte a que la build de Ollama del modelo original incluye un system prompt y Rhytex3 se ejecuta sin él.
- Repetición: aunque menor que el modelo base, se reporta un caso de respuesta atascada en repetición sobre 18 pruebas.
- Enfoque experimental: la modificación de pesos en el espacio de pesos y el blending no están documentados con detalle metodológico, lo que dificulta auditar el proceso de entrenamiento.
- Uso comercial: la licencia Apache 2.0 permite uso comercial, pero las limitaciones de fiabilidad recomendaciones restringirlo a tareas no críticas.

## Enlaces

- Hugging Face: https://huggingface.co/Rhyelr/Rhytex3
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
- Ollama: `ollama run rhyel/rhytex3:135M` (no se proporciona URL adicional en la información disponible)
