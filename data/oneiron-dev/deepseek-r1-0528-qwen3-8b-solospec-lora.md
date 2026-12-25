# oneiron-dev/DeepSeek-R1-0528-Qwen3-8B-SoloSpec-LoRA

## Resumen

DeepSeek-R1-0528-Qwen3-8B-SoloSpec-LoRA es un adaptador LoRA (PEFT) desarrollado por oneiron-dev que acelera la inferencia de DeepSeek-R1-0528-Qwen3-8B mediante decodificación especulativa con SoloSpec, la técnica de NVIDIA que reutiliza el propio modelo base como drafter sin cargar un segundo modelo en memoria. El adaptador se activa únicamente para las filas de borrador (draft) y se desactiva en las filas de verificación dentro de una misma pasada de 16 filas con visibilidad root-only del borrador.

El resultado medido en una RTX 4090 alquilada (Salad low tier) es un incremento de velocidad de 1,703x de extremo a extremo (326,65 frente a 191,80 tok/s) y 1,788x en la fase de decode (360,31 frente a 201,52 tok/s), con 1,9556 tokens aceptados por ronda de media y 0 diferencias en 581 prompts. El adaptador pesa 234,0 MiB en F32 y el pico de VRAM del runner completo (pesos base W4A16 empaquetados, KV caches y cabecera certificada) es de 16800 MiB sobre una tarjeta de 24 GiB.

