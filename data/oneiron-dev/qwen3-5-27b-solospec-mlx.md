# oneiron-dev/Qwen3.5-27B-SoloSpec-MLX

## Resumen

Qwen3.5-27B-SoloSpec-MLX es un adaptador LoRA en BF16 de 176,0 MiB desarrollado por oneiron-dev para acelerar la decodificacion de Qwen/Qwen3.5-27B en Apple Silicon mediante decodificacion especulativa de una sola pasada (SoloSpec, metodo de NVIDIA). El adaptador actua como "drafter" sobre el modelo base cuantizado a 4 bits (mlx-community/Qwen3.5-27B-4bit): se activa para proponer los dos tokens siguientes y se desactiva para verificar las propuestas anteriores dentro de una misma pasada de 4 filas, sin necesidad de cargar un segundo modelo borrador en memoria.

El resultado declarado por el autor es una mejora de 1,17x en extremo a extremo (27,20 frente a 23,21 tok/s) y de 1,21x en decodificacion (32,81 frente a 27,08 tok/s) sobre un Apple M4 Max de 64 GB, medido con decodificacion greedy en un panel de 120 prompts (80 IFEval, 20 HumanEval, 20 GSM8K) y respuestas de hasta 64 tokens nuevos. Es relevante porque ofrece una via practica de acelerar inferencia local de un modelo de 27B en Mac sin duplicar el peso del modelo, aunque con un alcance muy restringido (un solo usuario, greedy, contexto corto, solo M4 Max).

