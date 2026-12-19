# SerjTv/Kompas-4B

## Resumen

Kompas-4B es un modelo de decisión en ruso desarrollado por SerjTv sobre la base de Qwen/Qwen3.5-4B. No es una chat-model convencional: incorpora una cabeza de decisión Clef (formato de Unsloth Decision Model) que, dada una situación y entre 3 y 4 opciones de acción, selecciona una opción y devuelve la probabilidad asociada a cada alternativa. El modelo está pensado para escenarios cotidianos, laborales, financieros, técnicos, educativos y de comunicación.

El ajuste se realizó mediante QLoRA (carga en 4 bits, `lora_r=32`, `lora_alpha=16`) sobre un dataset sintético de decisión de 5800 ejemplos, con una longitud máxima de 512 tokens y 101 pasos de entrenamiento. La relevancia radica en su enfoque especializado: en lugar de competir como asistente generalista, propone una interfaz estructurada de decisión con probabilidades calibradas, lo que lo hace adecuado para sistemas de enrutamiento, recomendación o soporte a la decisión en contextos de habla rusa.

La licencia es Apache 2.0, heredada de la modelo base Qwen/Qwen3.5-4B, lo que facilita su uso comercial y su integración en producción. El autor advierte de que el modelo no es un asistente generalista y que los ejemplos médicos o de emergencia tienen carácter formativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen/Qwen3.5-4B) con cabeza de decisión Clef (Unsloth Decision Model) |
| Parametros totales | No disponible (modelo base de 4B; no se detalla el tamaño de la cabeza Clef) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (longitud máxima de entrenamiento) |
| Tipos de cuantizacion | QLoRA con `load_in_4bit=true` durante el ajuste; cuantizaciones de inferencia no disponibles |
| Idiomas soportados | Ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | `joint_head.safetensors`, `joint_head_config.json`, `joint_schema_model.py`, `unsloth_decision_config.json` |

## Arquitectura y entrenamiento

Kompas-4B parte de Qwen/Qwen3.5-4B, un transformer de 4B parámetros, y le añade una cabeza de decisión Clef en el layout de Unsloth Decision Model. El ajuste se llevó a cabo con QLoRA en 4 bits, con rango de adaptación `lora_r=32` y `lora_alpha=16`, durante 101 pasos de entrenamiento. La longitud máxima de secuencia es de 512 tokens, lo que limita las situaciones y opciones a contextos relativamente cortos.

El entrenamiento se realizó sobre un dataset sintético de decisión compuesto por 5800 ejemplos (nueva tanda). No se detalla la composición del dataset ni si hubo etapas de RLHF o DPO. La innovación principal es la interfaz de decisión: el modelo no genera texto libre, sino que puntúa las opciones propuestas y devuelve una distribución de probabilidad sobre ellas. En la partición de validación de 400 ejemplos se reportan Accuracy de 90,75% (363/400) y ECE de 0,0289, lo que indica una calibración razonable de las probabilidades.

## Capacidades

- Selección de una opción entre 3 y 4 alternativas de acción en situaciones cotidianas, laborales, financieras, técnicas, educativas y de comunicación.
- Devolución de probabilidad por cada opción propuesta, no solo la etiqueta ganadora.
- Interfaz estructurada de decisión mediante cabeza Clef, pensada para integrarse en pipelines de enrutamiento o recomendación.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el modelo está orientado a una decisión puntual.
- Capacidades multilingües: limitadas al ruso según la model card.
- Capacidades especiales: modo de pensamiento (etiquetas think) no disponible; visión y audio no disponibles.

## Casos de uso

- Enrutamiento de tickets de soporte: dado un mensaje en ruso y 3 o 4 colas posibles (facturación, técnico, comercial, devoluciones), el modelo devuelve la probabilidad de cada cola y permite asignar el ticket con umbral de confianza configurable.
- Recomendación de siguiente acción en asistentes conversacionales: ante una consulta del usuario y varias respuestas candidatas predefinidas, Kompas-4B puntúa cada opción y el sistema selecciona la de mayor probabilidad, manteniendo el control del texto final en plantillas.
- Ayuda a la decisión financiera personal: con 512 tokens de contexto, puede evaluar opciones como ahorrar, invertir o refinanciar en situaciones descritas brevemente, devolviendo probabilidades útiles como señal para un asesor humano.
- Soporte a la decisión en entornos educativos: selección entre opciones de estudio, refuerzo o repaso según el perfil del estudiante descrito en el prompt.
- Sistemas de triaje interno en empresas: elección entre escalar, resolver internamente o derivar a un especialista, con probabilidades que permiten aplicar reglas de negocio sobre el umbral de confianza.
- Evaluación comparativa de opciones en herramientas de productividad: integrado en un flujo que genera 3 o 4 alternativas (por ejemplo, planes de tarea) y usa Kompas-4B para priorizar la más adecuada según el contexto en ruso.
- Filtrado previo en pipelines de generación: usar la distribución de probabilidad como señal de confianza para decidir si se requiere revisión humana antes de ejecutar una acción.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| Accuracy | 90,75% (363/400) | Validación sintética de 400 ejemplos |
| ECE (calibración) | 0,0289 | Validación sintética de 400 ejemplos |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Las métricas reportadas corresponden únicamente a la tarea de decisión sobre el dataset sintético del autor, por lo que no son comparables con benchmarks generalistas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al partir de un modelo base de 4B, se espera que en 4 bits ronde los 3-4 GB y en FP16 en torno a 8-9 GB, aunque el autor no publica cifras.
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño del modelo base son razonables GPUs con 8-16 GB de VRAM.
- GPU de consumo: previsiblemente cabe en RTX 3060 12 GB, RTX 4070, RTX 4090 y similares en cuantización de 4 bits, aunque no está confirmado por el autor.
- Opciones de despliegue: el autor indica usar Unsloth Decision Model / Clef runner; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de modelos comparables publicados con la misma interfaz de decisión Clef y idioma ruso en la información proporcionada. Como referencia del modelo base:

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kompas-4B | Base 4B + cabeza Clef | 512 tokens | Decisión entre 3-4 opciones en ruso | Apache 2.0 | Hugging Face (SerjTv/Kompas-4B) |
| Qwen/Qwen3.5-4B | 4B | No disponible en esta ficha | Modelo base generalista | Apache 2.0 | Hugging Face |
| Alternativas de decisión en ruso | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Entrenado sobre datos sintéticos y plantillados: pueden aparecer errores ante formulaciones fuera de la distribución del dataset.
- Los ejemplos médicos y de emergencia son formativos y no sustituyen la consulta a un especialista.
- El modelo no es un asistente lingüístico de propósito general; no debe usarse como chat-model.
- Contexto máximo de 512 tokens: situaciones y opciones deben ser breves.
- Idioma limitado al ruso según la model card; el rendimiento en otros idiomas no está garantizado.
- Riesgo de alucinación: no disponible de forma explícita, pero al tratarse de un modelo de decisión sobre opciones cerradas el riesgo se traslada a una mala puntuación de las alternativas.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Requiere el runner específico de Unsloth Decision Model / Clef; no es un checkpoint estándar de transformers para generación de texto.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones de la modelo base Qwen/Qwen3.5-4B.

## Enlaces

- Hugging Face: https://huggingface.co/SerjTv/Kompas-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
