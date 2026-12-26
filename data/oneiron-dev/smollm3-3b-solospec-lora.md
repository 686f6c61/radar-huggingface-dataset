# oneiron-dev/SmolLM3-3B-SoloSpec-LoRA

## Resumen

SmolLM3-3B-SoloSpec-LoRA es un adaptador LoRA de PEFT publicado por oneiron-dev que convierte a SmolLM3-3B en su propio modelo borrador (*drafter*) para decodificación especulativa de un solo modelo mediante el método SoloSpec de NVIDIA. No requiere cargar un segundo modelo en memoria: el adaptador, de 72,0 MiB en F32, se activa para generar borradores y se desactiva para verificar los tokens ya generados dentro de la misma pasada.

Según las mediciones declaradas por el autor, en una única RTX 4090 alquilada (Salad, CPU AMD Ryzen 7 9700X) y con decodificación greedy en W4A16 sobre 581 prompts (541 de IFEval, 20 de HumanEval y 20 de GSM8K), el modelo pasa de 347,51 a 515,03 tok/s de extremo a extremo (1,48x) y de 367,48 a 565,73 tok/s en fase de decodificación (1,54x), con un pico de 7908 MiB de VRAM y cero diferencias locales respecto a la ruta sin adaptador.

Es relevante ahora porque demuestra una mejora de velocidad sustancial sobre un modelo de 3B sin añadir memoria ni cambiar los pesos base, algo útil para despliegues de baja latencia en GPU de consumo. Su alcance es experimental: solo funciona con una revisión concreta de SmolLM3-3B, requiere un runner CUDA propio porque llama.cpp, vLLM, SGLang y mlx-lm no soportan SoloSpec para este modelo, y no se han probado sampling, contextos largos ni modo thinking.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre SmolLM3-3B; el base es un transformer decoder-only con modo thinking opcional, aquí usado como drafter y verificador en una sola pasada SoloSpec |
| Parámetros totales | No disponibles para el adaptador; el modelo base SmolLM3-3B tiene 3B |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información del adaptador; medido solo con respuestas de hasta 64 tokens nuevos |
| Tipos de cuantización | Pesos base empaquetados W4A16; adaptador en F32 (72,0 MiB); cabecera LM densa en BF16 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (biblioteca peft), más un runner CUDA temporal incluido en el repo; tamaño del repositorio 0,1 GB |

## Arquitectura y entrenamiento

El adaptador aplica el método SoloSpec de NVIDIA sobre SmolLM3-3B: el modelo base genera tokens candidatos con el LoRA activado y luego verifica los tokens previos con el LoRA desactivado dentro de una pasada de 16 filas, usando visibilidad de borrador solo desde la raíz (*root-only draft visibility*). Así se evita instanciar un segundo modelo de borrador y el sobrecoste de memoria se limita al adaptador de 72,0 MiB.

El adaptador está vinculado a la revisión fcdab600285a1a9288ed2b08a38e2499bb9cca79 de HuggingFaceTB/SmolLM3-3B y no debe fusionarse en los pesos base, ya que las filas de verificación deben ejecutarse con el adaptador desactivado. No se han publicado en la información disponible datos sobre el dataset de entrenamiento del LoRA, el número de tokens usados, ni si hubo RLHF, DPO u otras etapas de ajuste.

## Capacidades

- Generación de texto en inglés con el modelo base SmolLM3-3B, acelerada por decodificación especulativa de un solo modelo.
- Decodificación especulativa integrada: el propio modelo actúa como drafter y verificador sin cargar un segundo modelo.
- Aceptación media de 1,731 tokens por ronda, según la medición del autor en greedy.
- Compatibilidad con tareas de instrucciones, código y matemáticas evaluadas en el panel (IFEval, HumanEval, GSM8K).
- Soporte del modelo base para tool calling y razonamiento multi-paso (capacidades de SmolLM3-3B), aunque no verificadas en esta configuración SoloSpec.
- No soporta en la configuración medida: sampling no greedy, múltiples usuarios simultáneos, contextos largos ni modo thinking.

## Casos de uso

- Servicio de generación de texto en tiempo real en GPU de consumo: con 515 tok/s de extremo a extremo en una RTX 4090 y respuestas de hasta 64 tokens, es adecuado para asistentes interactivos de un solo usuario donde la latencia perceptible importa.
- Evaluación en CI de modelos de 3B: el runner y el adaptador permiten reproducir el benchmark de 581 prompts (IFEval, HumanEval, GSM8K) para medir regresiones de velocidad tras cambios en kernels o cuantización.
- Investigación en decodificación especulativa: sirve como referencia reproducible para estudiar la relación entre longitud media de aceptación (1,731 tokens) y ganancia de throughput en un modelo 3B.
- Prototipado de agentes ligeros de un solo hilo: tareas de generación de código o razonamiento en lotes de uno, aprovechando la aceleración sin añadir VRAM de un segundo modelo.
- Despliegue en nodos de cómputo alquilados (como el host Salad usado en las pruebas): el pico de 7908 MiB permite ejecutar el modelo en GPUs de 24 GiB junto con otras cargas.
- Validación de fidelidad de la decodificación especulativa: la comparación con 0 diferencias locales y un máximo de 0,0 nats permite comprobar que acelerar no altera los tokens emitidos en modo greedy.
- Benchmarking de cuantización W4A16: el runner cuantizado en 4 bits sirve para medir el impacto de la cuantización en velocidad y fidelidad de salida frente a BF16.

