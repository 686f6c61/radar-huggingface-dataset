# OpenMOSS-Team/ETA0-preview-27B-1204

## Resumen

ETA0-preview-27B-1204 es un modelo multimodal de tipo imagen-texto-a-texto desarrollado por OpenMOSS-Team, orientado a robótica y uso de herramientas (tool calling). Se trata de un ajuste fino del checkpoint step6000 de ETA0-preview-27B, sobre el que se han realizado 1.575 pasos adicionales de entrenamiento con datos XML de llamadas a herramientas. El resultado es el checkpoint `hf-step-0001575` de esa continuación de entrenamiento.

El modelo parte de la arquitectura Qwen3.5 (clase `Qwen3_5ForConditionalGeneration`) y cuenta con 27.356.728.560 parámetros totales, exportados en precisión BF16 sin cuantizar en 18 shards de Safetensors. La configuración declara un límite de contexto de 262.144 tokens, aunque el autor advierte que ese límite configurado no constituye por sí mismo una evaluación del comportamiento en todas las longitudes de contexto.

Es relevante ahora porque combina capacidades de visión-lenguaje con entrenamiento específico en tool calling, un perfil poco habitual en modelos de este tamaño y con licencia Apache 2.0. Al ser una release de entrenamiento continuado, las puntuaciones del modelo original step6000 no deben atribuirse a este checkpoint sin una evaluación independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (`Qwen3_5ForConditionalGeneration`), transformer multimodal imagen-texto-a-texto |
| Parametros totales | 27.356.728.560 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (límite configurado) |
| Tipos de cuantizacion | no disponible (export publicado en BF16 sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (18 shards, BF16) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Qwen3.5 para generación condicional multimodal, registrada en la configuración como `Qwen3_5ForConditionalGeneration` con versión de Transformers 5.12.1. Procesa entradas de imagen y texto y genera texto, lo que lo sitúa en la categoría de modelos visión-lenguaje. El repositorio incluye configuración, tokenizador, procesador y plantilla de chat, que deben usarse tal cual para formatear las peticiones.

El entrenamiento parte de ETA0-preview-27B (checkpoint step6000) y continúa durante 1.575 pasos adicionales con datos XML de tool-call. El modelo es un derivado ajustado de Qwen3.8-27B a través de ETA0-preview-27B, con pesos modificados por el entrenamiento adicional. No se detalla en la información disponible la composición del dataset, el volumen de tokens ni si hubo RLHF o DPO. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto y razonamiento multimodal a partir de entradas de imagen y texto.
- Tool calling / function calling, reforzado específicamente mediante entrenamiento con datos XML de llamadas a herramientas.
- Comprensión de imágenes (pipeline image-text-to-text).
- Conversación multi-turno (etiqueta conversational).
- Orientación a robótica, según las etiquetas del repositorio.
- Ventana de contexto configurada de hasta 262.144 tokens.
- Capacidades multilingües: no disponible.
- Modo thinking, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Agentes robóticos con percepción visual: el modelo puede interpretar imágenes del entorno y emitir llamadas a herramientas en formato XML para controlar acciones, gracias a su entrenamiento específico en tool calling.
- Automatización de flujos con herramientas externas: integrado en un orquestador, traduce instrucciones en lenguaje natural a llamadas de función estructuradas para APIs, bases de datos o servicios.
- Asistentes multimodales de atención al cliente: gestiona conversaciones multi-turno con imágenes adjuntas (capturas, fotos de producto) dentro de una ventana de contexto amplia.
- Análisis documental con imágenes: extrae y razona sobre información de documentos escaneados o capturas combinando visión y texto.
- Pipelines de agentes multi-paso: su contexto de 262.144 tokens permite mantener historiales largos de razonamiento y resultados de herramientas en tareas encadenadas.
- Prototipado en robótica de investigación: sirve como modelo de rollout e inferencia en entornos de simulación o laboratorio, con pesos BF16 listos para transformers.
- Evaluación comparativa de tool calling: útil como referencia para estudiar el efecto del entrenamiento adicional con datos XML frente al checkpoint base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que las puntuaciones del modelo original step6000 no deben atribuirse a este checkpoint sin una evaluación separada.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 55 GB solo para pesos (27,36 mil millones de parámetros × 2 bytes), más memoria para KV cache y activaciones.
- El tamaño del repositorio (54,7 GB) confirma que la inferencia en BF16 requiere GPU de clase数据中心 con al menos 80 GB para contextos moderados.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU para contexto largo; en consumer GPU no cabe en BF16.
- Cuantización: no se publican versiones GGUF ni cuantizadas; sería necesario generarlas para intentar desplegar en GPUs de consumo (por ejemplo, RTX 4090 de 24 GB) con cuantizaciones de 4 bits, sin garantía documentada.
- Opciones de despliegue: transformers (librería declarada); vLLM, llama.cpp, Ollama o TGI no están confirmados en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| ETA0-preview-27B-1204 | 27,36 B | 262.144 | Apache 2.0 | Visión-lenguaje + tool calling para robótica | Hugging Face (transformers) |
| ETA0-preview-27B (step6000) | 27,36 B (mismo base) | 262.144 | Apache 2.0 | Visión-lenguaje base | Hugging Face |
| Qwen3.8-27B | 27 B (aproximado, según card) | no disponible | no disponible en la información | Modelo base del linaje | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Es una release de entrenamiento continuado: no hay evaluación publicada de este checkpoint y no deben heredarse las métricas del step6000.
- El límite de contexto de 262.144 tokens es una configuración; el comportamiento real en contextos largos depende del runtime y de la memoria disponible.
- No se documentan idiomas soportados, sesgos conocidos ni tasas de alucinación.
- El entrenamiento adicional se centró en datos XML de tool-call, lo que puede especializar en exceso el formato de las llamadas y degradar otros comportamientos no evaluados.
- Licencia Apache 2.0 permite uso comercial, pero al ser un derivado de Qwen3.8-27B conviene revisar las condiciones del linaje completo.
- No se ofrecen pesos cuantizados ni formatos GGUF, lo que limita el despliegue en hardware de consumo.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha, por lo que no existe validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/OpenMOSS-Team/ETA0-preview-27B-1204
- Modelo base: https://huggingface.co/OpenMOSS-Team/ETA0-preview-27B
- Repositorio del autor: https://huggingface.co/OpenMOSS-Team
