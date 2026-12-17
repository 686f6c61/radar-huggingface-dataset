# Thox-ai/ThoxHeretic-0.6B-v2

## Resumen

ThoxHeretic-0.6B-v2 es un modelo de lenguaje pequeno (0,6B parametros) desarrollado por THOX.ai LLC, obtenido mediante destilacion de conocimiento del modelo profesor ThoxOpen-8B-Heretic (cuantizado en Q8_0) sobre la base Qwen/Qwen3-0.6B. El objetivo es ofrecer un modelo de chat y redaccion para ejecucion local en dispositivos con recursos muy limitados, incluyendo hardware como Allwinner A733 y telefonos iPhone mediante builds MLX de 4 bits.

La relevancia del modelo reside en su enfoque on-device: el repositorio publica tres cuantizaciones GGUF (Q4_0, Q4_K_M y Q8_0) para Ollama, con estimaciones de memoria de runtime de entre 1.078 y 1.316 MiB incluyendo una cache de contexto de 4.096 tokens. El modelo se distribuye bajo licencia Apache-2.0 y esta orientado a generacion de texto conversacional en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basada en Qwen/Qwen3-0.6B (detalles internos no disponibles) |
| Parametros totales | 0,6B (segun nombre del modelo y base declarada) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (contexto configurado en Ollama) |
| Tipos de cuantizacion | Q4_0 (382 MB), Q4_K_M (397 MB), Q8_0 (639 MB), MLX 4-bit |
| Idiomas soportados | Ingles (segun model card; campo `language` de la tarjeta) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, GGUF, MLX |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura de Qwen/Qwen3-0.6B y se entrena mediante fine-tuning completo durante 1 epoca y 250 pasos de optimizador, usando destilacion de conocimiento desde el profesor ThoxOpen-8B-Heretic en cuantizacion Q8_0. El dataset citado en las etiquetas es HuggingFaceH4/ultrachat_200k. El estudiante aprende de las respuestas y preferencias de tokens del profesor manteniendo su arquitectura base.

La model card menciona que el modelo conserva etiquetas think de su base Qwen3, y que en las evaluaciones publicadas se desactiva el modo de razonamiento (thinking) para reproducir la configuracion de generacion reportada. No se detallan hiperparametros adicionales, composicion exacta del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles para chat local, resumenes cortos y borradores.
- Soporte de tool calling nativo, con metrica reportada de llamadas a herramientas (exactas y nativas) en las evaluaciones.
- Razonamiento matematico basico y de nivel escolar, evaluado con GSM8K y MATH niveles 1-4.
- Capacidad de seguir instrucciones simples, con limitaciones reconocidas por el autor.
- Modo thinking desactivable (etiquetas think heredadas de Qwen3).
- Ejecucion on-device en Ollama, Apple MLX y aplicaciones iPhone compatibles.
- Capacidades multilingues: no disponibles (la model card solo declara ingles).

## Casos de uso

- Chat local en dispositivos de bajo consumo: el modelo cabe en aproximadamente 1.078 MiB de memoria de runtime con Q4_K_M y contexto de 4.096 tokens, lo que permite ejecutarlo en placas Allwinner A733 con 4-12 GB de RAM mediante Ollama.
- Redaccion de borradores cortos y resumenes de notas: el modelo esta orientado explicitamente a "local chat and drafting" y puede generar resumenes de notas de proyecto mediante la API de chat de Ollama.
- Asistente integrado en aplicaciones iPhone: la build MLX 4-bit permite ejecutar inferencia local en silicio Apple dentro de apps compatibles, sin depender de la nube.
- Automatizacion de flujos con tool calling: el modelo soporta llamadas a herramientas nativas, lo que permite integrarlo en agentes ligeros que consulten APIs o ejecuten acciones simples en local.
- Prototipado rapido de pipelines de generacion de texto: al ser un modelo de 0,6B con licencia Apache-2.0, es adecuado para pruebas de concepto en entornos de desarrollo sin coste de GPU.
- Clasificacion y extraccion de informacion en texto corto: con contexto de 4.096 tokens puede procesar mensajes, correos o fragmentos de documentacion para tareas de etiquetado o resumen.
- Educacion y experimentacion con destilacion: al documentar el proceso profesor-estudiante, sirve como caso practico para estudiar tecnicas de knowledge distillation en modelos pequenos.

