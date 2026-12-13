# TalalCoder/Wasl-0.5B

## Resumen

Wasl-0.5B (وصل) es un modelo de lenguaje compacto y bilingüe urdu-inglés desarrollado por Muhammad Talal Majeed y Saad Khan en el marco del proyecto de la asignatura CS-417 Large Language Models de NUST SEECS. Se construye a partir de Qwen/Qwen2.5-0.5B mediante un proceso en dos etapas: un preentrenamiento continuado con LoRA (r = 64, fusionado) sobre 10,24 millones de tokens de un corpus en urdu con un 25 % de buffer de repetición en inglés procedente de FineWeb, seguido de un ajuste supervisado en formato ChatML sobre 71.531 pares de instrucciones en urdu e inglés.

El modelo aborda un problema concreto: la escasez de asistentes conversacionales ligeros que funcionen razonablemente en urdu. Los resultados publicados muestran una mejora sustancial frente a su base y frente a Qwen2.5-0.5B-Instruct en perplejidad en urdu (6,47 frente a 13,36 y 14,30), en la métrica chrF de traducción (47,7 frente a 1,7 y 10,4) y en la tasa de respuestas en el idioma correcto (60/60 frente a 28/60 y 46/60).

Con 494.032.768 parámetros y una ventana de contexto heredada de la familia Qwen2.5, el modelo está pensado para despliegue en dispositivos de recursos limitados, incluidos teléfonos, gracias a la disponibilidad de pesos en formato GGUF. Su licencia Apache 2.0 facilita la integración comercial y la experimentación académica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2, derivado de Qwen2.5-0.5B) |
| Parametros totales | 494.032.768 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen2.5-0.5B) |
| Tipos de cuantizacion | GGUF disponible en TalalCoder/Wasl-0.5B-GGUF (niveles concretos no especificados) |
| Idiomas soportados | Urdu (ur) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) y GGUF (llama.cpp) |

## Arquitectura y entrenamiento

Wasl-0.5B es un transformer decoder-only denso de 0,5 mil millones de parámetros, inicializado desde Qwen/Qwen2.5-0.5B. El entrenamiento se divide en dos fases. La primera es un preentrenamiento continuado con LoRA de rango 64 que posteriormente se fusiona en los pesos base, realizado sobre 10,24 millones de tokens del corpus en urdu del proyecto (Assignment 1) mezclado con un 25 % de buffer de repetición en inglés extraído de FineWeb. Esta fase produce el checkpoint intermedio TalalCoder/Wasl-0.5B-CPT y busca reforzar la competencia en urdu sin degradar en exceso el inglés.

La segunda fase es un ajuste supervisado en formato ChatML sobre 71.531 pares de instrucciones en urdu e inglés, con datos de urdu-instruct, Aya y alpaca-cleaned. El cálculo de la pérdida se restringe únicamente al turno del asistente, y se aplica una reparación posterior del embedding del token de parada `<|im_end|>` para asegurar terminaciones correctas de turno. La plantilla de chat incorpora automáticamente el system prompt "You are Wasl, a helpful assistant.". No se menciona en la información disponible el uso de RLHF, DPO ni técnicas de decodificación especulativa.

## Capacidades

- Generación de texto conversacional bilingüe en urdu e inglés con formato ChatML.
- Traducción entre urdu e inglés, con un salto notable en chrF (47,7) frente a los modelos de referencia.
- Resumen de texto en una frase, según los formatos de prompt empleados en el entrenamiento.
- Respuesta a preguntas de conocimiento general, con limitaciones severas por el tamaño del modelo.
- Seguimiento de instrucciones de un solo turno, con prompts formulados de forma similar a los datos de entrenamiento.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- No se documenta modo de razonamiento explícito, visión ni audio.
- No se documenta capacidad multilingüe más allá del par urdu-inglés.

## Casos de uso

