# oneiron-dev/Qwen3-8B-SoloSpec-LoRA

## Resumen

Qwen3-8B-SoloSpec-LoRA es un adaptador LoRA de PEFT desarrollado por oneiron-dev que acelera la inferencia de Qwen/Qwen3-8B mediante decodificación especulativa en un solo pase, implementando el método SoloSpec de NVIDIA. El adaptador actúa como "drafter" (borrador) dentro del propio modelo base: en un pase de 16 filas, el modelo genera tokens candidatos con el adaptador activado y los verifica con el adaptador desactivado, sin cargar un segundo modelo en memoria.

El adaptador ocupa 234,0 MiB en F32 y se aplica sobre Qwen3-8B en revisión b968826d9c46dd6066d109eabc6255188de91218, con pesos base empaquetados en W4A16. Según las mediciones del autor en una RTX 4090 alquilada (RunPod), eleva el rendimiento extremo a extremo de 194,87 a 311,73 tok/s (1,60x) y el de decodificación de 205,66 a 344,40 tok/s (1,67x), con 0 diferencias en los 581 prompts evaluados frente al camino de decodificación normal.

Es relevante porque demuestra una aceleración de decodificación especulativa sin memoria adicional de un segundo modelo, con licencia Apache 2.0, aunque actualmente requiere un runner CUDA temporal propio porque llama.cpp, vLLM, SGLang y mlx-lm no incluyen aún soporte SoloSpec de un solo pase para Qwen3-8B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen3-8B; decodificación especulativa SoloSpec de un solo pase |
| Parametros totales | 234,0 MiB en F32 para el adaptador; modelo base Qwen3-8B (8B, dato de la ficha del base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el autor indica que no se probaron contextos largos) |
| Tipos de cuantizacion | Base empaquetada en W4A16; adaptador en F32 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (PEFT LoRA), con runner CUDA incluido en el repositorio |

## Arquitectura y entrenamiento

El adaptador aplica un LoRA de rango 64 sobre las proyecciones QKVO de Qwen3-8B, con visibilidad de borrador solo desde la raíz (root-only draft visibility) y un árbol de hijo primario en la actualización v2. Durante la decodificación especulativa, el adaptador se activa para las filas de generación de candidatos y se desactiva para las filas de verificación dentro de un mismo pase de 16 filas, de modo que el modelo base actúa simultáneamente como borrador y verificador sin duplicar pesos en VRAM.

La medición se realizó con generación greedy de un solo usuario (batch 1), modo thinking desactivado y respuestas de hasta 64 tokens nuevos, sobre Qwen3-8B en W4A16. El pico de VRAM fue de 15612 MiB en una tarjeta de 24 GiB, incluyendo pesos base empaquetados, cachés KV, cabeza certificada y el runner. No se dispone de información sobre el conjunto de entrenamiento del adaptador, el número de tokens utilizados ni el proceso de ajuste (RLHF/DPO).

## Capacidades

- Generación de texto autorregresiva sobre Qwen3-8B (heredada del modelo base).
- Aceleración de decodificación especulativa de un solo pase mediante el método SoloSpec.
- Verificación exacta de tokens: 0 diferencias locales frente al camino de decodificación normal en 581 prompts, con brecha máxima de 0,0 nats y peor rango 1.
- Aceptación media de 1,8259 tokens por ronda con decodificación greedy.
- Compatibilidad con el pipeline text-generation y la librería peft.
- No se declaran capacidades de tool calling, agentes, visión, audio o multilingüismo en la información disponible.

## Casos de uso

- Aceleración de inferencia en RTX 4090 para generación greedy de un solo usuario: el runner CUDA incluido permite alcanzar 311,73 tok/s extremo a extremo frente a 194,87 tok/s con decodificación normal, útil en estaciones de trabajo con 24 GiB de VRAM.
- Evaluación de decodificación especulativa en investigación: permite reproducir la metodología SoloSpec con un panel de 581 prompts (541 IFEval, 20 HumanEval, 20 GSM8K) y verificar la equivalencia exacta de tokens frente al camino normal.
- Servicios de generación de texto corta en inglés: con respuestas de hasta 64 tokens y modo thinking desactivado, encaja en aplicaciones interactivas de baja latencia y un único usuario por GPU.
- Prototipado hasta que llegue soporte upstream: sirve para integraciones experimentales en llama.cpp, vLLM, SGLang o mlx-lm antes de que incorporen SoloSpec de un solo pase para Qwen3-8B.
- Benchmarking de hardware: permite medir el efecto de la cuantización W4A16 combinada con adaptadores LoRA de borrador sobre una misma GPU.
- I+D en adaptadores de borrador: base técnica para entrenar o evaluar LoRA drafter de rango 64 sobre proyecciones QKVO en otros modelos Qwen3.

