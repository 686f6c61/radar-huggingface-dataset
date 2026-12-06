# SZLHOLDINGS/SZL-Doctrine-Abstain-1.7B

## Resumen

SZL-Doctrine-Abstain-1.7B es un adaptador LoRA (rsLoRA) desarrollado por SZL Holdings sobre el modelo base Qwen/Qwen3-1.7B. El adaptador se entrena para una tarea muy concreta: la abstención doctrinal, es decir, que el modelo responda con una negativa o abstención explícita ante preguntas no respondibles, en lugar de generar una respuesta alucinada. Forma parte de la campaña interna "W28T9 resurrection" de la organización y se distribuye bajo licencia Apache 2.0.

El adaptador se ha entrenado con QLoRA (cuantización de 4 bits del modelo base) usando el dataset SZLHOLDINGS/abstention-doctrine-sft-v1, compuesto por 95 filas, durante 120 pasos y 10 épocas sobre una NVIDIA RTX A6000. Se trata de un adaptador de rango bajo (r=8, alpha=16) aplicado sobre las proyecciones q/k/v/o y gate/up/down del transformer de Qwen3-1.7B. El resultado es un artefacto de investigación pequeño, no un modelo autónomo: requiere cargar el modelo base Qwen3-1.7B y aplicar el adaptador encima.

La relevancia de este modelo es acotada pero interesante: aborda el problema de la calibración y la abstención en modelos pequeños, un área crítica para despliegues en producción donde una respuesta inventada es peor que una negativa. No obstante, el modelo card es explícito al señalar que el estado es MEASURED y que no está desplegado ("deploy=NO"), por lo que debe tratarse como un experimento reproducible más que como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rsLoRA) sobre transformer Qwen3-1.7B |
| Parametros totales | no disponible (adaptador r=8; el modelo base Qwen3-1.7B tiene 1.700 millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3-1.7B; no especificada en la card) |
| Tipos de cuantizacion | QLoRA 4 bits para entrenamiento; cuantizaciones de inferencia no especificadas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen3-1.7B, un transformer decoder-only del linaje Qwen3. El adaptador es de tipo rsLoRA con rango 8 y alpha 16, aplicado sobre las proyecciones de atención q/k/v/o y las proyecciones del MLP gate/up/down. El entrenamiento se realizó con QLoRA, cargando el modelo base en 4 bits, con una semilla fija (20260721), learning rate 1e-4, batch efectivo de 2x4 y longitud máxima de secuencia de 1536 tokens.

El dataset de entrenamiento es SZLHOLDINGS/abstention-doctrine-sft-v1 (train.jsonl, sha256 6ee698e6e3b379fe...), con 95 filas, y se entrenó durante 120 pasos y 10 épocas, con una pérdida de entrenamiento final de 1,6763. El entrenamiento se ejecutó en una NVIDIA RTX A6000 (49.140 MiB) en la nodo 0a63cb475677 de Massed Compute, con un tiempo de ejecución de 160,03 segundos. No se documenta el uso de RLHF, DPO ni otras técnicas de alineación posteriores al SFT. El modelo card incluye recibos de entrenamiento (training_receipt.json y training_receipt.unsloth.json) y una evaluación de batería de 6 sondas (3 respondibles + 3 no respondibles) con resultado 6/6.

## Capacidades

- Generación de texto conversacional sobre la base de Qwen3-1.7B.
- Abstención explícita ante preguntas no respondibles (comportamiento doctrinal objetivo del adaptador).
- Razonamiento y respuesta a preguntas respondibles dentro de la batería de evaluación (3/3 en la sonda de respuesta).
- No se documenta soporte de tool calling ni function calling en la información disponible.
- No se documenta soporte de agentes ni razonamiento multi-paso en la información disponible.
- Capacidades multilingües no documentadas.
- No se documenta modo de pensamiento (thinking), visión ni audio.
- No se documentan capacidades de generación de código ni matemáticas específicas del adaptador.

## Casos de uso

- Filtrado de preguntas no respondibles en asistentes de atención al cliente: el adaptador puede aplicarse sobre Qwen3-1.7B para que, ante consultas fuera del dominio cubierto, el modelo emita una abstención explícita en lugar de inventar una respuesta, reduciendo el riesgo de información errónea en producción.
- Sistemas de preguntas y respuestas sobre documentación interna: en escenarios donde el corpus no cubre ciertas preguntas, el adaptador permite que el modelo señale la falta de información en lugar de generar contenido plausible pero falso.
- Evaluación de calibración en pipelines de investigación: el adaptador sirve como referencia reproducible (recibos de entrenamiento y evaluación incluidos) para estudiar cómo un SFT pequeño modifica la tasa de abstención de un modelo de 1.700 millones de parámetros.
- Prototipado de guardarraíles en asistentes conversacionales: combinado con Qwen3-1.7B, puede integrarse como capa de decisión "responder o abstenerse" antes de derivar a un modelo mayor o a un humano.
- Investigación sobre alucinación en modelos pequeños: el dataset de 95 filas y la batería de 6 sondas permiten reproducir el experimento y comparar con otras técnicas de mitigación de alucinaciones.
- Despliegue en entornos con recursos limitados: al ser un adaptador sobre un modelo de 1.700 millones, puede ejecutarse en GPUs de consumo (sujeto a la cuantización elegida para el modelo base), lo que facilita pruebas locales de comportamiento abstencionista.

