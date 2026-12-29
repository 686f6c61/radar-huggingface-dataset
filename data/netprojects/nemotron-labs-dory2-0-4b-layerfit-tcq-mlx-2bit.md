# netprojects/Nemotron-Labs-Dory2.0-4B-LayerFit-TCQ-MLX-2bit

## Resumen

Nemotron-Labs Dory 2.0 4B LayerFit TCQ MLX 2bit es una compilación cuantizada a 2 bits del modelo de lenguaje Dory 2.0 4B de NVIDIA, publicada por NetProjects (Paris Michalas, sin afiliación con NVIDIA) para ejecución en Macs con Apple Silicon mediante la librería MLX. El modelo base es un transformer "looped" (recurrente por bloques): repite un bloque compartido de 24 capas entre una y cuatro veces por cada token, de modo que un único checkpoint puede intercambiar velocidad por precisión sin necesidad de cargar un segundo modelo. NVIDIA validó contextos de hasta 256K tokens y reporta que con más bucles el modelo razona mejor y además genera menos tokens.

La aportación de esta compilación concreta es LayerFit TCQ (trellis-coded quantization), una técnica que codifica los pesos conjuntamente sobre una retícula (trellis) a 2 bits por peso en lugar de cuantizarlos de forma independiente. El resultado es una build de 1,36 GB (2,0 GB de pico de memoria) que se mantiene cerca del modelo original: KL de 0,350 con 2 bucles y 0,344 con 4 bucles, frente al KL de 2,42 de una cuantización plana a 2 bits (que directamente no funciona). Es relevante ahora porque permite ejecutar un modelo de razonamiento y tool-calling de 4B en portátiles Apple Silicon con menos de 2,5 GB de VRAM, un caso de uso hasta hace poco inviable a esta precisión.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer looped: bloque compartido de 24 capas repetido de 1 a 4 veces por token; mezcla de capas recurrentes Gated DeltaProduct y 6 capas de atención |
| Parametros totales | 4B (según nombre del modelo base); recuento exacto no disponible |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | Hasta 256K tokens (validado por NVIDIA en el modelo base) |
| Tipos de cuantizacion | 2 bits (TCQ/LayerFit) en matrices principales; 8 bits en proyecciones de compuertas y maquinaria de bucle; 3 bits en embeddings y capa de salida |
| Idiomas soportados | No disponible |
| Licencia | OpenMDW-1.1 (etiqueta `other` en el repo) |
| Formato de pesos | MLX safetensors con código personalizado (`dory2_tcq.py`) |

## Arquitectura y entrenamiento

El modelo base es un transformer de 4B parámetros con un diseño "looped": un bloque compartido de 24 capas se ejecuta entre 1 y 4 veces por cada token. Las capas combinan mecanismos recurrentes Gated DeltaProduct con seis capas de atención convencional, lo que da al modelo memoria de estado a largo plazo además de atención clásica. NVIDIA validó contextos de hasta 256K tokens. El entrenamiento se realizó con el objetivo típico de un LLM de razonamiento; el modelo piensa antes de responder por defecto (etiquetas think) y soporta tool calls.

La contribución técnica de esta build es LayerFit TCQ. Las matrices de pesos principales se codifican a 2 bits por peso sobre una retícula (trellis) que tiene en cuenta cuánto importa cada entrada en texto de muestra. El decodificador `dory2_tcq.py` incluido en el repo descomprime los pesos en la GPU durante la propia multiplicación. Las proyecciones cuya forma no encaja en el formato trellis (dos proyecciones de compuertas pequeñas por capa recurrente) permanecen a 8 bits; los embeddings y la capa de salida, a 3 bits. La maquinaria de bucle (loop conditioning, entrada/salida de bucle, actualización de estado y adaptadores por capa) queda en 8 bits. Para un modelo looped, las capas del bloque compartido aprenden de todas las pasadas del bucle (2 y 4 bucles), por lo que cada peso se redondea según cómo lo usan realmente los bucles. La receta está en `layerfit-recipe.json`.

## Capacidades

- Generación de texto en modo conversacional con razonamiento previo ("thinking mode" por defecto, mediante etiquetas think).
- Tool calling / function calling: la model card indica explícitamente que las llamadas a herramientas funcionan en esta build.
- Razonamiento multi-paso: el número de bucles configurables (1 a 4) actúa como palanca de precisión; a 4 bucles NVIDIA reporta 94,6 en AIME25 y 65,5 en SWE-bench Verified.
- Razonamiento matemático y resolución de problemas.
- Escritura y comprensión de código.
- Contexto largo de hasta 256K tokens (validado por NVIDIA en el modelo base).
- Capacidades multilingües: no disponible.
- Visión y audio: no disponibles.

## Casos de uso

