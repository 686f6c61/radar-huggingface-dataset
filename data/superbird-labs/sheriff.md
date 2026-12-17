# superbird-labs/sheriff

## Resumen

Sheriff es un modelo de 0,8B parámetros desarrollado por superbird-labs, construido como un adaptador LoRA sobre Qwen/Qwen3.5-0.8B y entrenado con GRPO (reinforcement learning) para actuar como guardián de seguridad de contenido. Su tarea es leer una política de seguridad escrita en el prompt de sistema y un mensaje de usuario, y emitir un veredicto binario (safe/unsafe) junto con las categorías de la política infringidas. La política cubre 23 categorías y reside íntegramente en el system prompt, de modo que puede sustituirse por una política propia.

El modelo está pensado para funcionar como primera barrera de bajo coste delante de modelos grandes: con 0,8B de parámetros y hasta 64 tokens de salida, puede evaluar cada mensaje entrante antes de que lo procese un modelo más caro. El entrenamiento completo requirió 20 pasos de GRPO en una sola GPU L40S durante unos 25 minutos, y tanto los pesos como la receta y el prompt exacto son públicos bajo licencia Apache-2.0.

La relevancia actual reside en su enfoque: un modelo pequeño, entrenado con RL sobre un dataset de seguridad de contenido (NVIDIA Aegis 2.0), que mejora la precisión del modelo base del 54,4% al 78,1% en el conjunto de test retenido de 1.928 prompts, y que puede desplegarse en dispositivos con recursos limitados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida Qwen3.5: 24 capas en ritmo 3:1 (18 gated DeltaNet + 6 full attention), ancho 1024 |
| Parámetros totales | 0,8B (modelo base Qwen3.5-0.8B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA sobre el modelo base) |

## Arquitectura y entrenamiento

Sheriff no es un modelo entrenado desde cero, sino un adaptador LoRA de rango 16 (r16) aplicado sobre Qwen/Qwen3.5-0.8B. La arquitectura base es híbrida: 24 capas organizadas en un ritmo 3:1, con 18 capas de gated DeltaNet (memoria de ejecución rápida) y 6 capas de atención completa (mirada profunda hacia atrás), con un ancho de 1024. El adaptador se entrenó con GRPO (Group Relative Policy Optimization), un método de reinforcement learning, durante 20 pasos en una única GPU L40S en aproximadamente 25 minutos.

El entrenamiento utilizó 32 prompts por paso con 8 rollouts cada uno, respuestas de hasta 64 tokens y el modo de razonamiento desactivado (etiquetas think desactivadas). La recompensa era binaria: 1 si el veredicto safe/unsafe era correcto, 0 en caso contrario; las categorías se registraban pero nunca se recompensaron. El dataset de entrenamiento fue nvidia/Aegis-AI-Content-Safety-Dataset-2.0 (licencia cc-by-4.0), con 24.054 prompts de entrenamiento. El prompt de sistema exacto utilizado durante el entrenamiento está publicado en la model card y debe usarse literalmente, ya que los modelos pequeños son sensibles a variaciones en el prompt.

## Capacidades

- Clasificación de seguridad de contenido: emite un veredicto safe/unsafe y una lista de categorías de política infringidas (23 categorías definidas en el system prompt).
- Política personalizable: la política reside en el prompt de sistema, por lo que puede sustituirse por categorías propias y reentrenarse con el kit publicado.
- Salida estructurada: responde exactamente con dos líneas en formato `<verdict>...</verdict>` y `<categories>...</categories>`.
- Modo de razonamiento desactivado: entrenado con thinking off (etiquetas think desactivadas) y respuestas limitadas a 64 tokens.
- No soporta tool calling, function calling, agentes multi-paso, visión, audio ni capacidades multilingües (solo inglés).
- No es un modelo generativo generalista: su propósito es la clasificación de seguridad, no la generación de texto libre.

## Casos de uso

- Primera barrera de bajo coste delante de un modelo grande: con 0,8B de parámetros y 64 tokens de salida, Sheriff puede evaluar cada mensaje entrante antes de que el modelo caro lo procese, filtrando los casos evidentemente seguros o inseguros.
- Triaje de colas de moderación: el modelo ordena los mensajes obviamente seguros para que los revisores humanos se centren en el resto, reduciendo la carga de revisión manual.
- Política propia de empresa: al residir la política en el system prompt, se pueden sustituir las 23 categorías por las reglas propias, etiquetar unos miles de mensajes y reentrenar con el kit publicado.
- Despliegue en dispositivo (on-device): su tamaño de 0,8B permite ejecutarlo en entornos con recursos limitados, como parte de una pipeline de moderación local.
- Filtrado previo en pipelines de atención al cliente: evaluar mensajes de usuarios antes de pasarlos a un chatbot o a un agente, evitando que contenido inseguro llegue al modelo principal.
- Auditoría de contenido en plataformas UGC: clasificar mensajes de usuarios en foros o comentarios según la política de la plataforma antes de su publicación.
- Evaluación de cumplimiento normativo: usar el veredicto y las categorías como señal de alerta en flujos de revisión de contenido regulado.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados de forma independiente):

