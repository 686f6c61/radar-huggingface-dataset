# Xylolabs/gemma-4-31B-Tenstorrent-Tensix-BFP8

## Resumen

Gemma 4 31B Tenstorrent Tensix BFP8 es una cuantización en formato block floating point (BFP) del modelo multimodal google/gemma-4-31B, publicada por Xylolabs y empaquetada en tiles nativos de la arquitectura Tensix para aceleradores Tenstorrent Wormhole y Blackhole. El objetivo es ejecutar un modelo de 31B parámetros con pesos de 8 y 4 bits directamente sobre NPUs de Tenstorrent mediante tt-metal, ttnn y tt-forge, sin pasar por CUDA.

La variante BFP8 (`bfp8-packed/`) mantiene atención y MLP en `bfloat8_b` con el resto en `bf16`, ocupa 37,941 GB empaquetados y presenta una divergencia media de KL de 0,00154 frente al BF16 de referencia sobre 8.184 posiciones en inglés y coreano. Existe también una variante BFP4 (`bfp4-packed/`) de 27,537 GB y KL 0,02813, útil para despliegues de un solo chip.

Es relevante porque permite inferencia local e institucional de un modelo multimodal de 31B sobre hardware no NVIDIA, con métricas de rendimiento publicadas por chip y por configuración de tensor parallelism (TP2 y TP4), y con licencia Apache 2.0. El modelo es base, sin plantilla de chat, y no incluye datos de contexto máximo en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformador multimodal (pipeline image-text-to-text) del modelo base google/gemma-4-31B; empaquetado en tiles Tensix |
| Parámetros totales | 31B (según el nombre del modelo y el modelo base; recuento no verificado) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la model card; en benchmarks se evaluó un contexto de hasta 32K y `max_seq=4224` en pruebas de decodificación |
| Tipos de cuantización | Block floating point Tensix: `bfloat8_b` (BFP8) y `bfloat4_b` (BFP4), con capas restantes en `bf16`; descompactación a BF16 mediante `tensix_bfp.packed unpack` |
| Idiomas soportados | No disponible explícitamente; los benchmarks cubren inglés y coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados en tiles Tensix (`bfp8-packed/`, `bfp4-packed/`) para tensix-runner |

## Arquitectura y entrenamiento

El modelo es una cuantización post-entrenamiento del base google/gemma-4-31B. No es un modelo entrenado desde cero: los pesos se convierten y empaquetan en formatos block floating point específicos de Tensix. En la variante BFP8, las capas de atención y MLP usan `bfloat8_b` y el resto de pesos permanece en `bf16`. La variante BFP4 usa `bfloat4_b` en MLP, `bfloat8_b` en atención y `bf16` en el resto. El empaquetado en tiles exige ejecutar las herramientas de Tensix (tt-metal, ttnn, tt-forge) para desplegar.

No hay información sobre tokens de entrenamiento, composición del dataset, RLHF/DPO ni innovaciones de entrenamiento en la model card. La información técnica disponible se centra en la cuantización y en la integración con el stack de Tenstorrent. La evaluación de fidelidad compara la salida greedy con el original BF16: paridad 32/32 en BFP8 y 31+1/32 en BFP4 con 4 chips, con ratios de coincidencia de 0,999991–0,999993.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base Gemma 4 31B.
- Procesamiento multimodal de entrada imagen-texto (pipeline `image-text-to-text`).
- Codificación y matemáticas propias de un modelo base de 31B (sin métricas publicadas en la ficha).
- Capacidades multilingües: se reportan evaluaciones en inglés y coreano; no se detalla la lista completa de idiomas.
- No se ha documentado soporte de tool calling ni de agentes en la model card.
- No se ha documentado un modo de razonamiento extendido ni etiquetas think.
- No se ha documentado entrada de audio.
- Modelo base sin plantilla de chat; requiere definir el formato de prompt manualmente.

## Casos de uso

- Inferencia local en clústeres con NPUs Tenstorrent: ejecutar el modelo con `tensix-runner` sobre chips Blackhole o Wormhole, aprovechando TP2 o TP4 para 32K de contexto y menor consumo energético que una solución GPU equivalente.
- Despliegue en un solo chip para prototipado: la variante BFP4 cabe en un Blackhole (32 GB) con contexto de 4.096 tokens, útil para pruebas de concepto y desarrollo de pipelines.
- Investigación sobre cuantización block floating point: el modelo permite reproducir experimentos de KL frente a BF16 comparando BFP4 y BFP8 en los mismos datos de WikiText-2 y Wikipedia coreana.
- Procesamiento de documentos con imagen y texto: el pipeline image-text-to-text permite extraer y resumir información de capturas, tablas o figuras en entornos donde no se puede desplegar GPU NVIDIA.
- Generación de texto en entornos con restricción energética: las mediciones publicadas (4,585 J/token en BFP4 a un chip, 232 W de potencia media en TP4) permiten dimensionar costes energéticos por token.
- Evaluación de cadenas de inferencia con `oTensix` y `tensix-runner`: usar el nombre `gemma4:31b` como referencia para pruebas de integración de herramientas del ecosistema Tenstorrent.
- Benchmarking interno de redes Tensix: emplear los datos publicados de pp512, tg128 y tg512 como línea base para validar kernels propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K) en la información disponible. La model card sí incluye métricas de fidelidad de cuantización y rendimiento medido en Blackhole `p300c` a 180 W, decodificación trazada con kernels, batch 1 y `max_seq=4224`:

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | tg512 sostenido (tok/s) | Potencia (W) | Energía (J/tok) | Paridad |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| `bfp4-packed/` | 1 | 696,48 | 17,27 | 16,22 | 18,23 | 83,6 | 4,585 | 32/32 greedy (0,999993) |
| `bfp4-packed/` | 2 (TP2) | 1.321,09 | 30,07 | 28,04 | 31,08 | 157,1 | 5,055 | 31+1/32 greedy (0,999991) |
| `bfp8-packed/` | 2 (TP2) | 679,21 | 22,39 | 21,36 | 23,27 | 152,6 | 6,559 | 32/32 greedy (0,999992) |
| `bfp4-packed/` | 4 (TP4) | 1.444,11 | 40,57 | 38,88 | 44,55 | 277,1 | 6,221 | 31+1/32 greedy (0,999991) |
| `bfp8-packed/` | 4 (TP4) | 741,92 | 30,13 | 28,30 | 34,78 | 278,9 | 8,019 | 31+1/32 greedy (0,999992) |

