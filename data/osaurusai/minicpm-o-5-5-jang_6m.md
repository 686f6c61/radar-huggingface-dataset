# OsaurusAI/MiniCPM-o-5.5-JANG_6M

## Resumen

MiniCPM-o-5.5-JANG_6M es un bundle cuantizado en formato JANG (6,832 bits efectivos por parámetro) del modelo openbm/MiniCPM-o-5_5, publicado por OsaurusAI. El modelo base es un sistema omnimodal de mezcla de expertos (MoE) con 35.900 millones de parámetros totales y aproximadamente 3.000 millones activos, capaz de procesar y generar texto, imagen, vídeo y audio (entrada) además de síntesis de voz en modo full-duplex. Esta variante reduce los 71,89 GB de pesos en BF16 del original a 28,59 GiB, manteniendo una paridad de distribución de salida frente al máster BF16 (KL media 0,0018, top-1 98,92 % sobre 14.749 posiciones evaluadas).

La relevancia de esta ficha radica en que permite ejecutar un modelo omnimodal de 35,9 B parámetros en hardware Apple Silicon con memoria unificada, algo inviable para el original en BF16. Incluye además un borrador de decodificación especulativa DSpark (508,1 MiB) para acelerar el prefill en texto y visión, y cuantiza también los encoders de visión (`vpm`, `merger`) y audio (`apm`, `audio_projection_layer`) junto con el stack TTS.

El modelo está orientado a desarrolladores que trabajan con MLX y Apple Silicon, y requiere el runtime Osaurus 1.0.26 o superior (campo `required_osaurus_version` en `osaurus.json`). La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE omnimodal con 40 capas, combinación 3:1 de Gated DeltaNet (atención lineal) y GQA con atención completa; 256 expertos enrutados con enrutamiento top-8 más un experto compartido |
| Parametros totales | 35,9 B (según model card del paquete JANG) |
| Parametros activos | ~3 B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | JANG 6M: 6 bits afines (grupo 64) en expertos MoE enrutados; 8 bits afines (grupo 64) en experto compartido, atención, GDN y embeddings; BF16 en routers, normas, conv1d, A_log, dt_bias y stack TTS; borrador DSpark en 8 bits afines con cabeceras Markov y de confianza en BF16. Efectivo: 6,832 bits/parámetro |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX, con layout JANG); el repositorio incluye además artefactos ONNX y metadatos MLX |
| Tamano del repositorio | 32,6 GB (28,59 GiB de pesos cuantizados + 508,1 MiB de DSpark) |
| Biblioteca / runtime | MLX; requiere Osaurus 1.0.26+ |
| Pipeline | any-to-any |

## Arquitectura y entrenamiento

El modelo base es un MoE omnimodal de 40 capas con una proporción 3:1 entre capas de atención lineal Gated DeltaNet y capas de atención GQA completa (un quinto de las capas con atención completa). El router selecciona top-8 expertos de 256 expertos enrutados, más un experto compartido que se ejecuta siempre. Esta combinación reduce el coste computacional del prefill y la decodificación en secuencias largas frente a un transformer denso de tamaño equivalente, manteniendo una capacidad efectiva de 35,9 B parámetros con solo ~3 B activos por token.

Sobre el tronco LLM se construyen cuatro ramas de proceso: `vpm` + `merger` para codificación y alineación de imagen y vídeo, `apm` (Whisper-Medium) + `audio_projection_layer` para audio de entrada, un stack `tts` + `token2wav_causal_vocoder` que permite síntesis de voz en modo full-duplex, y un borrador de decodificación especulativa DSpark (`block_size=15`, taps en las capas [3, 11, 19, 27, 35]). Los datos de entrenamiento, composición del dataset y uso de RLHF/DPO no están disponibles en la información proporcionada.

La cuantización JANG_6M aplica 6 bits afines (grupo 64) a los expertos MoE enrutados, 8 bits afines (grupo 64) al experto compartido, la atención completa, las proyecciones qkv/z/out_proj de Gated DeltaNet, embeddings y `lm_head` sin atar. Los routers, normas, conv1d, A_log, dt_bias, in_proj_a/in_proj_b de GDN y el stack TTS permanecen en BF16 para preservar la precisión del original. El bundle incluye alineación AFPS de 16 KiB y compatibilidad con prefill Apple Silicon Mac INT8 NAX. La paridad de embeddings de los encoders cuantizados frente a BF16, medida sobre medios reservados, es de coseno 0,999933 para visión y 0,999981 para audio.

## Capacidades

