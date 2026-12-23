# oneiron-dev/SmolLM3-3B-SoloSpec-LoRA

## Resumen

SmolLM3-3B-SoloSpec-LoRA es un adaptador LoRA de PEFT publicado por oneiron-dev que actúa como *drafter* para decodificación especulativa de un solo pase sobre el modelo base HuggingFaceTB/SmolLM3-3B. Aplica el método SoloSpec de NVIDIA, en el que el propio modelo base genera borradores con el adaptador activado y verifica esos borradores con el adaptador desactivado dentro de un mismo pase de 16 filas, sin necesidad de cargar un segundo modelo en memoria.

El adaptador pesa 72,0 MiB en F32 y, según las mediciones del autor, eleva el rendimiento de extremo a extremo de 347,51 a 515,03 tok/s (1,48x) y el rendimiento en decodificación de 367,48 a 565,73 tok/s (1,54x) sobre una RTX 4090 alquilada en Salad, con un panel de 581 prompts y decodificación greedy. El pico de VRAM del conjunto (adaptador, pesos base W4A16, cachés KV y cabeza LM en BF16) fue de 7908 MiB.

Es relevante porque demuestra una vía de aceleración de inferencia de bajo coste de memoria (un adaptador de decenas de MiB frente a un modelo drafter completo) para un modelo de 3B, aunque su alcance práctico está muy acotado: un solo usuario, batch 1, greedy, contextos cortos y una GPU concreta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer SmolLM3-3B; método SoloSpec de decodificación especulativa en un solo pase |
| Parametros totales | No disponible para el adaptador (72,0 MiB en F32); el modelo base SmolLM3-3B tiene 3B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el autor solo probó respuestas de hasta 64 tokens nuevos) |
| Tipos de cuantizacion | Pesos base empaquetados en W4A16 en el runner CUDA del autor; adaptador en F32 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT LoRA); incluye runner CUDA temporal en el repositorio |

## Arquitectura y entrenamiento

El adaptador se aplica sobre HuggingFaceTB/SmolLM3-3B en la revisión fcdab600285a1a9288ed2b08a38e2499bb9cca79 y no funciona con otros modelos. SoloSpec es un método de NVIDIA en el que el modelo base actúa como su propio drafter: en un pase de 16 filas, las filas de borrador se ejecutan con el LoRA activado y las de verificación con el LoRA desactivado, usando visibilidad de borrador solo en la raíz. De este modo se evita mantener un segundo modelo drafter en memoria.

No se detallan en la información disponible los datos de entrenamiento del adaptador (número de tokens, composición del dataset, uso de RLHF o DPO) ni innovaciones adicionales más allá del propio esquema SoloSpec. El adaptador no debe fusionarse nunca con los pesos base, ya que las filas de verificación deben ejecutarse con el adaptador desactivado.

## Capacidades

- Generación de texto en inglés sobre SmolLM3-3B, con decodificación greedy y respuestas de hasta 64 tokens nuevos en las pruebas realizadas.
- Aceleración de inferencia mediante decodificación especulativa en un solo pase (SoloSpec), sin cargar un modelo drafter adicional.
- Verificación exacta: en las 581 pruebas, los tokens emitidos coincidieron con la ruta de decodificación simple del propio runner (0 diferencias locales, brecha máxima de 0,0 nats, peor rango 1).
- No soporta muestreo no greedy, modo thinking, contextos largos ni múltiples usuarios simultáneos según las limitaciones declaradas por el autor.
- No se declaran capacidades de tool calling, agentes, visión, audio ni multilingüismo más allá del inglés.

## Casos de uso

- Aceleración de inferencia en un servidor con RTX 4090 para un único usuario: el adaptador reduce el tiempo de generación de 347,51 a 515,03 tok/s en decodificación greedy, útil en entornos de desarrollo o prototipado donde se prioriza la latencia por token.
- Evaluación de técnicas de decodificación especulativa: el repositorio incluye un runner CUDA temporal que permite reproducir el esquema SoloSpec y medir su efecto sobre SmolLM3-3B sin integrar un drafter separado.
- Investigación sobre adaptadores LoRA como drafters: el caso sirve como referencia para estudiar cómo un adaptador de 72,0 MiB puede sustituir a un modelo drafter completo en un esquema especulativo.
- Pruebas de regresión de exactitud en decodificación: el panel de 581 prompts (541 IFEval, 20 HumanEval, 20 GSM8K) permite comprobar que la aceleración no altera los tokens emitidos respecto a la ruta simple del runner.
- Benchmark de rendimiento en GPUs de consumo: sirve para validar el rendimiento de SmolLM3-3B en W4A16 sobre una RTX 4090 con un pico de VRAM de 7908 MiB.
- Integración futura en motores de inferencia: cuando llama.cpp, vLLM, SGLang o mlx-lm incorporen SoloSpec para SmolLM3-3B, el adaptador podrá emplearse como drafter en esos motores, aunque en la fecha de publicación no había soporte.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en decodificación especulativa, un solo usuario, greedy, sobre una RTX 4090 alquilada en Salad (CPU host AMD Ryzen 7 9700X, 16 CPUs), panel de 581 prompts retenidos (541 IFEval, 20 HumanEval, 20 GSM8K), hasta 64 tokens nuevos:

| Metrica | Valor | Referencia |
|---|---|---|
| Throughput extremo a extremo | 515,03 tok/s | 347,51 tok/s sin adaptador (1,4821x) |
| Throughput en decodificacion | 565,73 tok/s | 367,48 tok/s sin adaptador (1,5395x) |
| Tokens aceptados medios por ronda | 1,731 | No disponible |
| Pico de VRAM | 7908 MiB | Tarjeta de 24 GiB |
| Diferencias locales | 0 de 581 | Brecha maxima 0,0 nats, peor rango 1 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible; los datos anteriores miden rendimiento y exactitud del runner, no capacidad del modelo.

## Requisitos de hardware

- VRAM estimada: 7908 MiB de pico para el conjunto completo (adaptador F32 de 72,0 MiB, pesos base empaquetados W4A16, cachés KV y cabeza LM en BF16) en una tarjeta de 24 GiB.
- GPU recomendada: NVIDIA GeForce RTX 4090; el autor solo probó esa GPU y advierte de que no ha validado otras.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GiB); no se han probado otras GPU de consumo.
- Opciones de despliegue: el repositorio incluye un runner CUDA temporal para RTX 4090; llama.cpp, vLLM, SGLang y mlx-lm no soportaban SoloSpec para SmolLM3-3B en la fecha de publicación (23 de diciembre de 2026).
- Latencia y throughput: 515,03 tok/s extremo a extremo y 565,73 tok/s en decodificación con batch 1 y greedy; no se han medido otros regímenes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SmolLM3-3B-SoloSpec-LoRA (adaptador) | 72,0 MiB en F32 sobre base de 3B | No disponible | 515,03 tok/s E2E en RTX 4090 (greedy, 64 tokens) | Apache 2.0 | Hugging Face, runner CUDA temporal |
| SmolLM3-3B (base sin adaptador) | 3B | No disponible | 347,51 tok/s E2E en RTX 4090 (greedy, 64 tokens) | Apache 2.0 | Hugging Face |
| Drafter completo (modelo separado) | No disponible | No disponible | No disponible | No disponible | No disponible |

No se encontró otro adaptador LoRA público de SoloSpec para HuggingFaceTB/SmolLM3-3B en Hugging Face en la fecha de publicación, según el autor.

## Limitaciones y advertencias

- Solo está validado para un único usuario, batch 1, decodificación greedy, modo thinking desactivado y respuestas de hasta 64 tokens nuevos.
- No se probaron muestreo no greedy, contextos largos, modo thinking ni otras GPU distintas de la RTX 4090.
- El adaptador está vinculado a la revisión fcdab600285a1a9288ed2b08a38e2499bb9cca79 de HuggingFaceTB/SmolLM3-3B y no funciona con otros modelos; no debe fusionarse con los pesos base.
- Las mediciones se realizaron con el runner propio del autor frente a su propia ruta W4A16 simple, no frente a BF16 ni cuBLAS; los resultados no son verificados.
- La exactitud declarada (0 diferencias) solo cubre los 581 prompts probados y no garantiza el comportamiento en otros prompts.
- No hay soporte en llama.cpp, vLLM, SGLang ni mlx-lm en la fecha de publicación; el runner CUDA incluido es temporal.
- El modelo base y el adaptador solo declaran inglés; no se han documentado sesgos específicos.
- Riesgo de alucinación: no evaluado en la información disponible; al ser un adaptador de aceleración, no altera la calidad del modelo base en los casos probados, pero tampoco la mejora.
- Licencia Apache 2.0, sin restricciones comerciales adicionales declaradas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oneiron-dev/SmolLM3-3B-SoloSpec-LoRA
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
- Metadatos de la release en JSON: https://huggingface.co/oneiron-dev/SmolLM3-3B-SoloSpec-LoRA/resolve/main/oneiron-release.json
- Repositorio de NVIDIA SoloSpec: https://github.com/NVlabs/SoloSpec
