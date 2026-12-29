# prithivMLmods/MiniCPM-o-5_5-GGUF

## Resumen

MiniCPM-o-5_5-GGUF es la reproducción en formato GGUF de MiniCPM-o 5.5, un modelo omni-modal de tipo agente desarrollado por OpenBMB. Se trata de un modelo MoE de 35B parámetros totales con 3B activos (35B-A3B) que procesa de forma nativa vídeo y audio en directo (full-duplex) mientras habla, razona y ejecuta herramientas. Esta variante concreta, publicada por prithivMLmods, contiene únicamente los pesos del LLM en GGUF y el proyector de visión (mmproj), y se distribuye como cuantización para inferencia local con llama.cpp o llama.cpp-omni.

Su relevancia reside en que combina razonamiento multimodal con capacidad de agente en tiempo real y, según los datos de la ficha, ofrece un rendimiento en benchmarks omni-modales full-duplex por encima de modelos como Doubao-Seed-Realtime-1.0, GPT-Live-1 o Gemini 4 Live en el rango de menos de 100B parámetros. Incluye cuantizaciones desde Q3_K_S (15,2 GB) hasta BF16 (69,4 GB), además de una variante NVFP4 de 22,5 GB orientada a GPU Blackwell. La licencia Apache 2.0 facilita su uso comercial y la integración en infraestructura propia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), 35B-A3B, omni-modal (LLM + proyector de visión) |
| Parámetros totales | 34.660.018.976 (~34,7B según metadatos del Hub) |
| Parámetros activos | ~3B (denominación A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | BF16, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q5_1, Q6_K, Q8_0, NVFP4; proyector mmproj en bf16 y q8_0 |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (el modelo base también se distribuye en BF16, GPTQ y AWQ) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 35B parámetros con 3B activos, diseñado como agente omni-modal full-duplex. Emplea el paradigma OmniAgent-Flow, que mediante multiplexación por división temporal intercala percepción, generación de voz, razonamiento y llamadas a herramientas en una línea temporal unificada con adaptación a barge-in (interrupción) en tiempo real. Se acompaña del paradigma DuFlex para políticas de turn-taking configurable y de CPM-o Desktop para ejecución asíncrona en primer y segundo plano junto a agentes externos como Codex y Claude Code.

No se han detallado en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO. La innovación técnica destacada en la model card es Lookahead Expert Scheduling 2.0 (LES 2.0) para despliegue en dispositivo, que reduce la huella de memoria un 82% (de 42,4 a 7,58 GiB) y la latencia P95 a nivel de frame de 2,28 s a 0,88 s, permitiendo ejecución full-duplex en un iPad con M4. Se incluye además un modelo draft especulativo VL-only opcional denominado DSpark.

## Capacidades

- Procesamiento omni-modal full-duplex: vídeo y audio en directo simultáneamente con generación de voz, razonamiento y ejecución de herramientas.
- Generación de texto y razonamiento multi-paso (tag de razonamiento en el pipeline, según tags "reasoning").
- Comprensión de imágenes y vídeo (pipeline image-text-to-text, visión a través del proyector mmproj).
- Llamada a herramientas (tool calling) y flujo de agentes, con soporte para agentes externos como Codex y Claude Code.
- Turn-taking configurable (DuFlex) y adaptación a barge-in en tiempo real.
- Multilingüismo en inglés y chino.
- Compatibilidad con Transformers (>=5.27.0), minicpmo-serve (WebSocket /v1/realtime), vLLM / vLLM-Omni, SGLang-Omni y llama.cpp / llama.cpp-omni.

## Casos de uso

- Asistente de atención al cliente en vídeo o voz: el modelo gestiona conversaciones full-duplex con percepción de audio y vídeo en directo, interrumpiendo y respondiendo en tiempo real, adecuado para soporte presencial o por videollamada.
- Agente local de escritorio: integrado con CPM-o Desktop y agentes externos, ejecuta tareas en primer y segundo plano con llamadas a herramientas, útil en automatización de flujos de trabajo.
- Comprensión de vídeo en producción: permite resumir, describir o etiquetar contenido audiovisual usando la ventana de contexto y el proyector de visión.
- Sistemas de accesibilidad en tiempo real: procesa audio y vídeo para generar descripciones e interacción con baja latencia (0,88 s P95 a nivel de frame según datos del fabricante).
- Inferencia en dispositivo: con LES 2.0 y cuantizaciones Q3/Q4 puede ejecutarse en hardware de borde como un iPad M4, para aplicaciones sin conexión.
- Despliegue en servidores con GPU: usando vLLM, SGLang-Omni o llama-server con la cuantización NVFP4 en GPU Blackwell, para servicios de agente omni-modal de alto throughput.

## Benchmarks y rendimiento

| Benchmark | MiniCPM-o 5.5 | Referencia comparada | Valor de referencia |
|---|---|---|---|
| Omni-StreamingEval (full-duplex, <100B) | 76,6 | Doubao-Seed-Realtime-1.0 | 61,5 |
| FDB v1.5 | 86,4 | GPT-Live-1 | 80,1 |
| FDB v3 | 60,0 | Gemini 4 Live | 59,0 |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) para este modelo.