- Generación de texto y razonamiento con múltiples regímenes de "thinking" (no-thinking, short, medium, deep) controlados mediante el parámetro `enable_thinking`, que por defecto es `false`.
- Codificación de imágenes y vídeo (`vpm` + `merger`), con precisión de paridad cuantizada (KL media 0,0016, top-1 99,15 % en la evaluación por modalidad).
- Comprensión de audio en inglés y chino (ASR, QA sobre habla) mediante el codificador `apm` Whisper-Medium y `audio_projection_layer`.
- Síntesis de voz en modo full-duplex mediante el stack `tts` y `token2wav_causal_vocoder`.
- Entrada conjunta de audio y visión (joint audio-vision), con paridad KL media 0,0055 y top-1 97,09 %.
- Llamada a herramientas XML (tool calling) y razonamiento multipaso orientado a agentes.
- Multilingüe limitado a inglés y chino.
- Decodificación especulativa integrada con DSpark para texto y visión; el modo duplex de audio no está soportado por DSpark.
- No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible; los datos presentados corresponden a una evaluación de fidelidad de cuantización frente al máster BF16.

## Casos de uso

- Agentes de escritorio en Mac con memoria unificada: aprovecha el formato MLX y la cuantización de 6 bits para ejecutar un modelo de 35,9 B parámetros con ~3 B activos en portátiles Apple Silicon, sin depender de la nube ni de GPUs dedicadas.
- Análisis multimodal de documentos y capturas: los encoders `vpm` y `merger` (con paridad de coseno 0,999933) permiten procesar capturas, tablas y OCR sobre la misma inferencia que razona en texto, útil en flujos de automatización de back-office.
- Transcripción y QA de audio en inglés y chino: el codificador `apm` Whispr-Medium más el tronco MoE cubren ASR y preguntas sobre grabaciones; la paridad de audio top-1 99,19 % frente a BF16 indica una degradación mínima de la transcripción.
- Asistentes por voz full-duplex: el stack TTS y el vocoder causal permiten conversaciones habladas bidireccionales, un caso inusual en modelos de 35,9 B ejecutados en local.
- Análisis de vídeo con descripción estructurada: el `vpm` procesa fotogramas consecutivos y el tronco razona sobre ellos; la cuantización de los encoders no se degrada de forma apreciable (top-1 99,15 % en visión).
- Tool calling y agentes XML en pipelines locales: el soporte de tool calling XML y de razonamiento multipaso (regímenes short, medium y deep) permite integrarlo en flujos de agentes con validación local de la salida.
- Inferencia on-device con presupuesto de memoria ajustado: DSpark reduce la latencia de prefill en texto y visión; el borrador ocupa solo 508,1 MiB y no requiere conversión adicional.

## Benchmarks y rendimiento

Los datos disponibles corresponden a la evaluación de fidelidad de la cuantización frente al máster BF16 del modelo, no a benchmarks estándar de razonamiento o código. Sobre 14.749 posiciones de respuesta reservadas de 30 prompts disjuntos:

| Variante | Tamaño | KL mediana | KL media | Top-1 | ΔNLL |
|---|---:|---:|---:|---:|---:|
| JANG_6M | 28,59 GiB | 0,00e+00 | 0,0018 | 98,92 % | +0,0003 |
| JANG_6M (simulación prefill INT8 NAX) | 28,59 GiB | 0,00e+00 | 0,0032 | 98,54 % | +0,0015 |

Desglose por modalidad (encoders cuantizados + LLM end-to-end):

| Modalidad | KL mediana | KL media | Top-1 | ΔNLL |
|---|---:|---:|---:|---:|
| Texto / razonamiento / código / herramientas | 0,00e+00 | 0,0018 | 98,89 % | +0,0005 |
| Visión (imágenes, gráficos, tablas, OCR) | 0,00e+00 | 0,0016 | 99,15 % | -0,0018 |
| Audio (QA de habla y ASR EN/ZH) | 0,00e+00 | 0,0026 | 99,19 % | -0,0007 |
| Audio + visión conjuntos | 0,00e+00 | 0,0055 | 97,09 % | +0,0075 |

Desglose por régimen de razonamiento:

| Modo | KL mediana | KL media | Top-1 | ΔNLL |
|---|---:|---:|---:|---:|
| Sin thinking (`enable_thinking=false`) | 1,00e-05 | 0,0035 | 98,30 % | +0,0016 |
| Thinking corto | 0,00e+00 | 0,0015 | 99,29 % | -0,0000 |
| Thinking medio | 0,00e+00 | 0,0014 | 98,84 % | -0,0001 |
| Thinking profundo | 1,00e-05 | 0,0014 | 99,14 % | +0,0001 |

