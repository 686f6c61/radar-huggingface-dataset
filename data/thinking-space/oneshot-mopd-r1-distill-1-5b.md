# Thinking-Space/OneShot-MOPD-R1-Distill-1.5B

## Resumen

OneShot-MOPD-R1-Distill-1.5B es un ajuste fino del modelo DeepSeek-R1-Distill-Qwen-1.5B desarrollado por Thinking-Space mediante destilación on-policy con múltiples profesores (Multi-Teacher On-Policy Distillation, MOPD). El objetivo del trabajo es demostrar que es posible mejorar de forma apreciable las capacidades de razonamiento, código e instrucciones con un único prompt de entrenamiento por dominio (uno de matemáticas, uno de código y uno de instrucción general), en lugar de requerir grandes volúmenes de datos.

El modelo mantiene la arquitectura Qwen2 del estudiante base, con 1.777.088.000 parámetros totales y pesos en formato safetensors. Se entrenó durante 300 pasos con 64 rollouts por paso y una tasa de aprendizaje de 1e-6 (AdamW), con longitud máxima de prompt de 4.096 tokens y de respuesta de 7.680 tokens. El resultado es un modelo compacto de 1.5B que mejora el promedio de tres dominios de 43,5 a 50,1 puntos, acercándose a los profesores especializados (55,4) y siendo relevante para despliegues con recursos limitados.

