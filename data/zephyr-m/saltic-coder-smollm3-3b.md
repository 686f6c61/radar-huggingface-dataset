# zephyr-m/saltic-coder-smollm3-3b

## Resumen
Saltic Coder · SmolLM es un ajuste fino (finetune) de SmolLM3-3B, desarrollado por el usuario zephyr-m, especializado en generar código en Saltic, un lenguaje de programación que compila a código nativo del procesador. El objetivo es que el modelo conozca el lenguaje sin necesidad de incluir documentación ni ejemplos en el prompt. Es relevante porque demuestra un caso de ajuste fino de bajo coste (LoRA con r=64 sobre una GPU T4 gratuita en Kaggle) para un lenguaje niche con licencia Apache 2.0 y pesos GGUF listos para servir con llama.cpp.

La arquitectura base es la de SmolLM3-3B (transformer, 3 mil millones de parámetros según el nombre y el modelo base, aunque el recuento de parámetros no está verificado), y el modelo se distribuye en GGUF (BF16, 6,2 GB) junto con el adaptador LoRA. El autor declara que no hay versiones cuantizadas porque el conocimiento de Saltic reside en una capa fina y la compresión lo degrada primero. La model card indica que el modelo no usa modo de razonamiento (sin etiquetas think) y responde directamente con código.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (basada en HuggingFaceTB/SmolLM3-3B) |
| Parametros totales | ~3B (según nombre del modelo; recuento de parámetros no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card (el ejemplo de llama-server usa -c 4096) |
| Tipos de cuantizacion | GGUF BF16; no se distribuyen versiones cuantizadas |
| Idiomas soportados | ru, en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (BF16) y adaptador LoRA |

## Arquitectura y entrenamiento
El modelo parte de SmolLM3-3B y se ha ajustado mediante LoRA con rango r = 64 utilizando Unsloth sobre una GPU T4 gratuita en Kaggle. El autor menciona en los tags GRPO y TRL, y en la tabla de versiones indica un entrenamiento "desde cero" sobre la base sin compresión con 610 pasos (full-v0.1). No se detalla el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO más allá de las referencias a GRPO en los tags.

Una innovación práctica del ajuste es la restricción del conocimiento del lenguaje al propio modelo: la documentación y los ejemplos no son necesarios en el prompt. El modelo responde directamente con código, sin modo de razonamiento ni etiquetas think. El examen de evaluación consta de 50 tareas, 4 intentos por tarea, con compilación real mediante el compilador de Saltic y verificación de la salida; las tareas del examen no aparecen en el entrenamiento.

## Capacidades
- Generación de código en Saltic orientada a compilación a código nativo.
- Generación de texto conversacional en ruso e inglés (tags ru, en; conversational).
- Respuesta directa con código en un único bloque `` ```saltic``` `` cuando se pide así.
- Conocimiento del lenguaje Saltic integrado en el modelo, sin documentación en el prompt.
- No dispone de modo de razonamiento: el autor indica explícitamente que la modelo no "piensa" antes de responder.
- No se declara soporte de tool calling, function calling, agentes, multi-step reasoning, visión ni audio.
- Capacidades multilingües limitadas a ruso e inglés según los metadatos.

## Casos de uso
- Generación de utilidades en Saltic: pedir al modelo programas pequeños (sumas, recorridos, conversiones) con una frase y la instrucción de responder en bloque saltic. Es adecuado porque el conocimiento del lenguaje está integrado y no requiere documentación en el prompt.
- Servicio local con llama.cpp: servir el GGUF BF16 mediante `llama-server` con `-ngl 99 -c 4096 --temp 0` y exponer la API en formato OpenAI. Adecuado para prototipos en local sin GPUs de gran VRAM.
- Integración en pipelines de compilación y verificación: generar código, compilarlo con el compilador de Saltic y validar la salida automáticamente, replicando el esquema del examen del autor (pass@1, pass@4, compile_rate).
- Educación y demos de lenguajes niche: mostrar generación de código para un lenguaje poco común en entornos de aprendizaje, dado que el modelo no usa modo de razonamiento y produce respuestas de código directas.
- Ajuste adicional del adaptador LoRA: el repositorio incluye la carpeta del adaptador para aplicar sobre SmolLM3-3B o continuar el entrenamiento con nuevos datos de Saltic.
- Evaluación comparativa de ajustes finos: usar el esquema de 50 tareas con compilación real para comparar versiones del modelo (full-v0.1 frente a futuras versiones) y medir estabilidad.
- Punto de partida para investigación en ajuste fino de bajo coste: LoRA r=64 con Unsloth sobre T4 gratuita, útil como referencia reproducible en entornos con recursos limitados.

## Benchmarks y rendimiento
Datos declarados por el autor (no verificados), sobre la versión full-v0.1 y el banco Saltic bench ступень 1 (14 tareas):

| Metrica | Valor |
|---|---|
| pass@1 (%) | 55.4 |
| pass@4 (%) | 78.6 |
| Tasa de compilación (%) | 78.6 |

Resultados adicionales de la model card: ступень 1 resuelve 11 de 14 tareas (no resuelve `hello`, `fizzbuzz`, `factorial`); ступень 2 resuelve 18 de 36 (pass@1 26 %). En el conjunto completo de 50 tareas: 29 de 50 resueltas, 34 % de intentos correctos y 70 % de compilación. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: el archivo GGUF BF16 pesa 6,2 GB; el tamaño exacto de memoria necesaria no está disponible en la información.
- GPU recomendadas: no se indican específicamente; el autor indica que el ajuste se hizo en una T4 gratuita de Kaggle y que el ejemplo de servidor usa `-ngl 99` (todas las capas en GPU) o `-ngl 20` si falta VRAM.
- Compatibilidad con consumer GPU: no confirmada explícitamente; con `-ngl 20` se reduce la descarga de capas a GPU, lo que permite ejecutar con menos VRAM aunque el rendimiento no está cuantificado.
- Opciones de despliegue: llama.cpp (llama-server con API compatible con OpenAI), y aplicación del adaptador LoRA sobre SmolLM3-3B en entornos con Hugging Face/Transformers (la librería declarada es gguf).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| saltic-coder-smollm3-3b (full-v0.1) | ~3B (no verificado) | no disponible | pass@1 55.4 %; pass@4 78.6 % en Saltic bench ступень 1 | apache-2.0 | GGUF BF16 + LoRA en Hugging Face |
| saltic-coder (Gemma) | no disponible | no disponible | no disponible | no disponible en esta ficha | enlace indicado en la model card |
| saltic-coder-granite-4.2-3b | no disponible | no disponible | no disponible | no disponible en esta ficha | enlace indicado en la model card |
| SmolLM3-3B (base) | ~3B | no disponible | no disponible | no disponible en esta ficha | HuggingFaceTB/SmolLM3-3B |

Los modelos hermanos (Gemma y Granite) y la base SmolLM3-3B se mencionan en la model card como alternativas, pero no se ofrecen datos comparativos en la información proporcionada.

## Limitaciones y advertencias
- Puede inventar sintaxis ante preguntas libres en chat: el conocimiento de Saltic depende del formato de petición esperado (tarea en una frase y petición de responder con código).
- Las tareas de ступень 2 se resuelven en aproximadamente la mitad de los casos o menos; pass@1 en ступень 2 es del 26 %.
- El conjunto de evaluación es pequeño (50 tareas): diferencias de una o dos tareas entre versiones pueden ser aleatorias.
- No hay versiones cuantizadas porque la compresión degrada el conocimiento de Saltic, que reside en una capa fina.
- No dispone de modo de razonamiento; el autor lo indica explícitamente.
- No se declaran capacidades de tool calling, agentes, visión, audio ni multi-step reasoning.
- Idiomas limitados a ruso e inglés según los metadatos; no hay indicación de soporte de español.
- Métricas de bench no verificadas por terceros (verificado: false).
- Licencia Apache 2.0, como la base, sin restricciones comerciales adicionales indicadas en la información disponible; los caveats de la base SmolLM3-3B no se detallan en esta información.

## Enlaces
- Hugging Face: https://huggingface.co/zephyr-m/saltic-coder-smollm3-3b
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
- Lenguaje Saltic: https://github.com/zephyr-m/saltic
- Repositorio de datos, examen y código de entrenamiento: https://github.com/zephyr-m/saltic-coder
- Modelo hermano Gemma: https://huggingface.co/zephyr-m/saltic-coder
- Modelo hermano Granite: https://huggingface.co/zephyr-m/saltic-coder-granite-4.2-3b
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Gráfica de entrenamiento: https://huggingface.co/zephyr-m/saltic-coder-smollm3-3b/resolve/main/charts/saltic-coder-smollm3-3b-full-v0.1.png
