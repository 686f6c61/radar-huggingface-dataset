# YuyangZhao/Qwen3.5-4B-CraigslistBargain-Buyer-SFT

## Resumen

Qwen3.5-4B-CraigslistBargain-Buyer-SFT es un ajuste fino de parámetros completos (SFT) del modelo base Qwen/Qwen3.5-4B, desarrollado por el usuario YuyangZhao. El modelo está especializado en un único dominio: interpretar al comprador en negociaciones de precio por turnos sobre artículos anunciados en Craigslist, siguiendo el protocolo del dataset CraigslistBargain (He et al., 2018). En cada turno el modelo emite un objeto JSON con una nota privada de razonamiento, una acción (oferta, aceptación o abandono), un precio y un mensaje dirigido al vendedor.

El modelo conserva la arquitectura multimodal del base (pipeline image-text-to-text, con codificador visual intacto) y 4.659.865.088 parámetros totales en formato safetensors. Solo se entrenaron los pesos del modelo de lenguaje; el codificador de visión y la cabeza MTP se copian del base sin modificar. El checkpoint publicado corresponde al paso 182 de 273 (2 épocas), seleccionado por tener la menor pérdida en el conjunto de validación (0,767 frente a 1,442 del base).

Su relevancia es acotada pero clara: demuestra cómo un ajuste fino ligero (unas 68 minutos en 4 × L40S) sobre un modelo de 4B puede convertir un LLM generalista en un agente de negociación con salida estructurada y política de decisión aprendida de datos humanos. Es útil como referencia para investigación en negociación automática y para construir agentes conversacionales con presupuesto privado y restricciones de protocolo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen3.5-4B, pipeline image-text-to-text); solo se entrena el modelo de lenguaje |
| Parámetros totales | 4.659.865.088 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de despliegue usa `--max-model-len 16384` |
| Tipos de cuantización | no disponible (repo en safetensors; sin variantes GGUF/AWQ publicadas) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamaño del repo: 9,3 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B, un transformer multimodal con codificador visual y cabeza MTP (multi-token prediction). El ajuste fino es de parámetros completos sobre los pesos del modelo de lenguaje, manteniendo congelados el codificador visual y la cabeza MTP. El entrenamiento usó fp32 para los pesos maestros y bf16 para el cómputo, con FSDP2 sobre 4 × L40S, learning rate 1e-5 con decaimiento coseno y 5% de warmup, AdamW (0,9, 0,95), weight decay 0,01 y clipping de gradiente 1,0. Se procesaron 64 muestras por paso durante 3 épocas (273 pasos); el checkpoint publicado es el paso 182.

Los datos provienen de los splits de entrenamiento y validación de CraigslistBargain: 5.859 muestras de 2.816 diálogos sobre 818 artículos (4.994 ofertas, 819 aceptaciones, 46 abandonos) para entrenar, y 642 muestras de 317 diálogos sobre artículos de validación reservados para medir la pérdida. La conversión al protocolo del modelo fusiona turnos consecutivos del mismo lado, descarta charla previa a la primera oferta del comprador y trunca el diálogo en el primer movimiento no permitido. El presupuesto privado se muestrea de U(0,77, 1,00) × precio de listado, con un mínimo igual a la oferta o aceptación más alta del humano. Las notas privadas no existen en los datos humanos: las generó Qwen3.5-27B (máximo 80 palabras, mediana 66) a partir del prompt del comprador y del movimiento real del humano. La pérdida cubre únicamente la respuesta del asistente.

| Paso | Épocas | Pérdida en validación |
| ---: | ---: | ---: |
| 0 (base) | 0 | 1,442 |
| 45 | 0,5 | 0,839 |
| 91 | 1 | 0,793 |
| **182 (este modelo)** | **2** | **0,767** |
| 273 | 3 | 0,838 |

## Capacidades

- Negociación de precio por turnos como comprador: emite ofertas por debajo del precio actual del vendedor, acepta o abandona según el protocolo de 8 rondas.
- Salida estructurada en JSON con cuatro campos: `private_note` (máximo 120 palabras), `action` (`offer`, `accept`, `walk_away`), `price` (número o null) y `message` (máximo 80 palabras).
- Razonamiento privado explícito en `private_note` antes de decidir la acción, útil para auditar la política del agente.
- Generación de mensajes conversacionales en inglés dirigidos al vendedor, con límite de longitud.
- Capacidad multimodal heredada del base (image-text-to-text), aunque el ajuste fino solo afecta al modelo de lenguaje y el uso previsto es textual.
- Modo thinking desactivable: la model card indica ejecutar con thinking off mediante `chat_template_kwargs: {"enable_thinking": False}`.
- Compatible con endpoints OpenAI (`endpoints_compatible`) y despliegue con vLLM en modo `--language-model-only`.