## Benchmarks y rendimiento

La model card indica que los resultados base-versus-estudiante se midieron en NVIDIA A10G con thinking desactivado, pero la informacion proporcionada se corta antes de mostrar las cifras concretas. Las tablas de cuantizaciones (Q4_0, Q4_K_M, Q8_0) aparecen con columnas GSM8K, MATH L1-4, ARC-C y tool calls sin valores, y el autor indica explicitamente que "per-quant benchmark scores are unavailable".

| Metrica | Q4_0 | Q4_K_M | Q8_0 |
|---|---|---|---|
| GSM8K | no disponible | no disponible | no disponible |
| MATH L1-4 | no disponible | no disponible | no disponible |
| ARC-C | no disponible | no disponible | no disponible |
| Tool calls (native / exact) | no disponible | no disponible | no disponible |

No se han publicado resultados numericos de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 1.316 MiB con Q8_0 y contexto de 4.096 tokens; 1.078 MiB con Q4_K_M y contexto de 4.096 tokens (estimaciones del autor que incluyen el modelo de texto, la cache de 4K y un margen de runtime, excluyendo sistema operativo y proyector de vision).
- GPU recomendadas: el autor evaluo en NVIDIA A10G; no se publican recomendaciones adicionales de GPU.
- Compatibilidad con GPU de consumo: si, el modelo cabe en cualquier GPU de consumo moderna gracias a su tamano inferior a 1 GB en cuantizacion Q4_K_M.
- Dispositivos objetivo declarados: Allwinner A733 (ThoxAir con 4 GB, ThoxMini y ThoxClip con 12 GB), XIAO ESP32-S3 Sense como periferico, y Apple silicon / iPhone mediante MLX 4-bit.
- Opciones de despliegue: Ollama (`Thox-ai/thoxheretic-0.6b-v2:latest`, `v2-q4_k_m`, `v2-q8_0`), MLX para Apple, transformers con safetensors.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ThoxHeretic-0.6B-v2 | 0,6B | 4.096 | Apache-2.0 | Hugging Face, Ollama, MLX |
| Qwen/Qwen3-0.6B (base) | 0,6B | no disponible en la informacion | Apache-2.0 | Hugging Face |
| ThoxOpen-8B-Heretic (profesor) | 8B | no disponible | no disponible | no disponible |

La comparativa con otros modelos de 0,6B de terceros no esta disponible en la informacion proporcionada. Frente a su base Qwen3-0.6B, ThoxHeretic incorpora el proceso de destilacion desde un profesor de 8B y publica cuantizaciones GGUF y MLX listas para Ollama y Apple.

## Limitaciones y advertencias

- Riesgo de alucinacion: el autor advierte explicitamente que el modelo "puede omitir detalles, malinterpretar instrucciones y producir errores con confianza".
- Idiomas: solo se declara soporte de ingles; no hay informacion sobre rendimiento en castellano u otros idiomas.
- Contexto limitado a 4.096 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Evaluacion de seguridad limitada: la evaluacion de rechazos cuenta marcadores de texto en dos conjuntos de prompts y no mide correccion factual ni seguridad real de las respuestas.
- Benchmarks por cuantizacion no publicados; solo se realizaron pruebas de humo (smoke tests) de generacion de texto para las tres cuantizaciones.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen3-0.6B y el profesor pueden tener terminos adicionales que deben revisarse.
- El modelo no incluye proyector de vision; las estimaciones de memoria excluyen cualquier componente visual cargado por separado.
- En produccion, el autor recomienda revisar el material generado antes de aplicarlo a tareas consecuentes.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/ThoxHeretic-0.6B-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Dataset citado: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Paper de referencia (destilacion, arXiv:1503.02531): https://arxiv.org/abs/1503.02531
- Ollama: https://ollama.com
