# Thox-ai/ThoxHeretic-1.7B-v2

## Resumen

ThoxHeretic-1.7B-v2 es un modelo de generacion de texto de 1.700 millones de parametros desarrollado por THOX.ai LLC, destilado a partir del modelo profesor ThoxOpen-8B-Heretic (en cuantizacion Q8_0) sobre la base de Qwen/Qwen3-1.7B. Su objetivo es ofrecer un asistente conversacional pequeno para chat local y redaccion de borradores en dispositivos con recursos limitados, incluyendo hardware embebido y movil.

La release se distribuye en tres cuantizaciones GGUF (Q4_0, Q4_K_M y Q8_0) para Ollama, ademas de una build MLX de 4 bits para Apple Silicon e iPhone. La ventana de contexto configurada en los despliegues publicados es de 4.096 tokens. El modelo se publica bajo licencia Apache-2.0, lo que permite uso comercial sin restricciones adicionales.

Es relevante por su enfoque de destilacion de conocimiento hacia un modelo de 1,7B optimizado para ejecucion on-device, con builds verificadas para placas Allwinner A733 con 4 GB y 12 GB de RAM, y con soporte de tool calling nativo evaluado por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3-1.7B) |
| Parametros totales | 1,7B (segun nombre del modelo y base Qwen/Qwen3-1.7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens (configurado en los despliegues publicados) |
| Tipos de cuantizacion | Q4_0 (1,05 GB), Q4_K_M (1,11 GB), Q8_0 (1,83 GB), MLX 4-bit |
| Idiomas soportados | Ingles (segun model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, GGUF, MLX |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Qwen3-1.7B y aplica destilacion de conocimiento desde el profesor ThoxOpen-8B-Heretic en cuantizacion Q8_0. El entrenamiento consistio en un LoRA fusionado de rango 64 (r64), durante 1 epoca y 250 pasos de optimizacion. El dataset indicado en los metadatos es HuggingFaceH4/ultrachat_200k, y la referencia bibliografica asociada es el paper de destilacion de Hinton et al. (arXiv:1503.02531).

El estudiante aprende de las respuestas y preferencias de tokens del profesor manteniendo su arquitectura base. No se detalla en la informacion disponible si hubo fases adicionales de RLHF, DPO o ajuste por preferencias, ni la composicion exacta del dataset de entrenamiento mas alla de ultrachat_200k.

## Capacidades

- Generacion de texto para chat local, resumenes cortos y redaccion de borradores.
- Tool calling / function calling nativo (evaluado por el autor con metricas de llamadas nativas y exactas).
- Razonamiento matematico basico (evaluado en GSM8K y MATH niveles 1-4, aunque sin puntuaciones por cuantizacion publicadas).
- Razonamiento de sentido comun y cientifico (evaluado en ARC-C).
- Modo de pensamiento configurable: la model card indica desactivar el pensamiento (`--think=false` en Ollama) para reproducir los ajustes de generacion reportados, lo que implica soporte de etiquetas think en el modelo base.
- Ejecucion on-device en hardware embebido (Allwinner A733) y en iPhone mediante MLX 4-bit.
- Capacidades multilingues limitadas al ingles segun la model card.

## Casos de uso

- Chat local en dispositivos embebidos: el modelo cabe en 1.764 MiB de memoria de runtime con cache de 4K en Q4_K_M, por lo que puede ejecutarse en placas Allwinner A733 con 4 GB de RAM (ThoxAir, ThoxClip) para asistentes conversacionales sin conexion.
- Asistente de redaccion en aplicaciones de iPhone: la build MLX 4-bit permite integrar generacion de texto en apps nativas de Apple Silicon con bajo consumo de memoria.
- Resumen de notas de proyecto: con 4.096 tokens de contexto, puede resumir documentos cortos y notas de reunion en flujos de trabajo personales o de pequeno equipo.
- Generacion de borradores de correos y mensajes: adecuado para completar o reescribir textos cortos en herramientas de productividad locales.
- Integracion con tool calling en agentes ligeros: soporta llamadas a funciones nativas, lo que permite conectarlo a APIs locales en pipelines de automatizacion sencillos.
- Prototipado rapido de asistentes conversacionales: al estar disponible en Ollama con tags versionados y en transformers, sirve para validar ideas de producto antes de escalar a modelos mayores.
- Evaluacion de destilacion en investigacion: al publicar comparativas base-vs-estudiante en el mismo entorno (NVIDIA A10G, pensamiento desactivado), es util como caso de estudio de destilacion de 8B a 1,7B.

## Benchmarks y rendimiento

La model card indica que las puntuaciones por cuantizacion (GSM8K, MATH L1-4, ARC-C, tool calls) estan marcadas como no disponibles ("–"). Se menciona que las tres cuantizaciones se probaron como smoke test de generacion de texto y que los resultados base-vs-estudiante provienen del entorno de evaluacion del entrenamiento en NVIDIA A10G con pensamiento desactivado, pero los valores numericos no aparecen en la informacion proporcionada.

| Metrica | Q4_0 | Q4_K_M | Q8_0 |
|---|---|---|---|
| Tamano de fichero | 1,05 GB | 1,11 GB | 1,83 GB |
| GSM8K | no disponible | no disponible | no disponible |
| MATH L1-4 | no disponible | no disponible | no disponible |
| ARC-C | no disponible | no disponible | no disponible |
| Tool calls (native / exact) | no disponible | no disponible | no disponible |

No se han publicado resultados numericos de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia (texto + cache 4K, excluyendo SO y proyector de vision):
  - Q4_K_M: 1.764 MiB.
  - Q8_0: 2.451 MiB.
- GPU recomendadas: NVIDIA A10G fue usada por el autor para la evaluacion; no se especifican otras GPU recomendadas.
- Cabe en GPU de consumo: si, al tratarse de un modelo de 1,7B cuantizado (1,05-1,83 GB), es compatible con GPU de consumo con 4 GB o mas de VRAM, aunque no se listan modelos concretos en la informacion disponible.
- Opciones de despliegue: Ollama (tags `latest` = Q4_K_M y `v2-q8_0`), llama.cpp via GGUF, MLX para Apple Silicon, transformers con safetensors, y endpoint local de chat de Ollama (`/api/chat`).
- Dispositivos verificados por el autor: Allwinner A733 + XIAO ESP32-S3 Sense con 4 GB (ThoxAir, ThoxClip) y Allwinner A733 con 12 GB (ThoxMini), todos con contexto 4.096.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ThoxHeretic-1.7B-v2 | 1,7B | 4.096 | Apache-2.0 | HF, Ollama, MLX | Destilado de ThoxOpen-8B-Heretic; builds on-device |
| Qwen/Qwen3-1.7B (base) | 1,7B | no disponible en esta ficha | Apache-2.0 | HF | Modelo base del que deriva el estudiante; sin destilacion |
| ThoxOpen-8B-Heretic (profesor) | 8B (segun nombre) | no disponible | no disponible | no disponible | Profesor usado en Q8_0 para la destilacion |

No se dispone de datos suficientes en la informacion proporcionada para comparar rendimiento numerico con alternativas de la misma categoria.

## Limitaciones y advertencias

- Riesgo de alucinacion: la model card advierte explicitamente de que el modelo puede omitir detalles, malinterpretar instrucciones y producir errores con confianza.
- Idiomas: solo ingles segun la model card; no se garantiza calidad en castellano ni en otros idiomas.
- Contexto limitado a 4.096 tokens en los despliegues publicados, insuficiente para documentos largos o conversaciones extensas.
- Evaluacion de seguridad limitada: la evaluacion de rechazos cuenta marcadores de texto en dos conjuntos de prompts y no mide correccion factual ni seguridad real de las respuestas.
- Benchmarks incompletos: las puntuaciones por cuantizacion no estan publicadas, lo que dificulta estimar el impacto de la cuantizacion en calidad.
- Uso comercial: la licencia Apache-2.0 lo permite, pero conviene revisar los terminos de la licencia del modelo base Qwen3-1.7B por si impone condiciones adicionales no reflejadas en esta ficha.
- En produccion: revisar manualmente el material generado antes de aplicarlo a tareas con consecuencias, segun recomienda el propio autor.
- La model card incluye notas del fundador y de la Chief Agentic Officer sobre politicas internas de la empresa; no afectan a la licencia pero conviene tenerlas en cuenta al evaluar el proyecto.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/ThoxHeretic-1.7B-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Paper de destilacion referenciado: https://arxiv.org/abs/1503.02531
- Imagen de badges y evidencias: https://huggingface.co/Thox-ai/ThoxHeretic-1.7B-v2/resolve/main/assets/thoxheretic-1.7b-v2-badges.png
- Diagrama teacher-to-device: https://huggingface.co/Thox-ai/ThoxHeretic-1.7B-v2/resolve/main/assets/thoxheretic-1.7b-v2-stack.png
- Grafica de memoria por dispositivo: https://huggingface.co/Thox-ai/ThoxHeretic-1.7B-v2/resolve/main/assets/devices.png
