# oneiron-dev/Qwen3-8B-SoloSpec-MLX

## Resumen

Qwen3-8B-SoloSpec-MLX es un adaptador LoRA de tipo drafter publicado por oneiron-dev para acelerar la decodificación especulativa del modelo base Qwen/Qwen3-8B en Apple Silicon mediante MLX. Implementa la técnica SoloSpec de NVIDIA, en la que el propio modelo de 8B en cuantización 4-bit actúa como borrador y verificador en una sola pasada: el adaptador se activa en las filas de borrador y se desactiva en las de verificación, sin necesidad de cargar un segundo modelo en memoria.

El adaptador ocupa 234,0 MiB en BF16 y no añade bytes de pesos adicionales al modelo base. Según el autor, sobre un Apple M4 Max con decodificación greedy, batch 1 y respuestas de hasta 64 tokens, eleva el rendimiento de extremo a extremo de 79,21 a 92,26 tok/s (1,16x) y la velocidad de decodificación a 110,63 tok/s (1,205x), con una longitud media aceptada de 1,4276 tokens por ronda y cero diferencias en los tokens generados frente al decodificador sin adaptador en las 120 prompts de prueba.

Su relevancia es acotada pero concreta: demuestra que la decodificación especulativa sin modelo borrador separado es viable en MLX con un adaptador de bajo rango, aunque en el momento de la publicación ninguna librería estándar (mlx-lm, llama.cpp, vLLM, SGLang) soporta SoloSpec para esta configuración, por lo que el repositorio incluye un runner propio para Apple M4 Max.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) de tipo drafter sobre Qwen/Qwen3-8B en MLX; técnica SoloSpec de NVIDIA |
| Parametros totales | No disponible (adaptador de 234,0 MiB en BF16; el modelo base Qwen3-8B tiene 8B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (el autor indica que no se probaron contextos largos) |
| Tipos de cuantizacion | Modelo base en 4-bit (mlx-community/Qwen3-8B-4bit, revisión 545dc4251c05440727734bcd94334791f6ab0192); adaptador en BF16 |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el modelo base MLX 4-bit por separado |

## Arquitectura y entrenamiento

El adaptador es un LoRA de bajo rango entrenado para actuar como drafter dentro del esquema SoloSpec. En lugar de mantener un modelo borrador independiente, SoloSpec reutiliza el modelo objetivo: en una pasada de cuatro filas, el adaptador se activa para predecir los dos tokens siguientes y se desactiva para verificar predicciones anteriores. Esta alternancia exige que el adaptador nunca se fusione en los pesos base, ya que las filas de verificación deben ejecutarse sin él.

No se dispone de información sobre el dataset de entrenamiento del adaptador, el número de tokens utilizados, ni si se emplearon técnicas de RLHF o DPO. El autor tampoco detalla hiperparámetros del LoRA (rango, alpha, módulos objetivo). La innovación técnica destacable es la propia integración de SoloSpec en MLX para un modelo de 8B en 4-bit, con un runner propio que gestiona el cambio de estado del adaptador entre filas de borrador y verificación.

## Capacidades

- Generación de texto autoregresiva en inglés con decodificación greedy.
- Decodificación especulativa integrada: el modelo base predice tokens candidatos con el adaptador activo y los verifica con el adaptador desactivado en la misma pasada.
- Aceleración de inferencia en Apple Silicon (MLX) sin cargar un segundo modelo en memoria.
- Preservación de la salida: en las 120 prompts de prueba, los tokens generados coinciden exactamente con los del decodificador sin adaptador.
- No soporta sampling, modo thinking, contextos largos ni múltiples usuarios simultáneos según las limitaciones declaradas por el autor.
- No se declaran capacidades de tool calling, function calling, agentes, visión ni audio.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: desarrolladores que ejecutan Qwen3-8B en 4-bit con MLX pueden aplicar el adaptador para obtener un 16% más de throughput de extremo a extremo en generación greedy de respuestas cortas, sin duplicar el consumo de memoria.
- Prototipado de decodificación especulativa: investigadores que quieran evaluar SoloSpec en MLX disponen de un runner funcional y un adaptador de referencia para reproducir el experimento en un M4 Max.
- Generación de respuestas cortas en aplicaciones interactivas: con respuestas de hasta 64 tokens y batch 1, el modelo es adecuado para asistentes de línea de comandos o completado de texto donde la latencia por token importa y el hardware es un Mac con M4 Max.
- Evaluación comparativa de técnicas de aceleración: el repositorio permite medir el impacto de SoloSpec frente a decodificación plana en un panel de 120 prompts (80 IFEval, 20 HumanEval, 20 GSM8K) con métricas de throughput y longitud aceptada.
- Base para integración futura en librerías: cuando mlx-lm, llama.cpp, vLLM o SGLang incorporen SoloSpec para esta configuración, el adaptador puede servir como referencia de formato y comportamiento esperado.
- Banco de pruebas de verificación de salida: el criterio de cero diferencias frente al runner sin adaptador permite usar el repositorio como caso de prueba para validar que una implementación de decodificación especulativa no altera la distribución de salida en modo greedy.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados) para decodificación especulativa, un solo usuario, greedy, en Apple M4 Max con MLX, sobre un panel retenido de 120 prompts (80 IFEval, 20 HumanEval, 20 GSM8K):

