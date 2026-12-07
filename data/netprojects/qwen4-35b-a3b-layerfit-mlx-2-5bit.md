# netprojects/Qwen4-35B-A3B-LayerFit-MLX-2.5bit

## Resumen

Qwen4-35B-A3B-LayerFit-MLX-2.5bit es una cuantización de 2,5 bits del modelo multimodal Qwen4-35B-A3B desarrollado por el equipo Qwen de Alibaba Group, empaquetada por NetProjects para su ejecución en Apple Silicon mediante la librería MLX. El modelo base es un mixture-of-experts (MoE) de tipo vision-language con 35B parámetros totales y 3B activos por token, complementado con una tabla de embeddings de n-gramas de 20B parámetros y una cabeza MTP (multi-token prediction) nativa. Esta build concreta reduce el peso de los pesos a 27,8 GB en 6 shards, lo que permite ejecutar el modelo en Macs de gama alta con memoria unificada moderada.

La relevancia de esta ficha radica en que aplica una estrategia de cuantización selectiva denominada LayerFit, que asigna bits en función de la sensibilidad medida de cada capa: las rutas siempre activas (atención, shared experts, embeddings, cabeza de salida) se mantienen en 8 bits, mientras que los expertos enrutados se comprimen a 2 bits (grupo 64) y a 3 bits en las 16 capas más sensibles. La tabla de n-gramas se cuantiza a 4 bits afines (grupo 32) y puede mapearse en memoria o residir en SSD.

El resultado es un modelo que conserva una fidelidad del 76,7% en top-1 y un KL medio de 0,283 frente al BF16 en texto y código, y del 83,8% en top-1 en respuestas de chat, con un consumo de memoria que permite su despliegue en equipos Apple Silicon con límites de memoria de 10 GB mediante offload de expertos y de la tabla de n-gramas a SSD.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención lineal, vision-language, n-gram embedding table y cabeza MTP |
| Parametros totales | 56.823.261.843 (según safetensors); 35B en el modelo base + 20B de embeddings n-grama |
| Parametros activos | 3B (MoE, 8 de 256 expertos por token) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | LayerFit 2.5-bit (rutas activas a 8-bit, expertos enrutados a 2-bit grupo 64, down-projections a 3-bit en 16 capas sensibles, n-gram table affine 4-bit grupo 32) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), 6 shards, 27,8 GB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE multimodal con atención lineal en determinadas proyecciones, diseñado para entrada image-text-to-text. Cuenta con 35B parámetros totales y 3B activos por token, con 256 expertos enrutados de los que se activan 8 por token. Incorpora además una tabla de embeddings de n-gramas de 20B parámetros y una cabeza de predicción multi-token (MTP) nativa, lo que permite decodificación especulativa y generación de varios tokens por paso. La revisión upstream utilizada es `849378c8db0d4537b7c6731738147378729d8920`.

La cuantización LayerFit se construyó con oMLX 0.8.5 en modo `oq` enhanced con calibración en streaming, usando 1.024 muestras de calibración de 512 tokens recogidas sobre los pesos BF16 originales, capa a capa. Se aplica redondeo con matriz de importancia. Las rutas siempre activas (proyecciones de atención y atención lineal, shared experts, mezcladores de hyper-connection, proyecciones clave/valor de n-gramas, tabla de embeddings y cabeza de salida) se mantienen a 8 bits; los expertos enrutados se cuantizan a 2 bits con grupo 64, y las down-projections de expertos a 3 bits en las 16 capas de mayor sensibilidad. La tabla de n-gramas de 12,8 GB se cuantiza a 4 bits afines con grupo 32 y admite memory-mapping. No se dispone de información sobre el número de tokens de entrenamiento ni sobre el uso de RLHF/DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento multi-turno en conversaciones.
- Comprensión de imágenes (pipeline image-text-to-text): responde preguntas sobre el contenido visual.
- Tool calling y function calling estructurado: la model card confirma que el paquete pasa una llamada a herramienta estructurada y el uso del resultado devuelto por la herramienta.
- Razonamiento multi-paso y uso de agentes, apoyado por la cabeza MTP para decodificación especulativa.
- Generación de código, según los conjuntos de evaluación de texto y código reportados.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.
- Decodificación codiciosa soportada por el runner offline incluido (`run_qwen4.py`), una petición a la vez.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede mantener conversaciones multi-turno con contexto amplio y tool calling, ejecutándose íntegramente en Apple Silicon sin conexión a la nube, gracias a los 27,8 GB de pesos y al soporte de oMLX.
- Análisis de imágenes en local: preguntas y respuestas sobre capturas, diagramas o fotografías usando el pipeline image-text-to-text, útil en entornos con requisitos de privacidad donde no se puede enviar la imagen a un servicio externo.
- Automatización de tareas con agentes: la combinación de tool calling estructurado y cabeza MTP permite construir agentes que encadenan llamadas a herramientas (APIs, cálculos, consultas) con latencia reducida por la decodificación multi-token.
- Generación y revisión de código en el editor: el modelo conserva un 76,7% de acuerdo top-1 frente a BF16 en texto y código, suficiente para autocompletado y revisión asistida en un IDE local.
- Despliegue en Macs con memoria limitada: con `qwen4_ple_ssd_offload` y `moe_expert_offload_enabled` a fracción residente del 25%, el modelo cabe en 6,8 GB de memoria MLX y mantiene un 90,5% de top-1 en chat frente a BF16 (medido con la build de 3 bits), lo que permite usarlo en portátiles con 16 GB de RAM unificada.
- Prototipado e investigación en Apple Silicon: el runner offline `run_qwen4.py` y la integración con oMLX permiten evaluar el modelo sin depender de CUDA, facilitando la experimentación en equipos de desarrollo Mac.
- Servicio de inferencia local con oMLX: el modelo puede servirse como endpoint local para aplicaciones que requieran un VLM con tool calling, con throughput indicativo de ~100 tok/s con todos los expertos en memoria en un M5 Max.