## Benchmarks y rendimiento

| Métrica | Valor | Contexto |
|---|---|---|
| Throughput extremo a extremo (tok/s) | 515,03 | SoloSpec activo, greedy W4A16, RTX 4090 |
| Throughput extremo a extremo sin SoloSpec (tok/s) | 347,51 | Decodificación plana, misma configuración |
| Speedup extremo a extremo | 1,4821x | Incluye prefill, hasta 64 tokens nuevos |
| Throughput de decodificación (tok/s) | 565,73 | SoloSpec activo |
| Throughput de decodificación sin SoloSpec (tok/s) | 367,48 | Decodificación plana |
| Speedup de decodificación | 1,5395x | Medido en la fase de decode |
| Tokens aceptados medios por ronda | 1,731 | Longitud media de aceptación |
| VRAM pico | 7908 MiB | Pesos W4A16, KV caches, cabecera LM BF16 y runner |
| Diferencias locales vs. ruta plana | 0/581 | Máxima diferencia 0,0 nats, peor rango 1 |

Las mediciones se hicieron en un host Salad de nivel bajo con NVIDIA GeForce RTX 4090 y CPU AMD Ryzen 7 9700X (16 CPUs), con un único usuario, batch 1, decodificación greedy y hasta 64 tokens nuevos. El autor no compara estos resultados con BF16 ni con cuBLAS.

## Requisitos de hardware

- VRAM estimada: 7908 MiB en el pico de la configuración medida (pesos base W4A16, KV caches, cabecera LM BF16, adaptador F32 de 72,0 MiB y runner).
- GPU recomendada: NVIDIA GeForce RTX 4090 es la única probada; el autor advierte de que no se ha validado en otras GPUs.
- GPU de consumo: sí cabe en una RTX 4090 de 24 GiB; los requisitos en GPUs con menos VRAM no están disponibles.
- Opciones de despliegue: el repositorio incluye un runner CUDA temporal para RTX 4090, ya que llama.cpp, vLLM, SGLang y mlx-lm no incluyen SoloSpec para SmolLM3-3B a fecha de 23 de diciembre de 2026.
- Latencia y throughput: 347,51 tok/s sin SoloSpec y 515,03 tok/s con SoloSpec de extremo a extremo (single-user, greedy, hasta 64 tokens).
- Precisión: el adaptador no debe fusionarse en los pesos base; las filas de verificación requieren el LoRA desactivado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SmolLM3-3B-SoloSpec-LoRA (este adaptador) | Adaptador LoRA sobre base de 3B | No disponible en el adaptador | 515,03 tok/s E2E en RTX 4090, 1,48x | Apache 2.0 | Hugging Face, runner CUDA propio |
| HuggingFaceTB/SmolLM3-3B (base sin adaptador) | 3B | No disponible en la información proporcionada | 347,51 tok/s E2E en la misma prueba | Apache 2.0 | Hugging Face, soporte amplio de frameworks |
| Adaptadores SoloSpec públicos alternativos para SmolLM3-3B | No disponibles | No disponible | No disponible | No disponible | El autor no encontró ninguno en Hugging Face a 23 de diciembre de 2026 |

No se han encontrado otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo funciona con HuggingFaceTB/SmolLM3-3B en la revisión fcdab600285a1a9288ed2b08a38e2499bb9cca79; no es compatible con otros modelos.
- No debe fusionarse en los pesos base, porque las filas de verificación deben ejecutarse con el adaptador desactivado.
- Medido únicamente con un usuario, batch 1, decodificación greedy y respuestas de hasta 64 tokens; no hay datos de sampling, contextos largos ni modo thinking.
- Solo validado en RTX 4090; el comportamiento en otras GPU es desconocido.
- La garantía de 0 diferencias se refiere exclusivamente a los 581 prompts reemplazados y frente al propio runner del autor, no a BF16, cuBLAS ni otros programas.
- Los resultados de throughput son declarados por el autor y no han sido verificados de forma independiente (verified: false en la model-index).
- Los frameworks de inferencia habituales no soportan SoloSpec para este modelo; el runner CUDA incluido es temporal.
- Uso comercial permitido por la licencia Apache 2.0, pero el adaptador depende de un runner experimental y solo soporta inglés.
- El método SoloSpec proviene de NVIDIA (NVlabs); el adaptador no documenta métricas de calidad como perplejidad o exactitud de tareas, solo velocidad y fidelidad de tokens.

## Enlaces

- Hugging Face: https://huggingface.co/oneiron-dev/SmolLM3-3B-SoloSpec-LoRA
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
- Repositorio de SoloSpec (NVIDIA): https://github.com/NVlabs/SoloSpec
- Metadatos de la release en JSON: https://huggingface.co/oneiron-dev/SmolLM3-3B-SoloSpec-LoRA/resolve/main/oneiron-release.json
