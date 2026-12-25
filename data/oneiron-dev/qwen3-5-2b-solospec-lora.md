# oneiron-dev/Qwen3.5-2B-SoloSpec-LoRA

## Resumen

Qwen3.5-2B-SoloSpec-LoRA es un adaptador LoRA de decodificación especulativa desarrollado por oneiron-dev para el modelo base Qwen/Qwen3.5-2B. Implementa el método SoloSpec de NVIDIA, que permite al modelo base "adivinar" tokens futuros con el adaptador activado y verificar esas predicciones con el adaptador desactivado dentro de una misma pasada de 16 filas, sin necesidad de cargar un segundo modelo draft en memoria.

El adaptador, de 48,0 MiB en precisión F32, acelera la decodificación greedy del modelo base en una única RTX 4090: 862,50 tok/s end-to-end frente a 587,92 tok/s sin adaptador (factor 1,467x), y 997,91 tok/s en fase de decode frente a 644,12 tok/s (1,5493x). El pico de VRAM medida es de 6972 MiB con pesos empaquetados en W4A16. Su relevancia radica en demostrar aceleración especulativa sin modelo draft separado sobre hardware consumer, aunque su aplicabilidad está restringida a un escenario muy concreto (un usuario, greedy, hasta 64 tokens nuevos, RTX 4090).

Es un adaptador PEFT (no un modelo autónomo) que requiere Qwen/Qwen3.5-2B en una revisión específica y un runner CUDA propio incluido en el repositorio, ya que los motores estándar (llama.cpp, vLLM, SGLang, mlx-lm) todavía no soportan SoloSpec para este modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen/Qwen3.5-2B; decodificación especulativa SoloSpec (draft-only, verificación en la misma pasada de 16 filas) |
| Parametros totales | No disponible (adaptador de 48,0 MiB en F32; los parámetros del LoRA no se detallan en la información proporcionada) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (el autor indica que no se probaron contextos largos; las pruebas usaron respuestas de hasta 64 tokens nuevos) |
| Tipos de cuantizacion | Pesos base empaquetados en W4A16 (runner CUDA); adaptador en F32 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT LoRA), más runner CUDA propio; librería peft |

## Arquitectura y entrenamiento

El adaptador implementa SoloSpec, método de NVIDIA Labs, sobre Qwen/Qwen3.5-2B. El mecanismo: el modelo base predice varios tokens con el LoRA activado (draft rows) y verifica las predicciones con el LoRA desactivado (verification rows) dentro de una única pasada de 16 filas, usando visibilidad root-only del draft. El adaptador aplica LoRA con rango r=128 en las proyecciones o_proj y out_proj, y utiliza un árbol de especulación P=(1,2) y visibilidad root-only (según el changelog de la v2).

No se proporcionan datos sobre el entrenamiento del adaptador: ni número de tokens, ni composición del dataset, ni proceso de optimización (RLHF, DPO u otro). No se describe si hubo ajuste fino supervisado, destilación o ningún otro procedimiento. El modelo base sobre el que se aplica es Qwen/Qwen3.5-2B en la revisión 15852e8c16360a2fea060d615a32b45270f8a8fc.

El adaptador no debe fusionarse nunca en los pesos base: las filas de verificación deben ejecutarse con el adaptador desactivado para que la decodificación especulativa funcione correctamente.

## Capacidades

- Generación de texto con decodificación especulativa acelerada sobre Qwen/Qwen3.5-2B, únicamente en modo greedy.
- Aceleración de tokens por segundo en RTX 4090: 862,50 tok/s end-to-end y 997,91 tok/s en decode, frente a 587,92 y 644,12 tok/s respectivamente sin adaptador.
- Verificación exacta respecto al camino greedy del propio runner: 0 diferencias locales en los 581 prompts de la panel de prueba, brecha máxima de 0,0 nats y peor rango 1.
- Soporte de prompts de instrucción (IFEval), código (HumanEval) y matemáticas (GSM8K) en el conjunto de evaluación del autor.
- Sin soporte de tool calling, agentes, multi-step reasoning, visión, audio ni modo thinking (el autor indica explícitamente que no se probaron y que el adaptador no actúa si se necesitan).
- Sin soporte para muestreo no greedy ni para múltiples usuarios simultáneos.
- Idioma: inglés exclusivamente.

