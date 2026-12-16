# Sentovara/Sentinel-3Bv3

## Resumen

Sentinel-3Bv3 es un ajuste fino (finetune) de la familia Sentinel-3B de Sentovara, construido sobre HuggingFaceTB/SmolLM3-3B y orientado específicamente a la llamada de funciones (function calling) y al uso de herramientas en conversaciones multi-turno. El modelo cuenta con aproximadamente 3.075 millones de parámetros y se distribuye en formato safetensors bajo licencia Apache 2.0, con soporte únicamente para inglés.

Su relevancia radica en que la versión v3 duplica la puntuación multi-turno de Sentinel-3Bv2 en el benchmark BFCL v4 (18,63 % frente a 9,25 %), gracias al uso de un conjunto de datos propio, Tool Worlds v1, compuesto por conversaciones de llamada a herramientas cuyos resultados fueron ejecutados y verificados. No obstante, el propio autor advierte de que en preguntas simples con listas cortas de herramientas la versión v2 sigue siendo superior.

El modelo se presenta como un modelo fusionado (merged) listo para usar como cualquier modelo SmolLM3, sin código adicional ni adaptadores LoRA que cargar. Está pensado para desarrolladores que necesitan un modelo pequeño (3B) capaz de encadenar varias llamadas a herramientas y mantener el estado entre turnos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de SmolLM3-3B) |
| Parámetros totales | 3.075.098.624 (~3B) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos en safetensors; cuantizaciones GGUF/4-bit no declaradas) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | Sentovara/Sentinel-3B (finetune), sobre HuggingFaceTB/SmolLM3-3B (revisión a07cc9a0) |
| Librería | transformers |
| Tamaño del repositorio | 6,2 GB |

## Arquitectura y entrenamiento

Sentinel-3Bv3 no es un modelo entrenado desde cero: hereda la mayor parte de su capacidad de HuggingFaceTB/SmolLM3-3B (revisión `a07cc9a0`, Apache 2.0). El entrenamiento continuó desde el adaptador LoRA (r16) de Sentinel-3B durante una pasada sobre 36.000 ejemplos, tras lo cual el adaptador se fusionó en los pesos del modelo base para producir un modelo completo sin dependencias adicionales.

El conjunto de entrenamiento combina datos propios y públicos: 24.000 ejemplos provienen de Sentovara/tool-worlds-v1 (Apache 2.0), de los cuales 15.154 son pasos de llamada a herramientas extraídos de peticiones que requieren dos o más llamadas, y 2.400 corresponden a casos de cierre. El resto se reparte entre Salesforce/xlam-function-calling-60k, Team-ACE/ToolACE, prem-research/Funcdex-MT-Function-Calling, NousResearch/hermes-function-calling-v1 y glaiveai/glaive-function-calling-v2. El autor declara que no se usaron preguntas de BFCL durante el entrenamiento y que cada pregunta de entrenamiento se comprobó contra BFCL v4. No se especifica si hubo RLHF o DPO, ni el número total de tokens de entrenamiento.

## Capacidades

- Generación de texto en inglés con soporte de conversaciones multi-turno.
- Llamada de funciones (function calling) y uso de herramientas (tool use), incluyendo llamadas en paralelo y llamadas encadenadas a lo largo de varios turnos.
- Capacidad de decidir no llamar a una herramienta cuando ninguna de las ofrecidas encaja con la petición (irrelevance detection).
- Capacidad de detectar que falta una herramienta necesaria y de solicitar un detalle ausente en la petición.
- Llamadas con tipado en Python y JavaScript (según los resultados de BFCL).
- Compatible con endpoints y con el pipeline `text-generation` de transformers.
- No se declaran capacidades de visión, audio, razonamiento matemático avanzado ni modo de pensamiento explícito.

## Casos de uso

- **Agentes conversacionales multi-turno**: el modelo puede encadenar varias llamadas a herramientas a lo largo de una conversación, arrastrando resultados anteriores, lo que lo hace adecuado para asistentes que deben consultar varias APIs en secuencia (por ejemplo, buscar un cliente, consultar su historial y generar una respuesta).
- **Integración con APIs externas en inglés**: su especialización en function calling permite conectar el modelo a servicios REST mediante esquemas de herramientas, con detección de cuándo no procede invocar ninguna herramienta.
- **Automatización de tareas con herramientas ausentes**: los tests de "missing tool" y "missing detail" muestran que el modelo puede reconocer cuándo falta una herramienta o un dato y pedirlo, útil en flujos donde el catálogo de herramientas es dinámico.
- **Llamadas en paralelo**: soporta varias llamadas simultáneas (173/200 en el test de llamadas paralelas), adecuado para pipelines que consultan múltiples fuentes a la vez.
- **Entornos con recursos limitados**: al ser un modelo de ~3B parámetros, puede desplegarse en una GPU de consumo para prototipos de agentes o asistentes de código con llamada a herramientas.
- **Evaluación de pipelines de function calling**: al estar entrenado sin preguntas de BFCL, sirve como referencia para medir la generalización de un modelo pequeño en tareas de uso de herramientas.

