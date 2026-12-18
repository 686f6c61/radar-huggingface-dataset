# Thinking-Space/FullData-MOPD-R1-Distill-1.5B

## Resumen

FullData-MOPD-R1-Distill-1.5B es un modelo de lenguaje de 1.777 millones de parametros derivado de DeepSeek-R1-Distill-Qwen-1.5B mediante destilacion on-policy multi-profesor (MOPD) sobre el conjunto completo de datos de matematicas, codigo e instrucciones. Lo desarrolla el equipo Thinking-Space y se publica bajo licencia MIT, con soporte para ingles y chino.

El modelo parte de la arquitectura Qwen2 (transformer decoder-only) y aplica una destilacion con tres profesores especializados: JustRL-DeepSeek-1.5B para matematicas, Nemotron-Research-Reasoning-Qwen-1.5B-v2 para codigo y UltraData-IF-1.5B para instruction following. El entrenamiento se realizo durante 300 pasos con 64 rollouts por paso y una tasa de aprendizaje de 1e-6, con longitudes maximas de prompt de 4.096 tokens y de respuesta de 7.680 tokens.

Su relevancia radica en que mejora de forma consistente al modelo base en los tres dominios evaluados, alcanzando una media de 52,8 frente a 43,5 del estudiante base, con un coste computacional reducido al tratarse de un modelo de 1.5B parametros desplegable en hardware consumer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 1.777.088.000 (1,78B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (prompt maximo de entrenamiento: 4.096; respuesta maxima: 7.680) |
| Tipos de cuantizacion | No disponible (pesos en safetensors, compatible con cuantizacion estandar) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen2 de DeepSeek-R1-Distill-Qwen-1.5B, un transformer decoder-only denso con 1.777 millones de parametros. El proceso de entrenamiento emplea destilacion on-policy multi-profesor (MOPD) con muestreo de tokens: el estudiante genera rollouts sobre los datos de entrenamiento y aprende de las distribuciones de tres profesores especializados segun el dominio.

Los datos de entrenamiento cubren el conjunto completo de matematicas (DAPO-17k), codigo (Codeforces) e instruction following (UltraData-SFT-2605), exportados en el paso 300. Se realizaron 300 pasos de optimizacion con AdamW, 64 rollouts por paso y una tasa de aprendizaje de 1e-6. El articulo asociado, "Rethinking On-Policy Distillation of Large Language Models II: One Training Example" (arXiv:2609.04172), describe la metodologia.

## Capacidades

- Generacion de texto y razonamiento en dominios de matematicas, codigo e instrucciones.
- Razonamiento matematico de varios pasos, con resultados destacados en MATH-500, AMC 2023 y AIME 2025.
- Generacion de codigo, evaluada en LiveCodeBench v6.
- Instruction following multilingue (evaluado en Multi-IF con 8 idiomas en el turno final).
- Capacidad de razonamiento extendido mediante etiquetas think heredadas del modelo base DeepSeek-R1.
- Soporte conversacional mediante chat template de transformers.
- No se documenta soporte de tool calling, function calling ni capacidades de vision o audio en la informacion disponible.

## Casos de uso

- Resolucion de problemas matematicos educativos: el modelo puede generar soluciones paso a paso para problemas de nivel de competicion (AMC, AIME) gracias a su entrenamiento especifico en DAPO-17k y su modo de razonamiento extendido.
- Asistencia en programacion competitiva: con un rendimiento de 25,33 en LiveCodeBench v6, es adecuado para generar soluciones a problemas de algoritmia en entornos de practica y formacion.
- Generacion de codigo en pipelines de desarrollo: puede integrarse mediante transformers en herramientas de autocompletado o generacion de funciones Python, aprovechando su entrenamiento en Codeforces.
- Chatbot de instrucciones multilingue: soporta conversaciones en ingles y chino con seguimiento de instrucciones complejas, adecuado para asistentes de proposito general en esos idiomas.
- Evaluacion y benchmarking de tecnicas de destilacion: sirve como referencia reproducible para investigadores que comparan metodos de destilacion on-policy frente a otros enfoques.
- Prototipado en hardware limitado: al ser un modelo de 1,78B parametros, puede desplegarse en GPUs consumer para experimentacion rapida con razonamiento y generacion de codigo.
- Generacion de datos sinteticos de razonamiento: puede utilizarse para producir trazas de razonamiento en matematicas y codigo que alimenten otros procesos de entrenamiento.

## Benchmarks y rendimiento

| Dominio | Benchmark | Estudiante base | FullData-MOPD-R1-Distill-1.5B | Profesor del dominio |
|---|---|---:|---:|---:|
| Matematicas | MATH-500 | 83,93 | 89,25 | 91,47 |
| Matematicas | AMC 2023 | 70,31 | 87,19 | 88,43 |
| Matematicas | AIME 2025 | 22,92 | 33,75 | 38,33 |
| Codigo | LiveCodeBench v6 | 19,43 | 25,33 | 30,10 |
| Instruction following | Multi-IF (8 idiomas, turno final) | 20,84 | 28,61 | 28,58 |
| Global | Media de 3 dominios | 43,5 | 52,8 | 55,4 |

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 3,6 GB de pesos mas overhead de activaciones y KV cache (el repositorio ocupa 3,6 GB).
- En cuantizacion de 8 bits: alrededor de 1,8 GB de pesos; en 4 bits: aproximadamente 1 GB.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para fp16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son adecuadas segun el regimen de despliegue.
- Cabe en GPU consumer: si, en tarjetas con 6 GB o mas en fp16 y en tarjetas con 4 GB o mas en cuantizacion de 4 bits.
- Opciones de despliegue: transformers (referencia oficial), text-generation-inference (el modelo incluye el tag text-generation-inference), y previsiblemente llama.cpp, Ollama o vLLM al ser compatible con el formato safetensors y la arquitectura Qwen2.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FullData-MOPD-R1-Distill-1.5B | 1,78B | No disponible | Media 3 dominios: 52,8 | MIT | Hugging Face |
| DeepSeek-R1-Distill-Qwen-1.5B | 1,78B | No disponible | Media 3 dominios: 43,5 | MIT (heredada) | Hugging Face |
| Profesor de matematicas JustRL-DeepSeek-1.5B | 1,5B (aprox.) | No disponible | MATH-500: 91,47 | No disponible | Hugging Face |
| Profesor de codigo Nemotron-Research-Reasoning-Qwen-1.5B-v2 | 1,5B (aprox.) | No disponible | LiveCodeBench v6: 30,10 | No disponible | Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al derivar de DeepSeek-R1-Distill-Qwen-1.5B hereda los posibles sesgos del modelo base.
- Riesgo de alucinacion: como todo modelo de lenguaje, puede generar contenido incorrecto, especialmente fuera de los dominios de entrenamiento (matematicas, codigo e instrucciones).
- Limitaciones de contexto e idioma: el entrenamiento uso prompts de hasta 4.096 tokens y respuestas de hasta 7.680; la longitud de contexto efectiva no se especifica. Solo se declaran ingles y chino, aunque la evaluacion Multi-IF cubre 8 idiomas en el turno final.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial, pero conviene verificar las licencias de los modelos profesores y del modelo base.
- Caveats para produccion: el modelo se exporta en el paso 300 de un entrenamiento de destilacion; no se han publicado datos de latencia, throughput ni estabilidad en despliegues de larga duracion. No se documenta soporte de tool calling ni de agentes multi-paso.

## Enlaces

- Hugging Face: https://huggingface.co/Thinking-Space/FullData-MOPD-R1-Distill-1.5B
- Articulo: https://arxiv.org/abs/2609.04172
- PDF del articulo: https://arxiv.org/pdf/2609.04172
- Repositorio GitHub (One-Shot-OPD): https://github.com/Thinking-Space/One-Shot-OPD
- HF Paper: https://huggingface.co/papers/2609.04172
- Coleccion HF: https://huggingface.co/collections/Thinking-Space/one-shot-opd
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Profesor de matematicas: https://huggingface.co/hbx/JustRL-DeepSeek-1.5B
- Profesor de codigo: https://huggingface.co/nvidia/Nemotron-Research-Reasoning-Qwen-1.5B-v2
- Profesor de instruction following: https://huggingface.co/Thinking-Space/UltraData-IF-1.5B
- Publicacion en X: https://x.com/HBX_hbx/status/2095716853196747175
