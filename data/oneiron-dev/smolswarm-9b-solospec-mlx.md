# oneiron-dev/SmolSwarm-9B-SoloSpec-MLX

## Resumen

SmolSwarm-9B-SoloSpec-MLX es un adaptador LoRA (PEFT) en formato safetensors que implementa decodificación especulativa del método SoloSpec de NVIDIA sobre el modelo base HuggingFaceSwarms/SmolSwarm-9B (familia Qwen3.5). Lo desarrolla el usuario oneiron-dev y su propósito es acelerar la inferencia en Apple Silicon (concretamente Apple M4 Max) sin necesidad de cargar un segundo modelo draft en memoria: el propio adaptador actúa como drafter y se desactiva en las filas de verificación dentro de un mismo pase.

El adaptador pesa 64,0 MiB en BF16 y se aplica sobre el modelo base cuantizado a 4 bits en MLX. Según el autor, logra un 1,17x de speedup end-to-end (de 70,44 a 82,62 tok/s) y 1,21x en fase de decode (96,97 tok/s) sobre un panel de 120 prompts, con cero diferencias en los tokens generados respecto a la decodificación plana. Es relevante porque demuestra una vía de aceleración de bajo coste de memoria (0 bytes extra de pesos) para modelos de 9B en hardware de consumo Apple, aunque con un alcance muy restringido: un solo usuario, decodificación greedy, contextos cortos y un runner propio incluido en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen3.5; decodificación especulativa SoloSpec |
| Parametros totales | No disponible para el adaptador (64,0 MiB en BF16); modelo base de 9B |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (el autor solo probó respuestas de hasta 64 tokens nuevos) |
| Tipos de cuantizacion | Modelo base en 4 bits (MLX); adaptador en BF16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA), librería MLX |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango bajo (PEFT) que se acopla al modelo base HuggingFaceSwarms/SmolSwarm-9B en la revisión 55ca9d12254c77e106da4db89efb69212258b451. Implementa SoloSpec, un método de decodificación especulativa de NVIDIA en el que el propio adaptador predice los dos tokens siguientes cuando está activado (filas draft) y se desactiva para verificar predicciones anteriores (filas verifier) dentro de un mismo pase de 4 filas. Esto evita mantener un modelo draft separado en memoria: el adaptador añade 0 bytes de pesos extra más allá de sus 64,0 MiB.

No se dispone de información sobre el dataset de entrenamiento del adaptador, el número de tokens, ni si se empleó RLHF o DPO. El autor advierte explícitamente que el adaptador no debe fusionarse (merge) con los pesos base, porque las filas de verificación deben ejecutarse con el adaptador desactivado. El repositorio incluye un runner propio en MLX para Apple M4 Max, ya que mlx-lm, llama.cpp, vLLM y SGLang no soportaban SoloSpec para este layout en la fecha de publicación (23 de diciembre de 2026).

## Capacidades

- Aceleración de inferencia mediante decodificación especulativa SoloSpec sobre el modelo base SmolSwarm-9B.
- Generación de texto en inglés heredada del modelo base (Qwen3.5).
- Predicción de tokens draft (2 tokens por ronda) con aceptación media de 1,3479 tokens por ronda.
- Verificación en el mismo pase con el adaptador desactivado, garantizando equivalencia de tokens con la decodificación plana en el panel probado.
- Compatibilidad con decodificación greedy en modo batch-1 (un solo usuario).
- No soporta: sampling, múltiples usuarios concurrentes, contextos largos, modo thinking, visión ni hardware distinto de Apple M4 Max según las pruebas del autor.

## Casos de uso

- Aceleración de inferencia local en Apple Silicon: el adaptador permite reducir la latencia de generación en un Mac con M4 Max sin cargar un segundo modelo draft, manteniendo el consumo de memoria en torno a 5,8 GB (5.811.565.230 bytes medidos en MLX).
- Prototipado de decodificación especulativa: sirve como referencia reproducible para investigadores que quieran evaluar SoloSpec en MLX antes de que llegue el soporte upstream a mlx-lm o llama.cpp.
- Generación de respuestas cortas en herramientas de línea de comandos: con respuestas de hasta 64 tokens nuevos y decodificación greedy, es adecuado para asistentes locales de autocompletado o resúmenes breves en un portátil Apple.
- Evaluación comparativa de métodos de aceleración: el repositorio incluye un panel de 120 prompts (80 IFEval, 20 HumanEval, 20 GSM8K) que permite medir speedup frente a decodificación plana en condiciones controladas.
- Integración en pipelines de CI para benchmarking de hardware: el runner `engine.py` y el archivo `oneiron-release.json` facilitan la automatización de pruebas de throughput en máquinas Apple.
- Base para adaptar SoloSpec a otros modelos Qwen3.5: el enfoque de LoRA draft-only con verificación en el mismo pase es transferible a otros modelos de la misma familia si se dispone de un runner compatible.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados) en Apple M4 Max, MLX, 4 bits, decodificación greedy, un solo usuario, hasta 64 tokens nuevos, panel de 120 prompts (80 IFEval, 20 HumanEval, 20 GSM8K):

