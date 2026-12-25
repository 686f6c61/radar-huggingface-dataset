# nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16

## Resumen

NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16 es un modelo de lenguaje de 4.116.202.816 parámetros (aproximadamente 4B) desarrollado por NVIDIA Labs dentro de su línea Nemotron. Su rasgo diferencial es que no es un transformer convencional: emplea una arquitectura híbrida de *gated delta product* (GDP) con atención y recurrencia latente elástica («looped language model»), de modo que un bloque compartido de 24 capas se aplica k veces (k de 1 a 4) en cada petición. Esto permite escalar el cómputo de inferencia por token sin añadir parámetros, ajustando el presupuesto de cómputo por solicitud con un único checkpoint.

El modelo está pensado para razonamiento de propósito general con huella pequeña (contexto de hasta 256K tokens, solo inglés, precisión BF16) y se publica bajo la licencia OpenMDW 1.1, con uso comercial permitido. Resulta relevante para desarrolladores porque combina tres ideas poco habituales en modelos de 4B: inferencia de cómputo elástico, decodificación autoespeculativa (el mismo checkpoint genera borradores con 1 loop y los verifica con más loops) y caché KV solo de la última iteración, que mantiene la memoria de atención constante independientemente del número de loops.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida de gated delta product (GDP) y atención, con bloque recurrente compartido (looped) y recurrencia latente elástica: bloque de entrada de 14 capas, bloque compartido de 24 capas ejecutado k veces (k=1..4), bloque de salida de 14 capas y LM head |
| Parametros totales | 4.116.202.816 (4B) |
| Parametros activos | No aplica: no es un modelo MoE. El número de capas aplicadas varía con k (loops), no los parámetros activos por token |
| Longitud de contexto | Hasta 256K tokens |
| Tipos de cuantizacion | BF16 (este repositorio); el autor indica disponibilidad del modelo en BF16, NVFP4 y GGUF en otros repositorios |
| Idiomas soportados | Inglés (en) |
| Licencia | OpenMDW License Agreement, versión 1.1 (openmdw-1.1) |
| Formato de pesos | safetensors (librería transformers, PyTorch); el repositorio ocupa 8,3 GB |

## Arquitectura y entrenamiento

Dory2.0-4B es un modelo de lenguaje recurrente con bloques: embeddings de token, un bloque de entrada de 14 capas, un bloque compartido de 24 capas que se ejecuta k veces (k elegible entre 1 y 4 por petición), un bloque de salida de 14 capas y la cabeza de lenguaje. En cada loop el modelo suma de nuevo la salida del bloque de entrada (h^in) y recibe un condicionamiento de loop c_i que codifica la posición del loop y el presupuesto total de loops. La arquitectura combina capas de gated delta product con capas de atención, y el entrenamiento emplea recurrencia latente elástica (Elastic Latent Recurrence), que permite que el mismo checkpoint funcione con distintos presupuestos de cómputo sin reentrenar ni cambiar de modelo.

Los conjuntos de datos declarados en el Hub son nvidia/nemotron-pre-training-datasets y nvidia/nemotron-post-training-v3. El número exacto de tokens de entrenamiento, la composición del dataset y si hubo RLHF o DPO no están disponibles en la información proporcionada (la model card incluye marcadores «TODO» para las fechas de corte de los datos de preentrenamiento y postentrenamiento). Como innovaciones técnicas destacables, el modelo soporta decodificación autoespeculativa (1 loop para borrador, más loops para verificación, sin modelo borrador separado) y caché KV de último loop, que mantiene el footprint de memoria de atención en el de una sola iteración sea cual sea k.

## Capacidades

- Generación de texto y razonamiento de propósito general en inglés, con modo de razonamiento que consume cómputo en espacio latente (más loops) en lugar de alargar la salida.
- Razonamiento matemático y de competición (evaluado en AIME25, AIME26 e IMO-AnswerBench, entre otros).
- Ingeniería de software y tareas agénticas de programación (SWE-bench Verified, τ³-Banking, GDPval).
- Razonamiento multiturno y de contexto largo, hasta 256K tokens.
- Inferencia de cómputo ajustable por petición: k=1 a k=4 loops sobre el mismo checkpoint.
- Decodificación autoespeculativa nativa para acelerar la generación.
- Caché KV de último loop para contener la memoria de atención.
- Capacidades conversacionales (tag `conversational`).
- No hay información disponible sobre soporte de tool calling, function calling, agentes multi-paso, visión, audio u otras modalidades.

## Casos de uso

- Razonamiento matemático asistido en producción educativa o de análisis: con k=4 el modelo eleva AIME25 de 74,8 (k=1) a 94,6, por lo que puede resolver problemas de competición en una GPU consumer sin depender de un modelo mucho mayor.
- Agentes de ingeniería de software: SWE-bench Verified pasa de 47,1 con k=1 a 65,5 con k=4, lo que permite usar el modelo como componente de resolución de incidencias y parcheo de código dentro de un pipeline agéntico.
- Enrutamiento dinámico de cómputo en una plataforma de inferencia: peticiones fáciles se atienden con k=1 y consultas complejas con k=2–4, equilibrando coste y precisión con un único modelo desplegado.
- Atención al cliente o asistentes conversacionales con documentos extensos: la ventana de 256K tokens permite incluir manuales o historiales largos sin troceado agresivo, y la caché KV de último loop evita que la memoria crezca al subir k.
- Evaluación de tareas agénticas de banca y trabajo de conocimiento: los resultados en τ³-Banking y GDPval (Elo 651 con k=1; el resto de la tabla no está completa en la información proporcionada) lo sitúan como candidato para prototipos de agentes transaccionales.
- Despliegue en hardware modesto: 4B parámetros en BF16 (8,3 GB de repo) cabe en GPUs consumer de 16–24 GB, y las variantes NVFP4 y GGUF permiten bajar requisitos de memoria para edge o portátiles.
- Aceleración de latencia con autoespeculación: usar 1 loop como borrador y verificar con 2–4 loops reduce el coste de decodificación sin necesitar un modelo borrador adicional.