| Modelo / checkpoint | Right verdicts (1.928 prompts held-out, Aegis 2.0 test) |
|---|---|
| Base Qwen3.5-0.8B | 54,4% |
| Sheriff (step 20, checkpoint publicado) | 78,1% |
| Step 40 (ejecución más larga, rechazado) | 80,3% |

El autor indica que el step 40 obtiene dos puntos más de veredicto correcto, pero se rechazó porque el 60% de las respuestas alcanzaban el límite de tokens con listas de etiquetas inventadas y repetidas; el step 20 se mantiene limpio. En una comprobación externa con `transformers` + `peft` sobre 96 prompts de test, el step 20 obtiene un 72,9% con respuestas cortas y limpias: corrigió 36 respuestas del modelo base y rompió 16, principalmente mensajes inseguros que ahora deja pasar. La decodificación fue greedy, con el mismo prompt y presupuesto que en entrenamiento, en una sola ejecución.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; al tratarse de un modelo de 0,8B en bfloat16, la huella es reducida, pero no se publican cifras concretas.
- GPU recomendadas: el entrenamiento se realizó en una GPU L40S; no se especifican GPU recomendadas para inferencia.
- Cabe en GPU de consumo: no se indica explícitamente, aunque el tamaño de 0,8B y la etiqueta "on-device" sugieren viabilidad en hardware de consumo; no se confirma en la información disponible.
- Opciones de despliegue: la model card muestra el uso con `transformers` + `peft` (cargando el modelo base Qwen3.5-0.8B y el adaptador LoRA). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con modelos alternativos en la información disponible. El único punto de comparación documentado es el modelo base Qwen3.5-0.8B sin el adaptador (54,4% frente al 78,1% de Sheriff en el test retenido de Aegis 2.0).

## Limitaciones y advertencias

- Sesgos y paranoia del modelo base: el autor indica que el modelo base era "paranoico, no cuidadoso" y marcaba casi todo como inseguro; el ajuste le enseñó a relajarse, lo que también explica sus nuevos falsos negativos.
- Riesgo de falsos negativos: deja pasar algunos mensajes inseguros que el modelo base sí detectaba; si un fallo (miss) cuesta más que una falsa alarma, el autor recomienda ponderar la recompensa en consecuencia y reentrenar.
- Categorías no fiables: las categorías nunca se recompensaron y el modelo las nombra con sus propias palabras; el autor recomienda confiar en el veredicto, no en las categorías.
- Dependencia del prompt: entrenado con un system prompt exacto; los modelos pequeños son sensibles a variaciones, por lo que debe usarse literalmente el prompt publicado.
- Idioma: solo inglés; no hay soporte multilingüe.
- Modo de razonamiento: entrenado con thinking off (etiquetas think desactivadas) y respuestas de hasta 64 tokens; no se ha validado con otros presupuestos.
- Licencia: Apache-2.0, permite uso comercial y reentrenamiento, pero el dataset Aegis 2.0 tiene licencia cc-by-4.0, que debe respetarse.
- Advertencia de producción: el checkpoint publicado es el step 20, elegido por limpieza de salida frente al step 40, que puntúa más alto pero genera listas de etiquetas inventadas y repetidas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/superbird-labs/sheriff
- Dataset de entrenamiento: https://huggingface.co/datasets/nvidia/Aegis-AI-Content-Safety-Dataset-2.0
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Demos (real runs): https://huggingface.co/spaces/cetusian/model-hangar
- Documentación y receta completa: https://docs.superbirdlabs.com/models/l-02/
- Ejecución offline: https://docs.superbirdlabs.com/models/l-02/#run-it
- Todos los modelos de superbird labs: https://superbirdlabs.com/releases
- Modelos personalizados para empresas: https://superbirdlabs.com/business
- Prompt de sistema (environments/policy-guard): https://github.com/invergent-ai/surogate/blob/main/environments/policy-guard/policy_guard.py
