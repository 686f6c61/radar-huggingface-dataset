# perfect7614/qwen3.5-9b-textonly-sys1

## Resumen

Qwen3.5-9b-textonly-sys1 es una conversión text-only del modelo multimodal Qwen/Qwen3.5-9B, publicada por el usuario perfect7614 como entrada a un desafío de extracción de "System One". El autor ha eliminado el codificador de visión y la cabeza de predicción multi-token del checkpoint original, y ha remapeado las claves de los pesos del modelo de lenguaje a la clase `Qwen3_5ForCausalLM`, de forma que el resultado carga directamente en vLLM sin necesidad de `trust_remote_code`.

El checkpoint conserva íntegros los pesos del modelo de lenguaje y de la cabeza LM; no se ha aplicado entrenamiento adicional, por lo que se trata de una cirugía de pesos y no de un fine-tuning. Con 8.953.803.264 parámetros (aproximadamente 9 mil millones) y un repositorio de 17,9 GB en safetensors, el modelo está pensado para despliegues de generación de texto y conversación donde no se necesita la parte visual.

Su relevancia práctica es doble: por un lado, ofrece una variante más ligera y compatible con el stack estándar de inferencia (vLLM, API de chat-completions); por otro, sirve como demostración técnica de cómo extraer el submodelo de lenguaje de un modelo multimodal sin perder calidad en la rama textual. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForCausalLM (transformer decoder-only, derivado de Qwen3.5-9B) |
| Parámetros totales | 8.953.803.264 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en safetensors; compatible con cuantización posterior vía herramientas estándar) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen3.5, concretamente la variante de 9B. El checkpoint original Qwen/Qwen3.5-9B es multimodal (incluye codificador de visión y una cabeza de predicción multi-token); esta conversión elimina ambos componentes y reasigna las claves de los pesos del modelo de lenguaje y de la cabeza LM a la clase `Qwen3_5ForCausalLM`. No se ha realizado entrenamiento adicional: los pesos del lenguaje son idénticos a los del modelo base.

La innovación técnica principal es de ingeniería de despliegue: el checkpoint resultante carga en vLLM (probado en v0.35.0) sin `trust_remote_code`, lo que simplifica la integración en producción. La plantilla de chat por defecto genera salida sin modo thinking; para reactivar el comportamiento original del modelo base se pasa `enable_thinking: true`, y para forzar salida JSON directa se usa `chat_template_kwargs={"enable_thinking": false}`. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y conversación multi-turno mediante la API estándar de chat-completions.
- Modo thinking opcional: la plantilla por defecto desactiva el razonamiento extendido, pero puede reactivarse con `enable_thinking: true`.
- Salida directa en JSON cuando se desactiva el modo thinking, útil para integraciones estructuradas.
- Compatibilidad nativa con vLLM (v0.35.0 probado) sin `trust_remote_code`.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Visión y audio: no soportados (el codificador de visión fue eliminado en esta conversión).

## Casos de uso

- Despliegue en vLLM para servicios de chat: el checkpoint carga sin `trust_remote_code` en vLLM v0.35.0, lo que reduce la fricción de integración en clústeres con versiones estándar del motor de inferencia.
- Generación de JSON estructurado: con `enable_thinking: false` la plantilla produce salida directa en JSON, adecuada para pipelines que necesitan respuestas parseables sin post-procesado del razonamiento.
- Sustitución de un modelo multimodal por uno text-only: en aplicaciones donde la rama de visión no se usa, este checkpoint evita cargar el codificador visual y reduce el consumo de memoria y el tiempo de arranque.
- Prototipado de asistentes conversacionales: la API de chat-completions estándar permite integrarlo en frameworks de agentes y orquestadores sin adaptadores personalizados.
- Evaluación comparativa de la rama textual de Qwen3.5-9B: al conservar los pesos del lenguaje intactos, sirve para aislar el rendimiento del submodelo de texto frente al modelo multimodal completo.
- Base para fine-tuning posterior: al estar en safetensors y con licencia Apache 2.0, puede servir como punto de partida para ajustes específicos de dominio sin las restricciones de un checkpoint multimodal.
- Investigación sobre extracción de submodelos: el repositorio documenta el procedimiento de remapeo de claves, útil como referencia para convertir otros modelos multimodales a variantes text-only.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa, un modelo de ~9B parámetros en FP16 requiere aproximadamente 18 GB de VRAM solo para pesos, más overhead de KV cache; en cuantización de 8 bits rondaría los 9-10 GB y en 4 bits unos 5-6 GB, aunque estas cifras no están confirmadas por el autor.
- GPU recomendadas: no disponibles en la información proporcionada. Por tamaño, cabría esperar compatibilidad con A100, H100 y GPUs consumer de gama alta, pero no se confirma.
- ¿Cabe en GPU consumer?: no confirmado. El tamaño del repositorio (17,9 GB) sugiere que en FP16 no cabría en GPUs con menos de 24 GB; con cuantización podría ser viable en tarjetas de 12-16 GB, sin datos oficiales.
- Opciones de despliegue: vLLM (v0.35.0 probado, sin `trust_remote_code`). Otras opciones como llama.cpp, Ollama o TGI no están confirmadas en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| perfect7614/qwen3.5-9b-textonly-sys1 | 8.953.803.264 | no disponible | Apache 2.0 | Hugging Face | Text-only, sin entrenamiento adicional, carga en vLLM sin `trust_remote_code` |
| Qwen/Qwen3.5-9B (base) | no disponible | no disponible | no disponible | Hugging Face | Multimodal; incluye codificador de visión y cabeza de predicción multi-token |
| Alternativas de ~9B text-only | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de modelos comparables en la información proporcionada |

La comparación con otras alternativas de la misma categoría no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Es una conversión de pesos sin entrenamiento adicional: hereda todos los sesgos y limitaciones del modelo base Qwen3.5-9B, que no se detallan en la información disponible.
- Riesgo de alucinación: no cuantificado en la información proporcionada; al ser un modelo de lenguaje generativo, el riesgo existe y debe mitigarse con validación en producción.
- Pérdida de capacidades multimodales: el codificador de visión y la cabeza de predicción multi-token fueron eliminados, por lo que no puede procesar imágenes ni realizar predicción multi-token.
- Idiomas soportados no documentados: no se puede confirmar el rendimiento multilingüe sin evaluación propia.
- Longitud de contexto no documentada: no se puede planificar el dimensionamiento de KV cache ni el truncado sin consultar la configuración del modelo base.
- Compatibilidad de despliegue limitada a lo probado: solo se confirma vLLM v0.35.0; otros motores (llama.cpp, Ollama, TGI) no están verificados.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso en producción ni de validación comunitaria.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-9B, ya que la información disponible no detalla su licencia original.

## Enlaces

- Hugging Face: https://huggingface.co/perfect7614/qwen3.5-9b-textonly-sys1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
