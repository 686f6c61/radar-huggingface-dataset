# Thinking-Space/16Shot-MOPD-R1-Distill-1.5B

## Resumen

16Shot-MOPD-R1-Distill-1.5B es un ajuste fino (finetune) del modelo DeepSeek-R1-Distill-Qwen-1.5B desarrollado por Thinking-Space. Se entrena mediante destilacion on-policy multi-profesor (Multi-Teacher On-Policy Distillation, MOPD) con tan solo 16 prompts semanticamente diversos por dominio, divididos a partes iguales entre matematicas, generacion de codigo e instrucciones (1:1:1). El checkpoint publicado corresponde al paso 300 de entrenamiento.

El modelo parte de la arquitectura Qwen2 (transformer decoder-only) con 1.777 millones de parametros y hereda las capacidades de razonamiento del modelo base destilado de DeepSeek-R1. La propuesta resulta relevante porque demuestra que una cantidad minima de datos (16 ejemplos por dominio) combinada con destilacion on-policy y profesores especializados por dominio puede superar al estudiante base y, en algunos casos, igualar o mejorar a la destilacion con datos completos.

La ficha tecnica asociada es el articulo arXiv:2609.04172, "Rethinking On-Policy Distillation of Large Language Models II: One Training Example", que analiza el regimen de entrenamiento con muy pocos ejemplos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 1.777.088.000 (1,78 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (max prompt de entrenamiento: 4.096 tokens; max response: 7.680 tokens) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; compatible con cuantizacion estandar via transformers/llama.cpp) |
| Idiomas soportados | Ingles (en) y chino (zh); evaluado en Multi-IF con 8 idiomas |
| Licencia | MIT |
| Formato de pesos | Safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen2 del checkpoint base DeepSeek-R1-Distill-Qwen-1.5B: un transformer decoder-only denso de 1,78 B de parametros. El entrenamiento se realiza mediante destilacion on-policy multi-profesor (MOPD) con muestreo de tokens, usando tres profesores especializados: JustRL-DeepSeek-1.5B para matematicas, Nemotron-Research-Reasoning-Qwen-1.5B-v2 para codigo y UltraData-IF-1.5B para instrucciones (IF).

Los datos de entrenamiento consisten en 16 representantes de cluster BGE-M3 por dominio (Math, Code, IF), en proporcion 1:1:1, lo que supone un total de 48 prompts. El regimen es de 300 pasos, 64 rollouts por paso, tasa de aprendizaje 1e-6 con AdamW. La longitud maxima de prompt es 4.096 tokens y la de respuesta 7.680 tokens. El checkpoint exportado corresponde al paso 300. No se menciona en la informacion disponible el uso de RLHF o DPO adicional, ni el numero total de tokens de entrenamiento.

## Capacidades

- Generacion de texto y razonamiento en dominios matematicos (MATH-500, AMC 2023, AIME 2025).
- Generacion de codigo (evaluado en LiveCodeBench v6).
- Seguimiento de instrucciones multi-turno y multilingue (Multi-IF con 8 idiomas).
- Razonamiento multi-paso orientado a problemas matematicos y de programacion.
- Soporte de chat mediante `apply_chat_template` y formato conversacional.
- Capacidad de razonamiento heredada del modelo base destilado de DeepSeek-R1 (etiquetas think).
- No se menciona soporte explicito de tool calling, function calling, vision ni audio en la informacion disponible.

## Casos de uso

- Resolucion de problemas matematicos en entornos educativos: el modelo alcanza 89,60 en MATH-500 y 84,22 en AMC 2023, por lo que es adecuado para tutoria automatica de ejercicios de competicion con explicaciones paso a paso.
- Generacion asistida de codigo en editores y pipelines: con 27,43 en LiveCodeBench v6 y 1,78 B de parametros, puede desplegarse en local para autocompletado y generacion de funciones en Python y otros lenguajes.
- Agentes de razonamiento ligero en produccion: el formato conversacional y las etiquetas think permiten integrarlo en flujos de razonamiento multi-paso con presupuesto de computo reducido.
- Evaluacion y benchmarking de tecnicas de destilacion: al ser un checkpoint de investigacion con datos y regimen documentados, sirve como referencia reproducible para estudiar destilacion on-policy con pocos ejemplos.
- Asistencia multilingue en ingles y chino: el soporte de ambos idiomas y la evaluacion en Multi-IF (8 idiomas) lo hacen util para tareas de instrucciones en entornos bilingues.
- Despliegue en dispositivos con recursos limitados: con 1,78 B de parametros y licencia MIT, es viable en GPU de consumo para prototipos y aplicaciones de inferencia local.
- Generacion de soluciones de programacion competitiva: el rendimiento en LiveCodeBench y matematicas lo hace adecuado para asistencia en problemas de competicion.

