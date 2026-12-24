# Xylolabs/OmniEVIE-4B-MLX-4bit

## Resumen

OmniEVIE-4B-MLX-4bit es la cuantización en 4 bits para MLX de OmniEVIE-4B, un modelo de recuperación multimodal y multi-vector desarrollado por Tencent IMA Product Center y Tencent Youtu Lab. La conversión y cuantización la firma Xylolabs, y está pensada para ejecutar recuperación de texto, imagen y documentos sobre Apple Silicon (MLX). No es un modelo generativo: su pipeline es `feature-extraction` y produce embeddings multi-vector con interacción tardía (late interaction) y puntuación MaxSim.

El modelo base, de 4,5 B de parámetros, se construye sobre Qwen3.5 con capas de atención bidireccional completa, proyección Prefix-MRL, clustering espacio-temporal Ward (ST-HAC) y una puerta de saliencia de consulta aprendida (`query_gate.safetensors`). Un mismo checkpoint sirve dos modos: modo Full, que retiene todos los tokens en 2048D sin compresión, y modo Compressed, que destila cada documento a como máximo 128 vectores de 64D en `int8` (≤ 9.472 bytes por registro, 8,82 GiB por millón de registros).

La relevancia de esta variante concreta es práctica: reduce el peso a 3,36 GB (frente a 5,15 GB de la versión 8-bit), cabe en cualquier Mac con 16 GB de memoria unificada a 8K tokens de contexto y mantiene una calidad muy cercana a la del modelo original en recuperación de documentos visuales y texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Qwen3.5 con capas de atención bidireccional completa; modelo de embeddings multi-vector con interacción tardía (late interaction) |
| Parametros totales | 4,5 B (según la model card del modelo base; el recuento de parámetros del repo no está verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8K tokens (valor indicado para el requisito de memoria de 16 GB en Mac) |
| Tipos de cuantizacion | 4-bit (MLX); el modelo base admite además cuantización con `truncate_dim` de 64 a 1024 (Matryoshka) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0, con el `NOTICE` de Tencent incluido |
| Formato de pesos | safetensors (MLX), tamaño del repo 3,4 GB |

## Arquitectura y entrenamiento

El modelo base OmniEVIE-4B se apoya en Qwen3.5 e introduce tres componentes técnicos propios: proyección Prefix-MRL para vectores Matryoshka de dimensión variable, clustering espacio-temporal Ward (ST-HAC) para la compresión de documentos y una puerta de saliencia de consulta aprendida (`query_gate.safetensors`). El resultado es un modelo de recuperación multi-vector con interacción tardía que puntúa consulta y documento mediante MaxSim sobre representaciones por token, lo que permite localizar la evidencia exacta (celda de tabla, región de página o segundo de vídeo) en lugar de devolver una única puntuación agregada.

El modo Compressed destila cada documento a como máximo 128 vectores de 64D en `int8`, con un tamaño de registro de hasta 9.472 bytes y 8,82 GiB por millón de registros; según la model card, permite recorrer un millón de registros en 54,2 ms con un solo hilo de CPU. El modelo base ocupa el puesto 1 en el MMEB-Leaderboard excluyendo audio, sobre 190 tareas. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO.

## Capacidades

- Recuperación multimodal de texto, imagen y documentos (pipeline `feature-extraction`).
- Embeddings multi-vector con interacción tardía y puntuación MaxSim mediante `maxsim`.
- Modo Full con tokens sin comprimir en 2048D y modo Compressed con hasta 128 × 64D en `int8`.
- Vectores Matryoshka truncables a 64, 128... hasta 1024 dimensiones mediante `truncate_dim`.
- Puerta de saliencia de consulta (`QueryGate`) para ponderar tokens de la consulta.
- Localización de la evidencia: trazabilidad de cada resultado a la región de página o al segundo de vídeo.
- Recuperación sobre corpus de gran escala (millones de registros) con latencia de milisegundos en CPU.
- No es un modelo generativo: no se documenta generación de texto, tool calling, agentes ni modo de razonamiento.

## Casos de uso

- Búsqueda en documentación técnica: indexar manuales y páginas de referencia en modo Compressed y recuperar la celda o el párrafo exacto que responde a una consulta, con la ventaja de que el modelo señala la región de la página.
- Recuperación de evidencia en corpus de vídeo: localizar el segundo concreto de un clip de dos minutos donde aparece un gesto o una frase, gracias al clustering ST-HAC y a la interacción tardía.
- RAG sobre documentos escaneados: usar el modelo como recuperador multimodal en un pipeline de generación aumentada, alimentando al generador con fragmentos de página localizados en lugar de texto plano.
- Búsqueda de imágenes por texto (texto a imagen): escenarios como catálogos visuales o archivos de capturas, evaluados en la model card sobre MSCOCO t2i (hit@1 de 80,6 en la versión 4-bit).
- Búsqueda de preguntas y respuestas sobre Wikipedia: recuperación de pasajes para sistemas de QA, evaluada en Wiki-SS-NQ con hit@1 de 85,4.
- Despliegue local en portátiles Apple Silicon: recuperación privada sin GPU dedicada, cabiendo en Macs de 16 GB de memoria unificada a 8K tokens de contexto.
- Filtrado y deduplicación semántica a escala: comparar millones de registros con vectores `int8` de 64D y MaxSim, aprovechando el tamaño reducido por registro.

## Benchmarks y rendimiento

Resultados publicados en la model card (ViDoRe V3 computer science: 1.360 páginas y 1.290 consultas; MMEB MSCOCO_t2i y Wiki-SS-NQ: 1.000 consultas cada uno; MaxSim completo de 2048 dimensiones):

| Formato | Tamano | ViDoRe V3 CS nDCG@10 | MSCOCO t2i hit@1 | Wiki-SS-NQ hit@1 | Coseno de tokens de consulta vs. Tencent fp32 | Coseno de tokens de página vs. Tencent fp32 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 3,36 GB | 79,89 | 80,6 | 85,4 | 0,9356 | 0,8860 |
| Xylolabs MLX 8-bit | 5,15 GB | 80,10 | 80,2 | 85,6 | 0,9948 | 0,9526 |

Datos adicionales del modelo base citados en la model card: puesto 1 en el MMEB-Leaderboard excluyendo audio sobre 190 tareas, con 84,70 en Visual Doc, 52,97 en Text y 54,14 en Agent; modo Full con 60,68 y modo Compressed con 60,06; recorrido de un millón de registros en 54,2 ms en un hilo de CPU.

## Requisitos de hardware

- VRAM/memoria: 3,36 GB de pesos en 4-bit; la model card indica que cabe en cualquier Mac con 16 GB de memoria unificada a 8K tokens de contexto.
- GPU: orientado a Apple Silicon mediante MLX; no se documenta soporte para GPU NVIDIA (A100, H100, RTX 4090) en esta variante.
- GPU de consumo: sí, en equipos Apple Silicon con al menos 16 GB de memoria unificada.
- Despliegue: librería `mlx` junto con `mlx-vlm` y el paquete `omnievie-mlx` (v0.1.2); no se documentan opciones vLLM, llama.cpp, Ollama ni TGI para esta variante.
- Latencia y throughput: no disponible para inferencia del modelo; sí se documenta el recorrido de un millón de registros en 54,2 ms en un hilo de CPU para el modo Compressed del modelo base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/OmniEVIE-4B-MLX-4bit | 4,5 B (base) | 8K tokens | MLX safetensors 4-bit, 3,36 GB | Apache 2.0 | ViDoRe V3 CS 79,89; MSCOCO t2i 80,6; Wiki-SS-NQ 85,4 |
| Xylolabs/OmniEVIE-4B-MLX-8bit | 4,5 B (base) | no disponible | MLX safetensors 8-bit, 5,15 GB | Apache 2.0 | ViDoRe V3 CS 80,10; MSCOCO t2i 80,2; Wiki-SS-NQ 85,6 |
| tencent/OmniEVIE-4B (base) | 4,5 B | no disponible | safetensors fp32 | Apache 2.0 | Puesto 1 en MMEB-Leaderboard excluyendo audio; referencia de los cosenos |

No se dispone de datos de otros modelos de recuperación multimodal comparables en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo de embeddings para recuperación, no un modelo generativo: no debe usarse para generar respuestas, código o texto.
- La cuantización a 4 bits degrada la fidelidad de los vectores frente al modelo fp32: coseno de 0,9356 en tokens de consulta y 0,8860 en tokens de página, con una caída pequeña en ViDoRe V3 CS (79,89 frente a 80,10 en 8-bit).
- El recuento de parámetros del repo no está verificado; el tamaño de 4,5 B procede de la model card del modelo base.
- No se documentan los idiomas soportados; la evaluación publicada se centra en inglés (ViDoRe V3 CS, MSCOCO, Wiki-SS-NQ).
- No se documentan sesgos conocidos ni tasas de alucinación; al ser un recuperador, el riesgo se traslada a los fragmentos recuperados que alimenten a un generador posterior.
- Restricción de plataforma: la variante MLX está pensada para Apple Silicon; para GPU NVIDIA habría que usar el modelo base en safetensors.
- Licencia Apache 2.0 con el `NOTICE` de Tencent: es necesario conservar ambos ficheros en redistribuciones.
- El contexto indicado (8K tokens) es el valor asociado al requisito de 16 GB en Mac; no se detalla el máximo real del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/OmniEVIE-4B-MLX-4bit
- Modelo base: https://huggingface.co/tencent/OmniEVIE-4B
- Variante 8-bit: https://huggingface.co/Xylolabs/OmniEVIE-4B-MLX-8bit
- Guía de ejecución: https://modelzoo.xylolabs.com/m/omnievie-4b-mlx-4bit/
- Repositorio de inferencia MLX: https://github.com/XylolabsInc/omnievie-mlx
- Repositorio del modelo base: https://github.com/Tencent/OmniEVIE
- Informe técnico: https://arxiv.org/abs/2611.32203
- MMEB-Leaderboard: https://huggingface.co/spaces/TIGER-Lab/MMEB-Leaderboard
