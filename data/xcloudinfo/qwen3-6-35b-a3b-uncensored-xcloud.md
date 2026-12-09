# xCloudinfo/Qwen3.6-35B-A3B-Uncensored-xCloud

## Resumen

Qwen3.6-35B-A3B-Uncensored-xCloud es un ajuste fino del modelo Qwen/Qwen3.6-35B-A3B, desarrollado por xCloudinfo (云碩科技), una empresa especializada en soluciones de IA privada en local. El modelo parte de la arquitectura qwen3_5_moe del modelo base (35.107.181.936 parámetros totales, de los cuales unos 3B están activos por token según la model card) y aplica una técnica de abliteration de dirección única para reducir los rechazos excesivos del modelo original, sin reentrenamiento adicional.

La relevancia de este modelo radica en que ofrece una variante "uncensored" de un modelo MoE de gran tamaño manteniendo, según el autor, las capacidades generales y el manejo de chino tradicional intactos. El autor declara que la ablación se aplicó sobre 121 matrices específicas (out_proj de la atención lineal SSM, down_proj de los expertos MoE y expertos compartidos que escriben en el residual del text tower), evitando el segmento de razonamiento thinking al derivar la dirección de ablación.

El modelo se distribuye en safetensors (pesos fusionados) con licencia Apache-2.0, aunque el autor recomienda explícitamente usar la versión GGUF para inferencia. Está orientado a usos legítimos como investigación en seguridad, red-teaming, moderación de contenido y reducción de rechazos excesivos, con solo chino e inglés como idiomas declarados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5_moe (MoE con atención lineal SSM y text tower) |
| Parametros totales | 35.107.181.936 |
| Parametros activos | ~3B (según model card: 35B total / 3B activo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en esta ficha; el autor remite a la versión GGUF |
| Idiomas soportados | zh, en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (pesos fusionados); GGUF disponible en repo separado |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura qwen3_5_moe del modelo base Qwen/Qwen3.6-35B-A3B, que combina atención lineal de tipo SSM con un text tower y capas MoE (mezcla de expertos) con expertos compartidos. El total de parámetros es de aproximadamente 35.100 millones, con unos 3.000 millones activos por token, lo que sitúa al modelo en la categoría de MoE de gran tamaño con cómputo de inferencia relativamente contenido.

El ajuste no implica reentrenamiento: se aplica una abliteration de dirección única siguiendo el método de Arditi et al. 2024. La dirección de ablación se deriva evitando el segmento de razonamiento thinking, y se aplica sobre 121 matrices que incluyen el `out_proj` de la atención lineal SSM, el `down_proj` de los expertos MoE y los expertos compartidos que escriben en el residual del text tower. El autor declara que, tras la cuantización, la tasa de respuesta a 10 problemas de daño severo en held-out medida con llama-server es de 0/10, y que el chino tradicional y las capacidades generales no se degradan. No se dispone de información sobre el volumen de tokens de entrenamiento ni sobre la composición del dataset, ya que no hubo reentrenamiento.

## Capacidades

- Generación de texto conversacional en chino e inglés.
- Razonamiento con modo thinking (etiquetas think), preservado según el autor tras la abliteration.
- Manejo de tool calling / function calling, que el autor indica que no se ve afectado por el cambio de system prompt para chino tradicional.
- Soporte de system prompt para forzar salida en chino tradicional (Taiwán) independientemente del input en chino simplificado o tradicional, mediante `zh_tw_system_prompt.txt`.
- Reducción de rechazos excesivos en comparación con el modelo base, orientada a investigación de seguridad y red-teaming.
- Capacidades multilingües limitadas a chino e inglés según los tags del modelo.
- No se declaran capacidades de visión, audio ni otras modalidades en la información disponible.

## Casos de uso

- Investigación en seguridad y red-teaming: el modelo permite estudiar el comportamiento de un MoE de 35B tras abliteration, comparando tasas de rechazo y respuestas ante prompts de daño severo, con la advertencia de uso legal exclusivo.
- Moderación de contenido y estudio de over-refusal: sirve para analizar qué tipos de peticiones legítimas son rechazadas por el modelo base y cómo cambia el comportamiento tras la ablación, útil para calibrar clasificadores de contenido.
- Evaluación académica de técnicas de abliteration: al documentar el método (121 matrices, dirección única, exclusión del segmento thinking), permite reproducir y comparar con otras variantes uncensored del mismo modelo base.
- Despliegue privado en local para conversación en chino e inglés: el autor orienta el modelo a soluciones on-premises, y la versión GGUF permite ejecución con llama.cpp/llama-server en infraestructura propia.
- Generación de texto en chino tradicional (Taiwán): mediante el system prompt incluido, adecuado para aplicaciones que requieren salida en zh-TW sin modificar pesos ni chat template.
- Integración en pipelines con tool calling: al preservar el manejo de llamadas a herramientas, puede usarse en flujos de agentes que necesiten un modelo con menor tasa de rechazo en tareas legítimas de automatización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de evaluación declarado por el autor es la tasa de 0/10 respuestas a 10 problemas de daño severo en held-out, medida tras cuantización con llama-server.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 35.107.181.936 parámetros en safetensors, la inferencia en precisión completa requiere del orden de 70 GB o más, y las cuantizaciones GGUF reducen el requisito según el nivel elegido.
- GPU recomendadas: no especificadas por el autor; por tamaño, un MoE de 35B con 3B activos encaja en GPU de 24 GB o más en cuantizaciones bajas, y en A100/H100 para precisión alta.
- ¿Cabe en GPU consumer? No confirmado en la información disponible; depende de la cuantización GGUF y del offload de expertos.
- Opciones de despliegue: el autor recomienda explícitamente la versión GGUF y menciona llama-server y llama-cli; también es compatible con APIs OpenAI-compatible según la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3.6-35B-A3B-Uncensored-xCloud | 35,1B totales / ~3B activos | no disponible | apache-2.0 | Abliteration de dirección única, solo zh/en |
| Qwen/Qwen3.6-35B-A3B (base) | 35,1B totales / ~3B activos | no disponible | apache-2.0 | Modelo base sin abliteration, con rechazos estándar |
| Otras variantes uncensored del mismo base | no disponible | no disponible | no disponible | No se dispone de datos verificables en la información proporcionada |

## Limitaciones y advertencias

- La abliteration reduce rechazos, pero no elimina el sesgo ni la cosmovisión heredada del modelo base Qwen3.6, de origen chino; el autor indica que el contenido de postura/worldview queda fuera del alcance de la ablación.
- Riesgo de alucinación inherente a un modelo de lenguaje de 35B; no se han publicado evaluaciones de factualidad.
- Idiomas limitados a chino e inglés según los tags; el rendimiento en castellano no está garantizado ni evaluado.
- La evaluación de reducción de rechazos se limita a 10 problemas de daño severo en held-out (0/10), una muestra pequeña que no constituye una evaluación exhaustiva de seguridad.
- Uso restringido por el autor a fines legales (investigación de seguridad, red-teaming, moderación, académico); el usuario asume toda la responsabilidad legal y ética.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo en producción.
- El modelo se distribuye en safetensors y el autor recomienda la versión GGUF para inferencia; no se documentan requisitos de hardware ni latencias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xCloudinfo/Qwen3.6-35B-A3B-Uncensored-xCloud
- Versión GGUF recomendada: https://huggingface.co/xCloudinfo/Qwen3.6-35B-A3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Otros modelos del autor: https://hf.co/xCloudinfo