| Metrica | Valor |
|---|---|
| Throughput de extremo a extremo (tok/s) | 92,26 |
| Aceleración de extremo a extremo frente a decodificación plana | 1,1647x |
| Throughput de decodificación (tok/s) | 110,63 |
| Aceleración de decodificación frente a decodificación plana | 1,2051x |
| Longitud media aceptada por ronda (tokens) | 1,4276 |

El autor indica que la línea base de decodificación plana fue de 79,21 tok/s de extremo a extremo, y que la memoria pico del modelo 4-bit más el adaptador fue de 5.583.287.115 bytes en MLX. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el modelo base Qwen3-8B en 4-bit más el adaptador de 234,0 MiB alcanzó un pico de 5,58 GB de memoria MLX en las pruebas del autor.
- GPU recomendadas: Apple M4 Max es el único chip probado. No se han probado otros chips de Apple Silicon ni GPUs NVIDIA.
- Compatibilidad con GPU de consumo: el adaptador está diseñado para MLX en Apple Silicon; no se declara soporte para RTX 4090 u otras GPUs de consumo.
- Opciones de despliegue: mlx-lm, llama.cpp, vLLM y SGLang no soportan SoloSpec para esta configuración en la fecha de publicación; el repositorio incluye un runner MLX propio (infer_mlx.py) para Apple M4 Max. Como alternativa con drafter separado en llama.cpp, el autor menciona Qwen3-8B-DFlash2-GGUF.
- Latencia y throughput: 92,26 tok/s de extremo a extremo y 110,63 tok/s de decodificación en M4 Max, batch 1, greedy, hasta 64 tokens nuevos, excluyendo el cooldown entre chunks.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-8B-SoloSpec-MLX | Adaptador LoRA sobre Qwen3-8B (8B base) | No disponible | 92,26 tok/s E2E, 1,16x en M4 Max | apache-2.0 | Hugging Face, MLX |
| Qwen3-8B (base, 4-bit MLX) | 8B | No disponible | 79,21 tok/s E2E en M4 Max (línea base del autor) | apache-2.0 | Hugging Face, MLX |
| Qwen3-8B-DFlash2-GGUF | Drafter separado para Qwen3-8B | No disponible | 2,10x según el autor, en prueba cronometrada por separado, no head to head | No disponible | Hugging Face, GGUF/llama.cpp |

## Limitaciones y advertencias

- Solo funciona con Qwen/Qwen3-8B emparejado con mlx-community/Qwen3-8B-4bit en la revisión 545dc4251c05440727734bcd94334791f6ab0192; no es compatible con otros modelos.
- Nunca debe fusionarse en los pesos base: las filas de verificación deben ejecutarse con el adaptador desactivado.
- Medido únicamente con un usuario, batch 1, decodificación greedy, modo thinking desactivado y hasta 64 tokens nuevos; no se probaron sampling, contextos largos ni otros chips de Apple Silicon.
- El criterio de cero diferencias solo compara el runner del autor consigo mismo en 120 prompts; no se comparó con otro programa ni garantiza comportamiento en prompts no probados.
- Sin soporte upstream en mlx-lm, llama.cpp, vLLM ni SGLang en la fecha de publicación; depende de un runner propio temporal.
- Idiomas: solo inglés declarado.
- Riesgo de alucinación y sesgos: no documentados por el autor; el adaptador no altera la salida en modo greedy según las pruebas, pero no hay evaluación de calidad independiente.
- Licencia apache-2.0: permite uso comercial, pero la dependencia de un runner propio y de una revisión concreta del modelo base limita su uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/oneiron-dev/Qwen3-8B-SoloSpec-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Modelo base cuantizado MLX: mlx-community/Qwen3-8B-4bit (revisión 545dc4251c05440727734bcd94334791f6ab0192)
- SoloSpec de NVIDIA: https://github.com/NVlabs/SoloSpec
- Alternativa con drafter separado en GGUF: https://huggingface.co/oneiron-dev/Qwen3-8B-DFlash2-GGUF
- Datos de la release en JSON: https://huggingface.co/oneiron-dev/Qwen3-8B-SoloSpec-MLX/resolve/main/oneiron-release.json
