# WaveCut/gemma-4-26B-A4B-it-QAT-Q4_0-MTP-NInfer-v3

## Resumen

Gemma 4 26B-A4B it QAT Q4_0 MTP NInfer v3 es un artefacto empaquetado por WaveCut (usuario de Hugging Face) en formato NInfer v3 que reúne el modelo Gemma 4 26B-A4B de Google (familia MoE, 26.000 millones de parámetros totales y aproximadamente 4.000 millones activos), su asistente de predicción multi-token (MTP) y su torre de visión en un único repositorio GGUF de 15,8 GB. El empaquetado está pensado para el fork NInfer-all de iamwavecut: el NInfer upstream rechaza el archivo porque la familia Gemma 4 y los formatos `gguf_*` solo existen en esa línea.

La propuesta técnica es mantener byte a byte los bloques ggml de la release QAT oficial de Google sin recuantizar nada: matrices Q4_0 para los 30 bloques y los 128 expertos enrutados por bloque, tabla de tokens y cabeza atada en Q6_K, y parámetros normales, enrutador y escalares en FP32. Encima, el motor multiplica los bloques in situ, extiende los borradores con el asistente (`--spec mtp`) y codifica imágenes y vídeo con la torre (`--vision`).

La relevancia es sobre todo de rendimiento local: según el autor, con decodificación especulativa activa el modelo logra 723 tok/s en una RTX PRO 6000, 692 tok/s en una RTX 5090, 478 tok/s en una RTX 4090, 439 tok/s en una RTX 5080 con expertos en RAM y 351 tok/s en una RTX 3090, cifras muy por encima de lo habitual en inferencia local de un MoE de 26B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención deslizante y atención completa alternadas (25 bloques sliding-window, 5 de atención completa) |
| Parametros totales | 26B (nombre del modelo: 26B-A4B) |
| Parametros activos | ~4B (A4B) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | QAT Q4_0 (matrices principales y expertos), Q6_K (tabla de tokens y cabeza atada), FP32 (normas, router, escalares), BF16 (componentes del proyector de visión) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (licencia del modelo base: Gemma 4 License, enlazada en la model card) |
| Formato de pesos | GGUF / NInfer v3 (`gemma-4-26B_q4_0-it.gguf` + componente `mtp` + componente `vision` con `gemma-4-26B-it-mmproj.gguf`) |

## Arquitectura y entrenamiento

El modelo base es Gemma 4 26B-A4B it, de Google: un transformer MoE con 30 bloques, de los cuales 25 usan atención deslizante y 5 atención completa. Cada bloque contiene 128 expertos enrutados, almacenados en formato expert-major (matrices gate/up de 2 × 704 filas y matriz down de 2.816 filas), todos en Q4_0. El entrenamiento del base es QAT (quantization-aware training) sobre Q4_0, según indica el nombre y la referencia a la release `google/gemma-4-26B-A4B-it-qat-q4_0-gguf`.

Este artefacto añade dos componentes. Por un lado, un asistente MTP (`mtp`) que es Google `gemma-4-26B-A4B-it-qat-q4_0-unquantized-assistant` en Q4_0 (su formato de entrenamiento), compuesto por cuatro bloques de ancho 1024 que leen la caché KV del modelo principal y usan su tabla de tokens Q4_0 como cabeza; sirve para generar borradores y acelerar la decodificación especulativa (`--spec mtp`). Por otro, la torre de visión (`vision`), que es el `gemma-4-26B-it-mmproj.gguf` de la release (formato `clip` de llama.cpp con proyector `gemma4v`), con 27 bloques de ancho 1152, matrices en BF16, normas en FP32 y proyección de parches y tabla de posiciones en BF16. El tokenizer incorpora la corrección de glitch-tokens de Google (2026-11-27): según el autor, repite 25 de 30 cadenas problemáticas frente a 17 del artefacto anterior, con pesos idénticos.

## Capacidades

- Generación de texto multimodal image-text-to-text: procesa imágenes y vídeo junto a texto.
- Razonamiento con modo thinking opcional: la cadena de razonamiento se devuelve en un canal propio cuando la petición lo activa.
- Soporte de tool calling / function calling en el marcado de Gemma, devuelto como llamadas de herramienta con esquema OpenAI.
- Salida estructurada (structured output).
- Hasta 64 peticiones concurrentes con reutilización de prefijo de prompt, incluyendo imágenes.
- Decodificación especulativa mediante el asistente MTP.
- Codificación de imágenes y vídeo mediante la torre de visión (`--vision`).

## Casos de uso