## Benchmarks y rendimiento

Fidelidad frente al modelo BF16 original, medida el 4 de diciembre de 2026 con los mismos token ids en ambos lados:

| Conjunto de prueba | Posiciones | Acuerdo top-1 | KL medio (top-64) |
|---|---|---|---|
| Texto plano y código (24 ventanas) | 7.488 | 76,7% | 0,283 |
| Respuestas de chat (12 prompts) | 451 | 83,8% | 0,353 |

Rendimiento de despliegue con offload (medido en un M5 Max con límite de memoria MLX de 10 GB, build de 3 bits como referencia):

| Expertos en memoria | Memoria MLX pico | Top-1 chat vs BF16 (3-bit) | Decodificación (indicativa) |
|---|---|---|---|
| 100% | 16,7 GB | 91,1% | ~100 tok/s |
| 25% | 6,8 GB | 90,5% | ~29 tok/s |
| 15% | 5,5 GB | 90,9% | ~24 tok/s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 27,8 GB de pesos en disco; en memoria, aproximadamente 16,7 GB de pico con todos los expertos residentes (medido con la build de 3 bits en M5 Max), y 6,8 GB con el 25% de expertos residentes y la tabla de n-gramas en SSD.
- GPU recomendadas: Apple Silicon exclusivamente (MLX). Probado en M5 Max; requiere Macs con memoria unificada suficiente (32 GB o más para carga completa, 16 GB con offload).
- Cabe en GPU de consumo: sí, en Apple Silicon de gama alta (M-series Pro/Max/Ultra) con memoria unificada; no es compatible con GPU NVIDIA/AMD vía MLX.
- Opciones de despliegue: oMLX 0.8.5 (Homebrew, runtime Qwen4 incluido) o el runner offline `run_qwen4.py` incluido en el repo. No compatible con vLLM, llama.cpp, Ollama ni TGI en este formato; para llama.cpp existe una build GGUF separada del mismo autor.
- Latencia y throughput: ~100 tok/s con todos los expertos en memoria en M5 Max; ~29 tok/s con 25% de expertos residentes; ~24 tok/s con 15%. Decodificación codiciosa, una petición a la vez en el runner offline.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-LayerFit-MLX-2.5bit (este) | 35B totales / 3B activos (+20B n-gram) | no disponible | Apache 2.0 | MLX, Apple Silicon | 27,8 GB, fidelidad top-1 76,7% texto/código |
| Qwen4-35B-A3B-LayerFit-MLX-3bit | 35B totales / 3B activos | no disponible | Apache 2.0 | MLX, Apple Silicon | Mayor fidelidad (91,1% top-1 chat), más memoria (16,7 GB pico) |
| Qwen4-35B-A3B-LayerFit-MLX-4bit | 35B totales / 3B activos | no disponible | Apache 2.0 | MLX, Apple Silicon | Build de mayor precisión del mismo autor |
| Qwen4-35B-A3B-GGUF | 35B totales / 3B activos | no disponible | Apache 2.0 | GGUF, llama.cpp | 9 tamaños desde IQ2_M hasta Q8_0, con proyector de imagen |

No se dispone de datos de benchmarks estándar para comparar el rendimiento absoluto frente a modelos de otros fabricantes.

## Limitaciones y advertencias

- La cuantización a 2,5 bits introduce degradación medible: 76,7% de acuerdo top-1 en texto y código y KL medio de 0,283 frente a BF16; no es adecuada para tareas que exijan máxima fidelidad.
- El soporte de Qwen4 no está incluido en `mlx-lm` / `mlx-vlm` estándar; requiere el runtime Qwen4 de oMLX 0.8.5 o el runner incluido, lo que limita la portabilidad.
- Exclusivo para Apple Silicon: no se puede ejecutar en GPU NVIDIA, AMD ni en CPU x86 mediante este formato.
- El runner offline incluido hace decodificación codiciosa y procesa una petición a la vez; no está pensado para servir cargas concurrentes.
- El offload de expertos y de la tabla de n-gramas a SSD reduce la memoria pero también el throughput (~24-29 tok/s frente a ~100 tok/s).
- Sesgos conocidos: no disponibles en la información proporcionada; al ser una cuantización del modelo base, hereda los sesgos de este.
- Riesgo de alucinación: no cuantificado en la información disponible; la degradación por cuantización puede incrementarlo en tareas de razonamiento largo.
- Idiomas soportados: no disponibles en la información proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero el autor declara no estar afiliado a Alibaba Group ni al equipo Qwen; la atribución al modelo base es obligatoria.
- La tabla de n-gramas de 12,8 GB en 4 bits puede requerir memory-mapping o residencia en SSD en equipos con poca memoria.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-2.5bit)
- [Modelo base Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- [Build LayerFit MLX 3bit](https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-3bit)
- [Build LayerFit MLX 4bit](https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-4bit)
- [Build LayerFit MLX 5bit](https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-5bit)
- [Build LayerFit MLX 6bit](https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-6bit)
- [Build LayerFit MLX 8bit](https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-8bit)
- [Build GGUF para llama.cpp](https://huggingface.co/netprojects/Qwen4-35B-A3B-GGUF)
- [Perfil de NetProjects en Hugging Face](https://huggingface.co/netprojects)
- [Sitio web de NetProjects](https://netprojects.com)