Desglose de dominio: ID (in-domain) KL media 0,0015, top-1 98,93 %; OOD (canary) KL media 0,0024, top-1 98,89 %. Paridad de embeddings de los encoders aislados frente a BF16: visión coseno 0,999933 (rel-L2 0,01153), audio coseno 0,999981 (rel-L2 0,0062). Peso del tronco DSpark a q8/g64: coseno 0,99998 frente a BF16.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el bundle ocupa 28,59 GiB (pesos) más 508,1 MiB del borrador DSpark y la sobrecarga de activaciones y KV cache. En Apple Silicon la memoria unificada debe cubrir pesos + activaciones, por lo que un Mac de 32 GB está al límite, 64 GB da margen y 96 GB o más permite ejecutar con el borrador DSpark activo y contexto amplio.
- GPU recomendadas: hardware Apple Silicon (M1/M2/M3/M4 con MLX, y en particular los chips compatibles con prefill INT8 NAX). No hay soporte anunciado para GPUs NVIDIA en esta ficha; el runtime indicado es Osaurus 1.0.26+, específico de macOS.
- Cabida en GPU de consumo: no hay datos para GPUs NVIDIA. En Mac, un equipo con 32 GB de memoria unificada puede cargar los pesos cuantizados, pero el margen para el contexto y el borrador es escaso; 64 GB es el mínimo recomendado para uso cómodo.
- Opciones de despliegue: MLX (requiere Osaurus 1.0.26+ en esta ficha); los artefactos ONNX indicados en los tags permiten exportar a otros runtimes compatibles, aunque no se detalla la ruta de conversión. No hay soporte documentado de vLLM, llama.cpp, Ollama o TGI en la model card.
- Latencia y throughput estimados: no disponibles. DSpark aporta aceleración de prefill en texto y visión con bloques de 16 tokens (`block_size=15`) y cinco taps en capas [3, 11, 19, 27, 35], pero no se publican cifras absolutas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| MiniCPM-o-5.5-JANG_6M (este bundle) | 35,9 B / ~3 B | no disponible | Apache-2.0 | Hugging Face, MLX/ONNX | Cuantización 6,832 bits/parám.; 28,59 GiB; paridad KL media 0,0018 |
| openbmb/MiniCPM-o-5_5 (base BF16) | 35,9 B / ~3 B | no disponible | Apache-2.0 | Hugging Face | 71,89 GB en BF16; el original |
| openbmb/MiniCPM-o-5_5-VL-only-DSpark | no disponible | no disponible | Apache-2.0 | Hugging Face | Variante solo VL con DSpark; citada como fuente de licencia |
| Otros modelos omnimodales de tamaño comparable | no disponible | no disponible | no disponible | no disponible | Sin datos en la información proporcinada para una comparación cuantitativa fiable |

La comparación con modelos de otra familia en la misma categoría (omnimodal MoE de ~35 B) no está disponible con datos verificables en la información proporcionada; los únicos puntos de referencia aquí son las variantes del propio MiniCPM-o-5_5.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información proporcionada. Al estar entrenado principalmente en inglés y chino, el rendimiento en castellano no está garantizado.
- Riesgo de alucinación: no hay datos específicos de benchmarks de fidelidad de texto libre en la información disponible; la evaluación presentada mide fidelidad de cuantización, no calidad de la generación.
- Limitaciones de contexto e idioma: la longitud de contexto no está disponible; el soporte multilingüe se limita a `en` y `zh`. El modo no-thinking es el predeterminado (`enable_thinking=false`), de modo que hay que activarlo explícitamente para razonamiento.
- Restricciones de licencia: Apache-2.0, sin restricciones conocidas para uso comercial; las condiciones derivan del modelo base `openbmb/MiniCPM-o-5_5` y de `openbmb/MiniCPM-o-5_5-VL-only-DSpark`.
- DSpark no soporta el modo de audio full-duplex; en ese modo se pierde la aceleración especulativa.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta (creado y actualizado el 2026-12-30); es un paquete recién publicado sin validación comunitaria.
- Requiere Osaurus 1.0.26 o superior; no se documentan rutas de despliegue con vLLM, llama.cpp, Ollama o TGI.
- El uso en producción en Apple Silicon debe validar la memoria disponible real frente a los 28,59 GiB de pesos más activaciones, DSpark y KV cache; 32 GB de memoria unificada puede resultar insuficiente en contextos largos.
- La cuantización de 6 bits introduce una degradación no nula (KL media 0,0018, top-1 98,92 %); para aplicaciones sensibles a errores de baja probabilidad conviene validar contra el BF16.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OsaurusAI/MiniCPM-o-5.5-JANG_6M
- Modelo base: https://huggingface.co/openbmb/MiniCPM-o-5_5
- Variante VL-only-DSpark referenciada en la licencia: https://huggingface.co/openbmb/MiniCPM-o-5_5-VL-only-DSpark
- Sitio del autor: https://osaurus.ai
