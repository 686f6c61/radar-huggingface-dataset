# Xylolabs/gpt-oss-20b-MLX-4bit

## Resumen

`Xylolabs/gpt-oss-20b-MLX-4bit` es una cuantización de 4 bits en formato MLX del modelo `openai/gpt-oss-20b`, publicada por Xylolabs para su uso con la librería `mlx-lm` en hardware de Apple Silicon. Su objetivo es reducir el peso en disco (11,468 GB) y la memoria necesaria para la inferencia manteniendo la fidelidad respecto al modelo original de OpenAI, con un 79,4 % de acuerdo en la siguiente elección de token (top-1) y una divergencia KL media de 0,1097 sobre WikiText-2, chat y texto reservado.

El modelo base, según la información de la ficha, mantiene una ventana de contexto de hasta 32K tokens según la model card del autor. Es relevante porque permite ejecutar en local, con herramientas del ecosistema MLX, una cuantización del modelo original con licencia Apache 2.0, orientada a generación de texto y conversaciones. Xylolabs publica además variantes de 3, 6 y 8 bits con distintas compensaciones entre tamaño y fidelidad.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (el modelo base hereda la arquitectura de `openai/gpt-oss-20b`, no detallada en la información proporcionada) |
| Parámetros totales | no disponible (el recuento de parámetros no está verificado) |
| Parámetros activos | no disponible |
| Longitud de contexto | 32K tokens (según la model card del autor) |
| Tipos de cuantización | 4-bit (MLX); el autor publica también variantes de 3, 6 y 8 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (repositorio de 11,5 GB; índice de ficheros no verificado) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura del modelo base ni su proceso de entrenamiento (número de tokens, composición del dataset, RLHF/DPO, innovaciones como decodificación especulativa o atención lineal). Lo que sí consta es que este repositorio es una cuantización de 4 bits del modelo `openai/gpt-oss-20b` realizada para `mlx-lm`, con un tamaño de 11,468 GB y una serialización compatible con el formato safetensors de MLX.

El autor aporta una evaluación de fidelidad frente al original: una divergencia KL media de 0,1097 y un 79,4 % de coincidencia top-1 en la predicción del siguiente token. En el mismo changelog se indica que los pesos de 4 bits fueron reemplazados el 2 de diciembre de 2026, por lo que la fidelidad reportada corresponde a la versión actual del repositorio.

## Capacidades

- Generación de texto y conversación en un pipeline `text-generation` con tag `conversational`.
- Decodificación de siguiente token con una fidelidad del 79,4 % top-1 respecto al modelo original.
- Ventana de contexto de hasta 32K tokens, adecuada para conversaciones multi-turno extensas.
- Compatibilidad con el ecosistema `mlx-lm` (instalación recomendada `mlx-lm==0.32.2`).
- El autor publica variantes de 3, 6 y 8 bits para ajustar memoria y fidelidad.
- Capacidades de razonamiento, código, matemáticas, vision, audio, tool calling o agentes: no disponibles en la información proporcionada.

## Casos de uso

- Ejecución local en portátiles y equipos de sobremesa con Apple Silicon: con 11,468 GB de pesos, el modelo cabe en la memoria unificada de Macs con 16 GB o más, permitiendo generar texto sin depender de la nube.
- Prototipado de asistentes conversacionales en desarrollo: con contexto de 32K tokens y `mlx-lm`, se puede integrar en un bucle de chat para iterar sobre prompts y evaluar respuestas antes de escalar a un despliegue mayor.
- Aplicaciones de privacidad en el borde: procesos que procesan texto sensible (documentos, mensajes, registros) se ejecutan localmente en MLX sin envío de datos a servidores externos.
- Investigación de cuantización y fidelidad: comparar las variantes de 3, 6 y 8 bits del mismo autor frente a este 4-bit permite estudiar la relación entre tamaño, divergencia KL y acuerdo top-1 (p. ej. 0,1097 / 79,4 % en 4-bit frente a 0,0575 / 86,9 % en 8-bit).
- Pipelines de generación de texto por lotes en macOS: el modelo base tiene pipeline de `text-generation`, por lo que puede ejecutar tareas de resumen, redacción y clasificación en scripts con `mlx_lm.generate`.
- Validación de modelos antes de producción: para equipos que no tienen acceso a GPU CUDA, esta versión MLX permite probar el comportamiento de `gpt-oss-20b` en hardware de Apple antes de desplegar en servidores.

## Benchmarks y rendimiento

El autor no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.), pero sí una tabla de fidelidad cuantitativa frente al modelo original:

| Cuantización | Tamaño (GB) | KL medio | Top-1 medio |
|---|---:|---:|---:|
| Xylolabs MLX 3-bit | 9,981 | 0,1245 | 77,6 % |
| Xylolabs MLX 4-bit | 11,468 | 0,1097 | 79,4 % |
| Xylolabs MLX 6-bit | 11,772 | 0,0720 | 84,9 % |
| Xylolabs MLX 8-bit | 12,076 | 0,0575 | 86,9 % |

