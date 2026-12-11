# YukiHSun/SmolLM2-135M-Instruct-GSM8K-SFT

## Resumen

SmolLM2-135M-Instruct-GSM8K-SFT es un ajuste fino supervisado (SFT) del modelo HuggingFaceTB/SmolLM2-135M-Instruct, desarrollado por Yuki Hamaguchi (YukiHSun) como proyecto final del capitulo 1 del curso smol-course (LLM Post Training). El modelo parte de la arquitectura SmolLM2 de 135 millones de parametros y se ha entrenado sobre la particion de entrenamiento completa de GSM8K (7.473 ejemplos) para mejorar la resolucion de problemas matematicos de nivel escolar.

El problema que aborda es acotado y experimental: adaptar un modelo muy pequeno a un formato concreto de pregunta-respuesta matematica mediante fine-tuning supervisado con TRL. No pretende competir con modelos de razonamiento de mayor tamano; el propio autor advierte que se trata de una ejecucion en CPU y que el modelo es aproximadamente 22 veces mas pequeno que el SmolLM3-3B empleado como referencia en el curso.

Su relevancia es fundamentalmente didactica y de investigacion: sirve como ejemplo reproducible de un pipeline completo de SFT (preparacion de datos, formateo con chat template, entrenamiento con completion_only_loss y evaluacion con lighteval) sobre hardware modesto. El resultado medido en GSM8K test es de 0,0584 de exactitud extractiva, lo que refleja las limitaciones de un modelo de 135M en razonamiento aritmetico multi-paso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (SmolLM2) |
| Parametros totales | 134.515.008 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (entrenamiento con max_length 384) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, fp32 en entrenamiento) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura SmolLM2 del checkpoint base HuggingFaceTB/SmolLM2-135M-Instruct, un transformer decoder-only de 135M de parametros. El ajuste fino se realizo con TRL SFTTrainer (TRL 0.24.0, transformers 4.57.6) en modo full fine-tuning, calculando la perdida unicamente sobre la respuesta del asistente (completion_only_loss=True). Los datos son los 7.473 ejemplos de la particion train de openai/gsm8k, barajados con semilla 42; el prompt usa el chat template con el formato `Question: {question}\nAnswer:` y la completion es la respuesta de referencia con las anotaciones de calculadora `<<...>>` eliminadas.

Los hiperparametros fueron: 2 epocas (936 pasos de optimizador), tamano de batch efectivo 16 (4 x acumulacion de gradiente 4), learning rate 1e-4 con schedule coseno y 3% de warmup, max_length 384, precision fp32 y semilla 42. El entrenamiento se ejecuto exclusivamente en CPU (8 nucleos, float32) y duro aproximadamente 1 hora y 39 minutos. No se menciona uso de RLHF, DPO ni tecnicas de decodificacion especulativa; la innovacion tecnica destacable es la propia reproducibilidad del pipeline en hardware sin GPU.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo instruct base.
- Resolucion de problemas matematicos de estilo GSM8K (aritmetica de nivel escolar con enunciado en lenguaje natural).
- Formato de respuesta ajustado al patron `Question: ...\nAnswer:` con pasos intermedios y respuesta final.
- Soporte de chat template mediante `apply_chat_template` con rol de usuario.
- Generacion greedy determinista (do_sample=False) validada en la model card.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo thinking.
- Capacidades multilingues limitadas al ingles segun el campo language.

## Casos de uso