## Casos de uso

- Servicio de generación de texto greedy para un único usuario sobre RTX 4090: deploying de Qwen3.5-2B con el adaptador activado para acelerar respuestas cortas (hasta 64 tokens) en un runner CUDA propio, aprovechando la velocidad de 862,50 tok/s end-to-end.
- Evaluación comparativa de tokens por segundo en entornos de desarrollo: usar el adaptador como referencia de benchmark de decodificación especulativa en una RTX 4090 para validar mejoras de runners o comparar configuraciones W4A16.
- Experimentación con SoloSpec sobre hardware consumer: investigadores que quieran estudiar o reproducir el método de NVIDIA sin necesitar un segundo modelo draft en memoria, con un LoRA de 48,0 MiB.
- Integración en pipelines de CI/CD para generación de respuestas cortas y deterministas: el modo greedy y la verificación exacta (0 diferencias en 581 prompts) lo hacen adecuado para pruebas reproduccibles de generación de texto, aunque requiere el runner CUDA propio.
- Prototipado de asistentes de código con respuestas cortas (ISO-style) en condiciones de una sola petición, aprovechando las métricas del panel de HumanEval del autor (20 prompts) como referencia preliminar.
- Pruebas de instrucciones cortas (IFEval) en entornos de un solo usuario con GPU RTX 4090, usando los 541 prompts del panel del autor como base de validación.
- Aceleración temporal de inferencia en producción hasta que los motores estándar (llama.cpp, vLLM, SGLang, mlx-lm) incorporen SoloSpec para Qwen3.5-2B, usando el runner CUDA incluido como puente.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente) en una RTX 4090 alquilada en Salad (tier low, CPU Intel Core i5-14600KF, 20 CPUs), decodificación greedy, thinking off, hasta 64 tokens nuevos, panel held-out de 581 prompts (541 IFEval, 20 HumanEval, 20 GSM8K):

| Metrica | Valor | Notas |
|---|---|---|
| End-to-end throughput (tok/s) | 862,50 | vs 587,92 sin adaptador |
| End-to-end speedup | 1,467x | frente a decodificación plain |
| Decode throughput (tok/s) | 997,91 | vs 644,12 sin adaptador |
| Decode speedup | 1,5493x | frente a decodificación plain |
| Media de tokens aceptados por ronda | 1,8148 | accept_len |
| Pico de VRAM | 6972 MiB | en tarjeta de 24 GiB |
| Diferencias locales | 0/581 | gap máximo 0,0 nats, peor rango 1 |
| Mejora v2 vs v1 | +3,99% E2E | de 1,4107x a 1,4670x |

No se proporcionan resultados de MMLU, HumanEval, GSM8K u otros benchmarks estándar en la información disponible; los datos anteriores son métricas de velocidad de decodificación especulativa, no de precisión en tareas.

## Requisitos de hardware

- VRAM estimada para inferencia: 6972 MiB de pico medido con pesos W4A16 empaquetados, cachés KV, adaptador F32 (48,0 MiB), cabeza certificada y el runner.
- GPU recomendada: NVIDIA GeForce RTX 4090 (24 GiB). El autor indica que no se probaron otras GPU.
- Cabe en GPU consumer: sí, en RTX 4090. No hay datos para otras tarjetas consumer.
- Opciones de despliegue: runner CUDA propio incluido en el repositorio (requiere compilación vía NVRTC de w4.cu y cert_head.cu, a partir de la actualización del 24 de diciembre de 2026). llama.cpp, vLLM, SGLang y mlx-lm no soportaban SoloSpec para Qwen3.5-2B en la fecha de publicación del modelo.
- Latencia y throughput: 862,50 tok/s end-to-end (incluyendo prefill) y 997,91 tok/s en decode, en modo batch-1, greedy, un único usuario, respuestas de hasta 64 tokens. No hay datos de latencia p50/p95.
- Compatibilidad: el adaptador solo funciona con Qwen/Qwen3.5-2B en la revisión 15852e8c16360a2fea060d615a32b45270f8a8fc.