## Benchmarks y rendimiento

| Dominio | Benchmark | Estudiante base | 16Shot-MOPD-R1-Distill-1.5B | MOPD con datos completos | Profesor del dominio |
|---|---|---:|---:|---:|---:|
| Math | MATH-500 | 83,93 | 89,60 | 89,25 | 91,47 |
| Math | AMC 2023 | 70,31 | 84,22 | 87,19 | 88,43 |
| Math | AIME 2025 | 22,92 | 34,17 | 33,75 | 38,33 |
| Code | LiveCodeBench v6 | 19,43 | 27,43 | 25,33 | 30,10 |
| IF | Multi-IF (8 idiomas, ultimo turno) | 20,84 | 29,31 | 28,61 | 28,58 |
| Overall | Media de 3 dominios | 43,5 | 52,9 | 52,8 | 55,4 |

El modelo supera al estudiante base en todos los benchmarks y, en la media de tres dominios, iguala o supera ligeramente a la variante entrenada con datos completos (52,9 frente a 52,8), quedando por debajo de los profesores especializados (55,4).

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 3,5-4 GB para los pesos, mas overhead de activaciones y cache KV.
- En cuantizacion de 8 bits: alrededor de 2 GB; en 4 bits: alrededor de 1-1,5 GB (estimacion orientativa, no confirmada en la informacion disponible).
- GPU recomendadas: A100, H100 o L40S para despliegue en produccion con mayor throughput; RTX 4090, RTX 3090 o RTX 4080 para inferencia en una sola GPU de consumo.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM en fp16, y en tarjetas de 4-6 GB con cuantizacion.
- Opciones de despliegue: transformers (soporte nativo), text-generation-inference (etiqueta `text-generation-inference` presente), endpoints compatibles; llama.cpp y Ollama no se mencionan explicitamente en la informacion disponible, pero el formato safetensors es convertible a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (media 3 dominios) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 16Shot-MOPD-R1-Distill-1.5B | 1,78 B | No disponible | 52,9 | MIT | Hugging Face |
| DeepSeek-R1-Distill-Qwen-1.5B (base) | 1,78 B | No disponible | 43,5 | MIT (segun modelo base) | Hugging Face |
| MOPD con datos completos | 1,78 B | No disponible | 52,8 | No disponible | Referencia en el paper |
| Profesor de dominio (JustRL-DeepSeek-1.5B, Nemotron-Research-Reasoning-Qwen-1.5B-v2, UltraData-IF-1.5B) | ~1,5 B | No disponible | 55,4 | No disponible | Hugging Face |

El modelo se posiciona como una alternativa eficiente en datos frente a la destilacion con datos completos, con rendimiento cercano a los profesores especializados pero con un coste de entrenamiento mucho menor (48 prompts frente a datasets completos).

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al derivar de Qwen2 y DeepSeek-R1, hereda los sesgos de sus datos de entrenamiento originales.
- Riesgo de alucinacion: presente como en cualquier modelo de 1,78 B; el rendimiento en AIME 2025 (34,17) indica que el razonamiento matematico complejo sigue siendo limitado.
- Limitaciones de contexto o idioma: el contexto maximo no esta documentado; el entrenamiento uso prompts de hasta 4.096 tokens y respuestas de hasta 7.680 tokens. Los idiomas declarados son ingles y chino, aunque se evalua en Multi-IF con 8 idiomas.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial con atribucion y sin garantia.
- Caveats para produccion: el checkpoint corresponde al paso 300 de un entrenamiento de investigacion con solo 48 prompts; no se han publicado datos de latencia, throughput ni estabilidad en produccion. El modelo no declara soporte de tool calling ni vision, por lo que no debe asumirse en integraciones de agentes que requieran esas capacidades.
- El modelo es un finetune de investigacion con 0 descargas y 0 likes en el momento de la consulta; su validacion en entornos reales es limitada.

## Enlaces

- Hugging Face: https://huggingface.co/Thinking-Space/16Shot-MOPD-R1-Distill-1.5B
- Articulo arXiv: https://arxiv.org/pdf/2609.04172
- HF Paper: https://huggingface.co/papers/2609.04172
- Repositorio GitHub: https://github.com/Thinking-Space/One-Shot-OPD
- Coleccion HF: https://huggingface.co/collections/Thinking-Space/one-shot-opd
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Profesor Math: https://huggingface.co/hbx/JustRL-DeepSeek-1.5B
- Profesor Code: https://huggingface.co/nvidia/Nemotron-Research-Reasoning-Qwen-1.5B-v2
- Profesor IF: https://huggingface.co/Thinking-Space/UltraData-IF-1.5B
- Twitter/X: https://x.com/HBX_hbx/status/2095716853196747175