- **Asistente de código en local en Mac Apple Silicon**: con 1,36 GB de descarga y soporte de tool calling, el modelo puede generar parches, explicar código y ejecutar llamadas a herramientas directamente en un MacBook sin GPU dedicada, lo que encaja en flujos de trabajo con datos sensibles que no deben salir del equipo.
- **Razonamiento matemático en cuadernos de investigación**: configurando `DORY2_LOOPS=4`, el modelo alcanza su máxima precisión (AIME25 94,6 según NVIDIA) y requiere menos tokens para terminar, adecuado para resolver problemas paso a paso en local.
- **Agente autónomo en pipelines de CI**: los bucles configurables permiten ejecutar con 1 bucle en fases rápidas de validación y con 4 bucles en fases de revisión, con un único modelo cargado.
- **Atención al cliente automatizada**: el soporte de tool calls (consulta de pedidos, actualización de tickets) y el contexto de hasta 256K tokens lo hacen apto para conversaciones multi-turno largas.
- **Prototipado de agentes multi-paso**: la combinación de thinking mode y tool calling permite construir bucles de razonamiento con herramientas (búsqueda, cálculo, APIs) sin infraestructura cloud.
- **Despliegue en portátiles con recursos limitados**: pico de memoria de 2,0 GB a 2 bucles y 107 tok/s en un M5 Max, viable para pruebas rápidas de prompts y evaluación local.
- **Análisis de documentos extensos en local**: el contexto de 256K tokens permite resumir o responder preguntas sobre informes, actas o código de un solo archivo sin truncado.

## Benchmarks y rendimiento

Datos de calidad y rendimiento publicados por el autor en la model card (medidos en un MacBook Pro M5 Max de 128 GB el 23 de diciembre de 2026; "mismo siguiente token" y KL frente a la build bf16 sobre 8.192 posiciones de documentos y código no usados en la cuantización):

| Build | Tamaño | Mismo token, 2 bucles | Mismo token, 4 bucles | KL, 2 bucles | KL, 4 bucles | Vel. 2 bucles | Pico memoria |
|---|---|---|---|---|---|---|---|
| 8-bit | 4,39 GB | 98,3 % | 98,1 % | 0,002 | 0,001 | 77 tok/s | 5,1 GB |
| 6-bit (recomendada) | 3,41 GB | 96,3 % | 96,2 % | 0,006 | 0,006 | 88 tok/s | 4,1 GB |
| 4-bit LayerFit | 2,40 GB | 90,1 % | 90,5 % | 0,051 | 0,050 | 116 tok/s | 3,1 GB |
| 4-bit plano | 2,42 GB | 86,9 % | 87,3 % | 0,081 | 0,079 | 115 tok/s | 3,1 GB |
| 3-bit LayerFit TCQ | 1,75 GB | 85,2 % | 84,9 % | 0,114 | 0,112 | 103 tok/s | 2,4 GB |
| 3-bit LayerFit | 1,91 GB | 79,7 % | 79,6 % | 0,258 | 0,266 | 129 tok/s | 2,6 GB |
| 3-bit plano | 1,92 GB | 74,4 % | 76,0 % | 0,334 | 0,324 | – | – |
| 2,5-bit LayerFit TCQ | 1,55 GB | 80,7 % | 81,2 % | 0,192 | 0,189 | 103 tok/s | 2,2 GB |
| **2-bit LayerFit TCQ (esta build)** | **1,36 GB** | **75,2 %** | **75,7 %** | **0,350** | **0,344** | **107 tok/s** | **2,0 GB** |
| 2-bit plano | 1,43 GB | 37,4 % | 38,6 % | 2,417 | 2,351 | – | – |

Rendimiento reportado por NVIDIA para el modelo base con 4 bucles: AIME25 94,6; SWE-bench Verified 65,5. No se han publicado resultados de benchmarks independientes del modelo completos en la información disponible.

## Requisitos de hardware