## Requisitos de hardware

- Tamaño de los ficheros GGUF: desde 15,2 GB (Q3_K_S) hasta 69,4 GB (BF16), más mmproj de 1,12 GB (bf16) o 733 MB (q8_0).
- VRAM estimada para inferencia: aproximadamente el tamaño del fichero más el estado de contexto y buffers; para Q4_K_M (~21,2 GB) se requiere en torno a 24 GB de VRAM, y para NVFP4 (22,5 GB) en torno a 24 GB, con soporte hardware FP4.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell (96 GB, probada según la ficha con llama-cli), RTX 50-series, B200 y B300 para NVFP4; para BF16 se necesitan GPU de 80 GB o más (H100/A100-80GB).
- En consumer GPU: las cuantizaciones Q3 y Q4 caben en GPU de 24 GB (RTX 4090, RTX 3090); las Q5 y superiores requieren más memoria.
- Opciones de despliegue: llama.cpp / llama.cpp-omni (llama-cli, llama-server), vLLM / vLLM-Omni, SGLang-Omni, minicpmo-serve (WebSocket /v1/realtime), Transformers >=5.27.0.
- Latencia: P95 a nivel de frame de 0,88 s con LES 2.0 (frente a 2,28 s sin él, según el fabricante); throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento full-duplex | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM-o 5.5 (esta ficha) | 35B-A3B MoE | no disponible | Omni-StreamingEval 76,6; FDB v1.5 86,4; FDB v3 60,0 | Apache 2.0 | HF, GGUF, BF16, GPTQ, AWQ |
| Doubao-Seed-Realtime-1.0 | no disponible | no disponible | Omni-StreamingEval 61,5 | no disponible | servicio propietario |
| GPT-Live-1 | no disponible | no disponible | FDB v1.5 80,1 | no disponible | servicio propietario |
| Gemini 4 Live | no disponible | no disponible | FDB v3 59,0 | no disponible | servicio propietario |

Los datos de parámetros, contexto y disponibilidad de los modelos de referencia no se detallan en la información disponible; los valores de rendimiento son los citados en la model card del modelo.

## Limitaciones y advertencias

- Idioma: la ficha solo declara soporte de inglés y chino; el rendimiento en castellano no está garantizado.
- Longitud de contexto no disponible en la información, por lo que no se puede asegurar su comportamiento en conversaciones largas.
- Riesgo de alucinación inherente a modelos de razonamiento multimodal; conviene validar salidas en producción.
- Requiere versiones específicas de software: Transformers >=5.27.0, llama.cpp-omni o vLLM-Omni para capacidades full-duplex.
- La cuantización NVFP4 solo es aprovechable en hardware Blackwell con soporte FP4; en otras GPU su rendimiento no está garantizado.
- Este repositorio contiene solo los pesos del LLM y el proyector de visión; para otras modalidades y variantes GGUF debe consultarse el repositorio del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero no se detallan condiciones adicionales sobre datos de entrenamiento en la información disponible.
- El repositorio es reciente (creado 2026-12-29) y cuenta con 0 descargas en el momento de redactar la ficha; se recomienda verificar integridad de pesos y compatibilidad antes de producción.

## Enlaces

- Hugging Face (esta cuantización): https://huggingface.co/prithivMLmods/MiniCPM-o-5_5-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM-o-5_5
- Repositorio GGUF oficial con otras variantes y proyectores: https://huggingface.co/openbmb/MiniCPM-o-5_5-gguf
- Referencias citadas en la ficha: arxiv:2604.27393, arxiv:2509.18154, arxiv:2408.01800
- Repositorio de llama.cpp: no disponible en la información proporcionada.