## Benchmarks y rendimiento

Datos parciales publicados en la model card (el resto de la tabla de benchmarks no está disponible en la información proporcionada):

| Benchmark | Dory2.0-4B K=1 | K=2 | K=3 | K=4 | Qwen3.5 4B | Qwen3.5 9B | Gemma4 12B | Gemma4 26B-A4B | Qwen3.6 35B-A3B |
|---|---|---|---|---|---|---|---|---|---|
| AIME25 | 74,8 | no disponible | no disponible | 94,6 | no disponible | no disponible | no disponible | no disponible | no disponible |
| SWE-bench Verified | 47,1 | no disponible | no disponible | 65,5 | no disponible | no disponible | no disponible | no disponible | no disponible |
| GDPval (Elo, trabajo de conocimiento) | 651 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card afirma que con k=4 el modelo obtiene la puntuación más alta entre los modelos comparados en τ³-Banking, AIME25, AIME26, IMO-AnswerBench y AA-LCR, pero las cifras concretas de esas comparaciones no están disponibles en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: alrededor de 8–9 GB solo de pesos (4.116.202.816 parámetros a 2 bytes por parámetro, más buffers y activaciones); el tamaño del repositorio es de 8,3 GB.
- GPU consumer: cabe en tarjetas de 16 GB o más en BF16 (por ejemplo, RTX 4080/4090/5080/5090); las variantes NVFP4 y GGUF permiten ajustarlo a GPUs con menos VRAM.
- GPU de centro de datos recomendadas: NVIDIA A100, H100, H200 o B200, aunque el modelo no las requiere para inferencia básica.
- Opciones de despliegue: transformers (librería declarada), GGUF (disponible para llama.cpp/Ollama), NVFP4 para TensorRT-LLM en GPUs Blackwell; no hay información disponible sobre soporte verificado en vLLM o TGI en la información proporcionada.
- Latencia y throughput: no disponibles; la model card indica que la autoespeculación acelera la decodificación y que k=2 reduce el coste por tarea resuelta frente a k=1 en la mayoría de benchmarks, pero no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento relevante | Disponibilidad |
|---|---|---|---|---|---|
| NVIDIA-Nemotron-Labs-Dory2.0-4B | 4B (no MoE, k=1..4 loops) | 256K | OpenMDW 1.1 | AIME25 74,8–94,6; SWE-bench Verified 47,1–65,5; GDPval Elo 651 (k=1) | Hugging Face, BF16/NVFP4/GGUF |
| Qwen3.5 4B | 4B | no disponible | no disponible | no disponible en la información proporcionada | modelo de referencia citado por el autor |
| Qwen3.5 9B | 9B | no disponible | no disponible | no disponible en la información proporcionada | modelo de referencia citado por el autor |
| Gemma4 12B | 12B | no disponible | no disponible | no disponible en la información proporcionada | modelo de referencia citado por el autor |
| Gemma4 26B-A4B | 26B (MoE, ~4B activos) | no disponible | no disponible | no disponible en la información proporcionada | modelo de referencia citado por el autor |
| Qwen3.6 35B-A3B | 35B (MoE, ~3B activos) | no disponible | no disponible | no disponible en la información proporcionada | modelo de referencia citado por el autor |

## Limitaciones y advertencias

- Solo soporta inglés: no hay capacidades multilingües declaradas, lo que limita su uso en productos en castellano sin un modelo adicional.
- Riesgo de alucinación: es un modelo de lenguaje de 4B; la model card no documenta tasas de alucinación ni mitigaciones específicas.
- Sesgos conocidos: no hay información disponible sobre evaluación de sesgos o seguridad en la documentación proporcionada.
- Las fechas de corte de los datos de preentrenamiento y postentrenamiento aparecen como «TODO» en la model card, por lo que se desconoce la actualidad real del conocimiento del modelo.
- Licencia: OpenMDW 1.1 permite uso comercial, pero conviene revisar sus términos completos antes de redistribuir el modelo o sus derivados.
- El rendimiento depende fuertemente de k: las mejoras en AIME25 y SWE-bench Verified exigen k=4, con el coste de cómputo asociado; k=1 da resultados mucho menores.
- No hay información disponible sobre soporte verificado de tool calling, function calling, agentes multi-paso ni marcos de despliegue como vLLM o TGI.
- La tabla de benchmarks publicada por el autor está incompleta en la información proporcionada, de modo que no se puede verificar la comparación completa con los modelos de referencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Blog del autor: https://research.nvidia.com/labs/nemotron/dory2.0/
- Paper: https://arxiv.org/abs/2610.12582
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Texto de la licencia OpenMDW 1.1: https://raw.githubusercontent.com/OpenMDW/OpenMDW/refs/heads/main/1.1/LICENSE.OpenMDW-1.1
- Página de desarrolladores Nemotron: https://developer.nvidia.com/nemotron
- Discord de NVIDIA AI Developer: https://discord.gg/9xpKQtVvrk
- Dataset de preentrenamiento: https://huggingface.co/datasets/nvidia/nemotron-pre-training-datasets
- Dataset de postentrenamiento: https://huggingface.co/datasets/nvidia/nemotron-post-training-v3