- Traducción urdu-inglés en aplicaciones de mensajería: el modelo traduce frases y párrafos con prompts del tipo "Translate into Urdu: ..." o su equivalente en urdu, aprovechando el chrF de 47,7 obtenido en la evaluación del proyecto.
- Asistente conversacional ligero para hablantes de urdu en entornos con recursos limitados: su tamaño de 0,5B y la disponibilidad de GGUF permiten ejecutarlo en teléfonos y dispositivos de borde, ofreciendo respuestas en urdu con una tasa de idioma correcto de 60/60 en las pruebas del autor.
- Resumen de documentos cortos: con prompts como "Summarize in one sentence: ...", puede condensar notas, correos o fragmentos de texto en una sola frase, útil en herramientas de productividad sencillas.
- Generación de respuestas de atención al cliente de primer nivel en urdu: para consultas frecuentes y de baja complejidad, donde el coste de inferencia es crítico y no se requiere conocimiento factual profundo.
- Prototipado académico y experimentación con preentrenamiento continuado: sirve como caso de referencia reproducible (CPT con LoRA más SFT en ChatML) para cursos y proyectos de investigación sobre adaptación lingüística de modelos pequeños.
- Filtrado y preprocesamiento de corpus en urdu: puede emplearse para tareas auxiliares de normalización, parafraseo o generación de pares de entrenamiento en pipelines de datos, dado su bajo coste computacional.
- Demostraciones educativas de ajuste fino: la disponibilidad de checkpoints intermedios (Wasl-0.5B-CPT) y de la receta completa facilita su uso como material didáctico en asignaturas de modelos de lenguaje.

## Benchmarks y rendimiento

Resultados publicados en la model card. La perplejidad se calcula sobre 262.144 tokens de test retenidos por idioma. El juez es Claude Sonnet 5.5, ciego a los nombres de los modelos, evaluando 60 prompts escritos por el proyecto (QA, resumen y traducción en cada idioma) con decodificación greedy.

| Modelo | PPL urdu (test) | PPL ingles (test) | Juez global /10 | Idioma correcto | chrF (traduccion) |
|---|---:|---:|---:|---:|---:|
| Qwen2.5-0.5B (base) | 13,36 | 20,05 | 1,88 | 28/60 | 1,7 |
| Qwen2.5-0.5B-Instruct | 14,30 | 21,38 | 2,45 | 46/60 | 10,4 |
| Wasl-0.5B | 6,47 | 21,00 | 3,37 | 60/60 | 47,7 |

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 1 GB para los pesos (494M parámetros), más overhead de activaciones y caché KV.
- En cuantización GGUF de 4 bits, el modelo ocupa del orden de 300-400 MB, lo que permite ejecución en dispositivos móviles y en GPUs integradas.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) ejecuta el modelo con holgura; también es viable en CPU.
- Cabe en GPUs consumer de gama baja e incluso en placas con poca memoria; no requiere A100 ni H100.
- Opciones de despliegue: transformers (safetensors), llama.cpp y entornos compatibles con GGUF (Ollama, LM Studio, entre otros). No se documenta soporte específico para vLLM ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PPL urdu | chrF trad. | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| Wasl-0.5B | 494M | No disponible | 6,47 | 47,7 | Apache 2.0 | safetensors y GGUF en HF |
| Qwen2.5-0.5B (base) | 494M | No disponible | 13,36 | 1,7 | Apache 2.0 | HF |
| Qwen2.5-0.5B-Instruct | 494M | No disponible | 14,30 | 10,4 | Apache 2.0 | HF |

La comparativa se limita a los modelos incluidos en la evaluación del autor. No se dispone de datos de otros asistentes bilingües urdu-inglés de tamaño comparable en la información proporcionada.

## Limitaciones y advertencias

- Conocimiento del mundo muy limitado por su tamaño de 0,5B: el autor indica que a menudo afirma hechos incorrectos, especialmente ante preguntas abiertas en urdu (el juez marcó 29 de 60 respuestas como alucinadas).
- Entrenado únicamente con turnos simples: no sigue bien conversaciones multi-turno.
- No debe usarse para asesoramiento médico, legal ni financiero.
- El soporte lingüístico se restringe a urdu e inglés; no se documentan otros idiomas.
- La evaluación se basa en 60 prompts escritos por el propio proyecto y en un juez automático, por lo que los resultados deben interpretarse con cautela y no sustituyen a una evaluación independiente.
- Licencia Apache 2.0: permite uso comercial, pero el usuario debe asumir la responsabilidad sobre sesgos y errores del modelo.
- No se documentan mecanismos de mitigación de sesgos ni de seguridad en la información disponible.
- El rendimiento depende de formular los prompts de manera similar a los datos de entrenamiento; formulaciones atípicas pueden degradar la calidad de la respuesta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TalalCoder/Wasl-0.5B
- Checkpoint intermedio de preentrenamiento continuado: https://huggingface.co/TalalCoder/Wasl-0.5B-CPT
- Pesos GGUF para llama.cpp y telefonos: https://huggingface.co/TalalCoder/Wasl-0.5B-GGUF
- Demo en vivo (Space): https://huggingface.co/spaces/TalalCoder/Wasl-0.5B-demo
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
