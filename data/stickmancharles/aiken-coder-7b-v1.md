# StickmanCharles/Aiken-Coder-7B-v1

## Resumen

Aiken-Coder-7B-v1 es un modelo de lenguaje de 7.615.616.512 parametros desarrollado por StickmanCharles (Charles Tao) como proyecto de investigacion personal. Se trata de un ajuste fino del modelo base Qwen2.5-Coder-7B-Instruct mediante QLoRA para especializarlo en Aiken, el lenguaje de contratos inteligentes de la blockchain Cardano. El modelo busca resolver la escasez de asistencia especializada para un lenguaje de nicho con poca representacion en los corpus de entrenamiento generalistas.

El ajuste se realizo sobre el dataset AmiBening/cardano-aiken-stdlib-v2-1 (licencia MIT), compuesto por 10.319 pares de pregunta y respuesta sobre Aiken v1.1 y su biblioteca estandar v2.2.1. El autor publica de forma transparente tanto los resultados del entrenamiento como las pruebas de evaluacion, incluyendo los casos en los que el modelo falla.

Es relevante porque demuestra un flujo de especializacion de bajo coste (QLoRA sobre un modelo de 7B) aplicado a un dominio tecnico muy concreto, y porque ofrece una evaluacion honesta frente a modelos frontera en una tarea de programacion con compilador real. La licencia Apache 2.0 del modelo base se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen2.5-Coder-7B-Instruct) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (4,68 GB); adaptador LoRA en PEFT; safetensors |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, GGUF, adaptador LoRA (PEFT) |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura transformer decoder-only de Qwen2.5-Coder-7B-Instruct y se especializa mediante QLoRA en cuantizacion NF4, con rango 16, alpha 32 y adaptadores aplicados a todas las proyecciones de atencion y MLP. El entrenamiento se realizo durante una sola epoca, calculando la perdida unicamente sobre las respuestas (loss on answers only), lo que concentra el aprendizaje en la generacion de codigo Aiken y no en la reproduccion de las preguntas.

El corpus de entrenamiento son 10.319 ejemplos del dataset AmiBening/cardano-aiken-stdlib-v2-1, orientado a Aiken v1.1 y la biblioteca estandar v2.2.1. No se documentan en la informacion disponible el numero total de tokens de entrenamiento, la composicion detallada del dataset ni fases de RLHF o DPO posteriores al ajuste supervisado. El repositorio incluye la curva de perdida (loss_curve.png) como parte de la publicacion de resultados.

## Capacidades

- Generacion de codigo en Aiken, el lenguaje de contratos inteligentes de Cardano, incluyendo funciones, validadores y comprobaciones de firmas, tiempo, tokens y salidas.
- Generacion de texto y respuestas conversacionales (pipeline text-generation, marcado como conversational).
- Razonamiento sobre logica de validadores on-chain en el contexto de la biblioteca estandar de Aiken v2.2.1.
- Capacidad de ejecucion local mediante GGUF Q4_K_M y Ollama (incluye Modelfile).
- Capacidad de ajuste adicional o reutilizacion del adaptador LoRA publicado (carpeta adapter/).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada (la evaluacion del modelo se realizo con prompt unico, no como agente).
- Capacidades multilingues: limitadas al ingles segun la metadata del modelo.
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Asistencia a desarrolladores de Cardano en el editor: el modelo puede generar borradores de funciones y validadores Aiken a partir de una descripcion en lenguaje natural, reduciendo el tiempo de escritura de codigo repetitivo en un lenguaje de nicho con poca documentacion en modelos generalistas.
- Generacion de validadores basicos: adecuado para tareas de nivel 1 (funciones simples) y, en menor medida, validadores sencillos de nivel 2, segun los resultados de la evaluacion del autor (8 de 10 aciertos en nivel 1).
- Prototipado rapido de contratos: util para explorar estructuras de validadores antes de una revision manual, dado que el modelo domina la sintaxis de Aiken v1.1 y la stdlib v2.2.1.
- Formacion y aprendizaje: sirve como tutor para quienes se inician en Aiken, generando ejemplos de codigo que el estudiante puede compilar y contrastar con el compilador real.
- Despliegue local en entornos con requisitos de privacidad: al distribuirse en GGUF Q4_K_M (4,68 GB) y con Modelfile para Ollama, puede ejecutarse en estaciones de trabajo sin enviar codigo a servicios externos.
- Base para ajustes posteriores: el adaptador LoRA publicado permite a otros equipos continuar el ajuste con datos propios de su organizacion sin partir de cero.
- Generacion de tests y ejemplos de uso: puede producir casos de prueba y fragmentos de codigo auxiliar alrededor de un validador, siempre con verificacion manual.

## Benchmarks y rendimiento

El autor publica los resultados en el "Aiken exam": 30 tareas de programacion con tests ocultos, corregidas por el compilador real (Aiken v1.1.24, stdlib v2.2.1). Una respuesta solo cuenta como aprobada si compila y supera todos los tests ocultos de su tarea. Los modelos externos se evaluaron como agentes en Google Antigravity (closed book, sin terminal ni navegador); Aiken-Coder y los modelos Qwen se evaluaron con prompt unico y decodificacion greedy en Colab.

