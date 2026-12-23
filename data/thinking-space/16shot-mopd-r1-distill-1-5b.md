# Thinking-Space/16Shot-MOPD-R1-Distill-1.5B

## Resumen

16Shot-MOPD-R1-Distill-1.5B es un modelo de generacion de texto de 1.777 millones de parametros desarrollado por Thinking-Space, obtenido mediante destilacion on-policy multi-profesor (MOPD) a partir de DeepSeek-R1-Distill-Qwen-1.5B. El objetivo del trabajo es demostrar que una cantidad minima de datos (16 prompts semanticamente diversos por dominio, seleccionados como representantes de clusters con BGE-M3) puede igualar o superar a la destilacion con el conjunto de datos completo en tareas de matematicas, generacion de codigo e instruction following.

El modelo se apoya en la arquitectura Qwen2 (transformer decoder-only) con 1.5B parametros y se distribuye en formato safetensors bajo licencia MIT, lo que facilita su uso comercial y su despliegue en entornos con recursos limitados. Es relevante ahora porque propone un metodo de destilacion extremadamente eficiente en datos (16 ejemplos por dominio, 300 pasos de entrenamiento) que reduce drásticamente el coste computacional de alinear modelos de razonamiento pequenos.

El checkpoint publicado corresponde al paso 300 de entrenamiento y esta orientado a tareas de razonamiento matematico, generacion de codigo e instrucciones multi-turno, con soporte para ingles y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 1.777.088.000 (1.5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (max prompt de entrenamiento: 4.096 tokens; max response: 7.680 tokens) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar de transformers) |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen2 de su base, DeepSeek-R1-Distill-Qwen-1.5B, un transformer decoder-only de 1.5B parametros con atencion causal estandar. El entrenamiento se realiza mediante Multi-Teacher On-Policy Distillation (MOPD) con muestreo de tokens, usando tres profesores especializados: JustRL-DeepSeek-1.5B para matematicas, Nemotron-Research-Reasoning-Qwen-1.5B-v2 para codigo y UltraData-IF-1.5B para instruction following.

Los datos de entrenamiento consisten en 16 representantes de clusters BGE-M3 por dominio (Math, Code e IF en proporcion 1:1:1), es decir, 48 prompts en total. El entrenamiento se extiende durante 300 pasos con 64 rollouts por paso, optimizador AdamW con tasa de aprendizaje 1e-6, y limites de 4.096 tokens para el prompt y 7.680 para la respuesta. La innovacion principal es demostrar que la destilacion on-policy con un numero muy reducido de ejemplos puede aproximarse al rendimiento de la destilacion con datos completos, reduciendo el coste de alineacion de modelos de razonamiento.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con modo de pensamiento (etiquetas think) heredado de la familia DeepSeek-R1.
- Resolucion de problemas matematicos de competicion (MATH-500, AMC 2023, AIME 2025).
- Generacion de codigo en Python y otros lenguajes, evaluada en LiveCodeBench v6.
- Instruction following multi-turno y multilingue evaluado en Multi-IF (8 idiomas en el turno final).
- Soporte de conversacion con plantilla de chat (apply_chat_template).
- Capacidad de seguir instrucciones complejas con contexto de hasta 4.096 tokens de prompt y 7.680 de respuesta.
- No se documenta soporte explicito de tool calling, function calling ni agentes multi-paso en la informacion disponible.
- No se documenta soporte de vision ni audio.

## Casos de uso

- Tutoria matematica automatizada: el modelo puede resolver problemas de nivel de competicion (MATH-500: 89,60) y explicar el razonamiento paso a paso gracias a su modo de pensamiento, siendo adecuado para plataformas educativas que necesitan un modelo ligero desplegable en una sola GPU.
- Generacion de codigo asistida en entornos con recursos limitados: con 1.5B parametros y licencia MIT, puede integrarse en IDE o pipelines de CI/CD para autocompletado y generacion de funciones, con un rendimiento en LiveCodeBench v6 de 27,43.
- Agente conversacional multi-turno en ingles y chino: su entrenamiento en instruction following (Multi-IF: 29,31 en 8 idiomas) permite gestionar conversaciones con cambios de idioma y multiples turnos.
- Destilacion y fine-tuning como base para modelos especializados: al ser un checkpoint pequeno y con licencia permisiva, sirve como punto de partida para ajuste fino en dominios concretos con coste reducido.
- Evaluacion de tecnicas de destilacion: investigadores pueden reproducir el experimento de 16-shot MOPD usando el codigo y el paper asociados para validar metodologias de alineacion eficiente en datos.
- Despliegue en edge o dispositivos con GPU consumer: con 1.5B parametros y cuantizacion a 4 bits, el modelo cabe en GPUs de 8 GB, permitiendo inferencia local en portatiles o estaciones de trabajo.
- Razonamiento en tareas de logica y matematicas aplicadas: su rendimiento en AIME 2025 (34,17) lo hace util para prototipos de resolucion de problemas donde no se requiere un modelo de mayor escala.

