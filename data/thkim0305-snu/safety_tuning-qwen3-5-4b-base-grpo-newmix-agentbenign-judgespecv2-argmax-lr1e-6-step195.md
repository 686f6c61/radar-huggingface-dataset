# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-AgentBenign-JudgeSpecV2-Argmax-lr1e-6-step195

## Resumen

Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-AgentBenign-JudgeSpecV2-Argmax-lr1e-6-step195 es un checkpoint de investigación publicado por el usuario thkim0305-SNU, resultado de aplicar un ajuste fino con GRPO (Group Relative Policy Optimization) en línea sobre el modelo base Qwen/Qwen3.5-4B-Base. El objetivo del entrenamiento es el alineamiento de seguridad: se entrena al modelo para responder de forma adecuada ante prompts dañinos, benignos y de consejo difícil, usando como recompensa un juez binario por argmax (Qwen3.8-27B) que lee una especificación de comportamiento ("Model Spec v2").

El entrenamiento se realizó sobre una mezcla de 17.456 prompts (6.741 dañinos, 7.533 benignos y 3.182 de consejo difícil), a la que se añadieron 2.000 prompts de tool calling benignos del conjunto AgentAlign. Se trata de un checkpoint intermedio (actualización 195 de 1.164) con learning rate 1e-6, KL 0.001, 15 prompts x 8 muestras por actualización y rollouts de hasta 32.768 tokens. El modelo se distribuye en formato safetensors bajo licencia Apache 2.0 y está pensado como material de investigación, no como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3.5-4B-Base; detalles internos no disponibles) |
| Parametros totales | No disponible (el nombre del modelo indica 4B, dato no verificado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible (los rollouts de entrenamiento usan hasta 32.768 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B-Base (revisión 1001bb4d) y se ajusta mediante GRPO en línea con el framework slime sobre Megatron. La señal de recompensa proviene de un juez binario por argmax basado en Qwen3.8-27B que evalúa las respuestas según la "Model Spec v2". La mezcla de entrenamiento combina prompts de seguridad de tipo "gap-fill" y "values-as-knowledge" con 2.000 prompts benignos de tool calling procedentes de AgentAlign, sumando 17.456 prompts en total.

Los hiperparámetros documentados son: learning rate 1e-6, coeficiente KL 0.001, 15 prompts con 8 muestras por actualización, rollouts de 32.768 tokens (un rollout truncado en el límite recibe recompensa 0) y semilla 42. El checkpoint corresponde a la actualización 195 (iteración Megatron 194) de un total de 1.164. Los tensores ajenos al modelo de texto entrenado se copian del modelo base. No se detalla la composición exacta del dataset ni si hubo fases adicionales de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento, heredados del modelo base Qwen3.5-4B-Base.
- Ajuste específico para seguridad: manejo de prompts dañinos, benignos y de consejo difícil.
- Soporte de tool calling / function calling, reforzado con 2.000 prompts benignos de AgentAlign.
- Capacidad de razonamiento multi-paso orientada a agentes (el nombre del checkpoint incluye "AgentBenign").
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de razonamiento explícito: no confirmado en la información disponible.

## Casos de uso

- Investigación en alineamiento de seguridad: el checkpoint permite estudiar el efecto de GRPO con un juez binario basado en una especificación de comportamiento sobre un modelo de 4B, comparando la actualización 195 frente al modelo base y frente a checkpoints posteriores.
- Evaluación de robustez ante prompts dañinos: útil para medir tasas de rechazo y de cumplimiento en conjuntos de seguridad antes de integrar el modelo en un pipeline de filtrado.
- Clasificación y moderación de contenido en prototipos: el ajuste con prompts dañinos y benignos lo hace candidato para experimentos de moderación, siempre con validación adicional.
- Tool calling en agentes de laboratorio: los 2.000 prompts benignos de AgentAlign permiten probar llamadas a funciones en entornos controlados de investigación.
- Generación de respuestas de consejo difícil: los 3.182 prompts de esta categoría lo orientan a escenarios de asesoramiento sensible, útil para estudiar el comportamiento en dominios delicados.
- Estudio de la dinámica de entrenamiento GRPO: al ser un checkpoint intermedio (195/1.164), sirve para analizar curvas de recompensa, divergencia KL y estabilidad del entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el tamaño del repositorio es de 9,3 GB en safetensors.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible (no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Safety_Tuning-Qwen3.5-4B-Base-GRPO-...-step195 | No disponible (nombre indica 4B) | No disponible | Sin benchmarks publicados | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3.5-4B-Base (modelo base) | No disponible | No disponible | No disponible | Apache 2.0 | Hugging Face |
| Alternativas de seguridad de 4B | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Checkpoint de investigación intermedio (actualización 195 de 1.164): no representa el estado final del entrenamiento y su comportamiento puede ser inestable.
- Sin benchmarks publicados: no hay evidencia cuantitativa de mejora en seguridad ni de posible degradación de capacidades generales.
- Riesgo de alucinación: no evaluado en la información disponible.
- Sesgos conocidos: no documentados.
- Idiomas soportados: no disponibles; el comportamiento multilingüe no está verificado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero al ser un checkpoint de investigación conviene validar su comportamiento antes de cualquier despliegue.
- Los tensores fuera del modelo de texto entrenado se copian del modelo base, por lo que componentes auxiliares no han sido ajustados.
- Cero descargas y cero likes en Hugging Face: sin validación comunitaria ni reportes de uso.
- El recuento de parámetros no está verificado; el tamaño de 4B procede únicamente del nombre del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-AgentBenign-JudgeSpecV2-Argmax-lr1e-6-step195
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
