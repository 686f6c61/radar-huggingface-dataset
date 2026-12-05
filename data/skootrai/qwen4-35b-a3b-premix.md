# SkootrAI/Qwen4-35B-A3B-premix

## Resumen

Qwen4-35B-A3B-premix es una cuantización mixta no oficial del modelo Qwen/Qwen4-35B-A3B de Alibaba Qwen, empaquetada por Skootr (SkootrAI) en el formato de pesos propietario `.2sw` para su motor de inferencia 2stroke. No se trata de un checkpoint estándar de Hugging Face: no es GGUF, ni Safetensors, ni MLX, y solo puede ejecutarse con el motor 2stroke. El objetivo es reducir el peso del modelo original en BF16 (113,65 GB) hasta 34,53 GB manteniendo una fidelidad alta respecto al modelo sin cuantizar.

El modelo base es un transformer disperso de tipo MoE con 256 expertos y top-8 activos, e incorpora atención lineal, hiper-conexiones, torre de visión y un drafter MTP especulativo nativo de una capa. La cuantización combina NVFP4 para los expertos, FP8 para atención y cabezas, Q8_0 para los embeddings y una tabla PLE n-gram de 10,13 GiB en INT4. La licencia es Apache 2.0, heredada del modelo base.

Es relevante porque demuestra una estrategia de cuantización selectiva por componente (no uniforme) orientada a maximizar el rendimiento en hardware consumer y profesional, con datos de throughput medidos en cuatro plataformas distintas y una evaluación de degradación frente a BF16 sobre 49.104 tokens. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso con atención lineal e hiper-conexiones; incluye torre de visión y drafter MTP |
| Parametros totales | 35B (según denominación del modelo base; no se detalla desglose) |
| Parametros activos | 3B (según denominación A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (expertos MoE), FP8 (atención, atención lineal, expertos compartidos, cabecera de salida, hiper-conexiones), Q8_0 (embeddings), INT4 (tabla PLE n-gram), BF16 (torre de visión y drafter) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.2sw` (exclusivo del motor 2stroke); no es GGUF, Safetensors ni MLX |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE) de 256 expertos y 8 activos por token, complementado con capas de atención lineal e hiper-conexiones. Incorpora además una torre de visión (pipeline image-text-to-text) y un drafter de decodificación especulativa MTP de una sola capa. El paquete premix conserva la torre de visión en BF16 y el drafter en BF16, mientras que el resto de componentes se cuantiza de forma diferenciada según su sensibilidad.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base. La innovación técnica del paquete es la cuantización mixta por componente: NVFP4 para los expertos dispersos (el grueso de los parámetros), FP8 para las partes más sensibles, y una tabla PLE n-gram en INT4 que 2stroke coloca en VRAM si cabe, con fallback a RAM del sistema y a disco. El archivo contiene 2.257 tensores, tokenizer y config embebidos, y verificación SHA-256.

## Capacidades

- Generación de texto y razonamiento (el modelo base, según su denominación y pipeline).
- Procesamiento de imagen y texto (pipeline image-text-to-text, torre de visión incluida en BF16).
- Capacidades de código y matemáticas (evaluadas en el informe de calidad del paquete frente a BF16).
- Decodificación especulativa nativa mediante drafter MTP de una capa, activable con `--spec`.
- Servido compatible con API OpenAI (`/v1`) a través de 2stroke.
- Caché KV de 4 bits (`turbo4`) soportada por el motor.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Despliegue en estaciones de trabajo con GPU profesional: con 32,15 GiB de pesos activos más la tabla PLE, el modelo cabe en una RTX PRO 6000 Blackwell (96 GB) y ofrece 307,5 tok/s en decodificación especulativa, adecuado para asistentes interactivos de baja latencia.
- Inferencia en GPU consumer de gama alta: en una Radeon AI PRO R9700 (32 GB) el paquete ofrece 117,0 tok/s con decodificación especulativa, lo que permite servir un MoE de 35B en hardware de 32 GB.
- Procesamiento de documentos con imagen: la torre de visión en BF16 permite tareas image-text-to-text (OCR, descripción de capturas, extracción de datos de formularios) sin perder precisión en la parte visual.
- Evaluación de cuantizaciones en investigación: el informe de calidad con divergencia KL y acuerdo top-1/top-5 frente a BF16 sirve como referencia para estudiar el impacto de NVFP4 en expertos MoE.
- Prototipado en Apple Silicon: en un M1 Ultra (64 GB unificados) se obtienen 83,5 tok/s con decodificación especulativa, útil para desarrollo local sin GPU dedicada.
- Servido con API compatible OpenAI: mediante `2stroke serve --port=8080` se expone un endpoint `/v1` que permite integrar el modelo en aplicaciones existentes que ya consumen la API de OpenAI.
- Pruebas de integración en CI/CD: el comando `2stroke models verify` valida cabecera, secciones y hash de cada tensor, lo que permite automatizar la verificación de artefactos en pipelines.

## Benchmarks y rendimiento

Rendimiento medido con `2stroke serve` (temperature = 0, caché KV `turbo4` de 4 bits, razonamiento activado por defecto):

| Hardware | pp512 (tok/s) | pp2048 (tok/s) | Decode sin MTP (tok/s) | Decode especulativo (tok/s) |
|---|---:|---:|---:|---:|
| NVIDIA RTX PRO 6000 Blackwell (96 GB) | 12.489 | 20.230 | 234,7 | 307,5 |
| AMD Radeon AI PRO R9700 (32 GB) | 2.644 | 3.351 | 79,1 | 117,0 |
| Apple M1 Ultra (64 GB unificados) | 740 | 1.020 | 59,1 | 83,5 |
| AMD Strix Halo iGPU (unificada) | 1.307 | 1.785 | 46,5 | 56,6 |

Calidad frente a BF16 (49.104 tokens puntuados, ventanas de 1.024 tokens, caché KV `turbo4`):

| Dominio (12.276 tok) | KL Divergence | Top-1 Agree | Top-5 Agree | BF16 PPL | Premix PPL | dPPL |
|---|---:|---:|---:|---:|---:|---:|
| Code | 0,0289 | 95,40% | 99,93% | 2,0903 | 2,0930 | +0,13% |
| Math | 0,0253 | 96,91% | 99,82% | 1,5610 | 1,5582 | -0,18% |
| WikiText-2 (test) | 0,0826 | 88,58% | 99,45% | 7,2009 | 7,3026 | +1,41% |
| UltraChat (test_sft) | 0,0300 | 93,13% | 99,85% | 4,0449 | 4,0548 | +0,25% |
| Overall (49.104 tok) | 0,0417 | 93,51% | 99,76% | - | - | +0,40% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 21,14 GiB de pesos activos en GPU más 10,13 GiB de tabla PLE n-gram (que puede ir a VRAM, RAM del sistema o disco según espacio disponible). Total del archivo: 34,53 GB (32,15 GiB).
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell (96 GB), AMD Radeon AI PRO R9700 (32 GB), AMD Strix Halo iGPU (memoria unificada), Apple M1 Ultra (64 GB unificados).
- Cabe en consumer GPU: la información disponible no confirma funcionamiento en GPUs consumer de 16-24 GB; el mínimo documentado es una GPU de 32 GB (R9700).
- Opciones de despliegue: exclusivamente el motor 2stroke (`2stroke pull`, `2stroke chat`, `2stroke serve`). No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks (desde 46,5 tok/s en Strix Halo hasta 307,5 tok/s en RTX PRO 6000 Blackwell con decodificación especulativa).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Motor |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-premix (este) | 35B totales / 3B activos (MoE) | no disponible | Apache 2.0 | `.2sw` | 2stroke |
| Qwen/Qwen4-35B-A3B (base BF16) | 35B totales / 3B activos (MoE) | no disponible | Apache 2.0 | Safetensors | Múltiples (vLLM, TGI, etc.) |
| Alternativas GGUF del mismo modelo base | 35B totales / 3B activos (MoE) | no disponible | Apache 2.0 | GGUF | llama.cpp, Ollama |

No se dispone de datos de benchmarks estándar ni de otras alternativas comparables en la información proporcionada.

## Limitaciones y advertencias

- Dependencia total del motor 2stroke: el archivo `.2sw` no funciona en vLLM, llama.cpp, Ollama, TGI ni MLX, lo que limita la portabilidad y el ecosistema de herramientas.
- Cuantización no oficial: no está avalada por Alibaba Qwen; el autor declara no estar afiliado ni respaldado por el equipo Qwen.
- Degradación medible frente a BF16: divergencia KL global de 0,0417 y caída de acuerdo top-1 al 93,51%; el dominio más afectado es WikiText-2 (+1,41% de perplejidad).
- Riesgo de alucinación: no cuantificado en la información disponible, pero inherente a modelos generativos y potencialmente amplificado por la cuantización.
- Idiomas soportados: no disponible; no se puede confirmar cobertura multilingüe.
- Longitud de contexto: no disponible; no se puede confirmar el soporte de contextos largos.
- Sesgos conocidos: no documentados en la información disponible.
- Uso comercial: permitido bajo Apache 2.0, pero sujeto a las condiciones de la licencia del modelo base y a la verificación de que el motor 2stroke sea adecuado para producción.
- Repositorio sin tracción: 0 descargas y 0 likes, lo que reduce la validación comunitaria y el soporte.
- Integridad: se recomienda verificar el SHA-256 (`cd624a324390c0283cd366c23fe4c15a1f984f4780fe7e996b40019323099c97`) antes de usar el archivo.

## Enlaces

- Hugging Face: https://huggingface.co/SkootrAI/Qwen4-35B-A3B-premix
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor 2stroke (GitHub): https://github.com/SkootrAI/2stroke
- Skootr: https://skootr.ai
- Script de instalación: https://skootr.ai/2stroke.sh