La ficha se publica bajo licencia MIT y está orientada a generación de texto con razonamiento en inglés y chino, con soporte de etiquetas think heredadas de la familia R1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2 (transformer decoder-only) |
| Parametros totales | 1.777.088.000 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (max prompt 4.096 / max response 7.680 en entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de DeepSeek-R1-Distill-Qwen-1.5B, un transformer decoder-only de la familia Qwen2 con 1.777.088.000 parámetros, ajustado previamente por DeepSeek a partir de razonamiento de R1. Sobre esa base, Thinking-Space aplica destilación on-policy con múltiples profesores (MOPD) usando tres profesores especializados: JustRL-DeepSeek-1.5B para matemáticas, Nemotron-Research-Reasoning-Qwen-1.5B-v2 para código y UltraData-IF-1.5B para instrucciones. La destilación se realiza a nivel de token muestreado (sampled-token).

El entrenamiento utiliza un único prompt por dominio (Math / Code / IF en proporción 1:1:1), 300 pasos, 64 rollouts por paso y una tasa de aprendizaje de 1e-6 con AdamW. La longitud máxima de prompt es de 4.096 tokens y la de respuesta de 7.680. El checkpoint publicado corresponde al paso 300. La innovación principal es metodológica: demostrar que la destilación on-policy multi-profesor puede producir ganancias sustanciales con un solo ejemplo de entrenamiento por dominio, reduciendo drásticamente el coste de datos frente a enfoques tradicionales.

## Capacidades

- Generación de texto y razonamiento paso a paso con etiquetas think heredadas de la familia R1.
- Razonamiento matemático: resolución de problemas de competición (MATH-500, AMC 2023, AIME 2025).
- Generación de código: funciones y programas, evaluado en LiveCodeBench v6.
- Seguimiento de instrucciones multilingüe (Multi-IF, 8 idiomas en la evaluación).
- Conversación multi-turno mediante plantilla de chat (apply_chat_template).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente, aunque el modo de razonamiento heredado lo facilita.
- Capacidades multilingües: inglés y chino declarados; la evaluación Multi-IF cubre 8 idiomas.
- Capacidades especiales: modo de razonamiento con etiquetas think; sin visión ni audio.

## Casos de uso

- Tutoría matemática automatizada: el modelo resuelve problemas de nivel MATH-500 y AMC con precisión del 88,44 y 80,94 respectivamente, por lo que puede usarse en plataformas de refuerzo educativo que necesitan explicaciones paso a paso en inglés o chino.
- Generación de código en pipelines de desarrollo: con 22,86 en LiveCodeBench v6, es adecuado para autocompletado de funciones, generación de tests unitarios y revisión de fragmentos en entornos con presupuesto de GPU reducido.
- Asistentes de instrucciones multilingües: su rendimiento en Multi-IF (27,38 en el último turno, 8 idiomas) lo hace útil para chatbots que deben seguir instrucciones compuestas en varios idiomas.
- Despliegue en edge o entornos con una sola GPU consumer: al tener 1.5B parámetros, cabe en GPUs de 8-16 GB con cuantización, lo que permite servir razonamiento matemático y de código en local.
- Evaluación de técnicas de destilación: investigadores pueden reproducir el experimento One-Shot MOPD con un único prompt por dominio y comparar contra el estudiante base.
- Prototipado rápido de agentes de razonamiento: el modo think permite encadenar pasos intermedios en tareas de planificación y resolución de problemas antes de emitir la respuesta final.
- Filtrado y clasificación de contenido técnico: puede usarse para etiquetar problemas matemáticos o fragmentos de código en inglés y chino con coste de inferencia bajo.

## Benchmarks y rendimiento

| Dominio | Benchmark | Estudiante base | OneShot-MOPD-R1-Distill-1.5B | Profesor del dominio |
|---|---|---:|---:|---:|
| Matemáticas | MATH-500 | 83,93 | 88,44 | 91,47 |
| Matemáticas | AMC 2023 | 70,31 | 80,94 | 88,43 |
| Matemáticas | AIME 2025 | 22,92 | 31,04 | 38,33 |
| Código | LiveCodeBench v6 | 19,43 | 22,86 | 30,10 |
| Instrucciones | Multi-IF (8 idiomas, último turno) | 20,84 | 27,38 | 28,58 |
| Global | Media de 3 dominios | 43,5 | 50,1 | 55,4 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,6 GB en fp16/bf16 (1.777.088.000 parámetros × 2 bytes); en cuantización de 8 bits ronda 1,8-2 GB y en 4 bits aproximadamente 1-1,2 GB, más overhead de contexto.
- GPU recomendadas: A100, H100 o L40S para servir en producción con lotes grandes; RTX 4090, RTX 3090 o RTX 4080 para uso individual.
- Cabe en GPU consumer: sí, en cualquier GPU con 8 GB o más en fp16 y en GPUs de 6-8 GB con cuantización de 4 u 8 bits.
- Opciones de despliegue: transformers (código de ejemplo en la model card), text-generation-inference (la model card incluye el tag text-generation-inference), endpoints compatibles; vLLM, llama.cpp y Ollama no están confirmados en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MATH-500 | LiveCodeBench v6 | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| OneShot-MOPD-R1-Distill-1.5B | 1,777B | no disponible | 88,44 | 22,86 | MIT | Hugging Face |
| DeepSeek-R1-Distill-Qwen-1.5B (base) | 1,777B | no disponible | 83,93 | 19,43 | MIT (según el modelo base) | Hugging Face |
| JustRL-DeepSeek-1.5B (profesor Math) | 1,5B | no disponible | 91,47 | no disponible | no disponible | Hugging Face |
| Nemotron-Research-Reasoning-Qwen-1.5B-v2 (profesor Code) | 1,5B | no disponible | no disponible | 30,10 | no disponible | Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: no se han documentado sesgos específicos en la información proporcionada; al derivar de Qwen2 y DeepSeek-R1, hereda los sesgos de sus datos de entrenamiento originales.
- Riesgo de alucinación: presente como en cualquier modelo de 1.5B; los resultados en AIME 2025 (31,04) y LiveCodeBench v6 (22,86) indican margen de error considerable en tareas de razonamiento avanzado y código.
- Limitaciones de contexto o idioma: la longitud de contexto efectiva no está publicada; el entrenamiento usó prompts de hasta 4.096 tokens y respuestas de hasta 7.680. Los idiomas declarados son inglés y chino; el resto de idiomas solo se evalúan en Multi-IF y sin garantía de calidad.
- Restricciones de licencia: MIT, permite uso comercial con atribución; el modelo base DeepSeek-R1-Distill-Qwen-1.5B también es MIT según la información disponible.
- Caveats para producción: el modelo se entrenó con un único prompt por dominio, por lo que su generalización fuera de los dominios Math, Code e IF no está validada. No se han publicado cuantizaciones oficiales (GGUF, AWQ, GPTQ) ni datos de latencia/throughput. El checkpoint corresponde al paso 300 y no se reporta una curva de entrenamiento completa.
- El modelo no declara soporte de tool calling ni de visión; no debe asumirse su disponibilidad en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Thinking-Space/OneShot-MOPD-R1-Distill-1.5B
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Paper (arXiv): https://arxiv.org/pdf/2609.04172
- Paper en Hugging Face: https://huggingface.co/papers/2609.04172
- Repositorio GitHub: https://github.com/Thinking-Space/One-Shot-OPD
- Colección One-Shot-OPD: https://huggingface.co/collections/Thinking-Space/one-shot-opd
- Profesor Math (JustRL-DeepSeek-1.5B): https://huggingface.co/hbx/JustRL-DeepSeek-1.5B
- Profesor Code (Nemotron-Research-Reasoning-Qwen-1.5B-v2): https://huggingface.co/nvidia/Nemotron-Research-Reasoning-Qwen-1.5B-v2
- Profesor IF (UltraData-IF-1.5B): https://huggingface.co/Thinking-Space/UltraData-IF-1.5B
- Anuncio en X: https://x.com/HBX_hbx/status/2095716853196747175
