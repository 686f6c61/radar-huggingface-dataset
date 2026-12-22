# oneiron-dev/DeepSeek-R1-0528-Qwen3-8B-SoloSpec-MLX

## Resumen

DeepSeek-R1-0528-Qwen3-8B-SoloSpec-MLX es un adaptador LoRA de tipo drafter desarrollado por oneiron-dev que acelera la inferencia del modelo DeepSeek-R1-0528-Qwen3-8B (8B parametros, base Qwen3) mediante decodificacion especulativa con el metodo SoloSpec de NVIDIA. El adaptador se aplica sobre la version cuantizada a 4 bits en formato MLX y permite que el propio modelo genere borradores de los dos tokens siguientes con el adaptador activado y verifique las predicciones anteriores con el adaptador desactivado, todo en una unica pasada y sin necesidad de cargar un segundo modelo en memoria.

El resultado declarado por el autor es una mejora de 1,22x en rendimiento extremo a extremo (de 79,14 a 96,40 tok/s) y de 1,27x en decodificacion (113,67 tok/s), medido en un Apple M4 Max con decodificacion voraz sobre un panel de 120 prompts. El adaptador ocupa 234 MiB en BF16 y no anade bytes de pesos al modelo base.

Es relevante porque propone una alternativa practica a la decodificacion especulativa clasica (que requiere un modelo drafter separado) en el ecosistema Apple Silicon, aunque su uso esta restringido: el autor advierte que no sirve para sampling, usuarios concurrentes, contextos largos ni hardware distinto de un M4 Max, y que los frameworks habituales (mlx-lm, llama.cpp, vLLM, SGLang) aun no soportan SoloSpec para este layout.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) para decodificacion especulativa SoloSpec sobre un transformer denso Qwen3 de 8B |
| Parametros totales | 8B (modelo base); adaptador LoRA de 234,0 MiB en BF16 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible (el autor solo probo respuestas de hasta 64 tokens nuevos) |
| Tipos de cuantizacion | Base en 4 bits (MLX); adaptador en BF16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA), MLX |

## Arquitectura y entrenamiento

El adaptador implementa el metodo SoloSpec de NVIDIA sobre DeepSeek-R1-0528-Qwen3-8B, un modelo denso de 8B parametros basado en la arquitectura Qwen3. En lugar de emplear un modelo drafter independiente, SoloSpec usa el propio modelo base con un adaptador LoRA activado para generar predicciones de los dos tokens siguientes y desactivado para verificar las predicciones previas, todo dentro de una misma pasada de cuatro filas. El adaptador pesa 234 MiB en BF16 y no anade bytes de pesos al modelo base en tiempo de ejecucion.

El adaptador esta disenado especificamente para emparejarse con `mlx-community/DeepSeek-R1-0528-Qwen3-8B-4bit` en la revision `b9b5af4fa18feb8cdbccdadf3aad2c83d0abbe51` y no funciona con otros modelos. El autor advierte explicitamente que nunca debe fusionarse (merge) en los pesos base, ya que las filas de verificacion deben ejecutarse con el adaptador desactivado. No se proporciona informacion sobre los datos de entrenamiento del adaptador (numero de tokens, composicion del dataset, ni si se uso RLHF o DPO).

## Capacidades

- Generacion de texto autoregresiva en ingles sobre el modelo base DeepSeek-R1-0528-Qwen3-8B.
- Aceleracion de inferencia mediante decodificacion especulativa SoloSpec: el modelo predice dos tokens con el adaptador activado y verifica los anteriores con el adaptador desactivado en una sola pasada.
- Decodificacion voraz (greedy) con batch 1, hasta 64 tokens nuevos por respuesta.
- Modo thinking desactivado en las pruebas del autor.
- Sin soporte declarado de tool calling, function calling, agentes, vision, audio ni capacidades multilingues mas alla del ingles.
- No soporta sampling, usuarios concurrentes ni contextos largos segun las limitaciones declaradas.

## Casos de uso

- Aceleracion de inferencia local en Apple Silicon: el adaptador permite ejecutar DeepSeek-R1-0528-Qwen3-8B en un Apple M4 Max con una mejora de 1,22x en rendimiento extremo a extremo, util para prototipado y demos en portatiles y equipos de escritorio con chip Apple.
- Evaluacion de tecnicas de decodificacion especulativa: investigadores que quieran reproducir o comparar SoloSpec frente a otras tecnicas de speculative decoding (drafter separado, DFlash2) en un entorno controlado con MLX.
- Generacion de codigo en local: el panel de evaluacion incluye 20 prompts de HumanEval, por lo que el modelo con el adaptador es adecuado para asistencia de codigo en local con respuestas cortas y decodificacion determinista.
- Tareas de instrucciones y formato: el panel incluye 80 prompts de IFEval, lo que lo hace util para generar respuestas que sigan instrucciones estrictas en entornos de un solo usuario.
- Razonamiento matematico basico: el panel incluye 20 prompts de GSM8K, adecuado para resolver problemas aritmeticos de pocos pasos en local.
- Investigacion sobre adaptadores LoRA para decodificacion especulativa: como referencia para desarrollar adaptadores similares en otros modelos Qwen3 o para portar SoloSpec a frameworks upstream cuando llegue el soporte.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en un Apple M4 Max con MLX, decodificacion voraz, batch 1, hasta 64 tokens nuevos, modo thinking desactivado, sobre un panel de 120 prompts (80 IFEval, 20 HumanEval, 20 GSM8K):

