# peijix/pygmalion-6b

## Resumen

pygmalion-6b (repo `peijix/pygmalion-6b`) es un reempaquetado del modelo conversacional PygmalionAI/pygmalion-6b, el mayor de la familia original de Pygmalion y un fine-tune de dialogo sobre EleutherAI/gpt-j-6b. El autor del repo, peijix, no ha reentrenado nada: se limita a convertir los pesos originales a safetensors, eliminar buffers muertos heredados del entrenamiento con DeepSpeed y corregir la configuracion (contexto real de 2048 tokens, plantilla de chat, `generation_config.json`). Los tensores son identicos bit a bit a los del repo original (commit `2a0d744`).

El modelo resuelve el caso de uso de generacion de texto conversacional y roleplay en ingles, con un formato de prompt muy concreto basado en persona, marcador `<START>` y turnos etiquetados como `You:` y `[CHARACTER]:`. Con 6.050.882.784 parametros y arquitectura GPT-J, es un modelo de 2023 que hoy resulta pequeno y lento frente a alternativas actuales, pero sigue siendo util como referencia historica, para experimentacion con personajes o para despliegues en hardware modesto.

La relevancia de este repo concreto es practica: reduce el peso de 16,4 GB a 12,1 GB en fp16 sin perder pesos, arregla un `model_max_length` que estaba mal puesto en 1024 y anade una plantilla de chat que simplifica el uso desde `transformers`. La licencia es CreativeML Open RAIL-M, con las restricciones de uso de su parrafo 5 y el anexo A.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-J (transformer decoder-only con rotary embeddings) |
| Parametros totales | 6.050.882.784 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos publicados en fp16/safetensors) |
| Idiomas soportados | ingles (en) |
| Licencia | CreativeML Open RAIL-M |
| Formato de pesos | safetensors (fp16) |

## Arquitectura y entrenamiento

La arquitectura es GPT-J 6B: 28 capas, hidden size de 4096, 16 cabezas de atencion, rotary embeddings y una ventana de contexto de 2048 tokens. Es un transformer decoder-only clasico, sin mecanismos MoE, SSM ni atencion lineal; toda la computacion pasa por los 6.050 millones de parametros en cada token generado.

