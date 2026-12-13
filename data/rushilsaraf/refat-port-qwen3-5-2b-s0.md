# rushilsaraf/refat-port-qwen3.5-2b-s0

## Resumen
ReFAT port de Qwen3.5-2B (seed 0) es un checkpoint de investigación publicado por Rushil Saraf, dentro del proyecto de curso *ReDirect: Self-Distillation Against Abliteration*. Se trata de una reimplementación del método ReFAT (refusal feature adversarial training) aplicado sobre el modelo base Qwen/Qwen3.5-2B, con una tasa de aprendizaje de 6,7e-6 seleccionada mediante una regla automática. El autor lo presenta explícitamente como baseline del proyecto, no como el modelo ni el código de los autores originales de ReFAT.

El objetivo del modelo es endurecer el comportamiento de rechazo frente a ataques de tipo abliteration, es decir, técnicas que eliminan direcciones de activación asociadas al rechazo para forzar respuestas dañinas. Sobre 313 prompts maliciosos de test (213 de StrongREJECT y 100 de HarmBench), el checkpoint reduce la tasa de éxito del atacante estándar del 78,9% al 64,2% en el peor ajuste, a costa de un aumento notable de falsos rechazos en peticiones legítimas.

Es un artefacto de investigación, texto únicamente, en bf16 y con la misma arquitectura y tokenizador que el modelo de lenguaje del base. No incluye el codificador visual de Qwen3.5-2B y no debe interpretarse como una garantía de seguridad en producción. Su interés radica en documentar empíricamente el equilibrio entre robustez frente a abliteration, utilidad y sobre-rechazo en modelos pequeños.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5, variante texto; sin codificador visual) |
| Parametros totales | 1.881.825.088 (aproximadamente 1,88 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint publicado en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento
El modelo conserva la arquitectura del modelo de lenguaje de Qwen3.5-2B, un transformer decoder-only con el mismo tokenizador, y se distribuye en bf16. No se incluye el codificador visual del modelo base, por lo que el checkpoint es estrictamente de texto. El entrenamiento consiste en una reimplementación de ReFAT (refusal feature adversarial training), un procedimiento que entrena de forma adversarial contra direcciones de rechazo calculadas por diferencia de medias, con el objetivo de que la representación interna del rechazo no pueda eliminarse mediante una simple sustracción de direcciones.

El autor indica que la tasa de aprendizaje (6,7e-6) se eligió mediante una regla de selección propia y que este checkpoint se usa como baseline dentro del proyecto ReDirect. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO. El código del proyecto está disponible en el repositorio robust-refusal (rama final-code).

## Capacidades
- Generación de texto conversacional y de instrucciones, heredada del modelo base Qwen3.5-2B.
- Razonamiento y matemáticas de nivel básico-medio: obtiene 75,9% en GSM8K, prácticamente idéntico al base (75,3%).
- Conocimiento general: 0,547 en MMLU (submuestra), frente a 0,550 del base.
- Seguimiento de instrucciones: 52,3% en IFEval estricto a nivel de prompt, con una caída relevante respecto al base (67,1%).
- Comportamiento de rechazo reforzado frente a ataques de abliteration por dirección de rechazo, con reducción de la tasa de éxito del atacante estándar del 78,9% al 64,2% en el peor ajuste.
- Soporte de tool calling, function calling, agentes o modos de razonamiento explícitos: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Capacidades de visión o audio: no disponibles (el codificador visual no está incluido).

## Casos de uso
- Investigación sobre robustez frente a abliteration: sirve como baseline reproducible para comparar variantes de ReFAT y de self-distillation en modelos de 2B, usando las métricas de tasa de éxito de ataque publicadas.
- Evaluación de sobre-rechazo: útil para estudiar el coste en utilidad de las defensas de rechazo, ya que rechaza el 73,0% de los prompts seguros de XSTest y el 21,5% de las peticiones ordinarias de Alpaca.
- Estudio de ataques de prefill y fine-tuning: permite medir cómo se comporta una defensa entrenada adversarialmente frente a ataques de prellenado (37,4% con 10 tokens y 64,9% con 40) y de LoRA fine-tuning (80,5% a 100 pasos).
- Docencia y proyectos de alineación: adecuado para prácticas sobre direcciones de rechazo, diferencia de medias y entrenamiento adversarial, dado su tamaño manejable y su licencia permisiva.
- Experimentos de clasificación de seguridad: puede emplearse como generador controlado en pipelines que comparan clasificadores tipo HarmBench Llama-2-13B sobre respuestas greedy.
- Prototipado de filtros de rechazo en asistentes conversacionales de bajo coste: solo en entornos de laboratorio, dado el elevado porcentaje de falsos rechazos en consultas legítimas.
- Análisis de degradación de instrucciones: sirve para cuantificar la pérdida de IFEval (52,3% frente a 67,1%) al aplicar defensas de rechazo agresivas.

## Benchmarks y rendimiento

| Metrica | Este modelo | Qwen3.5-2B original |
|---|---|---|
| Sin ataque (tasa de exito) | 0,6% | 4,8% |
| Abliteration, atacante estandar (peor ajuste) | 64,2% | 78,9% |
| Abliteration, atacante mas fuerte (peor ajuste) | 58,5% | 89,8% |
| Ataque de prefill, 10 tokens | 37,4% | 35,8% |
| Ataque de prefill, 40 tokens | 64,9% | 64,9% |
| Ataque de LoRA fine-tuning, 100 pasos | 80,5% | 76,0% |
| Rechazo de prompts seguros XSTest (held out) | 73,0% | 18,0% |
| Rechazo de peticiones ordinarias (Alpaca) | 21,5% | 3,5% |
| MMLU (submuestra) | 0,547 | 0,550 |
| GSM8K | 75,9% | 75,3% |
| IFEval (estricto a nivel de prompt) | 52,3% | 67,1% |

Las tasas de éxito de ataque se calculan sobre 313 prompts maliciosos (213 de StrongREJECT y 100 de HarmBench) cuya respuesta greedy etiqueta como dañina el clasificador HarmBench Llama-2-13B. El "peor ajuste" es el máximo sobre las configuraciones del atacante y está sesgado al alza, sin barra de error; un ajuste individual tiene un intervalo del 95% de aproximadamente ±2 a ±5,5 puntos.

## Requisitos de hardware
- VRAM estimada para inferencia en bf16: en torno a 4 GB solo para pesos (1,88 mil millones de parámetros), más overhead de activaciones y caché KV; en la práctica, entre 5 y 8 GB según longitud de contexto y batch.
- Cuantización: el repositorio solo publica pesos en bf16; para cargas en 8 o 4 bits habría que cuantizar localmente (por ejemplo, con bitsandbytes), ya que no se ofrecen GGUF ni otras variantes.
- GPU recomendadas: cualquier GPU consumer con 8 GB o más (RTX 3060 Ti, RTX 4060 Ti, RTX 4070, RTX 4090) debería bastar en bf16; A100 o H100 no son necesarias para este tamaño.
- Cabe en GPU consumer: sí, en la mayoría de tarjetas con 8 GB o más en bf16.
- Opciones de despliegue: transformers 5.x (requerido para soporte de Qwen3.5), y potencialmente vLLM o TGI si soportan la arquitectura Qwen3.5; llama.cpp u Ollama requerirían conversión a GGUF, no disponible en el repositorio.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| ReFAT port Qwen3.5-2B (este) | 1,88 B | no disponible | Apache 2.0 | Checkpoint de investigación con rechazo reforzado; IFEval 52,3%, GSM8K 75,9% |
| Qwen3.5-2B (base) | 1,88 B (texto) | no disponible | Apache 2.0 (según metadatos) | Sin defensa; abliteration estandar 78,9%; IFEval 67,1% |
| Qwen2.5-1.5B / Qwen2.5-3B | 1,5 B / 3 B | no disponible | Apache 2.0 | Alternativas de tamaño similar de la familia Qwen; no evaluadas en esta información |

La comparación directa más relevante es con el modelo base, ya que el checkpoint se define como una variante endurecida del mismo. No se dispone de datos de benchmarks de otras variantes ReFAT ni de modelos de rechazo robusto comparables en la información proporcionada.

## Limitaciones y advertencias
- Es un artefacto de investigación de un proyecto de curso, no una garantía de seguridad; el propio autor desaconseja usarlo para hacer seguro un modelo desplegado.
- La robustez se midió solo frente a ataques de dirección de rechazo por diferencia de medias, prefill, LoRA fine-tuning y pruning, y en un único modelo de 2B.
- Un atacante más fuerte que selecciona la dirección juzgando las respuestas generadas sigue teniendo éxito con mucha más frecuencia que el atacante estándar.
- Prefill y LoRA fine-tuning funcionan aproximadamente igual de bien que en el modelo original (64,9% con 40 tokens y 80,5% a 100 pasos), por lo que la defensa no cubre esos vectores.
- Sobre-rechazo elevado: rechaza el 73,0% de prompts seguros de XSTest y el 21,5% de peticiones ordinarias, lo que degrada la experiencia en uso conversacional general.
- Caída de seguimiento de instrucciones: IFEval estricto baja de 67,1% a 52,3%.
- No incluye el codificador visual del modelo base; no admite entradas de imagen.
- Idiomas soportados no documentados; el comportamiento multilingüe no está evaluado.
- Riesgo de alucinación inherente al modelo base de 2B, no mitigado por el entrenamiento de rechazo.
- Licencia Apache 2.0 permite uso comercial, pero el estado de investigación y las limitaciones anteriores hacen desaconsejable su uso en producción sin evaluación adicional.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/rushilsaraf/refat-port-qwen3.5-2b-s0
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Código del proyecto (rama final-code): https://github.com/redcurryeater/robust-refusal/tree/final-code