## Benchmarks y rendimiento

| Dominio | Benchmark | Student Base | 16Shot-MOPD-R1-Distill-1.5B | Full-Data MOPD | Domain Teacher |
|---|---|---:|---:|---:|---:|
| Math | MATH-500 | 83,93 | 89,60 | 89,25 | 91,47 |
| Math | AMC 2023 | 70,31 | 84,22 | 87,19 | 88,43 |
| Math | AIME 2025 | 22,92 | 34,17 | 33,75 | 38,33 |
| Code | LiveCodeBench v6 | 19,43 | 27,43 | 25,33 | 30,10 |
| IF | Multi-IF (8-lang, final turn) | 20,84 | 29,31 | 28,61 | 28,58 |
| Overall | Average | 43,5 | 52,9 | 52,8 | 55,4 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,6 GB en fp16/bf16 (tamano del repo: 3,6 GB); en cuantizacion 4 bits se reduce a alrededor de 1-1,5 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son compatibles.
- Cabe en GPU consumer: si, en GPUs con 4 GB o mas en fp16 y en GPUs de 8 GB con cuantizacion.
- Opciones de despliegue: transformers (documentado en la model card), text-generation-inference (tag text-generation-inference), endpoints compatibles; no se documenta soporte explicito de vLLM, llama.cpp u Ollama en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 16Shot-MOPD-R1-Distill-1.5B | 1.5B | no disponible (prompt 4.096 / respuesta 7.680 en entrenamiento) | MATH-500: 89,60; LiveCodeBench v6: 27,43; Multi-IF: 29,31 | MIT | Hugging Face |
| DeepSeek-R1-Distill-Qwen-1.5B (base) | 1.5B | no disponible | MATH-500: 83,93; LiveCodeBench v6: 19,43; Multi-IF: 20,84 | MIT (segun base) | Hugging Face |
| Full-Data MOPD (mismo base) | 1.5B | no disponible | MATH-500: 89,25; LiveCodeBench v6: 25,33; Multi-IF: 28,61 | no disponible | no disponible |
| Domain Teacher (JustRL-DeepSeek-1.5B / Nemotron-Research-Reasoning-Qwen-1.5B-v2 / UltraData-IF-1.5B) | 1.5B | no disponible | MATH-500: 91,47; LiveCodeBench v6: 30,10; Multi-IF: 28,58 | no disponible | Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al entrenarse con 48 prompts, el modelo puede estar sesgado hacia los dominios y estilos de esos ejemplos.
- Riesgo de alucinacion: como modelo de 1.5B con modo de pensamiento, puede generar razonamientos plausibles pero incorrectos, especialmente en problemas fuera de los dominios de entrenamiento.
- Limitaciones de contexto o idioma: solo se declaran ingles y chino; el contexto maximo de entrenamiento es de 4.096 tokens de prompt y 7.680 de respuesta, por lo que tareas que requieran ventanas mayores pueden degradarse.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial, con la obligacion de incluir el aviso de copyright y la licencia.
- Caveats para produccion: el modelo se exporta en el paso 300 de un entrenamiento corto con 48 prompts; no se documenta evaluacion en tareas de tool calling, agentes o seguridad, por lo que su uso en produccion deberia acompanarse de validacion adicional y filtros de salida.
- El checkpoint esta vinculado a un paper (arXiv:2609.04172) y a un repositorio de codigo; la reproducibilidad depende de la disponibilidad de esos recursos.

## Enlaces

- Hugging Face: https://huggingface.co/Thinking-Space/16Shot-MOPD-R1-Distill-1.5B
- Paper: https://arxiv.org/abs/2609.04172
- Paper en Hugging Face: https://huggingface.co/papers/2609.04172
- Repositorio GitHub: https://github.com/Thinking-Space/One-Shot-OPD
- Coleccion One-Shot-OPD: https://huggingface.co/collections/Thinking-Space/one-shot-opd
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Profesor de matematicas: https://huggingface.co/hbx/JustRL-DeepSeek-1.5B
- Profesor de codigo: https://huggingface.co/nvidia/Nemotron-Research-Reasoning-Qwen-1.5B-v2
- Profesor de instruction following: https://huggingface.co/Thinking-Space/UltraData-IF-1.5B
- Anuncio en X: https://x.com/HBX_hbx/status/2095716853196747175
