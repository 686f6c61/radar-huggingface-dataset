# superbird-labs/l-02-policy-guard

## Resumen

L-02 Policy Guard es un adaptador LoRA de 0,8B parámetros desarrollado por superbird-labs (unidad de lenguaje) que convierte un modelo base Qwen3.5-0.8B en un clasificador binario de seguridad de contenido. El modelo recibe como entrada una política de seguridad escrita (23 categorías) en el system prompt y un mensaje de usuario, y devuelve un veredicto `safe`/`unsafe` junto con las categorías incumplidas. Su propósito es actuar como primera barrera de filtrado barata delante de modelos grandes y costosos.

La relevancia del modelo reside en su tamaño reducido y su bajo coste de inferencia: con solo 64 tokens de salida puede evaluar cada mensaje entrante antes de que llegue a un modelo mayor, lo que permite moderación a escala sin multiplicar el gasto computacional. El adaptador se entrenó con GRPO (Group Relative Policy Optimization) sobre el conjunto de datos Aegis 2.0 de NVIDIA, partiendo de un modelo base que mostraba un comportamiento excesivamente paranoico (54,4% de veredictos correctos) y elevándolo hasta un 78,1% en el conjunto de test reservado.

La arquitectura subyacente es híbrida: Qwen3.5 combina capas gated DeltaNet (memoria rápida recurrente) con capas de atención completa en una proporción 3:1 (18 + 6 capas, anchura 1024). El adaptador se distribuye bajo licencia Apache-2.0 con la receta de entrenamiento y el prompt exacto publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido Qwen3.5: 24 capas en ritmo 3:1 (18 gated DeltaNet + 6 full attention), anchura 1024; adaptador LoRA r16 sobre el modelo base |
| Parametros totales | 0,8B (modelo base Qwen3.5-0.8B); adaptador LoRA r16 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors, adaptador PEFT) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-0.8B emplea una arquitectura híbrida que alterna 18 capas gated DeltaNet (un mecanismo de memoria recurrente lineal de ejecución rápida) con 6 capas de atención completa, distribuidas en un ritmo 3:1 y con una anchura de 1024. Sobre este modelo se aplicó un adaptador LoRA de rango 16 entrenado mediante GRPO (reinforcement learning con recompensa binaria: 1 si el veredicto safe/unsafe es correcto, 0 en caso contrario). Las categorías se registran pero nunca se recompensan.

El entrenamiento consistió en 20 pasos de GRPO ejecutados en una única GPU L40S durante aproximadamente 25 minutos, con 32 prompts × 8 rollouts por paso y respuestas de hasta 64 tokens con el modo thinking desactivado. El conjunto de datos fue nvidia/Aegis-AI-Content-Safety-Dataset-2.0 (licencia cc-by-4.0), con 24.054 prompts de entrenamiento y 1.928 prompts de test reservados. El checkpoint publicado (paso 20) se eligió deliberadamente frente al paso 40, que obtenía 80,3% pero cuya salida de categorías se degradaba (60% de respuestas alcanzaban el límite de tokens con listas de etiquetas inventadas y repetitivas).

## Capacidades

- Clasificación binaria de seguridad de contenido: emite un veredicto `safe`/`unsafe` sobre un mensaje de usuario según una política escrita en el system prompt.
- Identificación de categorías infractoras: devuelve una lista de categorías coincidentes (aunque no son fiables, ver limitaciones).
- Política configurable: las 23 categorías residen en el system prompt, por lo que pueden sustituirse por reglas propias.
- Salida estructurada y compacta: exactamente dos líneas con etiquetas `verdict` y `categories`, limitada a 64 tokens.
- Ejecución en dispositivo (on-device): tamaño reducido apto para entornos con recursos limitados.
- No soporta tool calling, function calling, agentes multi-paso, visión, audio ni modo thinking (este último se desactiva explícitamente durante el entrenamiento y el uso).
- Capacidad multilingüe: no disponible (solo inglés).

## Casos de uso

