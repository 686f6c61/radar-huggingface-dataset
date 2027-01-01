# prithivMLmods/MiniCPM-o-5_5-GGUF

## Resumen

MiniCPM-o-5_5 es un modelo omnicanal y agéntico de tipo Mixture-of-Experts (MoE) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token (35B-A3B), desarrollado por OpenBMB y distribuido bajo licencia Apache 2.0. Su rasgo diferencial es que funciona como un agente full-duplex nativo: procesa de forma simultánea flujos de vídeo y audio en directo mientras habla, razona y ejecuta herramientas, con capacidad de adaptación a interrupciones en tiempo real.

Este repositorio, mantenido por prithivMLmods, contiene los archivos GGUF del modelo de lenguaje y del proyector de visión en múltiples niveles de cuantización, desde NVFP4 (22,5 GB) hasta BF16 completo (69,4 GB), pasando por IQ3, Q3, Q4 y Q5. Esto permite desplegar el modelo en hardware muy diverso, desde GPUs de consumo hasta aceleradores NVIDIA Blackwell, usando llama.cpp, vLLM, SGLang o minicpmo-serve.

La relevancia actual radica en que combina un modelo multimodal de 35B bajo licencia permisiva con soporte nativo de streaming omnicanal y agentes multi-paso, además de optimizaciones como Lookahead Expert Scheduling 2.0 que reducen el uso de memoria un 82% (de 42,4 a 7,58 GiB) y la latencia P95 de decisión por fotograma de 2,28 s a 0,88 s, habilitando ejecución local en dispositivos como un iPad M4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) multimodal con codificador de visión, paradigma OmniAgent-Flow con multiplexación por división temporal |
| Parametros totales | 34.660.018.976 (35B) |
| Parametros activos | aproximadamente 3B (designación 35B-A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4, BF16, IQ3_S, IQ3_XS, IQ3_XXS, Q3_K_L, Q3_K_M, Q3_K_S, Q4_K_M, Q4_K_S, Q4_K_XL, Q5_1, Q5_K_M, Q5_K_S, Q5_K_XL; el modelo base ofrece también GPTQ y AWQ |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors, GPTQ y AWQ en el modelo base) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Mixture-of-Experts multimodal construida sobre el paradigma OmniAgent-Flow, que emplea multiplexación por división temporal para intercalar percepción, generación de habla, razonamiento y llamadas a herramientas en una línea temporal unificada con adaptación a interrupciones (barge-in) en tiempo real. El paradigma DuFlex aporta políticas de turno de palabra orientables (steerable turn-taking), y el componente CPM-o Desktop permite ejecución asíncrona en primer y segundo plano con agentes externos como Codex y Claude Code. El repositorio GGUF incluye el modelo de lenguaje y el proyector de visión; el resto de proyectores (por ejemplo, audio) deben obtenerse del repositorio fuente del modelo.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas como RLHF o DPO. Se menciona la existencia de un modelo borrador especulativo opcional para visión (DSpark) que sugiere soporte de decodificación especulativa en la versión base. Los metadatos del repositorio citan los artículos arXiv 2604.27393, 2509.18154 y 2408.01800 como referencias, y mencionan optimizaciones propias como Lookahead Expert Scheduling 2.0 (LES 2.0), que reduce la huella de memoria un 82% (de 42,4 a 7,58 GiB) y la latencia P95 de decisión por fotograma de 2,28 s a 0,88 s.

## Capacidades

- Generación de texto y razonamiento multimodal a partir de imagen y texto (pipeline image-text-to-text).
- Procesamiento omnicanal full-duplex: vídeo y audio en directo mientras genera respuestas, razona y ejecuta herramientas de forma simultánea.
- Agente multi-paso con soporte de llamadas a herramientas y adaptación a interrupciones en tiempo real (barge-in).
- Políticas de turno de palabra configurables mediante el paradigma DuFlex.
- Capacidades de compresión y cuantización multiplataforma (GGUF, GPTQ, AWQ, NVFP4) con compatibilidad con llama.cpp, vLLM, SGLang y Transformers.
- Soporte multilingüe limitado a inglés y chino.
- Ejecución local en hardware de consumo y aceleradores Blackwell mediante formatos NVFP4.
- Capacidades de razonamiento (etiquetas think) según los metadatos del repositorio.

## Casos de uso

- Asistentes conversacionales en tiempo real con vídeo y audio: el modelo puede mantener conversaciones full-duplex con interrupciones naturales, adecuado para interfaces de voz y videollamadas por su adaptación a barge-in en tiempo real.
- Agentes de automatización de escritorio: mediante CPM-o Desktop y la integración con agentes externos como Codex o Claude Code, permite coordinar tareas en primer y segundo plano como programación o gestión de archivos.
- Atención al cliente multimodal: gestión de conversaciones multi-turno con contexto visual (capturas, documentos, stream de vídeo) y llamadas a herramientas para consultas de estado o reservas.
- Análisis de vídeo en directo y moderación de contenido: la arquitectura omnicanal permite procesar flujos de vídeo y audio simultáneos para detección de eventos, transcripción y generación de alertas.
- Despliegue en dispositivos locales y edge: las optimizaciones LES 2.0 y el formato NVFP4 permiten inferencia en hardware de consumo (incluido un iPad M4 según la model card), útil para aplicaciones offline con requisitos de privacidad.
- Asistente de accesibilidad y traducción visual en tiempo real: el soporte de inglés y chino junto con el procesamiento de vídeo posibilita descripción de escenas o traducción simultánea.
- Orquestación de pipelines agénticos de código: integración con agentes como Claude Code o Codex para generar, revisar o ejecutar código con tool calling desde un modelo open-weights.

