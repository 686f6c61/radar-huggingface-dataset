# StickmanCharles/Aiken-Coder-7B-v1

## Resumen

Aiken-Coder-7B-v1 es un ajuste fino (fine-tune) del modelo Qwen/Qwen2.5-Coder-7B-Instruct, desarrollado por StickmanCharles (Charles Tao), orientado a la generación de código en Aiken, el lenguaje de contratos inteligentes de la blockchain de Cardano. El modelo se ha entrenado mediante QLoRA con 10.319 ejemplos de preguntas y respuestas sobre Aiken procedentes del dataset AmiBening/cardano-aiken-stdlib-v2-1 (licencia MIT), y apunta a Aiken v1.1 con librería estándar v2.2.1.

El modelo resuelve un nicho muy específico: la generación y asistencia en la escritura de validadores y funciones en Aiken, un lenguaje poco representado en los corpus de entrenamiento de los modelos generalistas. Su relevancia radica en que, aunque parte de una base de 7B parámetros, consigue 9 aprobados de 30 en el examen de Aiken (frente a 0 del Qwen2.5-Coder-7B-Instruct sin ajustar), lo que lo convierte en una alternativa ligera y desplegable localmente para tareas de desarrollo en Cardano.

Se trata de una release de investigación publicada el 1 de diciembre de 2026, con resultados del examen publicados de forma transparente, incluidos los fracasos. El autor advierte explícitamente de que no se debe desplegar en producción para contratos que manejen fondos reales sin revisión y auditoría.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen2.5-Coder-7B-Instruct, ajuste QLoRA) |
| Parametros totales | 7B (según el modelo base; recuento de parámetros no verificado por el autor) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (4,68 GB); adaptador LoRA (PEFT) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF Q4_K_M, adaptador LoRA/PEFT |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen2.5-Coder-7B-Instruct, un transformer denso de 7B parámetros. El ajuste se realizó con QLoRA en cuantización NF4, con rango 16, alpha 32, aplicado a todas las proyecciones de atención y MLP. La pérdida se calculó únicamente sobre las respuestas (loss on answers only) y se entrenó durante 1 época.

Los datos de entrenamiento son 10.319 ejemplos de preguntas y respuestas sobre Aiken procedentes del dataset AmiBening/cardano-aiken-stdlib-v2-1 (MIT). El objetivo es Aiken v1.1 y la librería estándar v2.2.1. No se menciona uso de RLHF, DPO ni técnicas como decodificación especulativa o atención lineal. El autor publica el archivo `loss_curve.png` y los resultados del examen de forma abierta, por lo que el entrenamiento y su evaluación son reproducibles.

## Capacidades

- Generación de código en Aiken para contratos inteligentes de Cardano.
- Orientado al formato conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Capacidad de escribir funciones (nivel 1), validadores simples (nivel 2) y validadores complejos que comprueban firmas, tiempo, tokens y salidas (nivel 3).
- Ajuste específico en Aiken v1.1 con librería estándar v2.2.1.
- No se dispone de información sobre soporte de tool calling, function calling, agentes, modo razonamiento (thinking), visión o audio.

## Casos de uso

- Asistencia local para desarrolladores de Cardano: el modelo puede generar esqueletos de funciones y validadores en Aiken para revisión manual antes de compilar, gracias a que está ajustado sobre la cadena de versiones Aiken v1.1 / stdlib v2.2.1.
- Generación de código offline en entorno controlado: al desplegarse con el GGUF Q4_K_M (4,68 GB) en Ollama, funciona sin conexión en máquinas de 8-16 GB de VRAM, útil para equipos que no pueden subir código a terceros.
- Educación y tutoring sobre Aiken: como el modelo responde a preguntas y respuestas (10.319 ejemplos de entrenamiento), puede servir como base para practicar la escritura de validadores en un entorno de estudio.
- Prototipado rápido de validadores: dada su capacidad en tareas de nivel 1 (8 aciertos de 10 en el examen), es apropiado para generar funciones simples que luego el desarrollador valida y termina con el compilador real.
- Pipeline de revisión previa al compilador: el modelo puede integrarse en un asistente que proponga código en Aiken y el desarrollador aplique las correcciones que señale el compilador Aiken v1.1.24.
- Comparación de modelos y investigación: por ser una release de investigación con benchmark transparente, sirve como baseline de fine-tuning LoRA de bajo coste sobre un modelo denso de 7B para un dominio de lenguaje escaso.
- Evaluación de técnicas QLoRA: el repositorio expone el adaptador LoRA y la curva de pérdida, lo que permite estudiar el efecto de un ajuste con pérdida solo en respuestas sobre un dominio concreto.

## Benchmarks y rendimiento

El autor publica un examen de Aiken de 30 tareas de programación con tests ocultos, corregidos por el compilador real (Aiken v1.1.24, stdlib v2.2.1). Una respuesta cuenta como aprobada solo si compila y pasa todos los tests de la tarea. Los resultados comparados con otros modelos:

