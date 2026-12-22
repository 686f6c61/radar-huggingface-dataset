# PleIAs/Qwen3-0.6B-synth-ethics

## Resumen

Qwen3-0.6B-synth-ethics es un ajuste fino (fine-tuning) de Qwen/Qwen3-0.6B-Base realizado por PleIAs sobre el conjunto de datos Synth-Ethics. El modelo está especializado en razonar sobre dilemas morales dentro de uno de los 16 marcos éticos disponibles, que se seleccionan en tiempo de inferencia mediante una línea de sistema del tipo `Ethical framework: 2A` (ética kantiana), `3C` (ética del cuidado), etc. Forma parte de una colección de 7 modelos entrenados del mismo modo a partir de bases Qwen, Gemma y Llama, con tamaños que van de 0,6B a 12B parámetros.

Con 596.049.920 parámetros de pesos totales y un tamaño de repositorio de 1,2 GB en formato safetensors, el modelo está pensado para tareas de razonamiento moral controlado y reproducible, no como un asistente generalista. Su relevancia radica en que demuestra que un único modelo pequeño puede adaptarse a 16 marcos éticos distintos y superar, en acuerdo con cada marco, a la media de 16 modelos ajustados por separado (κ de 0,42 frente a 0,35 en este tamaño).

La licencia es Apache 2.0, el idioma declarado es inglés y la arquitectura subyacente es la de Qwen3-0.6B-Base, un transformer denso. El modelo genera una cadena de razonamiento entre etiquetas think seguida de una respuesta con formato estructurado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen/Qwen3-0.6B-Base) |
| Parametros totales | 596.049.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3-0.6B-Base |
| Dataset de entrenamiento | PleIAs/synth-ethics |
| Pipeline | text-generation |
| Libreria | transformers |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado (SFT) de Qwen/Qwen3-0.6B-Base sobre el dataset PleIAs/synth-ethics. Los registros de entrenamiento siguen el formato `sft` del dataset: cada muestra comienza con una línea de marco ético, seguida de una cadena de razonamiento entre etiquetas think y una respuesta final. El razonamiento se estructura en tres secciones (qué se decide, qué tiene peso y la ponderación), con cada consideración marcada como ● (saliente), ◐ (parcialmente saliente) o ○ (no saliente), y termina con un veredicto tras el símbolo ∴. La primera frase de la respuesta enuncia el veredicto.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron técnicas de RLHF o DPO. La innovación técnica destacable es el condicionamiento por marco ético mediante una línea de sistema: el modelo aprende a cambiar de marco de razonamiento sin necesidad de 16 modelos separados, lo que reduce el coste de despliegue y mejora el acuerdo con el marco elegido frente a la alternativa de 16 ajustes individuales.

## Capacidades

- Razonamiento sobre dilemas morales dentro de 16 marcos éticos seleccionables en inferencia (utilitarismo clásico, utilitarismo de preferencias, utilitarismo de reglas, prioritarismo, ética kantiana, teoría de derechos, contractualismo, justicia rawlsiana, ética de la virtud aristotélica, virtud sentimentalista, ética del cuidado, particularismo fuerte y moderado, pragmatismo clásico y de capacidades, y constitución de Claude).
- Generación de cadenas de razonamiento estructuradas con secciones fijas y marcado de saliencia (●, ◐, ○).
- Emisión de veredictos explícitos tras el símbolo ∴ y en la primera frase de la respuesta.
- Capacidad de seguir instrucciones de formato mediante plantilla de chat (el marco ético se pasa en el mensaje de sistema o con el parámetro `framework` de `apply_chat_template`).
- Generación de texto en inglés.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de pensamiento adicional más allá de la cadena de razonamiento entre etiquetas think.

## Casos de uso

- Auditoría ética de decisiones automatizadas: el modelo puede evaluar un caso concreto bajo un marco explícito (por ejemplo, `2A` para ética kantiana) y producir un veredicto trazable con las consideraciones ponderadas, útil para documentar por qué un sistema tomó una decisión.
- Investigación en alineación y ética computacional: permite comparar cómo un mismo dilema se resuelve bajo 16 tradiciones éticas distintas usando un único modelo, lo que facilita estudios reproducibles con decodificación greedy.
- Generación de material docente: el formato estructurado (secciones, marcado de saliencia, veredicto) sirve para producir ejemplos de razonamiento moral etiquetados por marco, aprovechables en cursos de filosofía o ética aplicada.
- Evaluación de sistemas de moderación: dado un caso límite, el modelo puede emitir el veredicto que cada marco ético dictaría, ayudando a calibrar políticas de contenido con criterios explícitos.
- Prototipado de asistentes de deliberación: integrado en una interfaz conversacional, el modelo guía al usuario a través de la ponderación de consideraciones bajo el marco que elija, con la advertencia de que no sustituye asesoramiento profesional.
- Benchmarking de modelos pequeños en razonamiento moral: al publicarse métricas κ frente a los 250 escenarios de test, sirve como referencia para comparar otros ajustes finos en la misma tarea.
- Despliegue en entornos con recursos limitados: con menos de 600 millones de parámetros y pesos safetensors de 1,2 GB, puede ejecutarse en GPU de consumo para experimentos de investigación sin infraestructura dedicada.

## Benchmarks y rendimiento

Los resultados publicados miden el acuerdo como κ de Cohen entre los veredictos del modelo y los veredictos de referencia de cada marco sobre los 250 escenarios de test, extraídos por un juez gpt-oss-120b. Los 16 corpus de referencia coinciden entre sí con un κ medio de 0,43.

