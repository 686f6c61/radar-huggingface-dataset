# WaveCut/Inkling-2-Mini-UD-Q8_K_XL-NInfer-v3

## Resumen

Inkling-2-Mini-UD-Q8_K_XL-NInfer-v3 es un artefacto de cuantización en formato NInfer v3 del modelo Inkling 2 Mini de Thinking Machines, un transformer con arquitectura de mezcla de expertos (MoE) y bucle de capas ("looped transformer") de 26.400 millones de parámetros totales y 3.400 millones activos por token. El artefacto lo publica WaveCut y se deriva del GGUF UD-Q8_K_XL de Unsloth, con la torre de visión en Q8_0 y dos drafters de decodificación especulativa: DSpark (de la release original) y DFlash2 (de incoai).

El modelo resuelve tareas multimodales de imagen-texto a texto con soporte de razonamiento, tool calling y decodificación especulativa. Es relevante porque demuestra un formato de cuantización mixta (BF16, NVFP4 y MXFP8) que preserva exactamente los pesos originales sin recuantizar el modelo, y porque permite ejecutar un MoE de 26.4B parámetros en GPUs de consumo con un motor de inferencia específico (NInfer-all).

La licencia es Apache 2.0. El repositorio pesa 92.4 GB y el archivo principal de pesos ocupa aproximadamente 24.4 GB en BF16 con los bancos MXFP8 (24.421.141.504 bytes). El modelo base es `thinkingmachines/Inkling-2-Mini`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Looped transformer con MoE (24 capas almacenadas, 48 visitas) |
| Parámetros totales | 26.4B |
| Parámetros activos | 3.4B por token |
| Longitud de contexto | no disponible (atención con tabla aprendida de 1.024 distancias; capas 5, 11, 17 y 23 atienden todas las posiciones, el resto sobre 1.024) |
| Tipos de cuantización | BF16, NVFP4 (expertos enrutados capas 0-19), MXFP8 (expertos capas 20-23), Q8_0 (torre de visión), Q8_G32 (proyecciones del drafter DFlash2) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | NInfer v3 (contenedor propio de NInfer-all); derivado de GGUF |
| Librería | ninfer |
| Pipeline | image-text-to-text |
| Tamaño del repositorio | 92.4 GB |
| Modelo base | thinkingmachines/Inkling-2-Mini |
| Modelo base (cuantizado) | unsloth/Inkling-2-Mini-GGUF |

## Arquitectura y entrenamiento

La arquitectura es un transformer con bucle de capas: 24 capas almacenadas que se ejecutan como 48 visitas. El preludio (capas 0-5) se ejecuta una vez, el núcleo (capas 6-17) se repite tres veces con los mismos pesos y la coda (capas 18-23) se ejecuta una vez. Cada visita mantiene sus propias claves, valores e historiales de convolución. La atención usa 24 cabezas de consulta sobre 8 cabezas KV de dimensión 128, sin rotación posicional, con una tabla aprendida de 1.024 distancias y sinks. Las capas 5, 11, 17 y 23 atienden todas las posiciones; el resto atiende sobre 1.024.

La capa MoE tiene 128 expertos enrutados con 8 por token y activación sigmoide. En este artefacto, los expertos enrutados de las capas 0-19 están en NVFP4 y los de las capas 20-23 en MXFP8 (códigos E4M3 con una escala E8M0 por cada 32 valores), lo que preserva exactamente cada valor BF16 original. El resto de matrices mantiene los bloques ggml del GGUF o palabras BF16 byte a byte. Solo el drafter DFlash2 está cuantizado (proyecciones en Q8_G32). No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto e imagen-texto a texto (pipeline image-text-to-text).
- Razonamiento en bloques propios ("etiquetas think") y modo de razonamiento explícito.
- Tool calling con bloques JSON devueltos como llamadas de herramienta compatibles con OpenAI, con argumentos estrictos.
- Salida estructurada (structured output) y decisiones tipadas (typed decisions) y reranking.
- Soporte de agentes y razonamiento multi-paso.
- Decodificación especulativa con drafter DSpark (por defecto con una petición) y DFlash2 (`--spec dflash2`), o por búsqueda en contexto.
- Procesamiento concurrente de una a ocho peticiones con reutilización de prefijo de prompt.
- Visión a través de la torre de visión de la release (Q8_0).
- Capacidades multilingües: no disponible.

## Casos de uso