| Modelo | Modo de respuesta | Aprobados (de 30) | Nivel 1 / 2 / 3 |
|---|---|---|---|
| Claude Sonnet 5.5 | agente, Medium | 30 | 10 / 10 / 10 |
| Gemini 4 Hy | agente, Medium | 30 | 10 / 10 / 10 |
| Gemini 3.8 Flash | agente, Medium | 19 | 10 / 5 / 4 |
| Claude Haiku 5.5 | agente, Medium | 15 | 10 / 4 / 1 |
| GPT-5.6 Terra | agente, Medium | 12 | 7 / 4 / 1 |
| **Aiken-Coder 7B v1** | single prompt | **9** | 8 / 1 / 0 |
| GPT-5.6 luna | agente, Medium | 8 | 6 / 2 / 0 |
| DeepSeek v4.1 Flash (high) | agente | 8 | 8 / 0 / 0 |
| DeepSeek v4.1 Flash (low) | agente | 8 | 8 / 0 / 0 |
| Aiken-Coder 7B v1-clean | single prompt | 4 | 4 / 0 / 0 |
| v0 (3B, marzo 2026) | single prompt | 2 entrenado / 0 publicado | no disponible |
| gpt-oss-120B | agente, Medium | 0 | 0 / 0 / 0 |
| Qwen2.5-Coder-7B-Instruct, Qwen3-8B, Qwen3.5-9B (sin ajustar) | single prompt | 0 | 0 / 0 / 0 |

Notas del autor sobre la comparación: los modelos externos se ejecutaron en modo agente (Google Antigravity, closed book, sin terminal ni navegador), mientras que Aiken-Coder y los Qwen respondían de forma independiente a cada prompt en Colab con decodificación greedy. El autor aclara que la tabla es una instantánea de una habilidad muy concreta y no un ranking generalista. La corrección se realizó el 30 de noviembre de 2026.

## Requisitos de hardware

- VRAM estimada: para el GGUF Q4_K_M (4,68 GB) se necesitan aproximadamente entre 6 y 8 GB de VRAM si se carga completo en GPU; para el ajuste en bf16/fp16 completo se necesita alrededor de 14-16 GB.
- GPU recomendadas: no disponibles en la información proporcionada; la ficha no detalla modelos concretos, aunque por tamaño del GGUF cabe en GPUs consumer como RTX 3060 (12 GB), RTX 4070 (12 GB) y superiores.
- Cabe en consumer GPU: sí, con el GGUF Q4_K_M de 4,68 GB cabe en GPUs de 8 GB o más en cuantización Q4_K_M.
- Opciones de despliegue: Ollama (con el `Modelfile` incluido en el repositorio), llama.cpp para el GGUF, vLLM/TGI para el modelo base/adapter PEFT (no se confirma compatibilidad explícita). El repositorio incluye `adapter/` (LoRA/PEFT) y `Modelfile`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Examen Aiken (de 30) | Disponibilidad |
|---|---|---|---|---|---|
| Aiken-Coder-7B-v1 (este) | 7B (base) | no disponible | Apache 2.0 | 9 (single prompt) | HF + GGUF + Ollama |
| Qwen2.5-Coder-7B-Instruct (base sin ajustar) | 7B | no disponible en la ficha | Apache 2.0 | 0 | HF |
| Aiken-Coder-7B-v1-clean | 7B | no disponible | no disponible en esta ficha | 4 | HF |
| Cardano-Aiken-by-Charles-Tao-v0 | 3B | no disponible | no disponible | 2/0 | HF |
| DeepSeek v4.1 Flash | no disponible | no disponible | no disponible | 8 | API |
| Gemini 3.8 Flash | no disponible | no disponible | no disponible | 19 | API |

No hay datos de MMLU, HumanEval o GSM8K en la información proporcionada. La comparación se centra en el examen específico de Aiken; los modelos de la nube (Claude, Gemini, GPT) quedan fuera del mismo modo de evaluación (agente vs single prompt), por lo que la comparación directa debe interpretarse con cautela.

## Limitaciones y advertencias

- Release de investigación: el autor advierte explícitamente de no desplegar el código generado en contratos con fondos reales sin revisión y auditoría.
- Bajo rendimiento en tareas complejas: en el examen de Aiken solo pasa 8 de 10 en nivel 1, 1 de 10 en nivel 2 y 0 de 10 en nivel 3, por lo que no es fiable para validadores complejos.
- Idiomas: el modelo solo soporta inglés (en) según la metadata; no se garantiza cobertura multilingüe.
- Longitud de contexto: no disponible en la información proporcionada; no se puede asumir la del modelo base sin verificación.
- Alucinación de imports: según la propia tabla del autor, modelos como Gemini o Claude fallaron por importaciones incorrectas (por ejemplo, `VerificationKeyHash` y `ScriptHash` importados de `cardano/address` en lugar de `aiken/crypto`). Este tipo de error de imports provoca que el módulo no compile aunque el validator sea correcto.
- Evaluación comparativa no homogénea: los modelos externos se evaluaron en modo agente (con herramientas cerradas), mientras que Aiken-Coder respondió en modo single prompt; esto no es una comparación directa de igual a igual.
- Sesgos: no se han publicado análisis específicos de sesgo en la información disponible.
- Recuento de parámetros sin verificar: la ficha advierte de que el alcance del recuento de parámetros no está verificado, por lo que no se debe inferir tamaño de pesos ni VRAM del mismo.
- Licencia Apache 2.0 permite uso comercial, pero el estado de "research release" y la falta de auditoría desaconsejan su uso en producción sensible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/StickmanCharles/Aiken-Coder-7B-v1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/AmiBening/cardano-aiken-stdlib-v2-1
- Variante v1-clean: https://huggingface.co/StickmanCharles/Aiken-Coder-7B-v1-clean
- Versión v0 (3B): https://huggingface.co/StickmanCharles/Cardano-Aiken-by-Charles-Tao-v0
- Sitio del autor: https://stickmancharles.com
- Sitio EchoForge: https://echoforgeef.com
- Documentación de Aiken: https://aiken-lang.org
