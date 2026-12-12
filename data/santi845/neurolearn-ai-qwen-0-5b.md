# santi845/neurolearn-ai-qwen-0.5b

## Resumen

NeuroLearn AI es un ajuste fino mediante LoRA del modelo Qwen/Qwen2.5-0.5B-Instruct, desarrollado por el usuario santi845, orientado a la respuesta de preguntas educativas sobre programación e informática en español. El modelo parte de una arquitectura transformer decoder-only de la familia Qwen2, con 494.032.768 parámetros totales, y se distribuye en formato safetensors a través de la librería transformers.

El problema que aborda es la adaptación de un modelo base pequeño y multilingüe a un dominio concreto (tutoría técnica en castellano) mediante un entrenamiento ligero: 2200 ejemplos seleccionados del dataset firebotco/alexk_dataset, 3 épocas y un tiempo de entrenamiento registrado de 21,7 minutos. Se trata, por tanto, de un experimento de ajuste de bajo coste más que de un modelo de producción.

Su relevancia es limitada y acotada al ámbito educativo y de experimentación: demuestra un flujo completo de fine-tuning con LoRA sobre un modelo de 0,5B, con evaluación comparativa frente al base (ROUGE-L de 0,173 frente a 0,119). No obstante, el tamaño reducido del modelo, la ausencia de benchmarks de capacidad y la falta de validación técnica del código generado lo sitúan como una prueba de concepto, no como una herramienta lista para entornos críticos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2) |
| Parámetros totales | 494.032.768 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el modelo base Qwen2.5-0.5B-Instruct soporta hasta 32 768 tokens, según la documentación del modelo base) |
| Tipos de cuantización | no disponible en la información proporcionada |
| Idiomas soportados | español (declarado en la model card); el modelo base es multilingüe |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste LoRA sobre Qwen/Qwen2.5-0.5B-Instruct, un transformer decoder-only de 0,5B parámetros. El adaptador se entrenó con rango r=16, alpha=32 y dropout de 0,05, durante 3 épocas, con learning rate de 5e-05 y batch por dispositivo de 2. El entrenamiento se realizó sobre 2000 ejemplos de la partición de entrenamiento del dataset firebotco/alexk_dataset (seleccionados por streaming con semilla 42), reservando 200 ejemplos para evaluación. El tiempo registrado fue de 21,7 minutos, con una estimación orientativa de 0,025 kWh y 5,1 g de CO₂.

No se documenta en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron técnicas de RLHF o DPO. Tampoco se especifican innovaciones arquitectónicas propias: el modelo hereda la arquitectura y el tokenizador del base, y la única modificación es la inyección de los adaptadores LoRA. El dataset declara licencia MIT y campos instruction, input y output en español.

## Capacidades

- Generación de texto en español orientada a explicaciones de programación e informática.
- Explicación de conceptos técnicos, errores habituales y ejemplos de código.
- Respuesta a consultas educativas en formato instrucción-respuesta.
- Herencia de las capacidades del modelo base Qwen2.5-0.5B-Instruct, incluidas generación de código y razonamiento básico, aunque no se han validado específicamente tras el ajuste.
- Soporte de tool calling / function calling: no disponible en la información proporcionada (el base lo soporta, pero no se ha verificado en el ajuste).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: el ajuste se declara en español; el base es multilingüe, pero el fine-tuning puede haber degradado otros idiomas.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Tutoría de programación en español: el modelo puede responder preguntas sobre sintaxis, estructuras de datos y errores comunes, usando el dataset educativo como referencia de estilo y contenido.
- Explicación de fragmentos de código: dado un bloque de código, el modelo puede generar una descripción en castellano de su funcionamiento, adecuado para materiales docentes de iniciación.
- Generación de ejemplos didácticos: útil para producir ejercicios y explicaciones paso a paso en asignaturas de informática, siempre con revisión docente posterior.
- Asistente de dudas en foros o chats educativos: puede gestionar consultas técnicas de nivel básico en español, con la salvedad de que el código generado debe revisarse antes de ejecutarse.
- Prototipado rápido de asistentes técnicos: por su tamaño (0,5B) y formato safetensors, sirve para validar pipelines de fine-tuning y despliegue en entornos de bajo recursos.
- Investigación sobre ajuste LoRA: el modelo y su configuración (r=16, alpha=32, 3 épocas) constituyen un caso reproducible para estudiar el efecto del fine-tuning en modelos pequeños.
- Apoyo a la documentación interna: puede redactar borradores de explicaciones técnicas en español a partir de fragmentos de código o notas, sujeto a revisión humana.

