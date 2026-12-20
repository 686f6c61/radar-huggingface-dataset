# ReintAI/cotype-nano-1.5b-ternary

## Resumen

Cotype Nano 1.5B Ternary es una version cuantizada y reentrenada del modelo Cotype Nano 1.5B de MTS AI, una arquitectura Qwen2.5 de 1.540 millones de parametros y 28 capas. El autor del repositorio, ReintAI, ha convertido los pesos a un formato ternario/cuaternario (Q2_0, 4 estados, 2,25 bits por peso en las matrices lineales y 4 bits en los embeddings) y ha aplicado entrenamiento con cuantizacion consciente (QAT) para recuperar calidad.

El objetivo declarado es reducir drasticamente el tamano del modelo sin degradar la coherencia de las respuestas. El resultado es un fichero GGUF de unos 483 MiB, 6,1 veces menor que la version FP16, con una velocidad de generacion 1,69 veces superior en llama.cpp. El precio a pagar es una perdida de conocimiento: segun el propio autor, la version ternaria conserva aproximadamente dos tercios del conocimiento de la version FP16.

El modelo es relevante para escenarios de despliegue en hardware muy limitado, donde el ahorro de memoria y el aumento de throughput compensan la perdida de cobertura de conocimiento. No obstante, la informacion publicada es escasa y en gran parte en ruso, lo que limita la evaluacion independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen2.5, 28 capas |
| Parametros totales | 1.543.714.304 (1,54 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_0 ternario/cuaternario (4 estados), 2,25 bits/peso en matrices lineales, 4 bits en embeddings |
| Idiomas soportados | no disponible (la model card incluye evaluaciones en ruso e ingles) |
| Licencia | no disponible |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La arquitectura base es un transformer Qwen2.5 de 1,54 mil millones de parametros con 28 capas. Los 196 modulos de matriz lineal del modelo han sido convertidos a cuatro estados de peso (aproximadamente 2,25 bits por peso), mientras que los embeddings se mantienen a 4 bits. Tras la cuantizacion se aplico entrenamiento con cuantizacion consciente (QAT) sobre un flujo de datos propio del autor para recuperar calidad.

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. Tampoco se detalla el esquema exacto de cuantizacion mas alla de la descripcion de "cuatro estados" y "Q2_0". El autor menciona planes de escribir kernels propios y un fork de llama.cpp para acelerar aun mas la inferencia, pero no hay resultados publicados de ese trabajo.

## Capacidades

- Generacion de texto conversacional en ruso e ingles (la model card incluye evaluaciones de perplejidad en ambos idiomas).
- Razonamiento y respuesta a preguntas de opcion multiple, aunque con una retencion estimada de dos tercios del conocimiento de la version FP16.
- Ejecucion local mediante llama.cpp y llama-server, con soporte de offload completo a GPU (`-ngl 99`).
- Compatibilidad con endpoints (tag `endpoints_compatible` en el Hub).
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Despliegue en dispositivos con memoria muy limitada: el fichero GGUF de 483 MiB permite ejecutar el modelo en GPUs de gama baja o incluso en CPU, algo inviable con la version FP16 de 2,95 GiB.
- Generacion de texto conversacional en tiempo real: la velocidad de 351,8 tokens/s en una CMP 170HX (64 GB) lo hace adecuado para asistentes interactivos donde la latencia importa mas que la cobertura enciclopedica.
- Prototipado rapido de aplicaciones de chat: el tamano reducido permite cargar y descargar el modelo repetidamente en entornos de desarrollo sin saturar la memoria.
- Inferencia en entornos con restricciones de ancho de banda o almacenamiento: el peso de 483 MiB facilita la distribucion del modelo en contenedores o imagenes de despliegue.
- Tareas de generacion de texto en ruso e ingles donde no se requiera conocimiento factual profundo, como resumenes, reformulacion o generacion de respuestas breves.
- Evaluacion comparativa de tecnicas de cuantizacion extrema: el modelo sirve como caso de estudio para investigar el compromiso entre bits por peso y retencion de conocimiento.

## Benchmarks y rendimiento

Perplejidad (32 ventanas x 512 tokens, bf16, torch):

| Dominio | FP16 | Q2_0 (4 estados) |
|---|---:|---:|
| ru | 11,87 | 11,70 |
| en — enciclopedia | 31,99 | 30,82 |
| en — web | 14,78 | 16,76 |
| en — chat | 4,02 | 4,08 |

Velocidad de inferencia (llama.cpp, CUDA, 1x NVIDIA CMP 170HX 64 GB, `llama-bench -p 128 -n 64 -r 3`):

| Metrica | FP16 | Q2_0 (4 estados) | Ratio |
|---|---:|---:|---:|
| Generacion (tg64), tokens/s | 208,6 ± 0,6 | 351,8 ± 1,5 | 1,69x |

Tamano de fichero:

| | FP16 | Q2_0 (4 estados) | Ratio |
|---|---:|---:|---:|
| Tamano | 3.093.669.184 B (2,95 GiB) | 506.295.616 B (483 MiB) | 6,1x menor |
| Bits por peso (matrices) | 16 | 2,25 | 7,1x menor |

Conocimiento: segun el autor, la version Q2_0 conserva aproximadamente dos tercios del nivel de FP16 en un conjunto interno de preguntas de opcion multiple (ARC, MMLU, ruMMLU, ruOBQA, cloze). No se publican cifras absolutas por benchmark.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB para los pesos en Q2_0, mas el overhead de contexto y buffers de llama.cpp (tipicamente 1-2 GB en total segun longitud de contexto).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el autor reporta resultados en una NVIDIA CMP 170HX de 64 GB, pero el modelo cabe en GPUs consumer muy basicas.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna (GTX 1050 Ti, RTX 3050, etc.) y tambien en CPU.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: 351,8 tokens/s de generacion en una CMP 170HX con llama.cpp CUDA; no hay datos para otras GPUs.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Cotype Nano 1.5B Ternary (Q2_0) | 1,54 B | no disponible | no disponible | GGUF | 2,25 bits/peso, ~2/3 del conocimiento de FP16 |
| Cotype Nano 1.5B (FP16) | 1,54 B | no disponible | no disponible | no disponible | Version original de MTS AI, 2,95 GiB |
| Qwen2.5-1.5B-Instruct | 1,54 B | 32.768 tokens (segun documentacion publica de Qwen2.5) | Apache 2.0 (segun documentacion publica) | safetensors, GGUF | Modelo base de la familia Qwen2.5 |

No se dispone de datos de benchmarks comparativos directos entre estos modelos en la informacion proporcionada. La comparativa con Qwen2.5-1.5B-Instruct se basa en que la model card indica que Cotype Nano deriva de Qwen2.5, pero no se confirma la relacion exacta ni la licencia aplicable a la version derivada.

## Limitaciones y advertencias

- Perdida de conocimiento: el autor reconoce explicitamente que la version ternaria conserva solo aproximadamente dos tercios del conocimiento de la version FP16, atribuido a la falta de redundancia del modelo de 1,5B.
- Perplejidad degradada en dominio web en ingles (16,76 frente a 14,78 en FP16), lo que sugiere peor calidad en texto web generico.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; es un riesgo relevante para produccion.
- Idiomas no declarados formalmente: aunque hay evaluaciones en ruso e ingles, no se especifica la cobertura multilingue.
- Longitud de contexto no documentada: no se puede planificar el uso en tareas que requieran ventanas largas.
- Informacion limitada: la model card esta en ruso, no incluye resultados absolutos de benchmarks y no detalla el dataset de QAT.
- Riesgo de alucinacion: al tratarse de un modelo pequeno con conocimiento reducido, la probabilidad de respuestas factualmente incorrectas es mayor que en modelos de mayor tamano.
- Sin soporte documentado de tool calling ni agentes, lo que limita su uso en pipelines automatizados complejos.

## Enlaces

- Hugging Face: https://huggingface.co/ReintAI/cotype-nano-1.5b-ternary
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la informacion proporcionada.