- Atención al cliente multimodal con contexto largo: el modelo gestiona conversaciones multi-turno con reutilización de prefijo de prompt y procesamiento concurrente de hasta ocho peticiones, lo que reduce coste en despliegues de chat con imágenes adjuntas.
- Generación de código con tool calling en pipelines de CI/CD: los bloques JSON de llamada a herramienta se devuelven como tool calls compatibles con OpenAI y admiten argumentos estrictos, lo que permite integrarlo en agentes que ejecutan comandos o consultan APIs.
- Agentes multi-paso con razonamiento explícito: el modelo expone su razonamiento en bloques propios separados de la respuesta final, útil para depurar cadenas de decisión en agentes que requieren trazabilidad.
- Extracción estructurada de documentos con imágenes: la combinación de visión (torre Q8_0) y salida estructurada permite convertir facturas, formularios o capturas en JSON tipado con validación estricta de argumentos.
- Reranking y decisiones tipadas en motores de búsqueda: el soporte de typed decisions y reranking lo hace adecuado para reordenar resultados o clasificar candidatos en pipelines RAG.
- Inferencia especulativa de baja latencia en producción: con los drafters DSpark y DFlash2 y la decodificación por búsqueda en contexto, se reduce la latencia de generación en entornos con una o varias peticiones concurrentes.
- Despliegue en hardware limitado con expertos en memoria fijada (pinned host memory): el motor NInfer-all permite leer los expertos enrutados desde el archivo o desde memoria fijada, lo que facilita ejecutar el MoE en GPUs con VRAM insuficiente para los 26.4B parámetros completos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el archivo principal de pesos ocupa 24.421.141.504 bytes (aproximadamente 24.4 GB) en la variante con bancos MXFP8 y BF16. Los expertos enrutados pueden residir en GPU, en memoria fijada del host o leerse desde el archivo, lo que reduce la VRAM necesaria a costa de latencia.
- GPU recomendadas: no disponible. El tamaño de 24.4 GB de pesos sugiere GPUs con al menos 24 GB de VRAM para mantener los pesos en GPU, aunque no se especifica en la información proporcionada.
- Cabe en GPU de consumo: no disponible de forma confirmada; el tamaño de pesos es compatible con GPUs de 24 GB o superiores, pero no se detalla.
- Opciones de despliegue: NInfer-all (fork de NInfer, rama `master` de `iamwavecut/ninfer-all`) o la imagen Docker `ghcr.io/iamwavecut/ninfer-all`. El NInfer estándar rechaza este archivo; se requiere una release posterior a `2026-11-25.3` por el formato `mxfp8`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Parámetros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-UD-Q8_K_XL-NInfer-v3 | 26.4B | 3.4B | no disponible | Apache 2.0 | NInfer-all únicamente |
| Inkling-2-Mini (base, thinkingmachines) | 26.4B | 3.4B | no disponible | Apache 2.0 | Hugging Face |
| Inkling-2-Mini-GGUF (unsloth) | 26.4B | 3.4B | no disponible | Apache 2.0 | Hugging Face (GGUF) |

No se dispone de información sobre modelos comparables de otros autores en la documentación proporcionada.

## Limitaciones y advertencias

- El artefacto solo funciona en NInfer-all (fork de NInfer); el NInfer estándar no lo soporta y las releases anteriores a `2026-11-25.3` fallan con `unknown tensor format: mxfp8`.
- Requiere una release concreta del motor (posterior a `2026-11-25.3`); versiones más antiguas no cargan los bancos MXFP8.
- El repositorio pesa 92.4 GB, aunque el archivo de pesos principal es de aproximadamente 24.4 GB; hay que seleccionar el archivo correcto.
- No se han publicado datos sobre sesgos, alucinación, idiomas soportados ni evaluaciones de calidad.
- La licencia Apache 2.0 permite uso comercial, pero la dependencia de un motor específico (NInfer-all) y de un formato propietario limita la portabilidad a otros runtimes.
- El autor del artefacto solicita patrocinio para mantener las GPU de pruebas, lo que puede afectar a la continuidad del mantenimiento.
- No se dispone de información sobre la longitud de contexto efectiva ni sobre el rendimiento en tareas multilingües.

## Enlaces

- Hugging Face: https://huggingface.co/WaveCut/Inkling-2-Mini-UD-Q8_K_XL-NInfer-v3
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- GGUF de Unsloth: https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- NInfer-all (GitHub): https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- NInfer upstream: https://github.com/Neroued/ninfer
- Otros artefactos del autor: https://huggingface.co/WaveCut/Inkling-2-Mini-UD-IQ1_M-NInfer-all, https://huggingface.co/WaveCut/Inkling-2-Mini-UD-Q2_K_XL-NInfer-all, https://huggingface.co/WaveCut/Inkling-2-Mini-UD-Q3_K_XL-NInfer-all, https://huggingface.co/WaveCut/Inkling-2-Mini-UD-IQ4_XS-NInfer-all, https://huggingface.co/WaveCut/Inkling-2-Mini-APEX-I-MiniPlus-V2.1-NInfer-all