- Experimentacion educativa en post-entrenamiento: sirve como referencia reproducible de un pipeline SFT completo (datos, formateo, entrenamiento y evaluacion) para quienes estudian el curso smol-course o quieren replicar el flujo en CPU.
- Pruebas de infraestructura de evaluacion: util para validar integraciones con lighteval y el backend accelerate en entornos sin GPU, dado su bajo coste computacional.
- Generacion de respuestas aritmeticas simples en entornos con recursos minimos: puede desplegarse en dispositivos de bajos recursos para resolver sumas, restas y problemas de varios pasos muy acotados, asumiendo baja exactitud.
- Baseline para comparativas de fine-tuning: sirve como punto de partida para medir el efecto de ampliar datos, epocas o cambiar a modelos mayores en tareas de matematicas.
- Docencia y demostraciones de limitaciones de escala: permite ilustrar de forma practica por que los modelos de 135M tienen dificultades en razonamiento multi-paso, con una metrica concreta (0,0584 en GSM8K).
- Prototipado rapido de formato de respuesta: el modelo aprende el patron de respuesta GSM8K, por lo que puede emplearse para probar plantillas de salida antes de escalar a modelos mayores.

## Benchmarks y rendimiento

| Tarea | Metrica | Valor |
|---|---|---|
| lighteval\|gsm8k\|0 | extractive_match | 0,0584 (±0,0065) |

Evaluacion realizada sobre el conjunto de test de GSM8K (1.319 preguntas), 0-shot, con lighteval 0.10.0 y backend accelerate, generacion greedy, float32 y en CPU. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, etc.) en la informacion disponible. El autor advierte explicitamente de que no deben compararse directamente estas cifras con las de los envios basados en SmolLM3-3B.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 134,5M de parametros; en fp32 ocupa aproximadamente 0,54 GB de pesos y en fp16/bf16 unos 0,27 GB, a lo que se suma el coste del KV cache y activaciones.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; tambien puede ejecutarse en CPU, como demuestra el propio entrenamiento y evaluacion del autor en 8 nucleos.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1-2 GB de memoria libre (por ejemplo, GTX 1650, RTX 3060, RTX 4090), asi como en iGPU y CPU.
- Opciones de despliegue: transformers (validado en la model card), text-generation-inference (tag endpoints_compatible), y en principio llama.cpp u Ollama previa conversion a GGUF, aunque no se documenta en la informacion disponible.
- Latencia y throughput estimados: no disponibles; el entrenamiento completo en CPU duro 1 h 39 min, pero no se publican cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YukiHSun/SmolLM2-135M-Instruct-GSM8K-SFT | 134,5M | no disponible | 0,0584 (0-shot) | apache-2.0 | Hugging Face |
| HuggingFaceTB/SmolLM2-135M-Instruct (base) | 135M | no disponible en esta ficha | no disponible | apache-2.0 | Hugging Face |
| SmolLM3-3B (referencia del curso) | 3B | no disponible en esta ficha | no disponible | no disponible en esta ficha | Hugging Face |

La comparativa cuantitativa con el modelo base y con SmolLM3-3B no esta disponible en la informacion proporcionada; el autor solo senala que este modelo es aproximadamente 22 veces mas pequeno que el 3B y que las puntuaciones no son directamente comparables.

## Limitaciones y advertencias

- Modelo muy pequeno (135M): el razonamiento matematico es limitado y la exactitud en GSM8K es baja (0,0584), por lo que no es adecuado para produccion en tareas aritmeticas.
- Entrenado solo con problemas de estilo GSM8K; el rendimiento fuera de esa distribucion no esta caracterizado.
- Riesgo elevado de alucinacion en pasos intermedios y respuestas finales, inherente a su escala.
- Solo soporta ingles segun la model card.
- Entrenamiento y evaluacion realizados en CPU con fp32; no se han validado configuraciones de cuantizacion ni despliegue en GPU.
- Aunque la licencia es apache-2.0 y permite uso comercial, la calidad del modelo hace desaconsejable su uso en entornos productivos reales.
- Sin datos publicados sobre sesgos; al derivar del modelo base, puede heredar sesgos de sus datos de preentrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/YukiHSun/SmolLM2-135M-Instruct-GSM8K-SFT
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
- Dataset de resultados de evaluacion: https://huggingface.co/datasets/YukiHSun/details_YukiHSun__SmolLM2-135M-Instruct-GSM8K-SFT
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