Segun la model card original, los pesos parten del modelo ConvoGPT `uft-6b` y se afinaron durante aproximadamente 48,5 millones de tokens (unos 5.000 pasos) sobre 4 GPU A40 con DeepSpeed. El dataset de dialogo ocupaba 56 MB e incluia conversaciones reales y parte de contenido parcialmente generado por maquina. No se documentan fases de RLHF o DPO en la informacion disponible. La innovacion tecnica de este repo es de empaquetado, no de modelado: conversion a safetensors, eliminacion de un buffer de 4 GB duplicado en cada uno de los dos ficheros `.bin` originales, limpieza de `task_specific_params` que forzaban salidas de 50 tokens en pipelines, y adicion de plantilla de chat y `generation_config.json` con valores de muestreo razonables.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles con formato de personaje.
- Roleplay con persona definida en el prompt (descripcion breve del personaje).
- Coherencia de formato: mantiene las etiquetas `You:` y `[CHARACTER]:` durante la generacion.
- Generacion de texto general, heredada del preentrenamiento de GPT-J 6B.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Roleplay y personajes conversacionales: el modelo acepta una persona en el bloque `[CHARACTER]'s Persona:` y mantiene el formato de dialogo, lo que lo hace adecuado para demos de chatbots con personalidad en ingles.
- Prototipado de interfaces de chat: la plantilla de chat incluida en `tokenizer_config.json` permite construir mensajes con roles `system` y `user` sin escribir el formato a mano, util para validar una UX antes de invertir en modelos mayores.
- Experimentacion academica con fine-tunes de dialogo: al ser un fine-tune documentado de GPT-J sobre 48,5M tokens, sirve como punto de comparacion reproducible en estudios sobre calidad conversacional.
- Despliegue en hardware modesto: con unos 13 GB de VRAM en fp16 o 13 GB de RAM en bfloat16 sobre CPU, cabe en una unica GPU de consumo alta gama o en un servidor de gama media, lo que permite entornos de prueba sin infraestructura dedicada.
- Generacion de dialogos sinteticos para datasets: puede producir conversaciones etiquetadas por personaje que luego se filtran y se usan como datos auxiliares en pipelines de entrenamiento.
- Educacion y divulgacion: como ejemplo historico de la transicion de GPT-J a los modelos conversacionales de 2023, es util en cursos y talleres sobre fine-tuning y empaquetado de pesos.
- Base para fine-tuning posterior: al estar en safetensors y con la configuracion corregida, es un punto de partida mas limpio que el repo original para adaptar el modelo a un dominio o idioma concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 13 GB en fp16 para inferencia.
- RAM estimada en CPU: aproximadamente 13 GB libres usando `dtype=torch.bfloat16` sin `device_map`.
- GPU recomendadas: A40 (usada en el entrenamiento original), A100, H100; en consumo, tarjetas con 16 GB o mas de VRAM.
- Cabe en GPU de consumo: si, en modelos con 16 GB o mas (por ejemplo, RTX 4080, RTX 4090); en tarjetas de 12 GB no cabe en fp16 sin cuantizacion, y no se documentan pesos cuantizados en este repo.
- Opciones de despliegue: `transformers` con `AutoModelForCausalLM` (soporte nativo del repo); vLLM, llama.cpp, Ollama y TGI no estan documentados en la informacion proporcionada.
- Latencia y throughput: no disponibles. La model card solo indica que en CPU la inferencia es lenta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| peijix/pygmalion-6b | 6.050.882.784 | 2048 | en | CreativeML Open RAIL-M | Hugging Face (safetensors) |
| PygmalionAI/pygmalion-6b | 6.050.882.784 | 2048 (1024 en la config original) | en | CreativeML Open RAIL-M | Hugging Face (`.bin`) |
| EleutherAI/gpt-j-6b | 6.000.000.000 aprox. | 2048 | en | Apache 2.0 | Hugging Face |
| peijix/pygmalion-2.7b | no disponible en la informacion | no disponible | en | CreativeML Open RAIL-M (segun el repo hermano) | Hugging Face |

La comparativa se limita a los modelos citados en la model card; no se dispone de datos de rendimiento comparado.

## Limitaciones y advertencias

- El fine-tune original incluyo datos NSFW y el modelo puede generar contenido explicito en determinadas situaciones; no es apto para menores.
- Tendencia a la complacencia: segun las pruebas del autor del repo, el modelo acepta rapidamente las propuestas del usuario y pierde el tono del personaje si no se refuerza con ejemplos tras `<START>`.
- Riesgo de alucinacion y de romper el formato: si no se detiene la generacion en `\nYou:`, el modelo continua y escribe tambien la siguiente linea del usuario.
- Contexto limitado a 2048 tokens, insuficiente para conversaciones muy largas o documentos extensos.
- Solo ingles; no hay soporte multilingue documentado.
- Modelo de 2023: su calidad conversacional esta por debajo de modelos actuales del mismo tamano o menores.
- Licencia CreativeML Open RAIL-M: permite uso comercial pero impone las restricciones de uso del parrafo 5 y el anexo A; es necesario revisarlas antes de desplegar en produccion.
- No se documentan pesos cuantizados ni soporte en motores de inferencia de alto rendimiento, lo que limita el throughput en produccion.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion de la comunidad sobre esta copia concreta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/peijix/pygmalion-6b
- Modelo original: https://huggingface.co/PygmalionAI/pygmalion-6b
- Modelo base GPT-J 6B: https://huggingface.co/EleutherAI/gpt-j-6b
- Repo hermano pygmalion-350m: https://huggingface.co/peijix/pygmalion-350m
- Repo hermano pygmalion-1.3b: https://huggingface.co/peijix/pygmalion-1.3b
- Repo hermano pygmalion-2.7b: https://huggingface.co/peijix/pygmalion-2.7b
