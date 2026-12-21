# Thinking-Space/FullData-OPD-Math-R1-Distill-1.5B

## Resumen

FullData-OPD-Math-R1-Distill-1.5B es un modelo de lenguaje de 1.777 millones de parametros derivado de DeepSeek-R1-Distill-Qwen-1.5B mediante destilacion on-policy (On-Policy Distillation, OPD) a partir del profesor JustRL-DeepSeek-1.5B. Lo desarrolla el grupo Thinking-Space y esta especializado en razonamiento matematico, con un enfoque claro en la resolucion de problemas de competicion (MATH-500, AMC, AIME).

El modelo se entrena sobre el conjunto completo DAPO-Math-17k (aproximadamente 17.000 prompts) durante 300 pasos, con 64 rollouts por paso y una tasa de aprendizaje de 1e-6. La innovacion principal es el uso de destilacion on-policy con tokens muestreados, en lugar de destilacion offline clasica, lo que permite al estudiante aprender de las trayectorias generadas por el propio modelo y no solo de las del profesor.

Su relevancia radica en que demuestra que un modelo pequeno (1.5B) puede acercarse significativamente al rendimiento de su profesor (JustRL-1.5B) en tareas de matematicas, manteniendo un coste de inferencia muy bajo y una licencia MIT permisiva. Es un modelo pensado para investigacion en destilacion y para despliegues de razonamiento matematico en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2 (transformer decoder-only) |
| Parametros totales | 1.777.088.000 (~1.78B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (max prompt 1.024 y max response 7.168 durante entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion GGUF no publicada) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen2, un transformer decoder-only con atencion causal estandar. El modelo parte de DeepSeek-R1-Distill-Qwen-1.5B como estudiante y utiliza JustRL-DeepSeek-1.5B como profesor. El metodo de entrenamiento es On-Policy Distillation (OPD) con muestreo de tokens: en cada paso se generan 64 rollouts por prompt, y el estudiante se actualiza con AdamW a una tasa de aprendizaje de 1e-6 durante 300 pasos.

El conjunto de entrenamiento es el DAPO-Math-17k completo (aproximadamente 17.000 prompts), exportado en el paso 300. Los limites de entrenamiento son 1.024 tokens para el prompt y 7.168 tokens para la respuesta. El modelo conserva el formato conversacional de chat y las etiquetas think heredadas de la familia DeepSeek-R1, lo que permite razonamiento paso a paso antes de la respuesta final. No se documenta en la informacion disponible el uso de RLHF o DPO adicionales.

## Capacidades

- Generacion de texto y razonamiento matematico paso a paso, con soporte de etiquetas think para cadenas de razonamiento.
- Resolucion de problemas de matematicas de competicion (MATH-500, AMC 2023, AIME 2025).
- Generacion de codigo y matematicas basicas heredadas del modelo base Qwen2.
- Soporte de formato conversacional mediante chat template.
- Capacidad multilingue limitada al ingles (unico idioma declarado).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision ni audio en la informacion disponible.

## Casos de uso

- Resolucion automatica de problemas matematicos de competicion: el modelo puede generar soluciones paso a paso con etiquetas think y respuestas finales en formato `\boxed{}`, adecuado para pipelines de evaluacion de razonamiento matematico.
- Generacion de explicaciones didacticas de matematicas: al producir cadenas de razonamiento detalladas, sirve para crear materiales educativos o tutoria automatica en ingles.
- Investigacion en destilacion on-policy: el modelo es un caso de estudio reproducible para comparar OPD frente a destilacion offline, con datos y hiperparametros publicados.
- Evaluacion de tecnicas de razonamiento en modelos pequenos: util como baseline de 1.5B en benchmarks de matematicas para medir el impacto de tecnicas de entrenamiento.
- Despliegue en entornos con recursos limitados: su tamano de 1.78B permite inferencia en GPU de consumo, adecuado para prototipos de razonamiento matematico en local.
- Generacion de datasets sinteticos de matematicas: el modelo puede producir problemas resueltos paso a paso para aumentar corpus de entrenamiento.
- Integracion en pipelines de CI/CD para verificacion de soluciones matematicas: aunque no se documenta tool calling, su salida estructurada con `\boxed{}` facilita el parseo automatico de respuestas.

## Benchmarks y rendimiento

| Benchmark | Student Base | FullData-OPD-Math-R1-Distill-1.5B | Teacher (JustRL-1.5B) |
|---|---:|---:|---:|
| MATH-500 | 83.93 | 88.88 | 91.47 |
| AMC 2023 | 70.31 | 87.19 | 88.43 |
| AIME 2025 | 22.92 | 36.25 | 38.33 |
| Promedio | 59.05 | 70.77 | 72.74 |

El modelo mejora al estudiante base en todos los benchmarks, con incrementos destacados en AMC 2023 (+16.88 puntos) y AIME 2025 (+13.33 puntos), y se acerca al profesor con una diferencia de 1.97 puntos en el promedio.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 3.6 GB de pesos mas overhead de activaciones y KV cache; en la practica se recomienda al menos 6-8 GB de VRAM.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 2 GB; en 4 bits: alrededor de 1 GB (aunque no se publican pesos GGUF oficiales).
- GPU recomendadas: A100, H100, L40S para produccion; RTX 4090, RTX 3090, RTX 4080 para inferencia local.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en FP16, y en tarjetas de 4-6 GB con cuantizacion.
- Opciones de despliegue: transformers (soporte oficial), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; no se documenta soporte oficial de llama.cpp, Ollama ni vLLM, aunque al ser arquitectura Qwen2 es compatible con conversiones comunitarias.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MATH-500 | AMC 2023 | AIME 2025 | Licencia |
|---|---:|---|---:|---:|---:|---|
| FullData-OPD-Math-R1-Distill-1.5B | 1.78B | no disponible | 88.88 | 87.19 | 36.25 | MIT |
| DeepSeek-R1-Distill-Qwen-1.5B (base) | 1.78B | no disponible | 83.93 | 70.31 | 22.92 | MIT |
| JustRL-DeepSeek-1.5B (profesor) | 1.78B | no disponible | 91.47 | 88.43 | 38.33 | no disponible |

El modelo se situa entre el estudiante base y el profesor, con una mejora sustancial respecto al base en todos los benchmarks y una brecha pequena frente al profesor.

## Limitaciones y advertencias

- Entrenado exclusivamente en ingles; el rendimiento en otros idiomas no esta garantizado.
- Especializado en matematicas; su rendimiento en tareas generales de lenguaje, codigo o conversacion puede degradarse respecto al modelo base.
- Riesgo de alucinacion en problemas matematicos fuera de la distribucion de DAPO-Math-17k, especialmente en AIME 2025 donde la precision es del 36.25%.
- La longitud de contexto no esta documentada; los limites de entrenamiento (1.024 prompt / 7.168 respuesta) sugieren ventanas efectivas acotadas.
- No se documenta soporte de tool calling, agentes, vision ni audio.
- Licencia MIT permisiva para uso comercial, pero el modelo base y el profesor tienen sus propias condiciones que deben verificarse.
- No se publican pesos cuantizados oficiales (GGUF, AWQ, GPTQ), lo que limita el despliegue en entornos sin GPU.
- El modelo tiene pocas descargas (150) y 0 likes, lo que indica una validacion comunitaria limitada.

## Enlaces

- Hugging Face: https://huggingface.co/Thinking-Space/FullData-OPD-Math-R1-Distill-1.5B
- Paper: https://arxiv.org/abs/2609.04172
- Paper (PDF): https://arxiv.org/pdf/2609.04172
- Repositorio GitHub: https://github.com/Thinking-Space/One-Shot-OPD
- HF Paper: https://huggingface.co/papers/2609.04172
- Coleccion: https://huggingface.co/collections/Thinking-Space/one-shot-opd
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Profesor: https://huggingface.co/hbx/JustRL-DeepSeek-1.5B
- Dataset: https://huggingface.co/datasets/BytedTsinghua-SIA/DAPO-Math-17k
- Twitter: https://x.com/HBX_hbx/status/2095716853196747175