- Asistente de visión en local: análisis de capturas, documentos escaneados o fotos de productos en una máquina de escritorio, aprovechando que la torre de visión va empaquetada y el modelo corre entero en una RTX 3090 o 4090.
- Atención al cliente multiturno: hasta 64 peticiones concurrentes con reutilización de prefijo permiten servir un chat de soporte con contexto largo compartido sin recalcular el prefijo en cada turno.
- Agentes que llaman herramientas: el tool calling en marcado de Gemma devuelto como llamadas OpenAI permite integrarlo en orquestadores tipo LangChain o en frameworks con clientes compatibles con la API de OpenAI.
- Copiloto de código en editor: la decodificación especulativa con MTP a 478 tok/s en RTX 4090 y 351 tok/s en RTX 3090 lo hace viable para sugerencias interactivas con latencia baja.
- Extracción estructurada de datos con IA generativa en local: con salida estructurada activa, convierte formularios y facturas con imagen en JSON validado.
- Procesado de vídeo con etiquetado: la torre de visión permite describir o clasificar fotogramas y clips dentro de un pipeline por lotes, sin coste de API externa.
- Investigación reproductible con pesos abiertos: al conservar los bloques ggml originales de la release QAT, permite reproducir resultados con cuantización oficial sin recuantizar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Lo único que aporta el autor son cifras de velocidad de decodificación con el asistente MTP activado, para una petición de código (`--spec mtp`), que no son benchmarks de calidad sino de rendimiento:

| GPU | Velocidad (tok/s, con drafts) |
|---|---|
| RTX PRO 6000 | 723 |
| RTX 5090 | 692 |
| RTX 4090 | 478 |
| RTX 5080 (expertos en RAM) | 439 |
| RTX 3090 | 351 |

El autor indica además que existen filas sin drafts para A100 y L40S en una tabla externa, pero no se han transcrito aquí.

## Requisitos de hardware

- Repositorio de 15,8 GB: con cuantizaciones Q4_0 y Q6_K, la inferencia cabe en tarjetas de 16-24 GB de VRAM.
- Tarjetas con cifras publicadas: RTX PRO 6000, RTX 5090, RTX 4090, RTX 5080 (con expertos en RAM) y RTX 3090.
- GPUs de datacenter: el autor enlaza filas para A100 y L40S en documentación externa.
- Encaja en GPU de consumo en RTX 3090, 4090, 5090 y 5080 (esta última conviene con expertos en RAM, según la medición del autor).
- Despliegue: exclusivamente con NInfer-all (rama `master` de iamwavecut/ninfer-all) o la imagen Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4` (cuda12.9 para Pascal y Volta). El NInfer upstream no carga el archivo. No hay soporte en la model card para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: entre 351 y 723 tok/s según GPU, con drafts MTP activados, para una petición de código.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma 4 26B-A4B it QAT Q4_0 (Google) | 26B totales, ~4B activos | no disponible | Base de este artefacto | Apache 2.0 / Gemma 4 License | Hugging Face, GGUF |
| Este artefacto NInfer v3 | 26B totales, ~4B activos | no disponible | 351-723 tok/s según GPU | Apache 2.0 | Solo NInfer-all |
| GGUF de Unsloth (referenciado, incluye `mtp-gemma-4-26B-A4B-it.gguf`) | 26B totales, ~4B activos | no disponible | no disponible | Apache 2.0 | Hugging Face, GGUF |

No se dispone de datos de benchmarks de calidad ni de otros MoE comparables en la información proporcionada, por lo que la comparativa se limita al empaquetado y la disponibilidad del motor.

## Limitaciones y advertencias

- Compatibilidad restringida: solo funciona con NInfer-all (fork del autor); el NInfer upstream rechaza el archivo. La torre de visión requiere una versión igual o posterior al commit `877fe16e`.
- Riesgo de alucinación y sesgos: no hay datos publicados en la información disponible; deben evaluarse por caso antes de producción.
- Idiomas soportados: no disponibles en la información proporcionada (el sufijo `-it` indica fine-tuning de instrucciones).
- Contexto: no se indica la longitud máxima de contexto; las 25 capas deslizantes imponen ventanas locales pero no se especifica su tamaño.
- Dependencia de hardware NVIDIA con CUDA 12.9 o 13.4 según la imagen Docker; no se indica soporte de otros backends.
- Licencias: el artefacto se publica bajo Apache 2.0, pero la model card enlaza la Gemma 4 License, que es la que rige el modelo base; conviene revisarla para uso comercial.
- Ausencia de benchmarks: no hay evaluaciones de calidad (MMLU, HumanEval, etc.) publicadas en esta ficha, por lo que las cifras de velocidad no deben confundirse con calidad.
- Glitch-tokens: aun con la corrección del tokenizer, el autor reporta 25 de 30 cadenas problemáticas repetidas correctamente, no las 30.

## Enlaces

- Repositorio del modelo: https://huggingface.co/WaveCut/gemma-4-26B-A4B-it-QAT-Q4_0-MTP-NInfer-v3
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it-qat-q4_0-gguf
- Asistente MTP base: https://huggingface.co/google/gemma-4-26B-A4B-it-qat-q4_0-unquantized-assistant
- GGUF alternativo (Unsloth): https://huggingface.co/unsloth/gemma-4-26B-A4B-it-qat-GGUF
- NInfer upstream: https://github.com/Neroued/ninfer
- Fork NInfer-all: https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Commit de la torre de visión: https://github.com/iamwavecut/ninfer-all/commit/877fe16eff19734d19e86083d2e227048608af8c
- Tabla de rendimiento A100/L40S: https://iamwavecut.github.io/ninfer-all/docs/performance/gguf-cards-2026-11.html
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
