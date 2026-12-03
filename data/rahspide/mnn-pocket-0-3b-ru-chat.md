# Rahspide/MNN-Pocket-0.3B-RU-Chat

## Resumen

MNN-Pocket-0.3B-RU-Chat es un modelo de lenguaje de tipo asistente conversacional en ruso, desarrollado por el usuario Rahspide, que parte del modelo base de continuacion de texto `Rahspide/MNN-Pocket-0.3B-RU`. Con 302.830.976 parametros reales (303 M), emplea la arquitectura Qwen3 y una ventana de contexto de 40 960 posiciones. Su proposito es pasar de un modelo que "continua" texto a uno que "responde": un asistente de instrucciones en ruso y, de forma secundaria, en ingles.

La version v2.0, publicada el 25 de noviembre de 2026, reconstruye por completo la receta de ajuste supervisado (SFT) sobre el mismo modelo base. Frente a los 50 M tokens de la v1, la v2 usa 12,2 M tokens de SFT sobre un corpus filtrado de 8,5 M tokens unicos, con una capa sintetica de 1 014 ejemplos que respetan un formato explicito. El resultado declarado es una mejora de cumplimiento de requisitos de 2,52 a 3,81 sobre 5 en 90 prompts evaluados.

El modelo es relevante por su enfoque en despliegue on-device: su tamano de 303 M parametros, la disponibilidad de pesos GGUF (Q8_0, Q4_K_M y Q4_1) y su integracion con MNN lo situan como candidato para asistentes locales en dispositivos con recursos limitados, especialmente en el dominio del ruso, donde los modelos pequenos de calidad son escasos. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3 |
| Parametros totales | 302.830.976 (303 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 40 960 posiciones |
| Tipos de cuantizacion | GGUF Q8_0, Q4_K_M, Q4_1; safetensors en precision original |
| Idiomas soportados | Ruso (principal), ingles (replay) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |
| Tamano del repositorio | 2,9 GB |
| Plantilla de chat | ChatML (`<|im_start|>` / `<|im_end|>`) |
| Libreria | transformers |
| Modelo base | Rahspide/MNN-Pocket-0.3B-RU |
| Fecha de creacion | 2026-11-09 (v2.0 desde 2026-11-25) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de la familia Qwen3 con 303 M parametros y 40 960 posiciones de contexto. Parte del checkpoint de continuacion de texto `MNN-Pocket-0.3B-RU`, entrenado previamente con preentrenamiento continuado sobre 1.200 M tokens de texto en crudo en ruso, lo que permite que el SFT se centre unicamente en ensenar la forma conversacional sin tener que aprender el idioma desde cero. La plantilla ChatML se hereda del modelo base.

El ajuste supervisado de la v2.0 emplea 12,2 M tokens sobre un corpus de 8,5 M tokens unicos. La mezcla combina `IlyaGusev/saiga_scored` (9 723 dialogos filtrados mas 1 014 ejemplos de capa de formato, 4,85 M tokens) y `HuggingFaceH4/ultrachat_200k` como replay en ingles (6 000 dialogos, 3,67 M tokens). El muestreo es 85/15 ruso/ingles y el 35 % de las ranuras rusas proviene de la capa de formato. La perdida se calcula solo sobre tokens del asistente, enmascarando turnos de sistema y usuario. Los filtros aplicados a `saiga_scored` incluyen: solo ruso, descarte de filas marcadas `is_bad_by_regex`, descarte de puntuacion del dataset inferior a 6, dialogos de 80-6 000 caracteres y 2-8 turnos, descarte de respuestas sin palabra de contenido compartida con la pregunta, y eliminacion de personas de role-play. Las respuestas de mas de 600 tokens se truncan en frontera de frase. La capa de formato es sintetica: un modelo profesor respondio 1 014 preguntas rusas reservadas bajo una instruccion de formato explicita.

## Capacidades

- Generacion de texto conversacional en ruso con formato de asistente (respuesta a instrucciones, no continuacion).
- Seguimiento de instrucciones con requisitos de formato explicito (capa entrenada especificamente para ello).
- Conversacion multi-turno con contexto de hasta 40 960 tokens.
- Capacidad bilingue ruso-ingles, con el ruso como idioma principal y el ingles como idioma de replay.
- Respuestas de tipo Q&A y reescrituras cortas.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo thinking, vision ni audio.
- No se documenta capacidad de generacion de codigo o matematicas como objetivo de entrenamiento.

## Casos de uso

- Asistentes conversacionales locales en ruso: el modelo responde a mensajes de sistema y usuario en formato ChatML, adecuado para integrarse en aplicaciones de escritorio o moviles que requieran inferencia on-device sin conexion.
- Autocompletado y sugerencias de teclado en ruso: aunque el modelo esta orientado a responder, su base de continuacion permite usarlo en tareas de completado de prefijo si se emplea el checkpoint base `MNN-Pocket-0.3B-RU` en su lugar; para el chat se usaria este checkpoint.
- Q&A de dominio general en ruso: con 40 960 posiciones de contexto puede manejar documentos largos y conversaciones extensas en un solo prompt.
- Reescritura y resumen de textos cortos en ruso: el entrenamiento con respuestas truncadas en frontera de frase y la capa de formato lo hacen adecuado para tareas de transformacion de texto con requisitos de estructura.
- Prototipado rapido de asistentes bilingues ruso-ingles: el 15 % de replay en ingles permite mantener competencia basica en ingles sin sacrificar el rendimiento en ruso.
- Despliegue en entornos con CPU: los pesos GGUF Q4_K_M y Q4_1 alcanzan 84-85 tok/s en una CPU x86 de 16 hilos, lo que permite servir el modelo sin GPU en aplicaciones de baja concurrencia.
- Evaluacion e investigacion de SFT de bajo presupuesto: la documentacion detallada de la receta v1 frente a v2 sirve como referencia para estudiar el impacto de la calidad del corpus frente al volumen de tokens.

## Benchmarks y rendimiento

| Benchmark | Resultado | Contexto |
|---|---|---|
| ARC-Challenge | 26,2 % | Pesos publicos, medido por True Performance Network Workbench |
| Cumplimiento de requisitos (escala 1-5) | 3,81 (v2) frente a 2,52 (v1) | 90 prompts con requisito explicito, diferencia pareada +1,29 (t = 6,9, n = 90) |
| Velocidad de generacion | 84-85 tok/s | Builds Q4_K_M y Q4_1, CPU x86 de 16 hilos |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 303 M parametros, en FP16 el peso ronda los 0,6 GB y en Q4_K_M aproximadamente 0,2 GB, mas el coste de KV cache para 40 960 posiciones.
- GPU recomendadas: no se especifican; por tamano, cualquier GPU consumer con al menos 2-4 GB de VRAM puede alojar el modelo en cuantizacion.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna (RTX 3060, RTX 4090, etc.) en cuantizacion GGUF.
- Opciones de despliegue: llama.cpp y Ollama mediante los pesos GGUF; transformers para safetensors; MNN para despliegue on-device (build MNN disponible en el repositorio); text-generation-inference segun los tags del repositorio.
- Latencia y throughput: 84-85 tok/s en CPU x86 de 16 hilos con Q4_K_M y Q4_1. No se documenta throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| MNN-Pocket-0.3B-RU-Chat (este) | 303 M | 40 960 | ru, en | Apache 2.0 | Asistente ruso on-device, ARC-Challenge 26,2 % |
| Rahspide/MNN-Pocket-0.3B-RU | 303 M | 40 960 | ru, en | Apache 2.0 | Modelo base de continuacion de texto, no asistente |
| Qwen3 (familia base) | no disponible | no disponible | zh, en | no disponible | Arquitectura de referencia; el base MNN-Pocket es bilingue zh/en sin ruso |
| Modelos pequenos de chat en ruso | no disponible | no disponible | ru | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de datos de benchmarks comparativos con alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta entrenado principalmente en ruso; su competencia en ingles es limitada (solo 15 % de replay) y no se documenta soporte de otros idiomas.
- Riesgo de alucinacion inherente a un modelo de 303 M parametros; la model card no reporta tasas de factualidad.
- El benchmark ARC-Challenge de 26,2 % indica un rendimiento bajo en razonamiento, coherente con el tamano del modelo.
- No se documenta soporte de tool calling, agentes ni razonamiento multi-paso, por lo que no es adecuado para pipelines agenticos.
- El modelo base es de continuacion de texto; si se usa para autocompletado en lugar de chat, respondera en lugar de continuar, segun advierte el autor.
- La capa de formato se entreno con un modelo profesor sintetico; puede heredar sesgos o errores de ese profesor.
- Los datos de entrenamiento provienen de `saiga_scored` (licencia segun su propia model card) y `ultrachat_200k` (MIT); la licencia Apache 2.0 del modelo no exime de verificar las licencias de los datasets aguas arriba para uso comercial.
- El repositorio conserva los pesos v1 en la rama `v1`; verificar la version al descargar para reproducir resultados.
- No se documentan evaluaciones de sesgo, toxicidad ni seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Rahspide/MNN-Pocket-0.3B-RU-Chat
- Modelo base: https://huggingface.co/Rahspide/MNN-Pocket-0.3B-RU
- Rama v1: https://huggingface.co/Rahspide/MNN-Pocket-0.3B-RU-Chat/tree/v1
- Dataset Saiga: https://huggingface.co/datasets/IlyaGusev/saiga_scored
- Dataset UltraChat 200k: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