| Metrica | Valor | Verificado |
|---|---|---|
| Throughput extremo a extremo (tok/s) | 96,40 | No |
| Speedup extremo a extremo vs decodificacion simple | 1,2181x | No |
| Throughput de decodificacion (tok/s) | 113,67 | No |
| Speedup de decodificacion vs decodificacion simple | 1,2669x | No |
| Tokens aceptados de media por ronda | 1,4665 | No |

El autor indica que los tokens generados con el adaptador fueron identicos a los generados sin el en los 120 prompts (0/120 diferencias), comparando su propio runner consigo mismo. No se publican resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar.

## Requisitos de hardware

- VRAM (memoria unificada): el modelo base en 4 bits mas el adaptador alcanzaron un pico de 5.551.731.605 bytes (aproximadamente 5,17 GiB) de memoria MLX en las pruebas del autor.
- GPU recomendada: Apple M4 Max (unico hardware probado).
- Cabe en GPU de consumo: si, en Apple Silicon con memoria unificada suficiente (M4 Max probado); no se han probado otros chips Apple Silicon.
- Opciones de despliegue: el repositorio incluye un runner MLX propio para Apple Silicon (`infer_mlx.py`). mlx-lm, llama.cpp, vLLM y SGLang no soportan SoloSpec para este layout a fecha de 22 de diciembre de 2026.
- Latencia y throughput: 96,40 tok/s extremo a extremo y 113,67 tok/s de decodificacion en M4 Max, greedy, batch 1, hasta 64 tokens nuevos, con el cooldown entre chunks excluido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-R1-0528-Qwen3-8B-SoloSpec-MLX | 8B + LoRA 234 MiB | no disponible | 1,22x E2E, 113,67 tok/s decode en M4 Max | Apache 2.0 | Hugging Face (MLX) |
| DeepSeek-R1-0528-Qwen3-8B-DFlash2-GGUF (mismo autor) | 8B + drafter separado | no disponible | 1,77x (prueba anterior, no head to head) | Apache 2.0 | Hugging Face (GGUF, llama.cpp) |
| DeepSeek-R1-0528-Qwen3-8B (base) | 8B | no disponible | 79,14 tok/s E2E sin adaptador en M4 Max | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Solo funciona con `deepseek-ai/DeepSeek-R1-0528-Qwen3-8B` emparejado con `mlx-community/DeepSeek-R1-0528-Qwen3-8B-4bit` en la revision `b9b5af4fa18feb8cdbccdadf3aad2c83d0abbe51`; no es compatible con otros modelos.
- Nunca debe fusionarse en los pesos base: las filas de verificacion requieren el adaptador desactivado.
- No soporta sampling, usuarios concurrentes, contextos largos ni hardware distinto de Apple M4 Max segun el autor.
- Las pruebas se limitaron a decodificacion voraz, batch 1, hasta 64 tokens nuevos y modo thinking desactivado; no se probaron otros chips Apple Silicon.
- Los resultados de benchmarks son declarados por el autor y no estan verificados; la comparacion de tokens identicos es del runner consigo mismo, no frente a otro programa.
- mlx-lm, llama.cpp, vLLM y SGLang no soportan SoloSpec para este layout; el repositorio incluye un runner MLX temporal que deberia sustituirse por soporte upstream cuando este disponible.
- Solo soporta ingles.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada (heredados del modelo base).

## Enlaces

- Hugging Face: https://huggingface.co/oneiron-dev/DeepSeek-R1-0528-Qwen3-8B-SoloSpec-MLX
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-0528-Qwen3-8B
- Version 4-bit MLX: https://huggingface.co/mlx-community/DeepSeek-R1-0528-Qwen3-8B-4bit
- Alternativa GGUF DFlash2: https://huggingface.co/oneiron-dev/DeepSeek-R1-0528-Qwen3-8B-DFlash2-GGUF
- Metodo SoloSpec (NVIDIA): https://github.com/NVlabs/SoloSpec
- Datos de release en JSON: https://huggingface.co/oneiron-dev/DeepSeek-R1-0528-Qwen3-8B-SoloSpec-MLX/resolve/main/oneiron-release.json