La KL se calcula comparando probabilidades del siguiente token con el modelo original sobre WikiText-2, chat y texto reservado; el top-1 mide la frecuencia con la que ambos modelos eligen el mismo token.

## Requisitos de hardware

- Memoria mínima para los pesos: 11,468 GB (tamaño declarado por el autor). A eso hay que sumar memoria para KV cache y activaciones; no se publica una cifra exacta de VRAM/RAM total.
- Hardware objetivo: Apple Silicon con memoria unificada (el backend MLX). No se indican GPUs CUDA compatibles.
- En hardware NVIDIA, la información disponible no contempla este formato; sería necesario usar el modelo base o una cuantización GGUF/otra vía.
- Cabe en equipos de consumo Apple con 16 GB o más de memoria unificada, siempre que se reserve espacio para el contexto y el resto del sistema; el autor indica que la variante de 6 bits es solo 0,3 GB mayor y recomienda usarla si cabe.
- Despliegue: `mlx-lm` (instalación recomendada `mlx-lm==0.32.2`) con `mlx_lm.generate`. Alternativas como vLLM, llama.cpp, Ollama o TGI no están indicadas para este formato MLX en la información disponible.
- Latencia y throughput: no disponibles.
- El repositorio pesa 11,5 GB y contiene los ficheros de pesos, por lo que el almacenamiento disponible debe cubrir al menos ese tamaño.

## Comparativa con modelos similares

| Modelo | Tamaño en disco | Contexto | Fidelidad (KL / Top-1) | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Xylolabs MLX 4-bit | 11,468 GB | 32K | 0,1097 / 79,4 % | Apache 2.0 | Hugging Face (mlx-lm) |
| Xylolabs MLX 3-bit | 9,981 GB | 32K | 0,1245 / 77,6 % | Apache 2.0 | Hugging Face (mlx-lm) |
| Xylolabs MLX 6-bit | 11,772 GB | 32K | 0,0720 / 84,9 % | Apache 2.0 | Hugging Face (mlx-lm) |
| Xylolabs MLX 8-bit | 12,076 GB | 32K | 0,0575 / 86,9 % | Apache 2.0 | Hugging Face (mlx-lm) |
| `openai/gpt-oss-20b` (original) | no disponible | no disponible | referencia (KL 0) | no disponible en esta ficha | Hugging Face |

No se dispone de datos de otros modelos de la misma categoría o tamaño en la información proporcionada.

## Limitaciones y advertencias

- La cuantización introduce degradación: un 79,4 % de coincidencia top-1 implica que aproximadamente 1 de cada 5 siguientes tokens difiere del modelo original, con una KL de 0,1097. Para tareas sensibles a precisión, podría ser preferible la variante de 6 u 8 bits.
- Los pesos de 4 bits fueron reemplazados el 2 de diciembre de 2026; conviene verificar que la versión descargada coincide con la evaluada.
- No se detallan sesgos conocidos ni riesgos de alucinación específicos; al ser una cuantización de `gpt-oss-20b`, hereda el comportamiento del modelo base, no caracterizado aquí.
- Idiomas soportados: no disponibles; la card no detalla si el modelo mantiene plurilingüismo tras la cuantización.
- La única ventana de contexto reportada es de 32K tokens; usos por encima de ese límite no están soportados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el repositorio incluye documentos adicionales `USAGE_POLICY` y `NOTICE` que deben revisarse antes de producción.
- El recuento de parámetros no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM.
- No se especifican GPUs NVIDIA ni backends alternativos; el formato MLX restringe su uso a hardware Apple Silicon.
- El autor recomienda la variante de 6 bits si cabe en memoria; la de 4 bits es la opción intermedia en tamaño.

## Enlaces

- [Hugging Face: Xylolabs/gpt-oss-20b-MLX-4bit](https://huggingface.co/Xylolabs/gpt-oss-20b-MLX-4bit)
- [Modelo base: openai/gpt-oss-20b](https://huggingface.co/openai/gpt-oss-20b)
- [Guía de ejecución en Model Zoo](https://modelzoo.xylolabs.com/m/gpt-oss-20b-mlx-4bit/)
- [Variante 3-bit](https://huggingface.co/Xylolabs/gpt-oss-20b-MLX-3bit)
- [Variante 6-bit](https://huggingface.co/Xylolabs/gpt-oss-20b-MLX-6bit)
- [Variante 8-bit](https://huggingface.co/Xylolabs/gpt-oss-20b-MLX-8bit)
- [BENCHMARKS.md](https://huggingface.co/Xylolabs/gpt-oss-20b-MLX-4bit/blob/main/BENCHMARKS.md)
- [Repositorio tensix-bfp-gptq (autor)](https://github.com/XylolabsInc/tensix-bfp-gptq)
