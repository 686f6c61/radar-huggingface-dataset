# oneiron-dev/Qwen3.5-2B-SoloSpec-MLX

## Resumen

Qwen3.5-2B-SoloSpec-MLX es un adaptador LoRA en formato PEFT (BF16, 24 MiB) desarrollado por oneiron-dev que acelera la inferencia de Qwen/Qwen3.5-2B mediante decodificación especulativa usando el método SoloSpec de NVIDIA, implementado sobre MLX para Apple Silicon. No es un modelo independiente: requiere el modelo base Qwen3.5-2B cuantizado a 4 bits (mlx-community/Qwen3.5-2B-MLX-4bit, revisión fija 93760be4f1f69842a46bc13dbdc0f19e291392a3) y actúa como "drafter" interno en lugar de un segundo modelo completo en memoria.

La innovación principal es que el adaptador se activa únicamente en las filas de borrador (draft) del pase especulativo y se desactiva en las filas de verificación, permitiendo generar y validar tokens en un solo pase de 4 filas sin duplicar pesos. Según el autor, en un Apple M4 Max con decodificación greedy y 4 bits, el rendimiento end-to-end sube de 214,48 a 255,80 tok/s (1,19x) en un panel de 120 prompts, con 0 diferencias en los tokens generados respecto al modelo base sin adaptador.

Es relevante ahora porque demuestra que la decodificación especulativa sin modelo drafter separado es viable en hardware de consumo Apple Silicon, aunque el repositorio incluye su propio runner MLX temporal ante la falta de soporte nativo en mlx-lm, llama.cpp, vLLM y SGLang en la fecha de publicación (22 de diciembre de 2026).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen3.5-2B; decodificacion especulativa SoloSpec |
| Parametros totales | No disponible (adaptador de 24,0 MiB en BF16; el modelo base Qwen3.5-2B no especifica parametros exactos en la informacion) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (el autor indica que no probo contextos largos) |
| Tipos de cuantizacion | Base en 4 bits (mlx-community/Qwen3.5-2B-MLX-4bit); adaptador en BF16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA), libreria MLX |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango bajo en BF16 (24,0 MiB) diseñado para el modelo base Qwen/Qwen3.5-2B. No se trata de un modelo entrenado desde cero, sino de un drafter que se acopla al modelo base para implementar el método SoloSpec de NVIDIA: en cada ronda especulativa de 4 filas, el adaptador se activa en las filas de borrador para predecir los dos tokens siguientes y se desactiva en las filas de verificación, de modo que el modelo base valide los tokens propuestos en el mismo pase. El autor advierte explícitamente que el adaptador no debe fusionarse (merge) en los pesos base, porque las filas del verificador deben ejecutarse con el adaptador desactivado.

No se detallan en la información proporcionada los datos de entrenamiento del adaptador (número de tokens, composición del dataset, uso de RLHF/DPO). El rendimiento se midió en un panel held-out de 120 prompts (80 IFEval, 20 HumanEval, 20 GSM8K) con decodificación greedy, batch 1, hasta 64 tokens nuevos y modo thinking desactivado, en un Apple M4 Max. El pico de memoria MLX del modelo 4-bit más el adaptador fue de 1.660.712.127 bytes.

## Capacidades

- Generación de texto autoregresiva sobre el modelo base Qwen3.5-2B (tareas de instrucciones, código y matemáticas evaluadas en el panel de pruebas).
- Aceleración de inferencia mediante decodificación especulativa SoloSpec con un único conjunto de pesos (sin drafter separado en memoria).
- Preservación exacta de la salida: el autor reporta 0 diferencias en los tokens generados frente al modelo base sin adaptador en los 120 prompts probados.
- Soporte de decodificación greedy en batch 1 (single-user).
- No soporta (según el autor): sampling, múltiples usuarios simultáneos, contextos largos, imágenes ni modo thinking.
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitado a inglés según la model card.

## Casos de uso

- Aceleración de inferencia local en Apple Silicon: desarrolladores que ejecutan Qwen3.5-2B en un Mac con chip M4 Max pueden aplicar el adaptador para obtener ~1,19x de velocidad end-to-end en generación greedy de hasta 64 tokens, sin cargar un segundo modelo drafter en memoria.
- Prototipado de decodificación especulativa sin drafter: equipos de investigación que quieran experimentar con SoloSpec en MLX pueden usar este repositorio como referencia de implementación (incluye runner propio en `engine.py`) antes de que mlx-lm, llama.cpp, vLLM o SGLang incorporen soporte nativo.
- Evaluación de métodos de compresión de memoria: el caso de uso técnico de mantener el pico de memoria MLX en ~1,66 GB con modelo 4-bit más adaptador resulta útil para validar estrategias de despliegue en hardware con VRAM/unified memory limitada.
- Generación de respuestas cortas en asistentes locales: para tareas de instrucciones breves (IFEval) o fragmentos de código (HumanEval) en un único usuario, el adaptador mantiene la calidad del modelo base con menor latencia.
- Benchmarking comparativo de runners MLX: el repositorio incluye `SHA256SUMS` y un runner reproducible, adecuado para comparar el rendimiento de SoloSpec frente a otras técnicas de aceleración en el mismo hardware.
- Integración futura en pipelines de producción: cuando upstream (mlx-lm, vLLM, SGLang) soporte SoloSpec para este layout MLX, el adaptador podrá sustituir al runner temporal en servicios de generación de texto en inglés con decodificación greedy.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados) en Apple M4 Max, MLX, 4 bits, greedy, batch 1, hasta 64 tokens nuevos, panel held-out de 120 prompts (80 IFEval, 20 HumanEval, 20 GSM8K):