| Modelo | Modo | Aprobadas (de 30) | Nivel 1 / 2 / 3 |
|---|---|---|---|
| Claude Sonnet 5.5 | agente, Medium | 30 | 10 / 10 / 10 |
| Gemini 4 Hy | agente, Medium | 30 | 10 / 10 / 10 |
| Gemini 3.8 Flash | agente, Medium | 19 | 10 / 5 / 4 |
| Claude Haiku 5.5 | agente, Medium | 15 | 10 / 4 / 1 |
| GPT-5.6 Terra | agente, Medium | 12 | 7 / 4 / 1 |
| Aiken-Coder 7B v1 (este modelo) | prompt unico | 9 | 8 / 1 / 0 |
| GPT-5.6 luna | agente, Medium | 8 | 6 / 2 / 0 |
| DeepSeek v4.1 Flash, high | agente | 8 | 8 / 0 / 0 |
| DeepSeek v4.1 Flash, low | agente | 8 | 8 / 0 / 0 |
| Aiken-Coder 7B v1-clean | prompt unico | 4 | 4 / 0 / 0 |
| v0 (3B, marzo 2026) | prompt unico | 2 entrenado / 0 publicado | no disponible |
| gpt-oss-120B | agente, Medium | 0 | 0 / 0 / 0 |
| Qwen2.5-Coder-7B-Instruct, Qwen3-8B, Qwen3.5-9B (sin ajuste) | prompt unico | 0 | 0 / 0 / 0 |

El autor advierte que la tabla refleja una habilidad muy concreta y no un ranking general. Senala que un unico import incorrecto (por ejemplo, importar `VerificationKeyHash` o `ScriptHash` desde `cardano/address` en lugar de `aiken/crypto`) impide compilar todo el modulo; como diagnostico, al corregir solo ese import, Gemini 3.8 Flash subio de 19 a 29, Claude Haiku 5.5 de 15 a 24 y GPT-5.6 Terra de 12 a 22. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5-6 GB con la cuantizacion GGUF Q4_K_M (4,68 GB de pesos) y margen para el contexto; el adaptador LoRA en PEFT junto con el modelo base en precision completa requiere del orden de 15-16 GB en FP16.
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas para Q4_K_M (RTX 3060 Ti, RTX 4060, RTX 4070); A100 o H100 para servir el modelo en precision completa o con mayor paralelismo.
- Cabe en GPU consumer: si, en modelos con al menos 8 GB de VRAM usando Q4_K_M.
- Opciones de despliegue: Ollama (el repositorio incluye Modelfile), llama.cpp con el GGUF, vLLM o TGI con los pesos safetensors, y PEFT para cargar el adaptador sobre Qwen2.5-Coder-7B-Instruct.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Resultado en Aiken exam | Licencia |
|---|---|---|---|---|---|
| Aiken-Coder-7B-v1 | 7,62 B | no disponible | Aiken / Cardano (QLoRA) | 9/30 (prompt unico) | apache-2.0 |
| Qwen2.5-Coder-7B-Instruct | 7 B (aprox.) | no disponible | Codigo general | 0/30 (prompt unico) | no disponible en la informacion |
| Aiken-Coder-7B-v1-clean | 7,62 B (aprox.) | no disponible | Aiken / Cardano | 4/30 (prompt unico) | no disponible en la informacion |
| Cardano-Aiken-by-Charles-Tao-v0 | 3 B | no disponible | Aiken / Cardano | 2/30 entrenado, 0/30 publicado | no disponible en la informacion |

La comparativa con modelos frontera (Claude Sonnet 5.5, Gemini 4 Hy, Gemini 3.8 Flash, GPT-5.6, DeepSeek v4.1) figura en la seccion de benchmarks; conviene recordar que esos modelos se evaluaron como agentes y Aiken-Coder con prompt unico, por lo que la comparacion no es homogenea.

## Limitaciones y advertencias

- Es una version de investigacion: el propio autor advierte de no desplegar el codigo generado en contratos que custodien fondos reales sin revision y auditoria.
- El modelo se evalua con prompt unico y no como agente; no puede ejecutar el compilador ni corregir errores por si mismo, algo que un desarrollador humano haria en segundos.
- Rendimiento limitado en tareas complejas: 0 aciertos en nivel 3 y 1 en nivel 2 en el examen del autor, frente a 8 en nivel 1.
- Errores de importacion frecuentes en la stdlib v2.2.1 (por ejemplo, `VerificationKeyHash` y `ScriptHash` desde modulos incorrectos), que invalidan modulos completos.
- Riesgo de alucinacion en APIs, modulos y firmas de funciones de Aiken no vistas durante el entrenamiento.
- Idioma limitado al ingles segun la metadata; no se documenta soporte de castellano.
- Longitud de contexto no documentada, lo que dificulta planificar su uso en ficheros grandes.
- Sesgos conocidos: no documentados en la informacion disponible.
- Licencia Apache 2.0 heredada del modelo base; conviene verificar las condiciones del dataset de entrenamiento (MIT) y del modelo base antes de un uso comercial.
- Dataset y evaluacion de nicho: los resultados no son extrapolables a otros lenguajes ni a tareas generales de codigo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/StickmanCharles/Aiken-Coder-7B-v1
- Version clean: https://huggingface.co/StickmanCharles/Aiken-Coder-7B-v1-clean
- Version anterior v0 (3B): https://huggingface.co/StickmanCharles/Cardano-Aiken-by-Charles-Tao-v0
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/AmiBening/cardano-aiken-stdlib-v2-1
- Lenguaje Aiken: https://aiken-lang.org
- Web del autor: https://stickmancharles.com
- Web del proyecto: https://echoforgeef.com