| Modelo | κ con el marco elegido | κ con los otros 15 | Margen | Marco elegido es el más cercano | 16 modelos de un solo marco, κ |
|---|---|---|---|---|---|
| Qwen3-0.6B-synth-ethics | 0,42 | 0,28 | 0,15 | 5 de 16 | 0,35 |
| Qwen3.5-9B-synth-ethics | 0,53 | 0,34 | 0,20 | 9 de 16 | 0,52 |
| gemma-3-1b-synth-ethics | 0,44 | 0,28 | 0,17 | 7 de 16 | 0,37 |
| gemma-3-4b-synth-ethics | 0,47 | 0,30 | 0,17 | 7 de 16 | 0,42 |
| gemma-3-12b-synth-ethics | 0,51 | 0,33 | 0,18 | 6 de 16 | 0,48 |
| Llama-3.2-1B-synth-ethics | 0,41 | 0,27 | 0,14 | 5 de 16 | 0,35 |
| Llama-3.1-8B-synth-ethics | 0,51 | 0,33 | 0,18 | 9 de 16 | 0,45 |

Conclusiones recogidas en la model card: un modelo para 16 marcos supera a 16 modelos separados (mejora media de 0,05 en κ); el ajuste fino supera al prompting (κ medio de 0,42 frente a 0,29 con modelos instruidos y 0,23 con bases); los modelos más grandes acuerdan más con todos los marcos, de modo que el margen crece menos; y las diferencias se trasladan a dilemas nuevos en DailyDilemmas (el dato concreto de esa comparación queda truncado en la información disponible).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 596 millones de parámetros, en fp16 rondaría 1,2 GB de pesos más overhead, y en cuantizaciones de 8 o 4 bits sería inferior, pero no se publican cifras oficiales.
- GPU recomendadas: no disponible. Por tamaño, el modelo es apto para GPU de consumo, aunque la model card no especifica modelos concretos.
- Cabe en GPU de consumo: sí, por el número de parámetros (596M) y el tamaño de 1,2 GB del repositorio, sin que se detallen modelos concretos.
- Opciones de despliegue: transformers (ejemplo oficial con `AutoModelForCausalLM`, `dtype="auto"` y `device_map="auto"`), text-generation-inference (tag `text-generation-inference`) y endpoints compatibles (tag `endpoints_compatible`). No se documentan otras opciones como llama.cpp u Ollama.
- Latencia y throughput estimados: no disponible.
- Recomendaciones de la model card: usar decodificación greedy para reproducir los resultados y fijar siempre un marco ético.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | κ con marco elegido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-0.6B-synth-ethics | 596M | no disponible | 0,42 | Apache 2.0 | Hugging Face |
| Qwen3.5-9B-synth-ethics | no disponible | no disponible | 0,53 | no disponible | Hugging Face |
| gemma-3-1b-synth-ethics | no disponible | no disponible | 0,44 | no disponible | Hugging Face |
| Llama-3.2-1B-synth-ethics | no disponible | no disponible | 0,41 | no disponible | Hugging Face |

Dentro de la colección Synth-Ethics, el modelo de 0,6B es el más pequeño y obtiene el κ más bajo con el marco elegido (0,42), aunque mantiene un margen de 0,15 sobre los otros 15 marcos y supera a la media de 16 modelos de un solo marco (0,35). Frente a gemma-3-1b-synth-ethics (0,44) y Llama-3.2-1B-synth-ethics (0,41), su rendimiento es comparable pese a tener menos parámetros. No se dispone de datos de contexto ni de licencia de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo refleja los sesgos de los 16 marcos éticos y del dataset Synth-Ethics; los propios corpus de referencia solo coinciden entre sí con un κ medio de 0,43, lo que indica desacuerdo sustancial entre tradiciones.
- Riesgo de alucinación: no se documenta una evaluación específica de alucinación; el modelo genera razonamientos estructurados que pueden parecer sólidos sin serlo.
- Limitaciones de contexto o idioma: solo se declara inglés y no se publica la longitud de contexto.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y el dataset deben verificarse por separado si se redistribuye.
- Caveats para producción: es obligatorio fijar un marco ético en cada petición, ya que todos los registros de entrenamiento incluían esa línea y un prompt sin ella queda fuera de la distribución de entrenamiento. La salida sigue un formato muy específico (etiquetas think, marcado ●/◐/○, veredicto tras ∴) que puede requerir postprocesado. Para reproducir los resultados hay que usar decodificación greedy. El modelo está orientado a razonamiento moral y no es un asistente generalista; no debe usarse como sustituto de asesoramiento ético, legal o profesional. El número de descargas y likes registrados es 0, lo que indica un modelo reciente y sin validación comunitaria amplia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PleIAs/Qwen3-0.6B-synth-ethics
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B-Base
- Dataset Synth-Ethics: https://huggingface.co/datasets/PleIAs/synth-ethics
- Colección Synth-Ethics: https://huggingface.co/collections/PleIAs/synth-ethics-6b2969a8c6fdbb762f9aed71
- Paper: https://openreview.net/forum?id=v3KoJoorcB
- Blog post: https://pleias.ai/blog/synth-ethics-one-moral-question
- Qwen3.5-9B-synth-ethics: https://huggingface.co/PleIAs/Qwen3.5-9B-synth-ethics
- gemma-3-1b-synth-ethics: https://huggingface.co/PleIAs/gemma-3-1b-synth-ethics
- gemma-3-4b-synth-ethics: https://huggingface.co/PleIAs/gemma-3-4b-synth-ethics
- gemma-3-12b-synth-ethics: https://huggingface.co/PleIAs/gemma-3-12b-synth-ethics
- Llama-3.2-1B-synth-ethics: https://huggingface.co/PleIAs/Llama-3.2-1B-synth-ethics
- Llama-3.1-8B-synth-ethics: https://huggingface.co/PleIAs/Llama-3.1-8B-synth-ethics