El repositorio incluye, ademas del adaptador, un runner MLX propio para Apple M4 Max, ya que mlx-lm, llama.cpp, vLLM y SGLang no soportaban SoloSpec para este layout MLX en la fecha de publicacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) tipo drafter sobre transformer Qwen3.5-27B; decodificacion especulativa SoloSpec en una pasada |
| Parametros totales | No disponible (adaptador de 176,0 MiB en BF16; el modelo base Qwen3.5-27B tiene 27B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (el autor solo evaluo respuestas de hasta 64 tokens nuevos y advierte de que no probo contextos largos) |
| Tipos de cuantizacion | Adaptador en BF16; el modelo base se evalua en 4 bits (mlx-community/Qwen3.5-27B-4bit) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (PEFT/LoRA), libreria MLX |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango bajo en BF16 que se aplica sobre Qwen/Qwen3.5-27B (revision 81a287ca484a5e71148f5beb7f367bb5286d70f9) y se evalua sobre mlx-community/Qwen3.5-27B-4bit (revision 45797d2985a12c55e6473686e9ea91b95e959553). La innovacion tecnica es el uso de SoloSpec, un metodo de decodificacion especulativa de NVIDIA: en una misma pasada de 4 filas, el adaptador se activa para las filas de borrador (que proponen los dos tokens siguientes) y se desactiva para las filas de verificacion (que comprueban las propuestas anteriores). De este modo se obtiene el beneficio de un modelo borrador sin almacenar un segundo conjunto de pesos.

El adaptador no debe fusionarse nunca en los pesos base, porque las filas de verificacion deben ejecutarse con el adaptador desactivado. El autor no detalla en la informacion disponible el dataset de entrenamiento del adaptador, el numero de tokens ni si hubo tecnicas de alineacion como RLHF o DPO. El modelo base Qwen3.5-27B es un transformer de 27B de parametros; la model card no aporta mas detalles sobre su arquitectura interna.

## Capacidades

- Generacion de texto autoregresiva en ingles, con decodificacion greedy en la evaluacion publicada.
- Aceleracion de decodificacion mediante propuestas de tokens (borrador) y verificacion en una sola pasada de 4 filas.
- Mantiene la fidelidad del modelo base: en los 120 prompts evaluados, el runner con adaptador emitio exactamente los mismos tokens que el runner sin adaptador (0 diferencias en 936.341.377.316 elementos auditados de capas y estado).
- Soporte de inferencia local en Apple Silicon (M4 Max) mediante el runner MLX incluido en el repositorio.
- No hay soporte documentado de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo thinking en la evaluacion publicada (el autor indica explicitamente que no probo el modo thinking).
- Capacidad multilingue limitada al ingles segun la metadata del modelo.

## Casos de uso

- Aceleracion de inferencia local de Qwen3.5-27B en Mac: desarrolladores que ya ejecutan el modelo base en 4 bits con MLX pueden aplicar este adaptador para reducir la latencia de generacion en torno a un 17% en extremo a extremo, sin duplicar el peso del modelo en memoria.
- Prototipado de aplicaciones de texto en Apple Silicon: util para entornos de desarrollo en un M4 Max donde se quiere iterar sobre prompts cortos (hasta 64 tokens de respuesta) con una velocidad de decodificacion de 32,81 tok/s.
- Evaluacion de tecnicas de decodificacion especulativa: sirve como referencia reproducible para investigadores que quieran medir el impacto de SoloSpec en MLX frente a decodificacion plana sobre el mismo modelo base.
- Generacion de respuestas cortas y deterministas: tareas como clasificacion, extraccion de campos o respuestas de formato fijo en las que la decodificacion greedy es aceptable y el limite de 64 tokens nuevos no supone un problema.
- Benchmarking de hardware Apple Silicon: el panel de 120 prompts (IFEval, HumanEval, GSM8K) y las metricas de aceptacion (1,3693 tokens aceptados por ronda) permiten comparar configuraciones de memoria y termica en M4 Max.
- Integracion en pipelines de evaluacion offline: el runner incluido y el fichero oneiron-release.json con los datos de la release facilitan la automatizacion de pruebas de regresion de fidelidad (comparacion token a token frente al camino sin adaptador).

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en Apple M4 Max de 64 GB, MLX, 4 bits, un solo usuario, greedy, hasta 64 tokens nuevos, panel retenido de 120 prompts (80 IFEval, 20 HumanEval, 20 GSM8K):

| Metrica | Valor | Notas |
|---|---|---|
| Throughput extremo a extremo (tok/s) | 27,2 | Incluye prefill; frente a 23,21 tok/s sin adaptador |
| Speedup extremo a extremo | 1,1716x | Frente a decodificacion plana |
| Throughput de decodificacion (tok/s) | 32,81 | Frente a 27,08 tok/s sin adaptador |
| Speedup de decodificacion | 1,2119x | Frente a decodificacion plana |
| Tokens aceptados medios por ronda | 1,3693 | accept_len |
| Fidelidad | 0 diferencias en 120 prompts | 936.341.377.316 elementos auditados; comparacion del runner consigo mismo |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible; el panel de 120 prompts se uso solo para medir velocidad y fidelidad, no para reportar precision de tareas.

## Requisitos de hardware

- VRAM/pico de memoria: 16.910.937.620 bytes de memoria MLX en el pico (modelo base 4 bits de 14,97 GiB, adaptador BF16 de 176,0 MiB, estado KV y GDN, y runner) sobre un Apple M4 Max de 64 GB.
- GPU recomendadas: Apple M4 Max de 64 GB (unico hardware probado). No se probaron otros chips Apple Silicon ni GPUs NVIDIA.
- Cabe en GPU consumer: si, en un Mac con M4 Max de 64 GB; no hay datos para GPUs consumer tipo RTX 4090.
- Opciones de despliegue: runner MLX propio incluido en el repositorio (engine.py). mlx-lm, llama.cpp, vLLM y SGLang no soportaban SoloSpec para este layout MLX en la fecha de publicacion.
- Latencia y throughput: 27,20 tok/s extremo a extremo y 32,81 tok/s en decodificacion (greedy, batch 1, hasta 64 tokens nuevos); 675,89 s de cooldown termico entre chunks excluidos de la medicion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-27B-SoloSpec-MLX | Adaptador LoRA de 176,0 MiB sobre base de 27B | No disponible | 27,20 tok/s E2E (M4 Max, 4 bits) | Apache 2.0 | Hugging Face (oneiron-dev) |
| Qwen/Qwen3.5-27B (base) | 27B | No disponible | Referencia sin aceleracion | Apache 2.0 | Hugging Face (Qwen) |
| mlx-community/Qwen3.5-27B-4bit | 27B en 4 bits | No disponible | 23,21 tok/s E2E (M4 Max) | Apache 2.0 | Hugging Face (mlx-community) |

No se dispone de datos de otros adaptadores SoloSpec publicos para Apple Silicon MLX sobre Qwen3.5-27B; el autor indica que no encontro ninguno en Hugging Face el 23 de diciembre de 2026.

## Limitaciones y advertencias

- Solo funciona con Qwen/Qwen3.5-27B en la revision indicada y con mlx-community/Qwen3.5-27B-4bit en su revision concreta; no es portable a otros modelos.
- No debe fusionarse en los pesos base: las filas de verificacion requieren el adaptador desactivado.
- Evaluado unicamente con decodificacion greedy, un solo usuario (batch 1) y respuestas de hasta 64 tokens nuevos; no se probaron sampling, contextos largos, modo thinking ni otros chips Apple Silicon.
- El runner incluido es temporal hasta que mlx-lm, llama.cpp, vLLM o SGLang incorporen SoloSpec para este layout MLX.
- La comparacion de fidelidad es del runner consigo mismo (con y sin adaptador), no frente a otro programa; no garantiza nada para prompts no probados.
- Solo ingles segun la metadata del modelo.
- Licencia Apache 2.0: uso comercial permitido, pero el modelo base Qwen3.5-27B y la cuantizacion de mlx-community tienen sus propias condiciones que deben revisarse.
- Riesgo de alucinacion heredado del modelo base; el adaptador no altera la distribucion de salida en decodificacion greedy segun la auditoria del autor, pero no hay evaluacion de calidad.
- El repositorio no incluye el modelo base; es necesario descargarlo por separado y verificar SHA256SUMS.

## Enlaces

- Hugging Face: https://huggingface.co/oneiron-dev/Qwen3.5-27B-SoloSpec-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- Base cuantizada 4 bits: https://huggingface.co/mlx-community/Qwen3.5-27B-4bit
- Metodo SoloSpec (NVIDIA): https://github.com/NVlabs/SoloSpec
- Datos de la release en JSON: https://huggingface.co/oneiron-dev/Qwen3.5-27B-SoloSpec-MLX/resolve/main/oneiron-release.json
