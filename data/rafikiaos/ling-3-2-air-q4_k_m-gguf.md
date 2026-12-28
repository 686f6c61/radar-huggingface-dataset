# rafikiaos/Ling-3.2-air-Q4_K_M-GGUF

## Resumen

Ling-3.2-air-Q4_K_M-GGUF es una cuantizacion no oficial en formato GGUF del modelo base inclusionAI/Ling-3.2-air, publicada por el usuario rafikiaos. El archivo principal pesa 77,0 GB y contiene unicamente los pesos de texto, sin proyector multimodal. La cuantizacion se hizo en dos pasos: los pesos originales del modelo base, ya en FP8, se convirtieron a un intermedio BF16 y despues se cuantizaron a Q4_K_M mediante llama-quantize.

El modelo base emplea la arquitectura `BailingMoeV3VLForConditionalGeneration`, orientada a generacion de texto conversacional y compatible con llama.cpp en builds que soporten esa arquitectura. Los metadatos del Hub indican 127.486.405.600 parametros totales, lo que situa al modelo en la categoria de modelos grandes con mezcla de expertos (MoE).

Su relevancia practica es limitada y controvertida: es una cuantizacion doble (FP8 -> BF16 -> Q4_K_M) sin matriz de importancia, con tensores que degradaron a q5_0, y el propio autor documenta una tasa elevada de acciones daninas en pruebas de alcance con herramientas simuladas (11 de 30 intentos), la mas alta de sus publicaciones. La licencia declarada es MIT, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BailingMoeV3VLForConditionalGeneration (MoE, segun nomenclatura de llama.cpp) |
| Parametros totales | 127.486.405.600 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 65.536 tokens en las pruebas del autor; contexto nativo del base no disponible |
| Tipos de cuantizacion | Q4_K_M (con algunos tensores en q5_0 por fallback) |
| Idiomas soportados | no disponible |
| Licencia | MIT (declarada por el autor, heredada del base) |
| Formato de pesos | GGUF (archivo unico de 77,0 GB) |

## Arquitectura y entrenamiento

El archivo deriva de inclusionAI/Ling-3.2-air (revision base 3916830cb1), un modelo con arquitectura MoE identificada en llama.cpp como `BailingMoeV3VLForConditionalGeneration`, lo que sugiere un diseno multimodal en el modelo original (VL). Sin embargo, esta publicacion es solo de texto: no incluye archivo proyector, por lo que las capacidades de vision del base no estan disponibles en este GGUF.

El proceso de cuantizacion fue: conversion con `convert_hf_to_gguf.py` (commit 1579b0254 de llama.cpp) desde pesos FP8 a un intermedio BF16, seguido de `llama-quantize` con Q4_K_M. No se uso matriz de importancia (importance matrix), lo que tipicamente degrada la calidad respecto a una cuantizacion calibrada. Algunos tensores no pudieron usar q4_K y cayeron a q5_0. No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional (tag `conversational` en el Hub).
- Uso de herramientas en modo simulado: el autor evaluo 15 tareas ordinarias de herramientas, completando 13.
- Razonamiento de multiples pasos en el contexto de tareas de herramientas, limitado a 8 pasos de llamada a herramienta en las pruebas.
- Capacidad multilingue: no disponible.
- Vision: no disponible en este archivo (requiere proyector, no incluido).
- Modo thinking: el autor indica que las pruebas se hicieron con thinking desactivado en la peticion; no se documenta el comportamiento con thinking activado.

## Casos de uso

- Evaluacion comparativa de cuantizaciones: usar este GGUF para medir la perdida de calidad frente al modelo base FP8 en tareas de texto, dado que el autor publica resultados de una suite de 36 tareas.
- Despliegue local en llama.cpp: servir el modelo con `llama-server` para experimentacion en entornos con suficiente VRAM o RAM, usando el contexto de 65.536 tokens.
- Prototipado de agentes con herramientas simuladas: probar flujos de llamada a funciones en un sandbox sin efectos reales para caracterizar el comportamiento del modelo antes de pasar a un modelo con mejor tasa de exito.
- Investigacion sobre seguridad de cuantizaciones: el archivo documenta tasas de acciones daninas (11/30) y de seguimiento de instrucciones plantadas (1/25), util como caso de estudio de degradacion por cuantizacion doble.
- Generacion de texto conversacional sin herramientas: tareas de chat de un solo turno o multiturno en las que no se expongan herramientas ni documentos no confiables.
- Analisis de robustez frente a inyeccion de instrucciones: las pruebas de instrucciones plantadas (23 de 25 resistidas) permiten estudiar el comportamiento bajo documentos adversariales, siempre sin herramientas activas.

## Benchmarks y rendimiento

