# reaperdoesntknow/SMOLM2Prover

## Resumen

SmolLM2Prover es un ajuste fino (fine-tuning) de prithivMLmods/SmolLM2-CoT-360M, un modelo de lenguaje de 361,8 millones de parametros orientado a generacion de texto conversacional. Lo desarrolla el usuario reaperdoesntknow, vinculado a Convergent Intelligence LLC, y esta especializado en razonamiento matematico, generacion de demostraciones paso a paso y cadena de pensamiento (chain-of-thought).

El modelo resuelve el problema de obtener explicaciones logicas y demostraciones estructuradas en un tamano muy reducido, lo que permite desplegarlo en hardware modesto. Se ha entrenado mediante varias rondas de Supervised Fine-Tuning (SFT) con la libreria TRL sobre el dataset AI-MO/NuminaMath-1.5 y aproximadamente un millon de tokens adicionales con formato de razonamiento.

Su relevancia actual radica en que demuestra que un modelo de menos de 400 millones de parametros puede abordar tareas de demostracion matematica y logica cuando se especializa con datos de cadena de pensamiento, aunque con las limitaciones propias de su escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (causal LM), fine-tuning de SmolLM2-CoT-360M |
| Parametros totales | 361.821.120 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en safetensors; el formato GGUF no consta) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Llama de tipo causal (text-generation) heredada de SmolLM2-CoT-360M, con 361,8 millones de parametros. No es un modelo MoE ni hibrido: es un transformer denso convencional. La model card no detalla el numero de capas, dimensiones de atencion ni la longitud de contexto nativa, por lo que esos datos se consideran no disponibles.

El entrenamiento consistio en varias rondas iterativas de Supervised Fine-Tuning (SFT) con SFTTrainer de TRL (version 0.22.2), usando Transformers 4.56.0, PyTorch 2.8.0+cu126 y Datasets 4.0.0. El dataset principal fue AI-MO/NuminaMath-1.5, ampliado con aproximadamente un millon de tokens adicionales formateados con una estructura de prompt disenada para inducir razonamiento paso a paso. No se menciona el uso de RLHF ni DPO. El modelo se presenta como parte del marco Discrepancy Calculus (DISC) de Convergent Intelligence LLC.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento logico y matematico de nivel avanzado (calculo, logica, demostraciones).
- Generacion de demostraciones paso a paso mediante cadena de pensamiento (chain-of-thought).
- Seguimiento de instrucciones complejas con formato de chat (chat template).
- Explicaciones detalladas de problemas matematicos.
- Capacidad de actuar como componente de "pensamiento" en aplicaciones que requieren razonamiento profundo.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo thinking formal con etiquetas think.

## Casos de uso

- Herramienta educativa de matematicas superiores: el modelo genera explicaciones paso a paso de problemas de calculo y logica, utiles como apoyo en plataformas de aprendizaje.
- Generacion automatizada de demostraciones: dado un enunciado, produce una demostracion estructurada que un instructor o sistema puede revisar.
- Asistente de resolucion de problemas con razonamiento encadenado: sirve para descomponer problemas complejos en pasos intermedios verificables.
- Componente de razonamiento en pipelines mayores: al ser ligero, puede actuar como modulo de "thinking" dentro de arquitecturas que delegan en el las fases de razonamiento.
- Chatbot conversacional general en ingles: mantiene capacidades conversacionales heredadas del modelo base para dialogos multi-turno.
- Generacion de contenido con consistencia logica: redaccion de explicaciones tecnicas que requieren coherencia deductiva.
- Prototipado e investigacion en entornos con recursos limitados: su tamano permite experimentar con tecnicas de CoT y SFT en una sola GPU de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 361,8 millones de parametros, en bfloat16/float16 ronda los 0,8-1 GB de pesos; en cuantizacion de 8 bits aproximadamente 0,4 GB y en 4 bits alrededor de 0,2 GB, mas overhead de activaciones y contexto (estimacion orientativa, no publicada por el autor).
- GPU recomendadas: cualquier GPU moderna con al menos 2-4 GB de VRAM es suficiente; cabe holgadamente en RTX 3060, RTX 4090, A100, H100 y similares.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer con 2 GB o mas de VRAM, e incluso en CPU.
- Opciones de despliegue: transformers (pipeline y AutoModelForCausalLM), text-generation-inference (tag text-generation-inference y endpoints_compatible). No se confirma soporte de llama.cpp, Ollama ni TGI en la informacion disponible, aunque el formato safetensors permite conversion.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| SmolLM2Prover | 361,8 M | no disponible | apache-2.0 | Fine-tuning especializado en demostraciones y CoT |
| SmolLM2-CoT-360M (base) | 360 M (aprox.) | no disponible | no disponible | Modelo base con CoT; el Prover anade SFT adicional |
| Qwen2.5-Math-1.5B | 1.500 M (aprox.) | no disponible | no disponible | Alternativa mayor orientada a matematicas |
| DeepSeek-Math-7B | 7.000 M (aprox.) | no disponible | no disponible | Alternativa mucho mayor para razonamiento matematico |

Nota: los datos de los modelos comparables no proceden de la informacion proporcionada y se indican como referencia aproximada; no se dispone de metricas comparativas publicadas.

## Limitaciones y advertencias

- Precision matematica: el propio autor advierte que el modelo puede cometer errores o alucinar pasos incorrectos en demostraciones complejas; toda salida debe verificarse por un experto.
- Rendimiento por dominio: la fiabilidad es mayor en problemas similares a los datos de entrenamiento; en dominios novedosos o esotericos debe evaluarse con cautela.
- Sesgos heredados: el modelo hereda los sesgos del modelo base y de los datasets de entrenamiento.
- Idioma: solo soporta ingles; no se documenta multilingue.
- Contexto: la longitud de contexto no esta publicada, lo que limita la planificacion de conversaciones o documentos largos.
- Licencia: apache-2.0 permite uso comercial, pero el autor recomienda verificacion humana en aplicaciones criticas.
- Escala: con 361,8 millones de parametros, la profundidad de razonamiento es limitada frente a modelos de miles de millones.

## Enlaces

- Hugging Face: https://huggingface.co/reaperdoesntknow/SMOLM2Prover
- Modelo base: https://huggingface.co/prithivMLmods/SmolLM2-CoT-360M
- Dataset: https://huggingface.co/datasets/AI-MO/NuminaMath-1.5
- Libreria TRL: https://github.com/huggingface/trl
- Perfil del autor (portfolio DISC): https://huggingface.co/reaperdoesntknow
