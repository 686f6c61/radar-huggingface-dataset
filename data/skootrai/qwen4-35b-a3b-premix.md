# SkootrAI/Qwen4-35B-A3B-premix

## Resumen

Qwen4-35B-A3B-premix es una cuantización de precisión mixta, no oficial, del modelo Qwen/Qwen4-35B-A3B de Alibaba Qwen, empaquetada por Skootr en el formato de pesos `.2sw` para su motor de inferencia 2stroke. El modelo base es un transformer de tipo Mixture-of-Experts (MoE) con 256 expertos y top-8 activos, y esta build reduce el peso total de 113,65 GB en BF16 a 34,53 GB (32,15 GiB), lo que permite ejecutarlo en GPUs de consumo y aceleradores de gama profesional con memoria unificada.

La ficha resulta relevante porque documenta una estrategia de cuantización agresiva pero verificada: los expertos MoE dispersos se cuantizan a 4 bits NVFP4, mientras que atención, atención lineal, expertos compartidos, cabeza de salida y hyper-connections se mantienen en FP8, y el vision tower queda en BF16. La build incluye además un drafter MTP nativo de una capa para decodificación especulativa y una tabla PLE de n-gramas de 10,13 GiB en INT4.

El modelo es multimodal (pipeline `image-text-to-text`) y se distribuye bajo licencia Apache 2.0, aunque con una dependencia crítica: solo funciona en el motor 2stroke y no es compatible con GGUF, Safetensors ni MLX.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención lineal, hyper-connections y vision tower |
| Parámetros totales | 35B (según el nombre del modelo base; no se detalla el desglose en la información disponible) |
| Parámetros activos | A3B (aproximadamente 3B activos; 256 expertos, top-8 activos) |
| Longitud de contexto | No disponible de forma explícita; se han verificado pruebas de recall al 100% hasta 64K tokens |
| Tipos de cuantización | NVFP4 (expertos MoE), FP8 (atención, atención lineal, expertos compartidos, cabeza de salida, hyper-connections), Q8_0 (embeddings), INT4 (tabla PLE de n-gramas), BF16 (vision tower y drafter MTP) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.2sw` (exclusivo del motor 2stroke; no es GGUF, Safetensors ni MLX) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con 256 expertos y activación top-8, combinada con mecanismos de atención lineal y hyper-connections. La versión premix de Skootr aplica una cuantización de precisión mixta por componente: los expertos dispersos (la mayor parte del peso) bajan a NVFP4, las capas densas críticas se mantienen en FP8 para preservar calidad, los embeddings usan Q8_0 y la tabla PLE de n-gramas se almacena en INT4. El vision tower se conserva en BF16 para no degradar la entrada multimodal.

La build incorpora un drafter MTP (Multi-Token Prediction) nativo de una capa en BF16, actualizado con los pesos oficiales `1207` de Qwen, que habilita decodificación especulativa. Según la model card, esta actualización solo modificó 39 tensores MTP y dejó intactos los pesos del modelo principal y las puntuaciones KL. El motor 2stroke coloca por defecto la tabla PLE en VRAM si cabe, con fallback a RAM del sistema y luego a disco. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento, con modo de razonamiento activado por defecto según la configuración de pruebas.
- Procesamiento multimodal de imagen y texto (pipeline `image-text-to-text`), con vision tower incluido en BF16.
- Generación de código y matemáticas, con evaluaciones específicas de estos dominios en la model card.
- Decodificación especulativa mediante drafter MTP nativo, con incrementos de throughput de hasta el 39,5% en prefill largo según las pruebas.
- Atención dispersa Block-4 Sparse Attention (QSA) para contexto largo, activada por defecto en CUDA y ROCm, con recall del 100% en pruebas needle-in-a-haystack a 16K, 32K y 64K.
- Soporte de clientes compatibles con OpenAI a través del endpoint `/v1` del servidor 2stroke.
- No se menciona soporte explícito de tool calling, function calling ni agentes multi-paso en la información disponible.

## Casos de uso

- Inferencia multimodal en estación de trabajo: el modelo procesa imágenes y texto con el vision tower en BF16, adecuado para tareas de descripción, análisis visual y respuesta a preguntas sobre imágenes en entornos con GPU de 32 GB o más.
- Asistencia de código en local: con 21,14 GiB de pesos activos en GPU, puede desplegarse en GPUs de consumo de gama alta y usarse para autocompletado y generación de código sin depender de la nube.
- Procesamiento de documentos largos: la atención dispersa QSA mantiene el prefill casi plano hasta 64K tokens (22.896 tok/s en RTX PRO 6000 Blackwell), lo que permite analizar contratos, informes o repositorios extensos con recall verificado.
- Servicio de chat compatible con OpenAI: el servidor 2stroke expone `/v1` con el identificador `qwen4-35b-a3b`, lo que facilita integrarlo en aplicaciones existentes sin reescribir clientes.
- Evaluación de cuantizaciones en investigación: la model card publica KL divergence, top-1/top-5 agreement y perplejidad frente a BF16 en cuatro dominios, útil como referencia para estudiar el impacto de NVFP4 y FP8 en modelos MoE.
- Despliegue en hardware no NVIDIA: las pruebas cubren AMD Radeon AI PRO R9700, AMD Strix Halo iGPU y Apple M1 Ultra, lo que permite usar el modelo en entornos ROCm, Metal y memoria unificada.
- Razonamiento con decodificación especulativa: el drafter MTP eleva el decode de 277,3 a 384,7 tok/s en RTX PRO 6000 Blackwell, útil en aplicaciones interactivas sensibles a latencia.

## Benchmarks y rendimiento

La model card no incluye benchmarks estándar como MMLU, HumanEval o GSM8K. Los datos publicados son métricas de rendimiento del motor 2stroke y de calidad de cuantización frente a BF16.

Rendimiento en 2stroke v2026.12.07 (temperature = 0, KV cache `turbo4`, razonamiento activado):

| Hardware | pp512 | pp2048 | Decode plano | Decode especulativo |
|---|---:|---:|---:|---:|
| AMD Radeon AI PRO R9700 (32 GB) | 2.947 tok/s | 3.619 tok/s | 119,7 tok/s | 189,5 tok/s |
| AMD Strix Halo iGPU (unified) | 1.308 tok/s | 1.821 tok/s | 60,3 tok/s | 100,3 tok/s |
| Apple M1 Ultra (64 GB unified) | 918 tok/s | 1.103 tok/s | 72,0 tok/s | 115,2 tok/s |
| NVIDIA DGX Spark (GB10, 128 GB unified) | 3.372 tok/s | 4.747 tok/s | 72,7 tok/s | 123,7 tok/s |
| NVIDIA RTX PRO 6000 Blackwell (96 GB) | 14.359 tok/s | 25.122 tok/s | 277,3 tok/s | 384,7 tok/s |

Calidad frente a BF16 (49.104 tokens evaluados, 48 ventanas de 1.024 tokens):

| Dominio | KL Divergence | Top-1 Agree | Top-5 Agree | dPPL |
|---|---:|---:|---:|---:|
| Code | 0,0289 | 95,40% | 99,93% | +0,13% |
| Math | 0,0253 | 96,91% | 99,82% | -0,18% |
| WikiText-2 | 0,0826 | 88,58% | 99,45% | +1,41% |
| UltraChat | 0,0300 | 93,13% | 99,85% | +0,25% |
| Overall | 0,0417 | 93,51% | 99,76% | +0,40% |

## Requisitos de hardware

- VRAM estimada: 21,14 GiB de pesos activos en GPU más 10,13 GiB de tabla PLE de n-gramas; el total del archivo es de 34,53 GB (32,15 GiB). La tabla PLE puede residir en VRAM, RAM del sistema o disco según el espacio disponible.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell (96 GB), NVIDIA DGX Spark (GB10, 128 GB unificada), AMD Radeon AI PRO R9700 (32 GB), AMD Strix Halo iGPU y Apple M1 Ultra (64 GB unificada).
- Cabe en GPU de consumo: sí, en GPUs con al menos 32 GB de VRAM para cargar los pesos activos y parte de la tabla PLE; con menos memoria, el fallback a RAM del sistema permite la ejecución con penalización de latencia.
- Opciones de despliegue: exclusivamente el motor 2stroke (`2stroke pull`, `2stroke chat`, `2stroke serve`), con interfaz web integrada y endpoint compatible con OpenAI en `/v1`. No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: según las tablas anteriores, entre 60,3 y 277,3 tok/s en decode plano y entre 100,3 y 384,7 tok/s con decodificación especulativa, dependiendo del hardware.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. El modelo base Qwen/Qwen4-35B-A3B sería la referencia natural, pero no se incluyen sus métricas de benchmarks estándar ni las de alternativas de la misma categoría.

## Limitaciones y advertencias

- Dependencia total del motor 2stroke: el formato `.2sw` no es compatible con GGUF, Safetensors ni MLX, lo que impide usar el modelo en ecosistemas de inferencia estándar.
- Cuantización agresiva: los expertos MoE en NVFP4 y la tabla PLE en INT4 introducen degradación medible (KL overall de 0,0417 y dPPL de +0,40% frente a BF16), con mayor impacto en WikiText-2 (dPPL +1,41%).
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual ni de tasas de alucinación en la información disponible.
- Idiomas soportados no disponibles: no se especifica la cobertura multilingüe del modelo.
- Licencia Apache 2.0: permite uso comercial, pero el modelo es una cuantización no oficial y no está afiliado ni respaldado por Alibaba Cloud ni por el equipo Qwen.
- Hardware: con menos de 32 GB de VRAM, la tabla PLE se descarga a RAM o disco, lo que reduce el throughput de forma significativa.
- Estado del repositorio: 0 descargas y 1 like en el momento de la consulta, lo que indica un despliegue muy reciente y sin validación comunitaria amplia.
- El rendimiento de la decodificación especulativa varía según la tarea y la tasa de aceptación del drafter.

## Enlaces

- Hugging Face: https://huggingface.co/SkootrAI/Qwen4-35B-A3B-premix
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Commit de pesos MTP 1207: https://huggingface.co/Qwen/Qwen4-35B-A3B/commit/e45bb9529f2e6c3f4c2c91984926a3e1619f296d
- Motor 2stroke: https://github.com/SkootrAI/2stroke
- Skootr: https://skootr.ai
- Script de instalación: https://skootr.ai/2stroke.sh
