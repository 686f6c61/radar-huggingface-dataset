# SharpAir/Levante

## Resumen

Levante es un conjunto de adaptadores QLoRA publicados por el usuario SharpAir (proyecto independiente firmado como "Extra") sobre el modelo base Ministral 3 8B Instruct 2512 de Mistral AI. No es un modelo entrenado desde cero, sino un sistema de tres expertos LoRA que comparten una única copia del modelo base: uno para llamadas a funciones (tools), otro para código y otro para matemáticas. Un router ligero basado en reglas, sin dependencias ni modelo adicional, decide qué experto atiende cada petición.

El modelo aborda un problema práctico: especializar un modelo pequeño de 8B parámetros en tareas concretas sin multiplicar el coste de memoria. Cada adaptador ocupa unos 90 MB, de modo que un solo despliegue del modelo base en 4 bits sirve para los tres expertos, algo relevante para entornos con GPU de consumo. El repositorio ocupa 0,5 GB.

La relevancia actual es doble: por un lado, demuestra que es viable entrenar adaptadores útiles en GPUs gratuitas (Kaggle T4) con datos filtrados por verificación automática; por otro, la mejora más sólida se concentra en la selección de herramientas (152/200 frente a 129/200 del base), un aspecto crítico en pipelines de agentes. El proyecto está en desarrollo y no tiene afiliación con Mistral AI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Ministral 3 8B Instruct) con adaptadores LoRA; enrutado tipo mixture-of-experts a nivel de adaptador |
| Parametros totales | 8B en el modelo base; cada adaptador LoRA rank 16 (aprox. 90 MB) |
| Parametros activos | no disponible (no es un MoE nativo; los expertos son adaptadores) |
| Longitud de contexto | 4.096 tokens en entrenamiento; contexto nativo del base no disponible en la informacion |
| Tipos de cuantizacion | QLoRA 4-bit (bnb) para entrenamiento e inferencia; el adaptador se aplica sobre base en 4 bits |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptadores PEFT), libreria peft |

## Arquitectura y entrenamiento

El modelo base es Ministral 3 8B Instruct (2512), un transformer denso multimodal de Mistral AI. Sobre él se entrenaron tres adaptadores QLoRA independientes con rango 16, alpha 16, sin dropout, aplicados a las capas de atención y MLP del modelo de lenguaje (el codificador visual queda intacto). El entrenamiento usó hasta 4.096 tokens por ejemplo, una época, learning rate 2e-4 con decaimiento coseno y AdamW de 8 bits, calculando la pérdida solo sobre los tokens del asistente. Todo se ejecutó en GPUs T4 gratuitas de Kaggle.

Los datos se construyeron con filtrado por verificación: el experto de herramientas usa unas 1.500 conversaciones de Glaive function calling v2, Hermes function calling v1 y When2Call, incluyendo casos donde lo correcto es no invocar ninguna función. El experto de código parte de 509 problemas de MBPP y OpenCodeInstruct, y el de matemáticas de 952 problemas de GSM8K; en ambos casos las respuestas las generó el propio modelo base y solo se conservaron las que pasaban los tests unitarios o coincidían con la respuesta de referencia. La innovación principal no es arquitectónica sino de empaquetado: varios expertos LoRA sobre una sola copia del base, con enrutado por reglas léxicas.

## Capacidades

- Generación de texto conversacional en inglés con soporte de plantilla de chat del base.
- Llamada a funciones (function calling) y, de forma destacada, decisión de cuándo no llamar a ninguna herramienta.
- Razonamiento multi-paso orientado a agentes, usando el experto de tools como predeterminado.
- Generación de código que supera tests unitarios en problemas tipo MBPP y HumanEval.
- Resolución de problemas matemáticos de enunciado (word problems) paso a paso con respuesta final.
- Enrutado automático entre expertos mediante un router basado en reglas sin dependencias.
- Capacidad multimodal del modelo base no aprovechada: los adaptadores se entrenaron y evaluaron solo con texto.

## Casos de uso