## Benchmarks y rendimiento

Resultados declarados por el autor (una sola ejecución, no verificados) sobre BFCL v4 (bfcl-eval 2026.3.23):

| Modelo | Multi-turn | Live | Non-live | Knows not to call (live) | Knows not to call (non-live) |
|---|---|---|---|---|---|
| Sentinel-3Bv3 | 18,63 % (149/800) | 64,77 % | 82,52 % | 75,11 % (664/884) | 73,75 % (177/240) |
| Sentinel-3Bv2 | 9,25 % (74/800) | 64,17 % | 83,21 % | 73,64 % (651/884) | 79,17 % (190/240) |
| Sentinel-3B v1 | 4,75 % (38/800) | 62,84 % | 82,10 % | 69,34 % (613/884) | 78,75 % (189/240) |

Desglose multi-turno (aciertos de 200 por test):

| Test | v1 | v2 | v3 |
|---|---|---|---|
| Base | 14 | 24 | 45 |
| Contexto largo | 13 | 20 | 40 |
| Herramienta ausente | 6 | 16 | 40 |
| Detalle ausente | 7 | 14 | 24 |
| Total (de 800) | 38 | 74 | 149 |

No se han publicado resultados de benchmarks de propósito general (MMLU, HumanEval, GSM8K) en la información disponible. El autor no cita la puntuación "Overall" de BFCL porque no probó la sección agentic (búsqueda web / memoria).

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 6-7 GB para los 3.075 millones de parámetros más el contexto.
- En cuantización de 8 bits: en torno a 3-4 GB; en 4 bits: alrededor de 2-2,5 GB (estimaciones orientativas, no declaradas por el autor).
- GPU recomendadas: cabe en GPU de consumo como RTX 4090, RTX 3090 o RTX 4080 en fp16; en 4 bits puede ejecutarse en GPUs con 4-6 GB de VRAM.
- Para despliegue en servidor: A100, H100 o L40S con margen amplio, aunque el tamaño del modelo no las requiere.
- Opciones de despliegue: transformers (librería declarada), vLLM, TGI y llama.cpp/Ollama si se generan cuantizaciones GGUF (no declaradas en el repositorio).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | BFCL v4 multi-turn | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sentinel-3Bv3 | ~3B | No disponible | 18,63 % | Apache 2.0 | Hugging Face |
| Sentinel-3Bv2 | ~3B | No disponible | 9,25 % | Apache 2.0 | Hugging Face |
| SmolLM3-3B (base) | ~3B | No disponible | No disponible | Apache 2.0 | Hugging Face |

No se dispone de datos comparativos frente a otros modelos de la misma categoría (por ejemplo, Qwen o Llama de 3B) en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no se declaran capacidades multilingües.
- Los resultados de benchmarks son autoinformados, de una sola ejecución y no verificados; el autor indica que las dos ejecuciones de v2 difirieron hasta 0,63 puntos en una sección.
- No está en el leaderboard oficial de BFCL y no se probó la sección agentic (búsqueda web / memoria), por lo que la puntuación "Overall" no se cita.
- En preguntas simples con una a tres herramientas, v2 obtiene mejores resultados (non-live 83,21 % frente a 82,52 %; "knows not to call" non-live 190/240 frente a 177/240).
- La mayor parte de la capacidad proviene de SmolLM3-3B; no es un modelo entrenado desde cero.
- Riesgo de alucinación en llamadas a herramientas no evaluado explícitamente en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base SmolLM3-3B también es Apache 2.0, por lo que no hay restricciones adicionales declaradas.
- No se declaran cuantizaciones oficiales ni longitud de contexto, lo que obliga a verificarlas antes de desplegar en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Sentovara/Sentinel-3Bv3
- Modelo base Sentinel-3B: https://huggingface.co/Sentovara/Sentinel-3B
- Versión anterior Sentinel-3Bv2: https://huggingface.co/Sentovara/Sentinel-3Bv2
- Modelo base SmolLM3-3B: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
- Dataset propio Tool Worlds v1: https://huggingface.co/datasets/Sentovara/tool-worlds-v1
- Berkeley Function-Calling Leaderboard: https://gorilla.cs.berkeley.edu/leaderboard.html