Es relevante ahora porque SoloSpec aún no está soportado por llama.cpp, vLLM, SGLang ni mlx-lm para este modelo, por lo que el repositorio incluye un runner CUDA temporal para RTX 4090. El adaptador y los pesos base están bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA PEFT sobre DeepSeek-R1-0528-Qwen3-8B (modelo base transformer, Qwen3-8B) |
| Parametros totales | No disponible para el adaptador (peso de archivo 234,0 MiB en F32); deepseek-ai/DeepSeek-R1-0528-Qwen3-8B revisión 6e8885a6ff5c1dc5201574c8fd700323f23c25fa |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Probado con respuestas de hasta 64 tokens nuevos; no se probaron contextos largos |
| Tipos de cuantizacion | Base en W4A16 empaquetado; adaptador F32 (234,0 MiB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (PEFT LoRA), incluye runner CUDA en Python (infer.py) y solospec_config.json |

## Arquitectura y entrenamiento

El adaptador se aplica a todas las capas QKVO con rango r=64, la mitad del tamaño de la v1, y se combina con la técnica de árbol P=(1,2) y visibilidad root-only del borrador. En la pasada de 16 filas con SoloSpec, las filas de borrador se ejecutan con el adaptador activado y las filas de verificación con el adaptador desactivado, de modo que el propio modelo base actúa como drafter y verificador en el mismo ciclo sin la sobrecarga de cargar un segundo modelo. Es imprescindible no fusionar el adaptador (merge) en los pesos base, porque las filas de verificación deben ejecutarse sin él.

No hay información disponible sobre datos de entrenamiento del adaptador, número de tokens, composición del dataset, ni si se empleó RLHF o DPO. El modelo base DeepSeek-R1-0528-Qwen3-8B proviene de DeepSeek; el adaptador es obra de oneiron-dev. Las mediciones se realizaron en modo greedy, sin thinking, single-user, batch-1 y con respuestas de hasta 64 tokens nuevos, sobre una RTX 4090 alquilada en Salad low tier (CPU host AMD Ryzen 7 7800X3D, 16 CPUs). La v2 incrementó el speedup de extremo a extremo en un 2,71% sobre la v1 (de 1,6581x a 1,7030x).

## Capacidades

- Aceleración de la generación de texto del modelo base DeepSeek-R1-0528-Qwen3-8B mediante decodificación especulativa SoloSpec, manteniendo salidas idénticas al camino greedy del propio runner W4A16 (0 diferencias en 581 prompts, máxima diferencia 0,0 nats, peor rango 1).
- No es un modelo generativo autónomo: actúa como adaptador drafter que debe acompañar al modelo base en el runner CUDA incluido.
- Solo modo greedy (no soporta muestreo no greedy según las advertencias del autor).
- Sin soporte confirmado de tool calling ni function calling en la documentación.
- Sin soporte confirmado de agentes ni razonamiento multi-paso específico del adaptador.
- Capacidades multilingües limitadas al inglés (etiqueta language: en).
- No soporta thinking mode en los tests realizados (thinking off).
- Ventana de prueba limitada a respuestas de hasta 64 tokens nuevos; no se probaron contextos largos.
- Uso single-user, batch-1.

## Casos de uso

- Aceleración de inferencia de un solo usuario en RTX 4090: el adaptador reduce la latencia de extremo a extremo de 191,80 a 326,65 tok/s (1,703x) en el runner CUDA incluido, útil para prototipado interactivo o demostraciones en local.
- Prototipado de decodificación especulativa en investigación: sirve como referencia para evaluar la técnica SoloSpec con un único modelo base y sin cargar drafter adicional, útil en líneas de investigación sobre eficiencia en inferencia.
- Benchmarking de técnicas de compresión y decodificación: el repositorio incluye el runner CUDA, panel de 581 prompts (541 IFEval, 20 HumanEval, 20 GSM8K) y números de partida para reproducir experimentos sobre RTX 4090.
- Evaluación de IFEval y tareas de seguimiento de instrucciones: el panel mayoritario (541 de 581 prompts) son de IFEval, lo que permite comparar la calidad de salida con el camino greedy simple.
- Comparación frente a cuantizaciones y backends: útil para contrastar el rendimiento con llama.cpp, vLLM o SGLang cuando se incorpore el soporte upstream de SoloSpec.
- Validación de fidelidad de salidas: los 0 diferencias frente al camino W4A16 del runner ofrecen una referencia para verificar que la aceleración no introduce cambios en los tokens emitidos.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (single user, greedy, respuestas de hasta 64 tokens nuevos, RTX 4090 alquilada en Salad low tier, CUDA W4A16). No verificado.

| Metrica | Valor |
|---|---|
| Throughput de extremo a extremo (tok/s) | 326,65 |
| Speedup de extremo a extremo frente a decodificacion plana | 1,703x |
| Throughput de decode (tok/s) | 360,31 |
| Speedup de decode frente a decodificacion plana | 1,788x |
| Tokens aceptados por ronda (accept_len medio) | 1,9556 |

Datos de referencia de la model card (no presentes en el model-index): decodificación plana de extremo a extremo a 191,80 tok/s y de decode a 201,52 tok/s; panel de 581 prompts held-out (541 IFEval, 20 HumanEval, 20 GSM8K); 0/581 diferencias frente al camino plano del runner W4A16; pico de VRAM 16800 MiB.

Nota: los resultados comparan al runner con el adaptador frente al mismo runner sin adaptador (W4A16), no frente a BF16 ni cuBLAS.

## Requisitos de hardware

- VRAM estimada de pico: 16800 MiB en RTX 4090 para el runner completo (pesos base W4A16 empaquetados, KV caches, cabecera certificada y adaptador F32 de 234,0 MiB).
- GPU recomendada y probada: NVIDIA GeForce RTX 4090 (24 GiB), en host Salad low tier con CPU AMD Ryzen 7 7800X3D.
- Otras GPU: no probadas; la model card desaconseja su uso fuera de RTX 4090.
- Cabida en consumer GPU: sí, la RTX 4090 es una GPU consumer y es la única plataforma validada.
- Opciones de despliegue: el repositorio incluye un runner CUDA temporal (infer.py, solospec_config.json, SHA256SUMS). llama.cpp, vLLM, SGLang y mlx-lm no soportan one-pass SoloSpec para este modelo a 23 de diciembre de 2026.
- Rendimiento observado: 326,65 tok/s de extremo a extremo y 360,31 tok/s en decode (greedy, single user, hasta 64 tokens), frente a 191,80 y 201,52 tok/s del camino plano.
- No hay datos de latencia de primer token ni de throughput multi-usuario.

## Comparativa con modelos similares

No disponible. No hay información en la documentación sobre modelos comparables con implementaciones SoloSpec para este tamaño, ni resultados de otros drafters (Medusa, EAGLE, n-gram) sobre DeepSeek-R1-0528-Qwen3-8B que permitan una comparativa directa.

## Limitaciones y advertencias

- Solo funciona con deepseek-ai/DeepSeek-R1-0528-Qwen3-8B en la revisión 6e8885a6ff5c1dc5201574c8fd700323f23c25fa; no funciona con otros modelos.
- Nunca fusionar el adaptador en los pesos base: las filas de verificación deben ejecutarse con el adaptador desactivado.
- Solo medido en modo greedy, single-user, batch-1, thinking off, respuestas hasta 64 tokens nuevos y en RTX 4090; sampling, contextos largos, thinking mode y otras GPU no han sido probados.
- Sin soporte en llama.cpp, vLLM, SGLang ni mlx-lm a la fecha indicada; depende del runner CUDA temporal incluido.
- Idiomas: solo inglés.
- Sesgos y riesgo de alucinación: no se han publicado análisis para este adaptador; hereda los del modelo base DeepSeek-R1-0528-Qwen3-8B, no documentados en esta ficha.
- Licencia Apache 2.0 para el adaptador; los pesos base tienen su propia licencia que debe comprobarse en el repositorio de deepseek-ai.
- Las métricas del autor no están verificadas (verified: false) y comparan el runner contra su propio camino W4A16, no contra BF16 ni cuBLAS.
- Descargas bajas (50) y fecha de creación muy reciente (22 de diciembre de 2026), sin validación comunitaria documentada.

## Enlaces

- Hugging Face: https://huggingface.co/oneiron-dev/DeepSeek-R1-0528-Qwen3-8B-SoloSpec-LoRA
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-0528-Qwen3-8B
- SoloSpec (NVIDIA): https://github.com/NVlabs/SoloSpec
- Datos de release: https://huggingface.co/oneiron-dev/DeepSeek-R1-0528-Qwen3-8B-SoloSpec-LoRA/resolve/main/oneiron-release.json