## Casos de uso

- Investigación en negociación automática: permite reproducir y comparar políticas de comprador aprendidas de humanos frente a agentes basados en reglas o LLMs sin ajustar, usando la pérdida en validación como métrica de referencia.
- Simulación de contrapartes para entrenamiento: el modelo puede actuar como comprador sintético en entornos de negociación donde otro agente o un humano hace de vendedor, generando trayectorias etiquetadas con acción y precio.
- Evaluación de estrategias de puja: al exponer `private_note`, se puede analizar si el modelo razona sobre el presupuesto privado y el precio actual antes de ofertar, útil para estudiar racionalidad y coherencia.
- Prototipos de asistentes de compra con presupuesto: integrado en una aplicación de compraventa, sugiere al usuario una oferta y un mensaje listos para enviar, respetando un presupuesto máximo configurado en el system prompt.
- Generación de datos sintéticos de diálogo: produce conversaciones de regateo con estructura JSON consistente para aumentar datasets de negociación o entrenar clasificadores de intención.
- Docencia y demostraciones: sirve para ilustrar agentes con salida estructurada, presupuesto privado y protocolo de rondas en cursos de NLP aplicado o sistemas multiagente.
- Pruebas de robustez de protocolos: al truncar diálogos en movimientos no permitidos, el modelo es un banco de pruebas para validar que un entorno de negociación rechaza ofertas fuera de regla.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica reportada es la pérdida en validación (held-out loss): 1,442 en el base, 0,839 en el paso 45, 0,793 en el paso 91, 0,767 en el paso 182 (modelo publicado) y 0,838 en el paso 273.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 9,3 GB solo para pesos, más overhead de KV cache y activaciones; en la práctica, unos 12-16 GB para el contexto de 16.384 tokens indicado en el ejemplo.
- VRAM estimada en cuantización de 8 bits: alrededor de 5 GB de pesos; en 4 bits, alrededor de 3 GB (no hay variantes cuantizadas publicadas, requeriría cuantización propia).
- GPU recomendadas: L40S (usadas en el entrenamiento), A100, H100 para servicio de alta concurrencia; RTX 4090 (24 GB) y RTX 3090 (24 GB) suficientes para inferencia en bf16 con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090 y tarjetas con 16 GB o más en bf16; en 8 bits cabría en GPUs de 8-12 GB.
- Despliegue: vLLM con `--language-model-only --max-model-len 16384` (comando indicado en la model card); también es compatible con transformers y con endpoints estilo OpenAI. No se documentan opciones llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-CraigslistBargain-Buyer-SFT | 4,66 B | no disponible (ejemplo a 16.384) | Comprador en CraigslistBargain | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3.5-4B (base) | 4,66 B | no disponible | Generalista multimodal | Apache 2.0 | Hugging Face |
| Agentes de negociación basados en reglas (p. ej., implementaciones del protocolo CraigslistBargain) | no aplica | no aplica | Negociación determinista | variable | Repos de investigación |

No se dispone de datos de benchmarks que permitan comparar rendimiento entre estas alternativas; la comparación se limita a parámetros, licencia y especialización.

## Limitaciones y advertencias

- Dominio muy restringido: solo negocia como comprador en el protocolo de CraigslistBargain; fuera de ese formato o tarea su comportamiento no está validado.
- Solo inglés: la model card declara únicamente `en`; no hay evidencia de calidad en castellano ni en otros idiomas.
- Riesgo de alucinación en `private_note` y en `message`: las notas las generó otro modelo (Qwen3.5-27B) y no proceden de datos humanos, por lo que pueden contener razonamientos plausibles pero incorrectos.
- Salida JSON estricta: el modelo espera responder exactamente un objeto JSON; un parseo laxo o prompts fuera de formato pueden romper la integración.
- Límites de longitud: mensajes de hasta 80 palabras y notas de hasta 120 palabras; respuestas más largas no están garantizadas.
- Sesgos heredados: al entrenarse sobre diálogos humanos de CraigslistBargain, puede reproducir sesgos de estilo, género o precio presentes en el corpus original.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-4B debe verificarse por separado; además, el uso comercial en producción de negociación real conlleva riesgos legales y éticos no cubiertos por la licencia.
- Sin datos de benchmarks ni de latencia: no hay evidencia publicada de rendimiento en tareas estándar (MMLU, HumanEval, GSM8K) que respalde su uso fuera de la negociación.
- Repo con 0 descargas y 0 likes: ecosistema mínimo, sin garantías de mantenimiento ni soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/YuyangZhao/Qwen3.5-4B-CraigslistBargain-Buyer-SFT
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset CraigslistBargain: https://huggingface.co/datasets/stanfordnlp/craigslist_bargains
- Paper de CraigslistBargain (He et al., 2018): no disponible en la información proporcionada