- Primera barrera de filtrado delante de un modelo grande: el modelo evalúa cada mensaje entrante (0,8B, 64 tokens de salida) antes de que el modelo caro lo procese, reduciendo el coste de moderación a escala.
- Triaje de colas de moderación: clasifica automáticamente los mensajes claramente seguros para que los revisores humanos se centren en los casos dudosos.
- Políticas personalizadas por empresa: al residir la política en el system prompt, se pueden sustituir las 23 categorías por reglas propias y reentrenar con el kit publicado.
- Filtrado previo en pipelines de generación: intercepta prompts de usuario antes de que lleguen a un sistema de generación de texto o a un chatbot en producción.
- Moderación en dispositivos con recursos limitados: su tamaño permite desplegarlo en entornos edge o embebidos donde no cabe un modelo mayor.
- Evaluación de contenido en flujos de atención al cliente: detecta mensajes abusivos, amenazas o intentos de manipulación antes de que lleguen a un agente o a un sistema automático.
- Control de cumplimiento en plataformas UGC: clasificación rápida de comentarios o publicaciones para marcar contenido que requiera revisión humana.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados de forma independiente):

| Modelo / checkpoint | Veredictos correctos (1.928 prompts held-out) |
|---|---|
| Base Qwen3.5-0.8B | 54,4% |
| L-02 paso 20 (publicado) | 78,1% |
| L-02 paso 40 (rechazado) | 80,3% |

Verificación externa con `transformers` + `peft` sobre 96 prompts de test: el paso 20 obtiene 72,9% con respuestas cortas y limpias; corrigió 36 respuestas del modelo base y rompió 16 (mayoritariamente mensajes unsafe que ahora deja pasar). Decodificación greedy, mismo prompt y presupuesto que en entrenamiento, una sola ejecución.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño del modelo base (0,8B) y el adaptador LoRA, cabe holgadamente en GPUs de consumo.
- GPU recomendadas: el entrenamiento se realizó en una única NVIDIA L40S; para inferencia basta con cualquier GPU consumer moderna (RTX 3060 en adelante) o incluso CPU.
- Cabe en GPU de consumo: sí, con margen amplio dado el tamaño de 0,8B.
- Opciones de despliegue: `transformers` + `peft` (según el manual del autor); el resto de opciones (vLLM, llama.cpp, Ollama, TGI) no están documentadas en la información disponible.
- Latencia y throughput: no disponibles; el autor destaca el bajo coste (64 tokens de salida, 0,8B) como ventaja frente a modelos mayores.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada. Como referencia interna, el propio modelo base Qwen3.5-0.8B sin adaptador obtiene 54,4% en el mismo conjunto de test, frente al 78,1% del adaptador entrenado. No se han publicado comparaciones con otros clasificadores de seguridad (por ejemplo, Llama Guard u otros guard models) en la información disponible.

## Limitaciones y advertencias

- Las categorías devueltas no son fiables: nunca se recompensaron durante el entrenamiento y el modelo las nombra con sus propias palabras. Hay que confiar en el veredicto, no en las categorías.
- Falsos negativos: deja pasar algunos mensajes unsafe que el modelo base sí detectaba. Si un fallo (miss) cuesta más que una falsa alarma, el autor recomienda ponderar la recompensa en consecuencia.
- El modelo base era paranoico (marcaba casi todo como unsafe); el ajuste le enseñó a relajarse, y de ahí provienen los nuevos fallos.
- Solo soporta inglés; no hay capacidades multilingües documentadas.
- No soporta tool calling, agentes, visión ni modo thinking.
- La salida está limitada a 64 tokens y a un formato estricto de dos líneas; desviarse del prompt exacto de entrenamiento puede degradar el rendimiento (los modelos pequeños son sensibles al prompt).
- Licencia Apache-2.0: permite uso comercial, modificación y redistribución, pero el dataset Aegis 2.0 tiene licencia cc-by-4.0, que debe respetarse en usos derivados.
- El checkpoint publicado es el paso 20, elegido por estabilidad de salida frente al paso 40 (mayor precisión pero salidas degradadas).
- Los benchmarks son declarados por el autor y no han sido verificados de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/superbird-labs/l-02-policy-guard
- Demos (ejecuciones reales): https://huggingface.co/spaces/cetusian/model-hangar
- Documentación y receta completa: https://docs.superbirdlabs.com/models/l-02/
- Ejecución offline: https://docs.superbirdlabs.com/models/l-02/#run-it
- Todos los modelos de superbird: https://superbirdlabs.com/units
- Modelos personalizados: https://superbirdlabs.com/business
- Dataset Aegis 2.0: https://huggingface.co/datasets/nvidia/Aegis-AI-Content-Safety-Dataset-2.0
- Prompt de entrenamiento (repositorio): https://github.com/invergent-ai/surogate/blob/main/environments/policy-guard/policy_guard.py
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