- **VRAM estimada**: 2,0 GB de pico de memoria en esta build (1,36 GB de descarga).
- **GPU recomendadas**: exclusivamente Apple Silicon (M1 en adelante). NVIDIA y AMD no están soportados.
- **¿Cabe en consumer GPU?**: sí, en cualquier Mac Apple Silicon; no en GPU NVIDIA o AMD mediante esta build. El autor ofrece archivos GGUF aparte para llama.cpp.
- **Opciones de despliegue**: `mlx-lm==0.32.2` con `--trust-remote-code`. No funciona en LM Studio, Ollama ni llama.cpp.
- **Latencia y throughput estimados**: 107 tok/s escribiendo 128 tokens con 1 petición y 2 bucles, medido en un MacBook Pro M5 Max de 128 GB.
- **Número de bucles**: configurable (1 a 4) mediante `DORY2_LOOPS`, `model_config={"n_recurrent_loops": 4}` o `model.set_loops(4)`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Comparativa |
|---|---|---|---|---|---|
| Nemotron-Labs Dory 2.0 4B LayerFit TCQ MLX 2bit (esta build) | 4B (looped) | 256K | OpenMDW-1.1 | MLX, Apple Silicon | 1,36 GB, KL 0,350 a 2 bucles, 107 tok/s |
| Nemotron-Labs Dory 2.0 4B LayerFit MLX 4bit | 4B (looped) | 256K | OpenMDW-1.1 | MLX, Apple Silicon | 2,40 GB, KL 0,051, 116 tok/s; más calidad, más tamaño |
| Nemotron-Labs Dory 2.0 4B MLX 6bit (recomendada por el autor) | 4B (looped) | 256K | OpenMDW-1.1 | MLX, Apple Silicon | 3,41 GB, KL 0,006, 88 tok/s; calidad casi bf16 |
| Nemotron-Labs Dory 2.0 4B GGUF | 4B (looped) | 256K | OpenMDW-1.1 | llama.cpp, Ollama | Compatible con hardware no Apple; calidad 2 bits variable según cuantización |

No hay modelos comparables de otros autores con datos de benchmarks en la información disponible que permitan una comparación cuantitativa homogénea.

## Limitaciones y advertencias

- **Solo Apple Silicon**: la build no funciona en GPU NVIDIA o AMD, ni en LM Studio, Ollama o llama.cpp. Para ese caso hay que usar los GGUF del autor.
- **Pérdida de calidad no trivial**: con 2 bits, el "mismo siguiente token" es del 75,2 % (2 bucles) y 75,7 % (4 bucles) frente al modelo bf16; KL de 0,350 indica deriva de distribución medible. Es intercambio por tamaño, no equivalente al bf16.
- **Aviso del propio autor**: una cuantización plana a 2 bits "no funciona" (KL 2,42). Si se reutilizan pesos sin el decoder `dory2_tcq.py`, la calidad se desploma.
- **Código personalizado**: requiere `--trust-remote-code` para cargar `dory2_tcq.py`, con los riesgos de ejecución de código remoto asociados.
- **Licencia**: OpenMDW-1.1 (etiqueta `other`). Es necesario revisar los términos del modelo base de NVIDIA antes de uso comercial.
- **Riesgo de alucinación**: inherente a los LLM de 4B; no se han publicado evaluaciones de alucinación específicas en la información disponible.
- **Idiomas**: no hay datos publicados sobre cobertura multilingüe; el modelo se documenta en inglés.
- **Sesgos**: no se han publicado evaluaciones de sesgos en la información disponible.
- **Número de bucles afecta latencia y memoria**: configurar 4 bucles no cambia los pesos, pero sí el tiempo de inferencia; hay que reiniciar la caché de prompt tras cambiar bucles.
- **No afiliado a NVIDIA**: build de terceros; es responsabilidad del usuario verificar la correspondencia con el modelo base oficial.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/netprojects/Nemotron-Labs-Dory2.0-4B-LayerFit-TCQ-MLX-2bit)
- [Modelo base NVIDIA Nemotron-Labs Dory 2.0 4B BF16](https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16)
- [Build 6-bit recomendada](https://huggingface.co/netprojects/Nemotron-Labs-Dory2.0-4B-MLX-6bit)
- [Build 8-bit](https://huggingface.co/netprojects/Nemotron-Labs-Dory2.0-4B-MLX-8bit)
- [Build 4-bit LayerFit](https://huggingface.co/netprojects/Nemotron-Labs-Dory2.0-4B-LayerFit-MLX-4bit)
- [Build 3-bit LayerFit TCQ](https://huggingface.co/netprojects/Nemotron-Labs-Dory2.0-4B-LayerFit-TCQ-MLX-3bit)
- [Build 3-bit LayerFit](https://huggingface.co/netprojects/Nemotron-Labs-Dory2.0-4B-LayerFit-MLX-3bit)
- [Build 2,5-bit LayerFit TCQ](https://huggingface.co/netprojects/Nemotron-Labs-Dory2.0-4B-LayerFit-TCQ-MLX-2.5bit)
- [Archivos GGUF para llama.cpp](https://huggingface.co/netprojects/Nemotron-Labs-Dory2.0-4B-GGUF)
- [Repositorio LayerFit](https://github.com/internet-projects/layerfit)
- [Explicación de LayerFit TCQ](https://github.com/internet-projects/layerfit#layerfit-tcq-175-to-4-bits)
- [Licencia OpenMDW-1.1](https://openmdw.ai/license/1-1/)
- [NetProjects](https://netprojects.com)
