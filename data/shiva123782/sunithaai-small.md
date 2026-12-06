# shiva123782/sunithaAI-small

## Resumen

sunithaAI-small es un adaptador LoRA (PEFT) publicado por el desarrollador shiva123782 (firmado en la model card como "Riya") sobre el modelo base Qwen/Qwen2.5-0.5B-Instruct de Alibaba Cloud. Se trata de un ajuste fino de instrucciones orientado a dotar al modelo de una "persona" propia (sunithaAI) manteniendo el comportamiento conversacional del modelo original. El adaptador añade aproximadamente 4,2 millones de parámetros entrenables sobre los 494 millones del modelo base, con rango LoRA 16 y alpha 32 aplicados a los módulos de atención y MLP (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`).

El interés del modelo reside en su extrema ligereza: la model card declara un consumo de VRAM de aproximadamente 0,4 GB con cuantización 4-bit NF4 y doble cuantización, lo que permite ejecutarlo en GPU de gama baja, CPU, dispositivos edge o incluso móvil. Es un ejemplo de adaptación de subagentes ligeros para tareas de conversación con identidad controlada, más que un modelo de propósito general de alto rendimiento.

La relevancia es limitada y muy específica: no hay benchmarks publicados, el idioma declarado es únicamente inglés y el repositorio tiene un tamaño de 0,0 GB (solo pesos del adaptador). Debe evaluarse como un experimento de ajuste fino personal, no como una alternativa a modelos instruct de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) con adaptador LoRA sobre el modelo base |
| Parametros totales | 494M (modelo base) + ~4,2M (adaptador LoRA) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-0.5B-Instruct) |
| Tipos de cuantizacion | 4-bit NF4 con doble cuantizacion (BitsAndBytes); pesos del adaptador en safetensors |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); el modelo base se carga por separado |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de tipo PEFT sobre Qwen2.5-0.5B-Instruct, un transformer decoder-only de 494 millones de parámetros. El ajuste se realizó con cuantización QLoRA (4-bit NF4 con doble cuantización), rango 16 y alpha 32, aplicando adaptadores a los siete módulos lineales principales de atención y MLP. La model card no especifica el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO adicionales.

La innovación técnica declarada es únicamente la eficiencia: el adaptador pesa unos 30 MB en VRAM y mantiene una velocidad de inferencia prácticamente idéntica al modelo base (~47 frente a ~48 tokens/s en una T4, según cifras del autor). El objetivo del ajuste es la adherencia a una persona concreta ("sunithaAI Persona") frente al asistente general del modelo base. No se documentan técnicas como decodificación especulativa, atención lineal ni arquitecturas híbridas.

## Capacidades

- Generación de texto conversacional en inglés con formato de chat de Qwen (`<|im_start|>` / `<|im_end|>`).
- Ajuste de persona: responde con una identidad propia ("sunithaAI") según la model card.
- Razonamiento básico y respuesta a instrucciones heredados del modelo base Qwen2.5-0.5B-Instruct.
- Ejecución en CPU, GPU de gama baja, edge y móvil por su huella de ~0,4 GB en 4-bit.
- No se documenta soporte de tool calling, function calling ni agentes multi-paso.
- No se documenta capacidad multilingüe más allá del inglés.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito (etiquetas think).

## Casos de uso

- Asistente conversacional de identidad fija: el adaptador está entrenado para mantener una persona concreta, útil en demos, prototipos de marca o personajes virtuales donde la consistencia de identidad importa más que el conocimiento factual.
- Despliegue en dispositivos edge o móvil: con ~0,4 GB en 4-bit NF4, puede ejecutarse en CPU o GPUs integradas para asistentes offline sin conexión.
- Subagente ligero en pipelines multiagente: puede actuar como router o generador de respuestas cortas en inglés dentro de un sistema mayor, liberando modelos grandes para tareas complejas.
- Prototipado rápido de chatbots: sirve para validar flujos de conversación y formato de chat antes de invertir en modelos mayores.
- Experimentación educativa con PEFT/QLoRA: el repositorio y la model card documentan la configuración exacta (rango, alpha, módulos objetivo) para estudiar ajuste fino eficiente.
- Generación de texto corto en inglés para pruebas de interfaz: respuestas de hasta 80 tokens con latencia baja en T4, adecuado para tests de UI y carga.

## Benchmarks y rendimiento

El model-index oficial declara una lista de resultados vacía. La model card incluye una tabla comparativa del autor con métricas operativas, no de calidad:

| Metrica | Base (Qwen2.5 0.5B) | Fine-tuned (sunithaAI-small) |
|---|---|---|
| Desarrollador | Alibaba Cloud | Riya |
| Tamano del modelo | 494M params | 494M + 4,2M LoRA |
| VRAM en T4 | 0,4 GB | 0,4 GB + 30 MB LoRA |
| Velocidad de inferencia | ~48 tokens/s | ~47 tokens/s |
| Adherencia a persona | Asistente general | Persona sunithaAI |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: ~0,4 GB con cuantización 4-bit NF4 y doble cuantización, más ~30 MB del adaptador LoRA.
- GPU recomendadas: cualquier GPU con al menos ~1 GB de VRAM; el autor cita NVIDIA T4 como referencia. Funciona también en CPU.
- Cabe en cualquier GPU de consumo (RTX 3060, RTX 4060, GTX 1650, etc.) y en GPUs integradas.
- Opciones de despliegue: transformers + PEFT + BitsAndBytes (flujo documentado en la model card); el adaptador puede fusionarse con el modelo base para exportarse a GGUF y usarse con llama.cpp u Ollama, aunque este flujo no está documentado por el autor.
- Latencia y throughput: ~47 tokens/s en T4 según el autor; en CPU la velocidad será sustancialmente menor y no está cuantificada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| sunithaAI-small | 494M + 4,2M LoRA | no disponible | Apache-2.0 | Hugging Face (adaptador PEFT) | Persona ajustada, solo inglés, sin benchmarks |
| Qwen2.5-0.5B-Instruct | 494M | 32K (modelo base) | Apache-2.0 | Hugging Face | Modelo base, asistente general, multilingüe |
| Qwen2.5-1.5B-Instruct | 1,5B | 32K (modelo base) | Apache-2.0 | Hugging Face | Mayor capacidad a costa de más VRAM |
| SmolLM2-360M-Instruct | 360M | 8K (referencia pública) | Apache-2.0 | Hugging Face | Alternativa ligera de Hugging Face |

La comparativa con el modelo base es la más directa: sunithaAI-small no mejora capacidades generales, sino que especializa la persona. Frente a alternativas del mismo rango, carece de benchmarks que permitan una comparación de calidad objetiva.

## Limitaciones y advertencias

- Sin benchmarks publicados: no hay evidencia cuantitativa de mejora sobre el modelo base en ninguna tarea estándar.
- Riesgo de alucinación elevado: con 494M de parámetros, el conocimiento factual es muy limitado y propenso a errores.
- Solo inglés declarado: no apto para producción en castellano u otros idiomas sin evaluación adicional.
- Contexto no documentado en la ficha: aunque el modelo base soporta ventanas amplias, el autor no especifica la longitud efectiva tras el ajuste.
- Sesgos: no se documenta ningún análisis de sesgos; hereda los del modelo base y los del dataset de ajuste, que no se describe.
- Licencia Apache-2.0 permite uso comercial, pero el adaptador depende del modelo base Qwen2.5-0.5B-Instruct, cuya licencia también debe respetarse.
- Repositorio con 89 descargas y 0 likes: ecosistema mínimo, sin garantías de mantenimiento ni soporte.
- La model card incluye emojis y afirmaciones de marketing ("ultra-fast", "runs on any free GPU") no verificadas de forma independiente.
- No recomendado como modelo principal en producción; sí como componente auxiliar, demo o experimento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shiva123782/sunithaAI-small
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Repositorio PEFT: https://github.com/huggingface/peft
- Repositorio BitsAndBytes: https://github.com/TimDettmers/bitsandbytes
- Documentación de Qwen2.5: https://qwen.readthedocs.io/