## Benchmarks y rendimiento

| Benchmark | MiniCPM-o 5.5 | Referencia comparada |
|---|---|---|
| Omni-StreamingEval | 76,6 | Doubao-Seed-Realtime-1.0: 61,5 |
| FDB v1.5 | 86,4 | GPT-Live-1: 80,1 |
| FDB v3 | 60,0 | Gemini 4 Live: 59,0 |

Los datos anteriores corresponden a benchmarks omnicanales full-duplex entre modelos de menos de 100.000 millones de parámetros, según la model card. No se han publicado resultados de MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos del LLM y proyector de visión):
  - IQ3_XXS: 13,7 GB
  - IQ3_XS: 14,5 GB
  - Q3_K_S: 15,2 GB
  - IQ3_S: 15,3 GB
  - Q3_K_M: 16,8 GB
  - Q3_K_L: 18,2 GB
  - Q4_K_S: 19,9 GB
  - Q4_K_M: 21,2 GB
  - Q4_K_XL: 21,7 GB
  - NVFP4: 22,5 GB
  - Q5_K_S: 24 GB
  - Q5_K_M: 24,7 GB
  - Q5_K_XL: 25,2 GB
  - Q5_1: 26,1 GB
  - BF16: 69,4 GB
- GPU recomendadas: NVIDIA Blackwell (RTX Pro 6000, serie RTX 50, B200, B300) para NVFP4; GPUs de gran capacidad de VRAM (A100 80 GB, H100) para BF16. Compatibilidad declarada también con Huawei Ascend, Intel, MetaX y Houmo AI.
- Cabe en GPU de consumo: sí, en cuantizaciones IQ3 (a partir de 13,7 GB, aptas para GPUs de 16 GB) y Q4 (a partir de 19,9 GB, aptables para GPUs de 24 GB). La model card indica ejecución local full-duplex en M4 iPad con LES 2.0 (7,58 GiB de huella de memoria).
- Opciones de despliegue: Transformers (>=5.27.0), vLLM / vLLM-Omni, SGLang-Omni, llama.cpp / llama.cpp-omni, llama-server, minicpmo-serve (WebSocket /v1/realtime) y text-generation-inference.
- Latencia y throughput: P95 de decisión por fotograma de 0,88 s con LES 2.0 frente a 2,28 s sin él. No se han publicado cifras de throughput de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Multimodal | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM-o 5.5 | 35B totales / ~3B activos (MoE) | no disponible | Apache 2.0 | Vídeo, audio, imagen y texto full-duplex | GGUF, BF16, GPTQ, AWQ |
| Doubao-Seed-Realtime-1.0 | no disponible | no disponible | propietaria (referencia en benchmark) | omnicanal tiempo real | no disponible |
| GPT-Live-1 | no disponible | no disponible | propietaria (referencia en benchmark) | omnicanal tiempo real | no disponible |
| Gemini 4 Live | no disponible | no disponible | propietaria (referencia en benchmark) | omnicanal tiempo real | no disponible |

Los tres modelos de comparación aparecen únicamente como referencias en los benchmarks de la model card; no se dispone de sus especificaciones detalladas ni de sus pesos.

## Limitaciones y advertencias

- Idiomas soportados limitados a inglés y chino; el rendimiento en castellano no está documentado.
- No se dispone de datos sobre longitud de contexto, sesgos conocidos ni tasas de alucinación.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base incluye componentes o paradigmas propietarios mencionados (CMP-o Desktop, DuFlex) cuyo empaquetado no está detallado en este repositorio.
- Este repositorio GGUF contiene solo el LLM y el proyector de visión; el resto de proyectores (audio, etc.) y variantes deben obtenerse del repositorio oficial openbmb/MiniCPM-o-5_5-gguf, por lo que el despliegue completo requiere consultar dos fuentes.
- Requiere Transformers >= 5.27.0 para la versión de referencia; puede haber incompatibilidades con versiones anteriores.
- El tamaño total del repositorio es de 482,5 GB, lo que exige planificar el almacenamiento y descargar únicamente las variantes necesarias.
- Las cuantizaciones IQ3 y Q3 sacrifican calidad; para producción se recomienda Q4_K_M como mínimo, según la propia model card.

## Enlaces

- Hugging Face: https://huggingface.co/prithivMLmods/MiniCPM-o-5_5-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM-o-5_5
- Repositorio GGUF oficial del modelo base: https://huggingface.co/openbmb/MiniCPM-o-5_5-gguf
- Artículo arXiv 2604.27393: https://arxiv.org/abs/2604.27393
- Artículo arXiv 2509.18154: https://arxiv.org/abs/2509.18154
- Artículo arXiv 2408.01800: https://arxiv.org/abs/2408.01800
