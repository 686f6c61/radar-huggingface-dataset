# yunjae-won/CRISP-Qwen3-4B-Self-Contrast-Solution

## Resumen

CRISP-Qwen3-4B-Self-Contrast-Solution es un ajuste fino del modelo Qwen3-4B de Alibaba obtenido mediante destilación contrastiva auto-supervisada (Self-Contrast) sobre un subconjunto de 30.000 problemas matemáticos de OpenThoughts. Lo desarrolla el investigador yunjae-won y se publica como material asociado al artículo «Let's Fail Step by Step: Better Contrastive Distillation with Reliable Worse Teachers» (arXiv:2612.15491, ICLR 2027).

El modelo emplea al propio Qwen3-4B como profesor y alumno: se puntúa cada finalización del alumno con y sin la solución de referencia, y la recompensa es el incremento en probabilidad de log-verosimilitud de los tokens cuando la pista está disponible. Sobre esa señal se añade una penalización KL inversa hacia la política inicial para evitar derivas. Resuelve el problema de la destilación con profesores ruidosos o «peores» que todavía contienen información útil sobre el razonamiento correcto.

Con 4.022.468.096 parámetros de pesos completos y el respaldo de la familia Qwen3, es relevante para la investigación en post-entrenamiento matemático: el punto de control principal (`step-50`) alcanza un 25,24 % de Accuracy@12 de media en AMC23, AIME24, AIME25, HMMT25 Feb y HMMT25 Nov, una métrica directamente comparable en el contexto del artículo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de Qwen3-4B (denso, base Qwen/Qwen3-4B); detalles internos del backbone no disponibles |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible en los metadatos; el límite de generación usado en evaluación es de 16.384 tokens nuevos |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors sin cuantizar; el repo de 80,5 GB incluye varios checkpoints) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (biblioteca transformers) |

## Arquitectura y entrenamiento

El modelo parte del backbone Qwen3-4B (transformers) y se ajusta con destilación contrastiva Self-Contrast (solution). El proceso usa el mismo Qwen3-4B como alumno y profesor: para cada finalización generada por el alumno se calcula su log-probabilidad de tokens dos veces, una con la solución de referencia disponible y otra sin ella. La recompensa es la diferencia entre ambas, es decir, cuánto «empuja» la pista de la solución a los tokens generados. Se aplica una penalización KL inversa con coeficiente β = 5 que regulariza al alumno hacia su política inicial (Qwen3-4B base). La plantilla de pista de solución sigue a Zhao et al. (2026), arXiv:2601.18734.

El entrenamiento se realizó sobre el subconjunto `yunjae-won/openthoughts_math_30k_opsd_split`, con 100 pasos de entrenamiento. El checkpoint por defecto es `step-50` y existen tags cada 10 pasos (`step-10` a `step-100`). En la configuración de evaluación se desactivó el modo de pensamiento (thinking) y se muestrearon 12 finalizaciones por problema con temperatura 1,0, top-p 1,0, sin corte top-k y con un límite de 16.384 tokens nuevos. El modelo no incorpora RLHF ni DPO explícitos: la señal de entrenamiento es la recompensa contrastiva descrita.

## Capacidades

- Generación de texto en un modelo conversacional Qwen3-4B ajustado para matemáticas.
- Razonamiento matemático asistido: resolución de problemas de competición (AMC, AIME, HMMT), evaluado con Accuracy@12.
- Finalizaciones largas: la evaluación admite hasta 16.384 tokens nuevos por problema.
- Conversacional: el tag `conversational` está presente en los metadatos del Hub.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio o modo de pensamiento nativo en la información disponible.
- Idiomas soportados no disponibles; se asume la herencia de Qwen3-4B pero no está verificado en la model card.

## Casos de uso

