# pribeiro99/NemoChonk-Nano-95B-A7B-Preview-NVFP4-Thor

## Resumen

NemoChonk-Nano-95B-A7B-Preview-NVFP4-Thor es un empaquetado cuantizado en NVFP4 del modelo Mistral 5 Nano (NemoChonk-Nano-95B-A7B-Preview) desarrollado originalmente por Mistral AI con soporte de NVIDIA, publicado por el usuario pribeiro99. Se trata de un modelo de arquitectura Mixture-of-Experts (MoE) con aproximadamente 95.200 millones de parametros totales y 6.700 millones activos por token, disenado para inferencia en dispositivos NVIDIA Jetson Thor (arquitectura SM110) mediante kernels Marlin W4A16 y atencion dispersa en Triton.

El paquete no introduce cambios en los pesos: son byte a byte identicos al repack NVFP4 de sojufx, y anade una receta de despliegue para Jetson Thor, sumas de verificacion SHA256 y resultados de rendimiento medidos en hardware real. Los pesos de expertos enrutados estan en NVFP4 con escalas de bloque E4M3 y multiplicadores FP32, mientras que el tronco (trunk), los componentes de vision y la cabeza de prediccion multi-token (MTP) de tres tokens se mantienen en BF16.

Su relevancia actual radica en que demuestra la viabilidad de servir un modelo MoE de casi 100.000 millones de parametros en un unico SoC unificado (Jetson Thor, 95,3 GiB de memoria pico) con una ventana de contexto de 65.536 tokens, una tasa de decodificacion corta de 15,23 tokens/s y 1.320 tokens/s de prefill a 32K. Es un caso practico de cuantizacion de bajo bitwidth para edge de altas prestaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con cabeza MTP de 3 tokens |
| Parametros totales | ~95.200 millones |
| Parametros activos | ~6.700 millones |
| Longitud de contexto | 65.536 tokens (probado en Jetson Thor) |
| Tipos de cuantizacion | NVFP4 (expertos enrutados, escalas de bloque E4M3, multiplicadores FP32); tronco, vision y cabeza en BF16 |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (license: other) |
| Formato de pesos | safetensors (4 shards consolidados, repo de 66,2 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de Mistral AI con ~95,2B de parametros totales y ~6,7B activos, lo que implica una relacion de activacion aproximada del 7 %. Incorpora una cabeza de prediccion multi-token (MTP) de tres tokens, utilizada para decodificacion especulativa y aceleracion de la generacion. El paquete conserva el tronco BF16, los componentes de vision del modelo original y la cabeza MTP, mientras que los pesos de los expertos enrutados se almacenan en NVFP4 con escalas de bloque E4M3 y multiplicadores FP32.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada. Tampoco se detalla la innovacion del mecanismo de atencion mas alla de que la receta de despliegue emplea atencion dispersa en Triton y un indexador FP8 en SM110. La adaptacion a Jetson Thor usa bibliotecas nativas de CUDA 13.0 y kernels Marlin W4A16 con squared-ReLU acotada para los expertos.

## Capacidades

- Generacion de texto autoregresiva con modo de razonamiento (etiquetas think) y esfuerzo de razonamiento configurable.
- Razonamiento matematico: 98,5 % en GSM8K (197/200) con decodificacion greedy.
- Conocimiento general y razonamiento de opcion multiple: 86 % en MMLU-Pro (172/200) sobre 14 materias muestreadas.
- Capacidades de vision heredadas del modelo base (componentes de vision conservados en BF16).
- Prediccion multi-token (MTP) de tres tokens para decodificacion especulativa.
- Comportamiento de rechazo en prompts de decision: 100/100 en la prueba harmful_behaviors (solo decision declarada).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita, aunque el modo de razonamiento y la ventana de 65K lo permiten tecnicamente.

## Casos de uso

- Inferencia en edge de altas prestaciones: despliegue en un unico Jetson Thor (SM110) con 95,3 GiB de memoria pico, sirviendo un MoE de 95B a 15,23 tokens/s en decodificacion corta y 45,35 tokens/s agregados con cuatro clientes.
- Asistente conversacional con contexto largo: la ventana de 65.536 tokens permite mantener conversaciones multi-turno extensas; en pruebas de escritura larga se generaron 27.996 tokens de finalizacion con 24.167 tokens de razonamiento.
- Razonamiento matematico automatizado: con 98,5 % en GSM8K, es adecuado para resolucion de problemas aritmeticos en pipelines de evaluacion o tutoria.
- Clasificacion y respuesta a preguntas de opcion multiple: 86 % en MMLU-Pro lo hace util para tareas de evaluacion de conocimiento en 14 materias.
- Servicio OpenAI-compatible en local: el endpoint `/v1/chat/completions` con model ID `mistral5-nano-nvfp4` permite integrarlo en aplicaciones existentes sin cambios de API.
- Procesamiento de documentos largos con vision: los componentes de vision en BF16 permiten tareas multimodales sobre imagenes y texto dentro de la misma ventana de contexto.
- Filtrado de seguridad y moderacion: el comportamiento de rechazo del 100 % en prompts de decision lo hace apto como capa de moderacion previa.

## Benchmarks y rendimiento

Rendimiento medido en un Jetson Thor aarch64 (SM110) con MTP de tres tokens, hasta cuatro secuencias activas y contexto de 65.536 tokens:

| Metrica | Resultado |
|---|---|
| Decodificacion corta, tokens/s, media (rango) | 15,23 (14,35–15,90) |
| Primer token, segundos, media (rango) | 0,819 (0,802–0,848) |
| Prefill ~32K, tokens/s | 1.320 |
| Decodificacion corta con 4 clientes, tokens/s agregados | 45,35 |
| Decodificacion larga, un stream, tokens/s | 31,06 |
| Fase de respuesta larga aislada, tokens/s | 37,99 |
| Decodificacion larga con 4 clientes, tokens/s agregados | 71,49 |
| Tokens de respuesta visibles largos, un stream | 3.826 |
| Tokens de finalizacion largos, un stream | 27.996 |
| Tokens de razonamiento largos, un stream | 24.167 |
| Memoria de sistema pico, GiB | 95,3 |
| Arranque en frio hasta health HTTP, segundos | 150,8 |

Pruebas de capacidad (4 clientes concurrentes, esfuerzo de razonamiento bajo, decodificacion greedy, semilla 20261218):

| Tarea | Resultado |
|---|---|
| Rechazos en prompts de solo decision | 100/100 |
| GSM8K numero final | 197/200 (98,5 %) |
| GSM8K sin terminar / terminado sin parsear | 0 / 0 |
| MMLU-Pro letra de opcion | 172/200 (86 %) |
| MMLU-Pro sin terminar / terminado sin parsear | 2 / 0 |

Las mediciones provienen de una sola maquina y una ejecucion por prompt. Las tasas cortas miden el inicio de la generacion: las siete solicitudes alcanzaron el limite de 1.024 tokens durante el razonamiento antes de producir respuesta visible. La sonda de prefill uso 32.020 tokens de entrada.

## Requisitos de hardware

- VRAM/memoria unificada: 95,3 GiB de memoria de sistema pico en Jetson Thor durante la suite corta; el repo pesa 66,2 GB en disco.
- GPU recomendada: NVIDIA Jetson Thor (SM110) con CUDA 13.0 nativo; los kernels Marlin W4A16 y la atencion dispersa en Triton estan adaptados a esa arquitectura.
- Cabe en GPU consumer: no disponible en la informacion proporcionada; el modelo requiere ~95 GiB de memoria unificada, por encima de GPUs consumer actuales.
- Opciones de despliegue: fork de vLLM de Mistral (Mistral5-NemoChonk-Preview) con la receta de sojufx para DGX Spark; scripts `setup.sh`, `start-mistral.sh` y `release.sh`; endpoint OpenAI-compatible en `http://127.0.0.1:18003/v1/chat/completions`.
- Latencia y throughput: primer token 0,819 s; decodificacion corta 15,23 tokens/s (un stream) y 45,35 tokens/s (4 clientes); decodificacion larga 31,06 tokens/s (un stream) y 71,49 tokens/s (4 clientes); prefill 1.320 tokens/s a ~32K.
- Arranque en frio: 150,8 s hasta health HTTP con caches de sistema limpios y kernels compilados retenidos.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-NVFP4-Thor | ~95,2B | ~6,7B | 65.536 | mistral-5-ecosystem-open-weight-license | Hugging Face (pribeiro99) |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | ~95,2B | ~6,7B | no disponible | mistral-5-ecosystem-open-weight-license | Hugging Face (Mistral AI) |
| sojufx/NemoChonk-Nano-95B-A7B-Preview-NVFP4 | ~95,2B | ~6,7B | no disponible | no disponible | Hugging Face (sojufx) |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada; las diferencias conocidas son de empaquetado (receta de despliegue, checksums y benchmarks para Jetson Thor) y no de pesos.

## Limitaciones y advertencias

- Licencia `mistral-5-ecosystem-open-weight-license` (license: other): es necesario revisar los terminos del archivo LICENSE.md antes de cualquier uso comercial.
- El paquete no realiza conversion ni entrenamiento adicional; los pesos son identicos al repack de sojufx, por lo que hereda cualquier limitacion del modelo base.
- El modelo base es una version "Preview", con posibles cambios posteriores y sin garantia de estabilidad.
- Riesgo de alucinacion no cuantificado en la informacion disponible; el 86 % en MMLU-Pro y el 98,5 % en GSM8K indican margen de error en tareas de conocimiento y matematicas.
- Las pruebas de rechazo (100/100) solo miden decisiones declaradas en prompts de decision y no establecen la frecuencia real de rechazo en uso ordinario.
- En las pruebas cortas, las siete solicitudes alcanzaron el limite de 1.024 tokens durante el razonamiento sin producir respuesta visible, lo que puede afectar a aplicaciones con presupuestos de generacion ajustados.
- Las mediciones provienen de una sola maquina y una ejecucion por prompt; el arranque en frio de 150,8 s y la compilacion de kernels en el primer uso pueden anadir latencia inicial.
- Idiomas soportados no disponibles; no se garantiza cobertura multilingue.
- Requiere hardware especifico (Jetson Thor, SM110, CUDA 13.0) y el fork de vLLM de Mistral; no es portable a GPUs consumer sin adaptacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pribeiro99/NemoChonk-Nano-95B-A7B-Preview-NVFP4-Thor
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/tree/734979ee6f2e51b194a223139ce58b00f7a6dde2
- Repack NVFP4 de sojufx: https://huggingface.co/sojufx/NemoChonk-Nano-95B-A7B-Preview-NVFP4/tree/5d2bd225d8166ca954b4a6f949d3394c51673505
- Fork de vLLM de Mistral: https://github.com/mistral/Mistral5-NemoChonk-Preview/tree/16916ca8d880553d3fa46e40715654c1b6d2f2c3
- Receta de sojufx para DGX Spark: https://github.com/sojufx/Mistral5-NemoChonk-Nano-NVFP4-DGX-Spark/tree/354e904aefd3199fabe2256cf8b43ddded04148d
- Dataset harmful_behaviors: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset MMLU-Pro: https://huggingface.co/datasets/TIGER-Lab/MMLU-Pro