- Agentes con herramientas: el experto de tools decide si invocar una función y con qué argumentos, lo que reduce llamadas innecesarias en orquestadores de agentes. Es su punto más fuerte medido (152/200 frente a 129/200 del base).
- Asistente de atención al cliente con function calling: puede encadenar conversaciones multi-turno de hasta 4.096 tokens y derivar a APIs internas solo cuando corresponde.
- Generación de código en pipelines de CI: el experto de coding produce soluciones que pasan tests unitarios en problemas tipo MBPP/HumanEval, útil para autocompletar parches o generar tests.
- Tutoría de matemáticas: el experto de math resuelve problemas de enunciado paso a paso, adecuado para entornos educativos con verificación humana de resultados.
- Enrutado local en estaciones de trabajo: al caber en una GPU de 16 GB en 4 bits, permite desplegar los tres expertos en local sin servicios externos.
- Prototipado de investigación: sirve como referencia para estudiar mezclas de expertos a nivel de adaptador y evaluar routers ligeros frente a enrutado aprendido.
- Automatización de soporte técnico de código: el router dirige consultas de programación al experto de coding y el resto al de tools, con un único modelo cargado en memoria.

## Benchmarks y rendimiento

Resultados del autor sobre 200 prompts retenidos por experto, decodificación greedy y base en 4 bits:

| Experto | Ministral 3 8B | Levante |
|---|---|---|
| Tools | 129 / 200 | 152 / 200 |
| Coding | 163 / 200 | 168 / 200 |
| Math | 184 / 200 | 188 / 200 |

El autor advierte que las mejoras en coding y math quedan dentro del margen que permiten distinguir 200 prompts, por lo que deben leerse como "mantiene la fortaleza del base" más que como un salto. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval completo, GSM8K completo) en la información disponible.

## Requisitos de hardware

- VRAM estimada: unos 16 GB para el base en 4 bits más los tres adaptadores (aprox. 90 MB cada uno).
- GPU recomendadas: T4 (usada en entrenamiento), RTX 4090, A100 o H100 para mayor throughput; cualquier GPU con 16 GB o más para inferencia en 4 bits.
- Cabe en GPU de consumo: sí, en tarjetas de 16 GB o superiores (RTX 4060 Ti 16 GB, RTX 4080, RTX 4090).
- Opciones de despliegue: Transformers con PEFT (documentado por el autor), vLLM o TGI si se fusionan los adaptadores, llama.cpp/Ollama solo si se convierten los pesos a GGUF (no documentado).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Levante | 8B + 3 adaptadores LoRA | 4.096 (entrenamiento) | Function calling, código, matemáticas | apache-2.0 | Hugging Face (PEFT) |
| Ministral 3 8B Instruct | 8B | no disponible | Propósito general multimodal | apache-2.0 | Hugging Face |
| Mistral 7B Instruct | 7B | 32.768 | Propósito general | apache-2.0 | Hugging Face |

La comparación con alternativas de la misma categoría (adaptadores especializados en function calling sobre modelos de 7-8B) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El modelo base es multimodal, pero los expertos se entrenaron y evaluaron solo con texto; no se debe esperar buen rendimiento en visión.
- Entrenado con hasta 4.096 tokens por ejemplo; conversaciones más largas no están probadas.
- Las respuestas de código pueden alargarse y cortarse en el límite de tokens; el autor recomienda `max_new_tokens` de 1.024 o más.
- Como modelo pequeño, puede equivocarse con seguridad; conviene verificar código y cifras críticas.
- Solo soporta inglés; no hay capacidades multilingües declaradas.
- Proyecto en desarrollo, sin afiliación con Mistral AI y con 0 descargas en el momento de la ficha; no hay garantías de mantenimiento.
- El router es léxico y basado en reglas, por lo que puede enrutar mal consultas ambiguas.
- Licencia Apache 2.0 permite uso comercial, pero debe respetarse también la licencia de los datasets de entrenamiento citados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SharpAir/Levante
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512
- Dataset Glaive function calling v2: https://huggingface.co/datasets/hiyouga/glaive-function-calling-v2-sharegpt
- Dataset Hermes function calling v1: https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1
- Dataset When2Call: https://huggingface.co/datasets/nvidia/When2Call
- Dataset MBPP: https://huggingface.co/datasets/google-research-datasets/mbpp
- Dataset OpenCodeInstruct: https://huggingface.co/datasets/nvidia/OpenCodeInstruct
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Repositorio Levante (proyecto homónimo no afiliado): https://github.com/levante-hub/levante
