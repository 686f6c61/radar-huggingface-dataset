# OpenInline/Qwen2.5-Coder-7B-Go-FIM-MLX-8bit

## Resumen

OpenInline Go FIM 7B MLX-8bit es una cuantizacion en 8 bits para Apple Silicon de un ajuste fino de Qwen2.5-Coder-7B orientado a completado de codigo Go en modo fill-in-the-middle (FIM). Lo publica OpenInline, un proyecto que desarrolla una extension de VS Code para autocompletado inline con modelos locales. El modelo resuelve la tarea de insertar codigo entre un prefijo y un sufijo delimitados por los tokens FIM de Qwen (`fim_prefix`, `fim_suffix`, `fim_middle`), sin plantilla de chat.

La version v0.3.0 pesa 8,09 GB repartidos en dos ficheros safetensors (5,32 GB y 2,78 GB) y el adaptador LoRA ya esta fusionado en los pesos. Se distribuye bajo licencia Apache 2.0 y esta pensado para ejecutarse en local mediante `mlx-lm` u oMLX en equipos con chip de Apple, con el objetivo de mantener las peticiones de completado en la maquina del usuario sin servicio en la nube.

Su relevancia radica en que es una de las pocas builds publicadas especificamente para FIM en Go sobre MLX, con evaluacion propia de calidad de editor (OQS) y comparativa frente a la version 4-bit y frente al modelo base. El repo ocupa 24,3 GB, muy por encima del peso declarado de los pesos, lo que sugiere que incluye artefactos adicionales no detallados en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-Coder-7B), ajuste fino con LoRA fusionado para FIM |
| Parametros totales | 7B (heredados del modelo base Qwen2.5-Coder-7B; recuento no verificado en esta ficha) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8-bit (MLX); el proyecto publica tambien variantes MLX-4bit, GGUF y BF16 |
| Idiomas soportados | No disponible (orientado a codigo Go; el modelo base Qwen2.5-Coder es multilingue en codigo) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), dos shards: `model-00001-of-00002.safetensors` (5,32 GB) y `model-00002-of-00002.safetensors` (2,78 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-7B, un transformer decoder-only de 7.000 millones de parametros, y se ha ajustado mediante LoRA para la tarea de fill-in-the-middle en Go. El adaptador esta fusionado en los pesos finales, de modo que el checkpoint se usa directamente sin cargar adaptadores adicionales. La cuantizacion a 8 bits se realiza con la libreria MLX de Apple, lo que reduce el peso a 8,09 GB frente a los aproximadamente 15 GB de la version BF16.

Los datasets declarados son `OpenInline/OpenInline-FIM` y `sumpterc/go-fix-sft`. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta de los datos ni si se aplicaron tecnicas de RLHF o DPO. La innovacion principal es el propio formato de uso: el modelo espera el prompt con los tokens especiales de Qwen para FIM (`<|fim_prefix|>`, `<|fim_suffix|>`, `<|fim_middle|>`) y devuelve la insercion correspondiente al hueco del cursor, preservando espacios en blanco y sin plantilla de chat.

## Capacidades

- Completado de codigo Go en modo fill-in-the-middle: recibe prefijo y sufijo y genera el fragmento intermedio.
- Insercion de identificadores, expresiones y ediciones puntuales en codigo existente.
- Preservacion de espacios en blanco y formato del codigo Go, si se decodifican los IDs de token en conjunto.
- Integracion con el editor mediante la extension OpenInline para VS Code, con servidor local (oMLX) y endpoint `/v1` con plantilla `qwen`.
- Ejecucion local en Apple Silicon mediante `mlx-lm` y `huggingface-hub`.
- No se declaran capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido.
- Capacidades multilingues: no disponibles en la informacion proporcionada (el ajuste esta orientado a Go).

## Casos de uso

- Autocompletado inline en VS Code: el modelo se conecta a un servidor local oMLX y sugiere la continuacion en el cursor dentro de ficheros Go, manteniendo el codigo en la maquina del desarrollador sin enviar nada a la nube.
- Relleno de huecos en funciones Go: dado un prefijo como `return a +` y un sufijo `}`, el modelo inserta el operando o expresion que falta, util para completar ramas condicionales, argumentos o retornos.
- Edicion asistida de codigo existente: la evaluacion del autor mide "edits" y "identifiers", por lo que el modelo esta pensado para modificar lineas concretas (por ejemplo, cambiar espacios por guiones en una funcion de slug) sin reescribir el bloque completo.
- Entornos con requisitos de privacidad: al ejecutarse en local con MLX, encaja en equipos de desarrollo donde no se permite enviar codigo propietario a APIs externas.
- Prototipado y formacion: los desarrolladores pueden experimentar con FIM en Go usando el ejemplo autonomo de `mlx-lm` incluido en la model card, con decodificacion greedy (`temp=0.0`) para resultados deterministas.
- Comparacion de cuantizaciones: sirve como referencia 8-bit frente a la variante MLX-4bit del mismo proyecto para decidir el equilibrio entre memoria y calidad de sugerencias en un Mac.
- Integracion en pipelines de revision de codigo Go: aunque no se declara tool calling, el modelo puede invocarse desde scripts que construyan prompts FIM para sugerir correcciones puntuales en diffs.

## Benchmarks y rendimiento

La model card publica dos conjuntos de resultados propios del autor, no benchmarks estandar (MMLU, HumanEval, GSM8K no aparecen).

Comparativa de builds sobre 600 prompts de desarrollo en MLX, decodificacion greedy, limite de 128 tokens:

| Check | v0.2.0 | v0.3.0 | Cambio |
|---|---:|---:|---:|
| Natural gaps | 89 / 200 | 93 / 200 | +4 |
| Identifiers | 85 / 96 | 88 / 96 | +3 |
| Edits | 30 / 42 | 28 / 42 | −2 |
| Supported facts | 55 / 144 | 54 / 144 | −1 |
| Unwanted offers ↓ | 0 / 21 | 1 / 21 | +1 |

Comparativa 7B MLX 8-bit sobre 2.096 casos Go puntuados (OpenInline Quality Score v0.1, de 0 a 100; OQS-250 exige completar en menos de 250 ms):

| Modelo | OQS | OQS-250 |
|---|---:|---:|
| Qwen2.5-Coder Base | 55.6 | 33.9 |
| Go v0.2.0 | 57.7 | 37.6 |
| Go v0.3.0 | 57.8 | 36.9 |

El autor senala que no hay ganador claro entre v0.2.0 y v0.3.0: v0.3.0 gana 0,09 puntos de OQS y pierde 0,70 de OQS-250, con intervalos de confianza del 95% que incluyen cero. Las pruebas se hicieron en un Mac Studio M5 Ultra con oMLX 0.8.5 y OpenInline 0.11.0.

## Requisitos de hardware

- Peso de los pesos: 8,09 GB en 8-bit MLX (dos shards safetensors).
- VRAM/unified memory estimada para inferencia: por encima de los 8,09 GB de pesos, mas overhead de contexto y cache KV; no se proporciona cifra oficial.
- Plataforma: exclusivamente Apple Silicon (MLX). No es ejecutable en GPU NVIDIA/AMD con este formato.
- Cabe en equipos Apple con memoria unificada de 16 GB o superior; en configuraciones de 8 GB el margen es muy ajustado.
- Despliegue: `mlx-lm` (libreria declarada) y oMLX como servidor local; el proyecto ofrece tambien variantes GGUF y MLX-4bit para otros entornos.
- Latencia: el autor reporta OQS-250, que mide la proporcion de decisiones completadas en menos de 250 ms; no se publican cifras de throughput en tokens por segundo.
- No se dispone de datos de despliegue con vLLM, TGI, llama.cpp u Ollama para esta build concreta (la variante GGUF del proyecto podria usarse con llama.cpp/Ollama, pero no se detalla en la informacion disponible).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenInline Go FIM 7B MLX-8bit (v0.3.0) | 7B | No disponible | OQS 57,8; OQS-250 36,9 | Apache 2.0 | Hugging Face, MLX (Apple Silicon) |
| OpenInline Go FIM 7B MLX-4bit | 7B | No disponible | No disponible | Apache 2.0 | Hugging Face, MLX |
| OpenInline Go FIM 7B BF16 | 7B | No disponible | No disponible | Apache 2.0 | Hugging Face, BF16 |
| Qwen2.5-Coder Base (7B) | 7B | No disponible | OQS 55,6; OQS-250 33,9 | Apache 2.0 | Hugging Face |

Las tres variantes de OpenInline comparten base y datos de entrenamiento; la diferencia es la cuantizacion y el formato. Frente al Qwen2.5-Coder Base sin adaptar, el ajuste Go FIM mejora el OQS en aproximadamente 2,2 puntos, segun la evaluacion del propio autor.

## Limitaciones y advertencias

- Alucinacion en informacion ausente: segun la model card, el adaptador Go v0.3.0 "acerto a ciegas" en los 72 prompts con informacion faltante, por lo que hay que verificar identificadores, operandos y condiciones contra el codigo circundante.
- Riesgo de cambios de comportamiento: una sugerencia puede compilar y aun asi alterar la semantica del codigo.
- Espacios en blanco: algunos flujos MLX eliminaron un espacio inicial en expresiones de retorno; conviene revisar el espaciado en el cursor y decodificar los IDs de token en conjunto.
- Regresion respecto a v0.2.0 en ediciones y hechos soportados (−2 y −1 respectivamente), aunque mejora en huecos naturales e identificadores.
- Sugerencias no deseadas: v0.3.0 hizo 1 oferta no deseada sobre 21 prompts de codigo completo, frente a 0 en v0.2.0.
- Plataforma: solo Apple Silicon con MLX; no hay soporte CUDA en esta build.
- Formato de prompt estricto: requiere tokens FIM de Qwen y no plantilla de chat; un uso incorrecto degrada la calidad.
- Idiomas y contexto: no se especifican; el ajuste esta orientado a Go y no se documenta el soporte de otros lenguajes ni la longitud de contexto efectiva.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias sobre la calidad en produccion.
- Tamano del repo (24,3 GB) muy superior al de los pesos: conviene revisar que artefactos adicionales se descargan antes de clonar.
- Los benchmarks son propios del autor (OQS), no comparables directamente con suites estandar como HumanEval o MMLU.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Go-FIM-MLX-8bit
- Checksums: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Go-FIM-MLX-8bit/blob/main/SHA256SUMS
- Variante LoRA: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Go-FIM-LoRA
- Variante BF16: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Go-FIM-BF16
- Variante MLX-4bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Go-FIM-MLX-4bit
- Variante GGUF: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Go-FIM-GGUF
- Repositorio LoRA v0.3.0: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Go-FIM-LoRA/tree/v0.3.0
- Documentacion: https://docs.openinline.dev/
- Documentacion de oMLX: https://docs.openinline.dev/providers/omlx/
- Guia de inicio: https://docs.openinline.dev/getting-started/
- GitHub: https://github.com/OpenInline/OpenInline
- Documentacion de OQS: https://github.com/OpenInline/training/blob/773b9c1f09379879b29e418204706fb2be6daf05/docs/evaluation/oqs.md
- Extension VS Code: https://marketplace.visualstudio.com/items?itemName=nick-rose-gh.openinline
- Dataset OpenInline-FIM: https://huggingface.co/datasets/OpenInline/OpenInline-FIM
- Dataset go-fix-sft: https://huggingface.co/datasets/sumpterc/go-fix-sft
