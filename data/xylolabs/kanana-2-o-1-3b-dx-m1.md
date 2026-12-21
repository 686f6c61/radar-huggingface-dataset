# Xylolabs/kanana-2-o-1.3b-DX-M1

## Resumen

kanana-2-o-1.3b-DX-M1 es un paquete cuantizado en INT8 (formato DXNN v9) del modelo multimodal y omnimodal kakaocorp/kanana-2-o-1.3b, empaquetado por Xylolabs para su ejecución en la NPU DEEPX DX-M1 mediante el runtime dx-open-runtime. El paquete incluye los tres componentes del modelo original: el decodificador de texto, la torre de visión y la torre de audio, distribuidos en 431 grafos de NPU.

El modelo base es un modelo de 1.3 mil millones de parámetros con capacidades de texto, visión y audio, orientado a entrada multimodal y con especial atención al idioma coreano. Esta versión cuantizada está pensada para despliegue en hardware de borde (edge NPU) con huella de memoria reducida: aproximadamente 1.212 GiB para decodificación de texto y 0.100 GiB para visión en la NPU DX-M1.

Es relevante porque demuestra la viabilidad de ejecutar modelos multimodales de 1.3B en una NPU de bajo consumo (DX-M1 M.2, PCIe 3.0 x4) con calidad cercana a FP32: KL de 0.0057 en WikiText-2, 94.96% de top-1 y WER de 0.00% en audio-a-texto. Publica benchmarks detallados y recibos de reproducibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo multimodal/omnimodal (decodificador de texto + torre de visión + torre de audio); arquitectura interna del modelo base no disponible en la información proporcionada |
| Parametros totales | 1.3B (según el nombre del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | No especificada en la model card; los benchmarks usan `--ctx 512` y 128 tokens de salida |
| Tipos de cuantizacion | INT8 (DXNN v9, empaquetado para NPU DEEPX DX-M1) |
| Idiomas soportados | Coreano e inglés (los benchmarks evalúan 33 prompts EN/KO); lista completa no disponible |
| Licencia | kanana-open-license (Kanana Open License Agreement, heredada de kakaocorp/kanana-2-o-1.3b) |
| Formato de pesos | DXNN v9 (pack + graphs para dx-open-runtime); no safetensors ni GGUF |
| Tamano del repo | 3.0 GB |
| Libreria | dxrt |
| Hardware objetivo | NPU DEEPX DX-M1 (M.2, PCIe 3.0 x4) |
| Grafos NPU | 431 (texto, visión y audio) |
| Modelo base | kakaocorp/kanana-2-o-1.3b (commit 5112669c1f03) |

## Arquitectura y entrenamiento

El paquete es una cuantización INT8 del modelo base kakaocorp/kanana-2-o-1.3b, que combina un decodificador de texto con torres de visión y audio para entrada omnimodal. La cuantización se realiza en formato DXNN v9 para la NPU DEEPX DX-M1, generando 431 grafos de NPU que cubren las tres modalidades. No se dispone de detalles sobre la arquitectura interna del modelo base (tipo de transformer, número de capas, mecanismo de atención) ni sobre su proceso de entrenamiento (tokens, composición del dataset, RLHF/DPO) en la información proporcionada.

La innovación técnica destacable de esta versión es el empaquetado para NPU de borde con runtime propio (dx-open-runtime) y la publicación de recibos de reproducibilidad (BENCHMARKS.md y npu-benchmarks) que comparan la salida cuantizada frente a FP32 en texto, chat, visión y audio. El empaquetado y los fuentes del runtime son obra de Xylolabs Inc. (Jiyong Youn / hletrd), proyecto comunitario independiente no afiliado a DEEPX Co., Ltd.

## Capacidades

- Generación de texto y conversación multi-turno (evaluado con 281 filas de chat).
- Razonamiento y matemáticas (los benchmarks incluyen una categoría code+math con KL de 0.004862).
- Generación de código (evaluada dentro de la categoría code+math).
- Visión: procesamiento de imágenes (evaluado con 4 imágenes COCO, coseno 0.989223 frente a FP32).
- Audio: reconocimiento de voz / audio-a-texto (WER 0.00% en una locución de LibriSpeech de 11.065 s, coincidencia exacta con FP32).
- Multimodalidad y omnimodalidad: entrada combinada de texto, imagen y audio mediante empalme de torres (splice) con kanana_vis_enc.cpp y kanana_aud_enc.cpp.
- Soporte multilingüe limitado a coreano e inglés según los benchmarks (lista completa no disponible).
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Asistentes de voz en dispositivos de borde: el modelo integra torre de audio con WER de 0.00% frente a FP32 y puede ejecutarse en una NPU DX-M1 de bajo consumo, lo que permite transcripción y respuesta conversacional local sin nube.
- Descripción de imágenes en tiempo real en hardware embebido: la torre de visión ocupa 0.100 GiB en la NPU y mantiene un coseno de 0.989223 frente a FP32, adecuado para cámaras industriales o domóticas con presupuesto de memoria reducido.
- Atención al cliente en coreano e inglés: el modelo base está orientado al coreano y los benchmarks EN/KO obtienen 28/33 respuestas greedy correctas (igual que BF16), útil para chats locales en kioscos o terminales.
- Procesamiento de documentos con OCR y audio combinados: al ser omnimodal, puede recibir imagen y audio en la misma sesión, por ejemplo para extraer texto de una factura y responder preguntas por voz.
- Inferencia en pasarelas IoT sin GPU: el paquete está diseñado para DX-M1 M.2 (PCIe 3.0 x4) con 1.212 GiB de memoria de decodificación de texto (2.269 GiB con prefill), lo que permite desplegar en equipos x86 de bajo coste (el benchmark usa un Ryzen 5 9600X con 64 GB DDR5).
- Evaluación de cuantización y reproducibilidad: los recibos de benchmarks (KL, top-1, PPL, WER) permiten a investigadores validar la fidelidad de la cuantización INT8 frente a FP32 en un pipeline reproducible.
- Prototipado de aplicaciones multimodales con contexto corto: con `--ctx 512` y 128 tokens de salida y 19.12 tok/s de decodificación, es adecuado para tareas de respuesta corta y comandos.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (DX-M1 M.2, PCIe 3.0 x4, fw 2.7.6; Ryzen 5 9600X, 64 GB DDR5, Ubuntu 26.04.1 LTS, dxm1-open 3.2.2; 4.088 filas WikiText-2, 281 filas de chat, 33 prompts EN/KO, timing 128-in/128-out, 4 imágenes COCO y una locución LibriSpeech de 11.065 s):

| Metrica | Valor |
|---|---:|
| Memoria DX-M1 (decodificación texto) | 1.212 GiB (2.269 GiB con prefill) |
| Memoria DX-M1 (visión) | 0.100 GiB |
| Memoria DX-M1 (audio) | 0.107 GiB |
| TTFT texto / velocidad de decodificación | 840.68 ms / 19.12 tok/s |
| WikiText-2 KL vs FP32 | 0.005708 (94.96% top-1, PPL 35.597) |
| Chat KL vs FP32 | 0.004941 (93.95% top-1; cont/prefill 0.002913, 100.0% top-1; code+math 0.004862) |
| Respuestas greedy EN/KO (`--prefill`) | 28/33 (BF16: 28/33) |
| Coseno visión vs FP32 | 0.989223 (4 imágenes COCO) |
| Coseno audio vs FP32 | 0.999251 (139 tokens) |
| WER audio-a-texto extremo a extremo | 0.00% (coincidencia exacta con FP32) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPU DEEPX DX-M1 en formato M.2 (PCIe 3.0 x4), con firmware 2.7.6 y driver dxm1-open 3.2.2.
- Memoria en NPU: 1.212 GiB para decodificación de texto (2.269 GiB con prefill), 0.100 GiB para visión y 0.107 GiB para audio.
- CPU/host del benchmark: Ryzen 5 9600X con 64 GB DDR5 y Ubuntu 26.04.1 LTS.
- GPU: no aplica; el paquete está empaquetado para NPU DX-M1, no para CUDA ni consumer GPU. No se indica compatibilidad con GPU en la información disponible.
- Opciones de despliegue: dx-open-runtime (compilando src/dxm1_new_rt.cpp, más kanana_vis_enc.cpp y kanana_aud_enc.cpp para el empalme de visión/audio). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFT de 840.68 ms y 19.12 tok/s de decodificación con ventana de 128 tokens de entrada y 128 de salida.
- Tamaño del repo: 3.0 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kanana-2-o-1.3b-DX-M1 (este) | 1.3B | No especificada (benchmarks con ctx 512) | INT8 DXNN v9 para NPU DX-M1 | kanana-open-license | Hugging Face (Xylolabs) |
| kakaocorp/kanana-2-o-1.3b (base) | 1.3B | No disponible | Pesos del modelo original (no cuantizados para DX-M1) | kanana-open-license | Hugging Face (kakaocorp) |
| Otros modelos multimodales de ~1-2B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos frente a modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La información sobre sesgos conocidos no está disponible en la model card.
- Riesgo de alucinación: no evaluado explícitamente; los benchmarks miden fidelidad frente a FP32 (KL, top-1, WER), no veracidad.
- Contexto limitado en los benchmarks (`--ctx 512`, 128 tokens de salida); no se especifica la longitud máxima real del modelo base.
- Idiomas: los benchmarks solo cubren inglés y coreano; el soporte de otros idiomas no está confirmado.
- Licencia: kanana-open-license (Kanana Open License Agreement). Es una licencia "other"; deben revisarse sus términos antes de uso comercial.
- Dependencia de hardware específico: requiere NPU DEEPX DX-M1 y el runtime dx-open-runtime; no es desplegable en GPU estándar sin reconversión.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por DEEPX Co., Ltd.; DEEPX y DX-M1 son marcas registradas de DEEPX Co., Ltd.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; madurez y soporte de la comunidad no verificables.
- El paquete está atado a un commit concreto del modelo base (5112669c1f03); cambios posteriores del base no están cubiertos.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/kanana-2-o-1.3b-DX-M1
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-o-1.3b
- Commit del modelo base: https://huggingface.co/kakaocorp/kanana-2-o-1.3b/tree/5112669c1f031c13c2e648c23fdaaa6e33ad88e3
- Runtime dx-open-runtime: https://github.com/XylolabsInc/dx-open-runtime
- Driver dx-open-driver: https://github.com/XylolabsInc/dx-open-driver
- Repositorio de benchmarks entre NPUs: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio tensix-bfp-gptq (assets): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md y LICENSE: incluidos en el repositorio de Hugging Face del modelo.