Fidelidad de cuantización (KL medio frente a BF16, 8.184 posiciones en WikiText-2 y Wikipedia coreana):

| Cuantización | Tamaño empaquetado (GB) | KL medio |
|---|---:|---:|
| BFP4 | 27,537 | 0,02813 |
| BFP8 | 37,941 | 0,00154 |

## Requisitos de hardware

- Aceleradores objetivo: Tenstorrent Wormhole y Blackhole (chips Tensix). No se especifican requisitos para GPU convencional.
- Cada chip Blackhole dispone de 32 GB de memoria. Con caché para 32K de contexto (29,5 GB), `bfp8-packed/` ocupa 67,5 GB y requiere al menos cuatro chips; con 4.096 tokens funciona en dos.
- `bfp4-packed/` ocupa 57,1 GB y requiere al menos dos chips; con 4.096 tokens cabe en un solo chip.
- Tamaño del repositorio completo: 58,7 GB.
- Despliegue: `tensix-runner` (v0.4.0 de `tensix-kernels` recomendado en el quickstart), `oTensix` con el nombre `gemma4:31b`, y utilidades `tensix_bfp` para descompactar a BF16.
- No se reporta despliegue mediante vLLM, llama.cpp, Ollama ni TGI.
- La primera ejecución compila kernels y tarda más.
- Rendimiento y latencia: ver la tabla de benchmarks (de 16,22 a 38,88 tok/s en tg128 según chips y cuantización).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs gemma-4-31B Tenstorrent Tensix BFP8 | 31B (recuento no verificado) | No disponible | 22,39–30,13 tok/s en tg128 (TP2/TP4, BFP8); KL 0,00154 | Apache 2.0 | Hugging Face, empaquetado para Tensix |
| Xylolabs gemma-4-31B Tenstorrent Tensix BFP4 | 31B (recuento no verificado) | No disponible | 17,27–40,57 tok/s en tg128 (1–4 chips); KL 0,02813 | Apache 2.0 | Hugging Face, empaquetado para Tensix |
| google/gemma-4-31B | 31B | No disponible | Original BF16 de referencia (sin métricas publicadas en la ficha) | No disponible en la ficha | Hugging Face |
| Alternativas de 31B en cuantización GGUF/BF16 para GPU | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Cuantización con pérdida: la variante BFP4 presenta un KL medio de 0,02813 frente a BF16, considerablemente peor que BFP8 (0,00154); no se recomienda BFP4 para tareas sensibles a precisión sin validación propia.
- Modelo base sin plantilla de chat: necesita un formato de prompt definido por el usuario para aplicaciones conversacionales.
- No se documentan sesgos del modelo base ni riesgos de alucinación específicos en la model card.
- Compatibilidad condicionada a hardware Tenstorrent; no es ejecutable de forma directa en GPU NVIDIA o AMD ni mediante runners estándar de Hugging Face.
- El empaquetado en tiles exige las herramientas del ecosistema Tensix (tt-metal, ttnn, tt-forge, tensix-kernels v0.4.0); una versión incompatible puede invalidar el rendimiento o la ejecución.
- El periodo de calentamiento de la primera ejecución (compilación de kernels) puede dificultar entornos de producción con arranques frecuentes.
- La licencia del modelo base google/gemma-4-31B no está reflejada en la ficha; la cuantización indica Apache 2.0, por lo que conviene verificar las condiciones del modelo original antes de uso comercial.
- Proyecto comunitario independiente: no está afiliado ni respaldado por Tenstorrent Inc.
- No se dispone de la longitud de contexto máxima oficial ni de la lista completa de idiomas soportados.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-31B-Tenstorrent-Tensix-BFP8
- Modelo base: https://huggingface.co/google/gemma-4-31B
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/gemma-4-31b-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio oTensix: https://github.com/XylolabsInc/oTensix
- Detalles de benchmarks: BENCHMARKS.md (referenciado en la model card)