## Comparativa con modelos similares

| Modelo / adaptador | Tipo | Parametros | Contexto | Metrica principal | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3.5-2B-SoloSpec-LoRA (este) | LoRA SoloSpec sobre Qwen3.5-2B | No disponible (adapter 48 MiB) | No disponible | 862,50 tok/s E2E, 1,467x en RTX 4090 | Apache-2.0 | Hugging Face (oneiron-dev) |
| Qwen/Qwen3.5-2B (base, sin adaptador) | Modelo base | No disponible en esta ficha | No disponible | 587,92 tok/s E2E en el mismo runner | No indicada (consultar modelo base) | Hugging Face (Qwen) |
| Otros adaptadores LoRA de decodificación especulativa para Qwen3.5-2B | LoRA | No disponible | No disponible | No disponible | No disponible | No disponible |

No se identifican en la información proporcionada otros adaptadores comparables de decodificación especulativa para este modelo base, por lo que la comparativa queda limitada al propio modelo base y a la ausencia de datos de alternativas.

## Limitaciones y advertencias

- Solo funciona en modo greedy (decodificación determinista). El autor indica que no se probó muestreo no greedy.
- Diseñado para un único usuario (batch-1); no se probaron escenarios multi-usuario.
- No probado con contextos largos; las pruebas usaron respuestas de hasta 64 tokens nuevos.
- No probado con modo thinking, visión ni audio.
- No probado en GPU distintas de la RTX 4090; los resultados de velocidad no son extrapolables sin verificación.
- Requiere Qwen/Qwen3.5-2B en la revisión exacta 15852e8c16360a2fea060d615a32b45270f8a8fc; no funciona con otras revisiones.
- Nunca debe fusionarse el adaptador con los pesos base: las filas de verificación deben ejecutarse con el adaptador desactivado.
- Los motores estándar (llama.cpp, vLLM, SGLang, mlx-lm) no soportan SoloSpec para Qwen3.5-2B en la fecha de publicación del modelo; se requiere el runner CUDA propio incluido en el repositorio.
- La verificación de 0/581 diferencias se refiere exclusivamente a la comparación entre el propio runner con y sin adaptador, no frente a BF16, cuBLAS ni otros programas; no ofrece garantías para prompts no probados.
- Métricas declaradas por el autor sin verificación independiente (verified: false en el model-index).
- Solo inglés como idioma soportado.
- Riesgo de alucinación: no se ofrecen datos del modelo base sobre tasas de alucinación; aplican las limitaciones de Qwen/Qwen3.5-2B.
- Sesgos conocidos: no disponible en la información proporcionada.
- Restricciones de licencia: Apache-2.0 (permite uso comercial), pero verificar las condiciones del método SoloSpec de NVIDIA y del modelo base Qwen/Qwen3.5-2B antes de uso comercial.
- Herramientas de descarga: `hf download oneiron-dev/Qwen3.5-2B-SoloSpec-LoRA --local-dir ./Qwen3.5-2B-SoloSpec-LoRA` descarga el adaptador y el runner, no el modelo base; hay que cachear Qwen/Qwen3.5-2B por separado y comprobar SHA256SUMS.

## Enlaces

- Hugging Face (adaptador): https://huggingface.co/oneiron-dev/Qwen3.5-2B-SoloSpec-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Repositorio SoloSpec de NVIDIA Labs: https://github.com/NVlabs/SoloSpec
- Datos de release del autor: https://huggingface.co/oneiron-dev/Qwen3.5-2B-SoloSpec-LoRA/resolve/main/oneiron-release.json
- Papers, blogs y demos adicionales: no disponibles en la información proporcionada.