## Benchmarks y rendimiento

| Modelo | ROUGE-L medio |
|---|---:|
| Base (zero-shot) | 0,119 |
| NeuroLearn AI (LoRA) | 0,173 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El propio autor advierte que ROUGE-L mide solapamiento textual y no equivale a corrección técnica.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 494 millones de parámetros, en fp16 requiere aproximadamente 1 GB de VRAM; en cuantización de 8 bits, alrededor de 0,5 GB; en 4 bits, menos de 0,5 GB (estimaciones orientativas, no confirmadas en la información disponible).
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM es suficiente; RTX 3060, RTX 4060, RTX 4090 o superiores no presentan problemas. Para entrenamiento LoRA, una GPU con 8-16 GB es holgada.
- Cabe en GPU consumer: sí, en prácticamente todas las GPU dedicadas modernas e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: transformers (librería declarada), y por compatibilidad con el base Qwen2, cabría esperar soporte en llama.cpp, Ollama, vLLM y TGI, aunque no se confirma en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---:|---|---|---|
| NeuroLearn AI (este modelo) | 494 M | no disponible | no disponible | Hugging Face |
| Qwen/Qwen2.5-0.5B-Instruct | 494 M | 32 768 tokens (según documentación del base) | Apache 2.0 (según el base) | Hugging Face |
| Qwen/Qwen2.5-1.5B-Instruct | 1,5 B | 32 768 tokens | Apache 2.0 | Hugging Face |
| TinyLlama-1.1B-Chat | 1,1 B | 2048 tokens | Apache 2.0 | Hugging Face |

La comparación con el modelo base es la más directa: NeuroLearn AI añade un ajuste de dominio en español con un coste de entrenamiento mínimo, pero hereda las limitaciones de capacidad de un modelo de 0,5B. Frente a alternativas de mayor tamaño como Qwen2.5-1.5B o TinyLlama, el modelo pierde capacidad general pero gana especialización en el dominio educativo en español. No se dispone de datos de rendimiento comparativo más allá del ROUGE-L frente al base.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al entrenarse sobre un dataset concreto, puede reflejar los sesgos de ese corpus.
- Riesgo de alucinación: alto, inherente a un modelo de 0,5B; el autor advierte explícitamente de que puede generar código incorrecto, inseguro o desactualizado.
- Limitaciones de contexto o idioma: el ajuste se declara solo en español; el rendimiento en otros idiomas no está validado y puede haberse degradado respecto al base. La longitud de contexto efectiva tras el ajuste no se especifica.
- Restricciones de licencia: la licencia no está disponible en la información proporcionada, lo que impide confirmar si se permite uso comercial. El dataset de entrenamiento declara licencia MIT, pero la del modelo ajustado no se indica.
- Caveats para producción: no validado para decisiones críticas, ciberseguridad ofensiva ni entornos de producción; requiere revisión humana del código y de las explicaciones. El dataset no garantiza cobertura equilibrada de todos los lenguajes, niveles o áreas de informática.
- El modelo tiene solo 47 descargas y 0 likes, sin validación externa conocida.

## Enlaces

- Hugging Face: https://huggingface.co/santi845/neurolearn-ai-qwen-0.5b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset: https://huggingface.co/datasets/firebotco/alexk_dataset
