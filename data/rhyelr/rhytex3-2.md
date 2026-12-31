# Rhyelr/Rhytex3

## Resumen

Rhytex3 es una familia de dos modelos de lenguaje de 135M y 360M parámetros publicada por el usuario Rhyelr en Hugging Face, derivada de SmolLM2-135M-Instruct y SmolLM2-360M-Instruct de Hugging Face. El autor parte de los modelos base y aplica una combinación de fine-tuning sobre ejemplos propios de conversación, instrucciones, aritmética, problemas de palabras y memoria, un mezclado de pesos con los originales y una técnica que denomina "weight-space programming", con el objetivo declarado de corregir comportamientos defectuosos de los modelos pequenos originales.

El resultado se distribuye únicamente en formato GGUF con template de chat ChatML, orientado a ejecución local mediante Ollama y a entornos con recursos muy limitados (GPU de consumo, CPU, dispositivos embebidos). Los puntos fuertes declarados son la mejora en seguimiento de instrucciones y aritmética básica respecto a SmolLM2 en sus versiones de Ollama, mientras que la memoria de hechos empeora en el modelo de 135M.

Es relevante ahora porque ocupa el segmento de modelos por debajo de 500M parámetros, útil para prototipado de agentes locales, pruebas de pipelines de inferencia y experimentación con técnicas de edición de pesos, aunque con fiabilidad limitada para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM2); no se detalla configuración interna |
| Parametros totales | 134,5M (variante 135M); 361,8M (variante 360M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens (declarado por el autor) |
| Tipos de cuantizacion | Pesos publicados en F16; GGUF apto para cuantizaciones estándar de llama.cpp/Ollama |
| Idiomas soportados | Inglés únicamente (tag `en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con template ChatML y token de fin de turno `<|im_end|>`) |

## Arquitectura y entrenamiento

La arquitectura es la de SmolLM2 (transformer decoder-only), de la que Rhytex3 hereda la topología: 134,5M parámetros en la variante pequeña y 361,8M en la mayor. No se publica el detalle de capas, cabezas de atención ni el presupuesto de cómputoempleado en el fine-tuning.

El entrenamiento combina varias fases según la model card: partida de SmolLM2-135M-Instruct y SmolLM2-360M-Instruct, fine-tuning con ejemplos escritos por script específicamente para el proyecto (conversación, instrucciones, aritmética, problemas de palabras y memoria; en la variante 360M también pares de pregunta-respuesta), un mezclado posterior con los pesos originales para preservar capacidades previas y una etapa descrita como "weight-space programming" para "reparar" pesos. Los datos de pregunta-respuesta provienen de TriviaQA, Natural Questions, GSM8K y SmolTalk, con licencias abiertas; las respuestas de preservación se generaron con los propios modelos base. No se menciona RLHF ni DPO.

La innovación declarada es la combinación de edición en espacio de pesos con el mezclado de pesos originales, aunque el autor no publica el procedimiento ni el detalle técnico de la etapa de reparación.

## Capacidades

- Generación de texto conversacional en inglés con plantilla ChatML.
- Seguimiento de instrucciones cortas: el autor reporta 9/10 en su test frente a 3/10 del SmolLM2-135M en Ollama.
- Aritmética elemental y resolución de problemas verbales sencillos: 15/16 en aritmética y 10/10 en problemas verbales en la variante 135M según los tests propios.
- Memoria de conversación a corto plazo: 8/8 en recordar un mensaje anterior en la variante 135M.
- Reducción de respuestas atascadas en repeticiones: 0 casos de 18 en la variante 135M frente a 2 del original.
- Capacidad de contexto declarada de 8.192 tokens, consistente con SmolLM2.
- No se declara soporte de tool calling, function calling, uso de agentes, visión ni audio.
- Capacidad multilingüe: no disponible (solo inglés).

## Casos de uso

- Prototipado de asistentes conversacionales locales en inglés: con 134,5M parámetros y GGUF F16 ocupa unos cientos de MB, lo que permite levantar un chatbot básico en un portátil o en un contenedor sin GPU para validar flujos de conversación multi-turno.
- Pruebas de pipelines de inferencia (Ollama, llama.cpp, endpoints compatibles): el repo se anuncia como compatible con endpoints y el GGUF incluye ChatML, por lo que sirve como modelo de humo para medir latencia y throughput de un despliegue antes de pasar a modelos mayores.
- Automatización de tareas de aritmética escolar y problemas verbales simples en inglés: los resultados propios del autor (15/16 en aritmética, 10/10 en problemas verbales en 135M) indican que puede usarse en ejercicios educativos de baja exigencia, siempre con validación posterior.
- Investigación sobre edición de pesos y fine-tuning de modelos muy pequeños: el repo documenta una receta de fine-tuning + mezclado + reparación de pesos sobre SmolLM2, útil como referencia experimental reproducible a escala reducida.
- Generación de respuestas cortas en entornos de recursos restringidos (Raspberry Pi, CPU-only, dispositivos embebidos): el tamaño de 135M en GGUF cuantizado permite ejecución sin GPU y con huella de memoria mínima.
- Generación de datos sintéticos de conversación: el modelo puede servir para producir pares de diálogo en inglés que luego se filtren manualmente, aprovechando su seguimiento de instrucciones mejorado respecto al base en tareas cortas.

## Benchmarks y rendimiento

Los únicos datos disponibles son los tests propios del autor contra los modelos SmolLM2 en Ollama, con respuestas greedy y preguntas cortas:

| Test | smollm2:135M | rhytex3:135M | smollm2:360M | rhytex3:360M |
|---|---|---|---|---|
| Conversación (saludos, gracias, despedidas, sentimientos) | 11 de 16 | 14 de 16 | 11 de 16 | 13 de 16 |
| Recuerda un mensaje anterior | 6 de 8 | 8 de 8 | 4 de 8 | 7 de 8 |
| Instrucciones | 3 de 10 | 9 de 10 | 5 de 10 | 7 de 10 |
| Aritmética | 2 de 16 | 15 de 16 | 10 de 16 | 16 de 16 |
| Problemas verbales | 3 de 10 | 10 de 10 | 1 de 10 | 10 de 10 |
| Hechos | 11 de 16 | 8 de 16 | 10 de 16 | 14 de 16 |
| Respuestas atascadas en repetición (de 18; menor es mejor) | 2 | 0 | 1 | 1 |

El propio autor advierte que son tests pequenos con preguntas cortas, que los ejemplos de entrenamiento incluyen preguntas del mismo tipo que los tests con otras palabras, y que en la comparación de hechos influye que el build de SmolLM2 en Ollama lleva un system prompt incorporado que Rhytex3 no usa. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en F16, aproximadamente 270 MB para la variante 135M y unos 725 MB para la 360M; en cuantización Q8 o Q4 el consumo baja a decenas y pocos cientos de MB respectivamente. El repo completo ocupa 1,5 GB.
- GPU recomendadas: no requiere GPU dedicada; cualquier GPU de consumo (GTX 1060, RTX 3060, RTX 4090) puede ejecutarlo con holgura. GPUs de datacenter (A100, H100) son innecesarias para un modelo de este tamaño.
- Cabe en cualquier GPU de consumo, así como en Raspberry Pi, CPUs modernas y dispositivos embebidos.
- Opciones de despliegue: Ollama (`ollama run rhyel/rhytex3:135M` y `ollama run rhyel/rhytex3:360M`), llama.cpp y cualquier runtime compatible con GGUF; el repo se marca como compatible con endpoints.
- Latencia y throughput: no disponible (no se publican medidas).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idioma | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Rhytex3 135M | 134,5M | 8.192 | Inglés | Apache 2.0 | GGUF F16 | Mejora en instrucciones y aritmética según tests propios; peor en hechos que SmolLM2-135M |
| Rhytex3 360M | 361,8M | 8.192 | Inglés | Apache 2.0 | GGUF F16 | Igualado o mejor que SmolLM2-360M en los tests propios salvo en hechos |
| SmolLM2-135M-Instruct | 135M | 8.192 | Inglés | Apache 2.0 | Safetensors y GGUF | Modelo base original de Hugging Face; en Ollama lleva system prompt incorporado |
| SmolLM2-360M-Instruct | 360M | 8.192 | Inglés | Apache 2.0 | Safetensors y GGUF | Modelo base original; referencia directa de la variante 360M |

## Limitaciones y advertencias

- El propio autor advierte que los modelos inventan detalles sobre temas abiertos y no deben confiarse para hechos, matemáticas ni código.
- Riesgo de alucinación alto: los tests de hechos muestran un descenso en la variante 135M (8 de 16 frente a 11 de 16 del original).
- La conversación libre es más débil que los resultados de los tests, que están sesgados porque los ejemplos de entrenamiento comparten tipos de pregunta con los tests.
- Solo inglés; no hay soporte multilingüe declarado.
- No se declara soporte de tool calling, agentes ni capacidades de visión o audio.
- Licencia Apache 2.0 permite uso comercial, pero al derivar de SmolLM2 conviene revisar las obligaciones de atribución de Apache 2.0 en la redistribución.
- El procedimiento de "weight-space programming" no está documentado técnicamente, lo que dificulta auditar el origen y la calidad de los pesos.
- Los datos de la model card son tests caseros, sin evaluación independiente ni benchmarks estándar.
- Sin métricas de latencia, throughput ni cuantizaciones verificadas publicadas.

## Enlaces

- Hugging Face: https://huggingface.co/Rhyelr/Rhytex3
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct
- Ejecución en Ollama: `ollama run rhyel/rhytex3:135M` y `ollama run rhyel/rhytex3:360M`