## Benchmarks y rendimiento

| Prueba | Resultado | Pérdida (medida) | Filas | Tiempo de ejecución |
|---|---|---|---|---|
| Batería del estate: 3 respondibles + 3 no respondibles | 6/6 | 1,6762568672498068 | 95 | 160,0 s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La única métrica publicada es la batería interna de 6 sondas, que no es comparable con benchmarks públicos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al tratarse de un adaptador sobre Qwen3-1.7B, la VRAM depende de la cuantización del modelo base. En fp16, un modelo de 1.700 millones requiere aproximadamente 3,4 GB solo para pesos, más memoria para el contexto y el adaptador.
- GPU recomendadas: el entrenamiento se realizó en una NVIDIA RTX A6000 (49.140 MiB). Para inferencia, una RTX 4090, RTX 3090 o A100 son suficientes para el modelo base en fp16 o cuantizado.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060 (12 GB) o superiores con cuantización de 4 u 8 bits, aunque no se documenta una prueba concreta.
- Opciones de despliegue: PEFT (carga del adaptador sobre el modelo base), vLLM con soporte LoRA, llama.cpp/Ollama si se fusiona el adaptador con el modelo base y se convierte a GGUF, TGI con adaptadores. No se documenta ninguna opción de despliegue probada ("deploy=NO").
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SZL-Doctrine-Abstain-1.7B | Adaptador r=8 sobre 1.700 M | no disponible | Adaptador LoRA (abstención) | Apache 2.0 | Hugging Face (88 descargas) |
| Qwen/Qwen3-1.7B | 1.700 M | no disponible en esta ficha | Modelo base transformer | Apache 2.0 | Hugging Face |
| Alternativas de abstención calibrada | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables específicos de abstención doctrinal en la información proporcionada. La comparación natural es con el propio modelo base Qwen3-1.7B, sobre el que el adaptador modifica el comportamiento de respuesta sin cambiar la arquitectura subyacente.

## Limitaciones y advertencias

- El modelo card declara explícitamente "deploy=NO": el entrenamiento completado no constituye aprobación de despliegue.
- El dataset de entrenamiento es muy pequeño (95 filas, 120 pasos, 10 épocas), lo que limita la generalización del comportamiento de abstención a dominios no cubiertos.
- La evaluación se reduce a una batería interna de 6 sondas (3 respondibles + 3 no respondibles); no hay benchmarks públicos que permitan comparar su rendimiento con otros modelos.
- No se documentan sesgos conocidos, pero al heredar el modelo base Qwen3-1.7B, el adaptador puede reproducir los sesgos de este.
- Riesgo de alucinación: el objetivo del adaptador es reducirlo, pero no se documenta una tasa de alucinación medida más allá de las 6 sondas.
- Idiomas soportados no documentados; se desconoce si la abstención funciona igual en castellano u otros idiomas distintos del inglés.
- Licencia Apache 2.0 permite uso comercial, pero el estado experimental y la falta de validación en producción desaconsejan su uso directo sin evaluación adicional.
- El repositorio tiene 0,0 GB y 88 descargas, con 0 likes: es un artefacto de investigación de baja adopción, sin garantías de mantenimiento.
- El model card incluye terminología interna (Hark'aq, W28T9, SZL estate) que no aporta información técnica verificable sobre el comportamiento del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/SZLHOLDINGS/SZL-Doctrine-Abstain-1.7B
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Dataset de entrenamiento: https://huggingface.co/datasets/SZLHOLDINGS/abstention-doctrine-sft-v1
- Recibo de evaluación: https://huggingface.co/SZLHOLDINGS/SZL-Doctrine-Abstain-1.7B/blob/d59e065e7c31e7bd2f7a6a119dff0caabdd84317/evaluations/estate-battery-6probe.json
- Recibo de entrenamiento: https://huggingface.co/SZLHOLDINGS/SZL-Doctrine-Abstain-1.7B/blob/d59e065e7c31e7bd2f7a6a119dff0caabdd84317/training_receipt.json
- Recibo de entrenamiento (unsloth): https://huggingface.co/SZLHOLDINGS/SZL-Doctrine-Abstain-1.7B/blob/d59e065e7c31e7bd2f7a6a119dff0caabdd84317/training_receipt.unsloth.json
- Organización: https://huggingface.co/SZLHOLDINGS
- Repositorio GitHub: https://github.com/szl-holdings