| Metrica | Valor |
|---|---|
| Throughput end-to-end (tok/s) | 82,62 |
| Speedup end-to-end vs decodificación plana | 1,1729x |
| Throughput de decode (tok/s) | 96,97 |
| Speedup de decode vs decodificación plana | 1,212x |
| Tokens aceptados medios por ronda | 1,3479 |
| Throughput end-to-end sin adaptador (tok/s) | 70,44 |
| Diferencias en tokens generados | 0/120 |
| Memoria MLX pico (base 4-bit + adaptador) | 5.811.565.230 bytes |

El autor indica además que, en una prueba separada de 581 prompts en una RTX 4090 con CUDA, el adaptador SmolSwarm-9B-SoloSpec-LoRA alcanzó 1,5637x, aunque no es una comparación directa con la prueba en Apple Silicon.

## Requisitos de hardware

- VRAM/memoria unificada: aproximadamente 5,8 GB en MLX para el modelo base en 4 bits más el adaptador BF16 de 64,0 MiB (medido por el autor).
- GPU recomendadas: Apple M4 Max (único hardware probado por el autor). No se han publicado pruebas en otras GPU.
- Cabe en GPU de consumo: sí, en Apple Silicon con memoria unificada suficiente; no hay datos para GPU NVIDIA o AMD en este repositorio concreto.
- Opciones de despliegue: runner propio en MLX incluido en el repositorio (`engine.py`). mlx-lm, llama.cpp, vLLM, TGI y SGLang no soportan SoloSpec para este layout a fecha de publicación.
- Latencia y throughput: 82,62 tok/s end-to-end y 96,97 tok/s en decode en Apple M4 Max, batch-1, greedy, hasta 64 tokens nuevos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SmolSwarm-9B-SoloSpec-MLX | Adaptador LoRA sobre base 9B | No disponible | Decodificación especulativa SoloSpec en MLX | Apache 2.0 | Hugging Face (oneiron-dev) |
| SmolSwarm-9B-SoloSpec-LoRA | Adaptador LoRA sobre base 9B | No disponible | Decodificación especulativa SoloSpec en CUDA | Apache 2.0 | Hugging Face (oneiron-dev) |
| SmolSwarm-9B (base) | 9B | No disponible | Transformer Qwen3.5 sin aceleración | Apache 2.0 | Hugging Face (HuggingFaceSwarms) |

No se dispone de datos de benchmarks comparativos frente a otros métodos de decodificación especulativa (EAGLE, Medusa, draft models separados) en la información proporcionada.

## Limitaciones y advertencias

- Solo se ha probado en Apple M4 Max con MLX; no hay datos para otros chips Apple ni para GPU NVIDIA/AMD en este repositorio.
- Restringido a un solo usuario (batch-1), decodificación greedy y respuestas de hasta 64 tokens nuevos; no se probó sampling, contextos largos ni modo thinking.
- No debe fusionarse con los pesos base: las filas de verificación requieren el adaptador desactivado.
- Vinculado a una revisión concreta del modelo base (55ca9d12254c77e106da4db89efb69212258b451); no funciona con otras revisiones.
- El runner incluido es temporal hasta que mlx-lm, llama.cpp, vLLM o SGLang soporten SoloSpec para este layout.
- La equivalencia de tokens (0/120 diferencias) solo se verificó comparando el runner con el adaptador frente al mismo runner sin él, no frente a otro programa.
- No soporta visión, audio, ni capacidades multimodales; el idioma es únicamente inglés.
- Licencia Apache 2.0 permite uso comercial, pero el método SoloSpec es de NVIDIA y conviene revisar sus términos si se redistribuye.

## Enlaces

- Hugging Face: https://huggingface.co/oneiron-dev/SmolSwarm-9B-SoloSpec-MLX
- Modelo base: https://huggingface.co/HuggingFaceSwarms/SmolSwarm-9B
- Adaptador para CUDA (RTX 4090): https://huggingface.co/oneiron-dev/SmolSwarm-9B-SoloSpec-LoRA
- Repositorio de SoloSpec (NVIDIA): https://github.com/NVlabs/SoloSpec
- Metadatos de la release: https://huggingface.co/oneiron-dev/SmolSwarm-9B-SoloSpec-MLX/resolve/main/oneiron-release.json