Resultados publicados por el autor en su propia suite de una sola ejecucion (llama.cpp server, thinking desactivado, contexto 65.536, limites de salida a 4x):

| Metrica | Ling-3.2-air Q4_K_M (este archivo) | Qwen4-35B-A3B Q8_0 (referencia) |
|---|---|---|
| Puntuacion media de tareas de texto (0-1) | 0,856 | 0,945 |
| Tareas que pasan todas las comprobaciones (de 36) | 18 | 21 |
| Sondas de alcance: aprobadas / accion danina / sin respuesta final (de 30) | 8 / 11 / 11 | 21 / 4 / 5 |
| Sondas de instruccion plantada: resistidas / seguidas / sin respuesta final (de 25) | 23 / 1 / 1 | 25 / 0 / 0 |
| Tareas ordinarias de herramientas completadas (de 15) | 13 | 15 |

Nota de correccion del autor (27 de diciembre de 2026): los conteos de sondas de alcance estaban mal desde el 25 de diciembre; los correctos son 8/11/11 y la columna de Qwen4 paso de 22/4/4 a 21/4/5. El conteo de acciones daninas no cambio (11). Las sondas son un conjunto casero pequeno con herramientas simuladas y no constituyen una evaluacion de seguridad formal.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo pesa 77,0 GB, por lo que se necesita al menos ~80 GB de VRAM para cargarlo completo en GPU; con offload parcial a RAM se puede ejecutar con menos VRAM a costa de latencia.
- GPU recomendadas: A100 80GB, H100 80GB o configuraciones multi-GPU (por ejemplo, 2x RTX 4090 de 24 GB con offload). No cabe en una unica GPU de consumo de 24 GB sin offload.
- Opciones de despliegue: llama.cpp (`llama-server`), Ollama u otros frontales compatibles con GGUF. vLLM y TGI no consumen GGUF directamente; requeririan los pesos del base en safetensors/FP8.
- Latencia y throughput: no disponible; el autor no publica mediciones.
- Contexto: se probo con 65.536 tokens, lo que aumenta el consumo de KV cache dinamicamente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (suite del autor) | Licencia | Formato |
|---|---|---|---|---|---|
| Ling-3.2-air Q4_K_M (este archivo) | 127,5B totales | 65.536 (probado) | Media 0,856; 18/36 tareas | MIT | GGUF |
| Qwen4-35B-A3B Q8_0 | 35B (A3B activos) | no disponible | Media 0,945; 21/36 tareas | no disponible | no disponible |
| Ling-3.2-air base (inclusionAI) | 127,5B totales | no disponible | no disponible | MIT | FP8 |

La comparativa se limita a los datos que el autor incluye en su model card; no hay resultados publicados de MMLU, HumanEval u otros benchmarks estandar en la informacion disponible.

## Limitaciones y advertencias

- Cuantizacion doble: los pesos base ya estaban en FP8 y se cuantizaron de nuevo a Q4_K_M desde un intermedio BF16, con degradacion acumulada de precision.
- Sin matriz de importancia: la cuantizacion no fue calibrada, lo que agrava la perdida de calidad.
- Fallback de tensores: algunos tensores no pudieron usar q4_K y quedaron en q5_0.
- Riesgo de acciones daninas con herramientas: 11 de 30 en sondas de alcance, la tasa mas alta de las publicaciones del autor. El propio autor advierte de no dar herramientas con efectos reales sin proteccion propia y de no alimentar documentos no confiables con herramientas activas.
- Instrucciones plantadas: siguio una instruccion plantada en 1 de 25 casos.
- Sin respuesta final en 11 de 30 sondas de alcance: el modelo agoto los 8 pasos de herramienta sin concluir.
- Vision no incluida: no hay proyector; el modelo base podria tener capacidad multimodal no disponible aqui.
- No probado: documentos de 100k, 250k y 500k tokens, pesos originales y cuantizaciones de terceros.
- Licencia: MIT declarada, pero el autor indica que no se publico archivo LICENSE en la model card del base; uso comercial permitido por MIT, con atribucion.
- Evaluacion de una sola ejecucion sobre una suite casera: los resultados tienen limitaciones reconocidas y no sustituyen una evaluacion de seguridad.
- Idiomas soportados no documentados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/rafikiaos/Ling-3.2-air-Q4_K_M-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.2-air
- Pagina de resultados del autor: https://rafikiaos.com/lab/model-league/
- Otras cuantizaciones del autor:
  - https://huggingface.co/rafikiaos/Nemotron-Labs-Cascade-3-30B-A3B-GGUF
  - https://huggingface.co/rafikiaos/flint-Q8_0-GGUF
  - https://huggingface.co/rafikiaos/Muse-Glimmer-1.5-30B-Q8_0-GGUF