| Metrica | Valor |
|---|---|
| Throughput end-to-end (tok/s) | 255,80 |
| Speedup end-to-end vs decodificacion plana | 1,1927x |
| Throughput de decodificacion (tok/s) | 282,67 |
| Speedup de decodificacion vs decodificacion plana | 1,2138x |
| Tokens aceptados medios por ronda | 1,3014 |
| Diferencias de tokens vs modelo base sin adaptador | 0 / 120 |

Referencia del autor: la decodificacion plana (sin adaptador) alcanzó 214,48 tok/s end-to-end. El autor menciona además que Qwen3.5-2B-DSpark-GGUF (otro repositorio suyo para llama.cpp) alcanzó 1,57x, pero en una prueba anterior cronometrada por separado, no head-to-head.

## Requisitos de hardware

- VRAM / memoria unificada: el pico de memoria MLX del modelo base 4-bit más el adaptador fue de 1.660.712.127 bytes (~1,66 GB).
- GPU recomendada: Apple M4 Max (único hardware probado por el autor).
- Compatibilidad con consumer GPU: no se probaron GPUs NVIDIA ni otras Apple Silicon; el autor indica explícitamente que no testeó otros chips.
- Opciones de despliegue: runner MLX propio incluido en el repositorio (`engine.py`); mlx-lm, llama.cpp, vLLM y SGLang no soportan SoloSpec para este layout MLX en la fecha de publicación (22 de diciembre de 2026).
- Latencia y throughput: 255,80 tok/s end-to-end y 282,67 tok/s de decodificación en Apple M4 Max con decodificación greedy.
- Requiere descargar por separado `mlx-community/Qwen3.5-2B-MLX-4bit` en la revisión fija 93760be4f1f69842a46bc13dbdc0f19e291392a3 y verificar `SHA256SUMS`.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3.5-2B-SoloSpec-MLX | Adaptador LoRA (drafter SoloSpec) sobre Qwen3.5-2B | Adaptador 24,0 MiB BF16; base 2B (4 bits) | No disponible | 255,80 tok/s E2E, 1,19x vs plano (M4 Max) | Apache 2.0 | Hugging Face (oneiron-dev) |
| Qwen3.5-2B (base) | Modelo de texto | 2B (segun nombre) | No disponible | 214,48 tok/s E2E (referencia del autor) | Apache 2.0 | Hugging Face (Qwen) |
| Qwen3.5-2B-DSpark-GGUF | Drafter separado para llama.cpp | No disponible | No disponible | 1,57x (prueba separada, no head-to-head) | No disponible | Hugging Face (oneiron-dev) |

No se dispone de datos de otros adaptadores SoloSpec públicos para Qwen3.5-2B en MLX según el autor (22 de diciembre de 2026).

## Limitaciones y advertencias

- Solo funciona con Qwen/Qwen3.5-2B emparejado con mlx-community/Qwen3.5-2B-MLX-4bit en la revisión 93760be4f1f69842a46bc13dbdc0f19e291392a3; no es compatible con otros modelos.
- Nunca debe fusionarse el adaptador en los pesos base: las filas del verificador deben ejecutarse con el adaptador desactivado.
- Solo se probó decodificación greedy, batch 1, un único usuario, hasta 64 tokens nuevos y modo thinking desactivado; no hay datos para sampling, contextos largos, modo thinking ni otros chips Apple Silicon.
- El resultado de "0 diferencias" es una comparación del runner consigo mismo (con y sin adaptador) en 120 prompts; no se comparó con otro programa y no garantiza nada para prompts no probados.
- El repositorio incluye un runner MLX temporal propio; mlx-lm, llama.cpp, vLLM y SGLang no soportan SoloSpec para este layout en la fecha de publicación.
- Idiomas: solo inglés según la model card.
- Licencia Apache 2.0: permite uso comercial, pero el adaptador depende del modelo base Qwen3.5-2B (verificar su licencia y términos).
- Riesgo de alucinación: no evaluado en la información proporcionada; el adaptador no altera la distribución de salida respecto al modelo base en los prompts probados.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Las métricas de rendimiento son declaradas por el autor y no están verificadas (`verified: false` en el model-index).

## Enlaces

- Hugging Face: https://huggingface.co/oneiron-dev/Qwen3.5-2B-SoloSpec-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Modelo base cuantizado MLX 4-bit: https://huggingface.co/mlx-community/Qwen3.5-2B-MLX-4bit
- Metodo SoloSpec (NVIDIA): https://github.com/NVlabs/SoloSpec
- Alternativa GGUF del mismo autor: https://huggingface.co/oneiron-dev/Qwen3.5-2B-DSpark-GGUF
- Metadatos de la release (JSON): https://huggingface.co/oneiron-dev/Qwen3.5-2B-SoloSpec-MLX/resolve/main/oneiron-release.json