## Benchmarks y rendimiento

Resultados declarados por el autor (model-index, RTX 4090 alquilada en RunPod, greedy, hasta 64 tokens nuevos, panel retenido de 581 prompts: 541 IFEval, 20 HumanEval, 20 GSM8K):

| Metrica | Valor | Verificado |
|---|---|---|
| Rendimiento extremo a extremo (tok/s) | 311,73 | No |
| Aceleracion E2E frente a decodificacion normal | 1,5997x | No |
| Rendimiento de decodificacion (tok/s) | 344,40 | No |
| Aceleracion de decodificacion frente a normal | 1,6746x | No |
| Tokens aceptados medios por ronda | 1,8259 | No |

Datos adicionales de la model card: la decodificación normal fue de 194,87 tok/s E2E y 205,66 tok/s en decodificación; el pico de VRAM fue de 15612 MiB; las diferencias locales fueron 0/581 con brecha máxima de 0,0 nats y peor rango 1. La v2 mejora un +2,72% en E2E respecto a la v1 (1,5573x → 1,5997x).

## Requisitos de hardware

- VRAM pico observada: 15612 MiB sobre una tarjeta de 24 GiB, incluyendo pesos base W4A16, adaptador F32 de 234,0 MiB, cachés KV, cabeza certificada y runner.
- GPU medida: NVIDIA GeForce RTX 4090 en instancia RunPod secure cloud con CPU AMD Ryzen 9 7950X (32 CPUs). No se probaron otras GPU.
- Cabe en GPU de consumo de 24 GiB (RTX 4090); no se aportan datos para GPU de menor VRAM.
- Despliegue: el autor indica que llama.cpp, vLLM, SGLang y mlx-lm no incluyen aún SoloSpec de un solo pase para Qwen3-8B, por lo que el repositorio incluye un runner CUDA temporal (infer.py y solospec_config.json) para RTX 4090.
- Latencia y rendimiento: 311,73 tok/s E2E y 344,40 tok/s en decodificación con batch 1 y greedy en RTX 4090; no se midió muestreo ni concurrencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-8B-SoloSpec-LoRA | Adaptador de 234,0 MiB sobre Qwen3-8B | No disponible | 1,60x E2E y 1,67x decodificacion en RTX 4090 (no verificado) | Apache 2.0 | Hugging Face, 61 descargas, runner CUDA propio |
| Qwen3-8B (base) | 8B | No disponible en la informacion proporcionada | 194,87 tok/s E2E como referencia | Apache 2.0 | Hugging Face (Qwen/Qwen3-8B) |
| Otros drafter LoRA para decodificacion especulativa | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Solo válido para Qwen/Qwen3-8B en la revisión b968826d9c46dd6066d109eabc6255188de91218; no funciona con otros modelos.
- Nunca debe fusionarse el adaptador en los pesos base, porque las filas de verificación deben ejecutarse con el adaptador desactivado.
- Solo se midió decodificación greedy con un usuario (batch 1), thinking desactivado y hasta 64 tokens nuevos; no se probaron muestreo, contextos largos, modo thinking ni otras GPU.
- Las cifras son comparaciones del runner del autor contra su propio camino normal en W4A16, no frente a BF16, cuBLAS u otro programa.
- Las métricas del model-index figuran como no verificadas (verified: false).
- No hay soporte nativo en llama.cpp, vLLM, SGLang ni mlx-lm; el runner CUDA incluido es temporal.
- La versión v2 publicada el 22 de diciembre de 2026 tuvo una corrección de cargador y configuración el 23 de diciembre de 2026 (clave body_plan vacía en solospec_config.json); los pesos y las cifras no cambiaron.
- Idioma declarado únicamente inglés; no se declara soporte multilingüe ni de capacidades de agentes, tool calling o visión.
- Los datos de entrenamiento del adaptador no están disponibles, por lo que no puede evaluarse su sesgo ni su comportamiento fuera de los 581 prompts de prueba.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oneiron-dev/Qwen3-8B-SoloSpec-LoRA
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Método SoloSpec de NVIDIA: https://github.com/NVlabs/SoloSpec
- Datos de la release: https://huggingface.co/oneiron-dev/Qwen3-8B-SoloSpec-LoRA/resolve/main/oneiron-release.json