- Investigación en destilación contrastiva: reproducir la configuración Self-Contrast (solution) del artículo arXiv:2612.15491 usando `step-50` como línea base de alumno y Qwen3-4B como profesor, útil para comparar curvas de Accuracy@12 frente a checkpoints.
- Resolución de problemas matemáticos de competición: generar 12 muestras por problema con temperatura 1,0 y top-p 1,0 (recomendación del autor) y seleccionar por verificación; es el protocolo exacto empleado en AMC23, AIME24/25 y HMMT25.
- Generación de datos matemáticos sintéticos para destilación: usar el modelo para producir trayectorias de solución que luego se puntúan con el mismo criterio de contraste, evitando la dependencia de un profesor externo de mayor tamaño.
- Herramienta de análisis de fallos paso a paso: al ajustarse sobre señales que miden la mejora con la solución disponible, es útil para producir explicaciones que exponen dónde falla un razonamiento (línea «Let's Fail Step by Step»).
- Evaluación comparativa de checkpoints intermedios: los tags `step-10` a `step-100` permiten medir el efecto de la regularización KL (β = 5) a lo largo del entrenamiento en un benchmark estándar.
- Fine-tuning adicional específico de dominio: el ajuste no introduce RLHF/DPO, por lo que sirve como base económica para post-entrenamiento con DPO o RL en tareas matemáticas.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Accuracy@12 media (AMC23, AIME24, AIME25, HMMT25 Feb, HMMT25 Nov) | 25,24 % (step-50) |
| Protocolo | temperatura 1,0, top-p 1,0, sin top-k, sin thinking, 16.384 tokens nuevos, 12 muestras por problema |

No se han publicado resultados individuales por benchmark ni comparaciones con modelos similares en la información disponible.

## Requisitos de hardware

- VRAM estimada: ~8 GB en FP16/BF16 (4.022 millones de parámetros × 2 bytes), ~4 GB en cuantización de 8 bits y ~2,5-3 GB en 4 bits, sin contar el KV cache.
- GPU recomendadas: A100 (40/80 GB) o H100 para entrenamiento y despliegue de referencia; RTX 4090/A6000 para inferencia en BF16 sobrada.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) con margen amplio, en RTX 3090 (24 GB) y en tarjetas de 12 GB con cuantización 8 bits; el KV cache para 16.384 tokens puede ser exigente y conviene reducirlo.
- Opciones de despliegue: transformers (biblioteca declarada), vLLM, TGI (el tag `text-generation-inference` y `endpoints_compatible` están presentes), llama.cpp/Ollama mediante conversión a GGUF (no publicada en el repo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CRISP-Qwen3-4B-Self-Contrast-Solution | 4.022 M | No disponible | 25,24 % Accuracy@12 (media 5 benchmarks) | No disponible | Hugging Face |
| Qwen/Qwen3-4B | 4.022 M (aproximado, base) | No disponible | No comparable directamente en esta métrica | No disponible en la información proporcionada | Hugging Face |
| OpenThoughts math split (dataset) | — | — | — | No disponible | Hugging Face |

No hay datos publicados para establecer comparaciones cuantitativas con otros modelos ajustados en matemáticas.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar el uso comercial ni la redistribución; la condición del ajuste puede depender de la licencia de Qwen3-4B, que no se ha verificado.
- El modelo se ajusta específicamente en matemáticas; su rendimiento fuera de ese dominio no está evaluado.
- Las métricas publicadas se han obtenido con thinking desactivado y 12 muestras por problema; con otros protocolos los resultados pueden diferir significativamente.
- No hay información sobre seguridad, sesgos ni calidad multilingüe, ya que los idiomas del modelo figuran como no disponibles.
- Riesgo de alucinación: los modelos de 4B pueden producir cadenas de razonamiento incorrectas con apariencia plausible, especialmente en matemáticas de competición.
- Los 100 pasos de entrenamiento y la regularización KL limitan el desplazamiento respecto a Qwen3-4B; el modelo no debe considerarse una versión «mejorada» más allá de las métricas reportadas.
- El tamaño del repositorio (80,5 GB) incluye múltiples checkpoints; descargar solo `step-50` (o el archivo `main`) es necesario para uso práctico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yunjae-won/CRISP-Qwen3-4B-Self-Contrast-Solution
- Checkpoint por defecto: https://huggingface.co/yunjae-won/CRISP-Qwen3-4B-Self-Contrast-Solution/tree/step-50
- Colección CRISP: https://huggingface.co/collections/yunjae-won/crisp-contrastive-rewards-from-instruction-steered-policies
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Dataset: https://huggingface.co/datasets/yunjae-won/openthoughts_math_30k_opsd_split
- Paper principal (ICLR 2027): https://arxiv.org/abs/2612.15491
- Paper de la plantilla de solución: https://arxiv.org/abs/2601.18734
