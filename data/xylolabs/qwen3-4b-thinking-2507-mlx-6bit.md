# Xylolabs/Qwen3-4B-Thinking-2507-MLX-6bit

## Resumen

Qwen3-4B-Thinking-2507-MLX-6bit es una version cuantizada a 6 bits en formato MLX del modelo Qwen3-4B-Thinking-2507 de Qwen (Alibaba). El modelo base es un transformer causal de 4.000 millones de parametros (3.600 millones sin contar los embeddings) disenado especificamente para razonamiento en modo thinking, con una ventana de contexto nativa de 262.144 tokens. Esta version la publica Xylolabs, que convierte y cuantiza los pesos originales en BF16 para ejecutarlos con la libreria MLX de Apple en hardware Apple Silicon.

La relevancia de esta variante radica en que reduce el peso del modelo a 3,27 GB manteniendo una fidelidad alta frente a la referencia BF16: una divergencia KL de 0,003970 en WikiText-2 y un 96,81 % de coincidencia top-1. Frente a la cuantizacion de 4 bits del mismo autor (2,32 GB, con KL de 0,055407 y top-1 del 88,86 %), el salto de calidad es notable a cambio de menos de 1 GB adicional de disco. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen3), GQA con 32 cabezas Q y 8 KV, 36 capas |
| Parametros totales | 4,0B (3,6B sin embeddings) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | 6 bits (esta version); el autor publica tambien 4 bits y 8 bits |
| Idiomas soportados | no disponible en la model card (el modelo base declara capacidades multilingues) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria `mlx`) |

## Arquitectura y entrenamiento

El modelo base Qwen3-4B-Thinking-2507 es un transformer causal de 36 capas con atencion de consultas agrupadas (GQA), 32 cabezas de consulta y 8 de clave-valor, entrenado en dos fases: preentrenamiento y post-entrenamiento. La version 2507 es una actualizacion de Qwen3-4B orientada a escalar la capacidad de razonamiento, con mejoras en razonamiento logico, matematicas, ciencia, codigo y comprension de contexto largo de 256K. La model card del autor original indica que el modelo opera exclusivamente en modo thinking: no requiere `enable_thinking=True` y el chat template incluye por defecto la etiqueta de apertura think, de modo que la salida puede contener solo la etiqueta de cierre.

Esta variante concreta no altera la arquitectura: Xylolabs convierte los pesos BF16 a MLX y los cuantiza a 6 bits. La model card no detalla el metodo de cuantizacion ni los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset o uso de RLHF/DPO), por lo que esos datos figuran como no disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento en modo thinking, con cadenas de razonamiento mas largas que la version anterior.
- Razonamiento logico, matematicas, ciencia y codigo, con benchmarks especificos en la model card (AIME25, HMMT25, LiveCodeBench).
- Instrucciones complejas y alineacion con preferencias humanas (IFEval, Arena-Hard v2).
- Uso de herramientas y function calling, con evaluaciones en BFCL-v3 y TAU1/TAU2.
- Comportamiento de agente en tareas multi-paso (retail, airline, telecom).
- Capacidades multilingues del modelo base (MultiIF, MMLU-ProX, INCLUDE, PolyMATH).
- Comprension de contexto largo de 262.144 tokens.
- No incluye vision ni audio segun la informacion disponible.

## Casos de uso

- Razonamiento matematico y cientifico asistido: el modelo puede resolver problemas de competicion y ejercicios de nivel universitario con cadenas de razonamiento largas, apoyandose en su modo thinking y su contexto de 262K para incluir enunciados extensos o documentacion de referencia.
- Generacion y revision de codigo: con soporte de tool calling y resultados en LiveCodeBench v6 (55,2) y CFEval (1852), puede integrarse en pipelines de revision de codigo o generacion de pruebas dentro de un flujo de desarrollo.
- Agentes conversacionales con herramientas: las puntuaciones en BFCL-v3 (71,2) y TAU1/TAU2 lo hacen adecuado para asistentes que encadenan llamadas a APIs en dominios como retail, aerolineas o telecomunicaciones.
- Atencion al cliente automatizada: la ventana de 262.144 tokens permite mantener conversaciones multi-turno con historial extenso y documentos adjuntos sin truncar el contexto.
- Analisis de documentos largos en local: gracias a la cuantizacion MLX de 3,27 GB, puede ejecutarse en un Mac con Apple Silicon para resumir, extraer datos o responder preguntas sobre documentos extensos sin salir del dispositivo.
- Prototipado de investigacion en razonamiento: su tamano reducido y su fidelidad frente a BF16 (96,81 % top-1 en WikiText-2) permiten reproducir experimentos de razonamiento en un portatil con memoria unificada.
- Generacion de contenido escrito: las puntuaciones en WritingBench (83,3) y Creative Writing v3 (75,6) lo respaldan para redaccion asistida y generacion de textos creativos.

## Benchmarks y rendimiento

Resultados del modelo base Qwen3-4B-Thinking-2507 publicados en la model card, comparados con Qwen3-4B Thinking y Qwen3-30B-A3B Thinking:

| Tarea | Qwen3-30B-A3B Thinking | Qwen3-4B Thinking | Qwen3-4B-Thinking-2507 |
|---|---:|---:|---:|
| MMLU-Pro | 78,5 | 70,4 | 74,0 |
| MMLU-Redux | 89,5 | 83,7 | 86,1 |
| GPQA | 65,8 | 55,9 | 65,8 |
| SuperGPQA | 51,8 | 42,7 | 47,8 |
| AIME25 | 70,9 | 65,6 | 81,3 |
| HMMT25 | 49,8 | 42,1 | 55,5 |
| LiveBench 20241125 | 74,3 | 63,6 | 71,8 |
| LiveCodeBench v6 | 57,4 | 48,4 | 55,2 |
| CFEval | 1940 | 1671 | 1852 |
| OJBench | 20,7 | 16,1 | 17,9 |
| IFEval | 86,5 | 81,9 | 87,4 |
| Arena-Hard v2 | 36,3 | 13,7 | 34,9 |
| Creative Writing v3 | 79,1 | 61,1 | 75,6 |
| WritingBench | 77,0 | 73,5 | 83,3 |
| BFCL-v3 | 69,1 | 65,9 | 71,2 |
| TAU1-Retail | 61,7 | 33,9 | 66,1 |
| TAU1-Airline | 32,0 | 32,0 | 48,0 |
| TAU2-Retail | 34,2 | 38,6 | 53,5 |
| TAU2-Airline | 36,0 | 28,0 | 58,0 |
| TAU2-Telecom | 22,8 | 17,5 | 27,2 |
| MultiIF | 72,2 | 66,3 | 77,3 |
| MMLU-ProX | 73,1 | 61,0 | 64,2 |
| INCLUDE | 71,9 | 61,8 | 64,4 |
| PolyMATH | 46,1 | 40,0 | 46,2 |

Fidelidad de la cuantizacion frente a la referencia BF16 (datos del autor de la cuantizacion):

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 6-bit | 3,27 GB | 0,003970 | 96,81 % | 0,004281 | 97,10 % | 0,004056 | 96,84 % | 7/7 |
| Xylolabs MLX 8-bit | 4,27 GB | 0,001442 | 98,28 % | 0,002618 | 98,65 % | 0,001809 | 97,86 % | no disponible |
| Xylolabs MLX 4-bit | 2,32 GB | 0,055407 | 88,86 % | 0,061059 | 89,20 % | 0,067007 | 87,63 % | no disponible |

## Requisitos de hardware

- VRAM/memoria unificada estimada: alrededor de 3,5-4 GB para cargar los pesos de 3,27 GB y el overhead de ejecucion; el contexto activo anade memoria adicional segun la longitud de secuencia.
- Hardware objetivo: Apple Silicon con libreria MLX. No es un formato pensado para GPU NVIDIA o AMD.
- Cabe en cualquier Mac con Apple Silicon y al menos 8 GB de memoria unificada; con 16 GB o mas se puede aprovechar contexto largo.
- Despliegue: `mlx_lm.generate --model Xylolabs/Qwen3-4B-Thinking-2507-MLX-6bit --prompt "Hello"`, o mediante `ml-explore/mlx-lm`. No es compatible directamente con vLLM, llama.cpp, Ollama ni TGI al estar en formato MLX.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Qwen3-4B-Thinking-2507-MLX-6bit | 4,0B (3,6B sin embeddings) | 262.144 | MMLU-Pro 74,0; AIME25 81,3; 96,81 % top-1 frente a BF16 | Apache 2.0 | Hugging Face, formato MLX |
| Qwen/Qwen3-4B-Thinking-2507 (BF16) | 4,0B | 262.144 | Mismo rendimiento base; referencia de fidelidad | Apache 2.0 | Hugging Face, safetensors BF16 |
| Xylolabs Qwen3-4B-Thinking-2507-MLX-8bit | 4,0B | 262.144 | 98,28 % top-1 frente a BF16; 4,27 GB | Apache 2.0 | Hugging Face, formato MLX |
| Xylolabs Qwen3-4B-Thinking-2507-MLX-4bit | 4,0B | 262.144 | 88,86 % top-1 frente a BF16; 2,32 GB | Apache 2.0 | Hugging Face, formato MLX |

## Limitaciones y advertencias

- El modelo opera exclusivamente en modo thinking y genera cadenas de razonamiento mas largas que la version anterior; esto incrementa la latencia y el consumo de tokens de salida.
- La model card original recomienda su uso en tareas de razonamiento altamente complejas; para tareas simples el coste de la cadena de razonamiento puede ser innecesario.
- La cuantizacion a 6 bits introduce una divergencia pequena pero medible frente a BF16 (KL de 0,003970 en WikiText-2 y 96,81 % de coincidencia top-1); en tareas sensibles a la precision conviene validar contra la referencia.
- Riesgo de alucinacion no cuantificado en la informacion disponible; como cualquier modelo de lenguaje, puede generar contenido plausible pero incorrecto.
- La model card no declara la lista de idiomas soportados; las capacidades multilingues se infieren de las metricas del modelo base (MultiIF 77,3; MMLU-ProX 64,2; INCLUDE 64,4).
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y aviso de licencia.
- El formato MLX limita el despliegue a hardware Apple Silicon; no es directamente portable a entornos con GPU NVIDIA sin reconversion.
- No se han publicado datos de latencia ni throughput en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Thinking-2507-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- Version MLX 8-bit: https://huggingface.co/Xylolabs/Qwen3-4B-Thinking-2507-MLX-8bit
- Version MLX 4-bit: https://huggingface.co/Xylolabs/Qwen3-4B-Thinking-2507-MLX-4bit
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-4b-thinking-2507-mlx-6bit/
- Libreria ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- Repositorio GitHub de Qwen3: https://github.com/QwenLM/Qwen3
- Documentacion de Qwen: https://qwen.readthedocs.io/en/latest/
- Chat de Qwen: https://chat.qwen.ai/
- Paper arXiv: https://arxiv.org/abs/2505.09388
