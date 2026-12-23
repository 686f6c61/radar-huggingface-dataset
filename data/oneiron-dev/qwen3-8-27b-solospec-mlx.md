# oneiron-dev/Qwen3.8-27B-SoloSpec-MLX

## Resumen

Qwen3.8-27B-SoloSpec-MLX es un adaptador LoRA (PEFT) en BF16 de 176,0 MiB que acelera la decodificación especulativa de Qwen/Qwen3.8-27B en Apple Silicon mediante el método SoloSpec de NVIDIA. Lo publica el usuario oneiron-dev y su función no es generar texto por sí mismo, sino actuar como "drafter" dentro de un único pase de 5 filas: el adaptador se activa para predecir los tres tokens siguientes y se desactiva para verificar las predicciones previas, evitando cargar un segundo modelo draft en memoria.

El resultado declarado por el autor es una mejora de 1,16x en extremo a extremo (26,66 frente a 23,07 tok/s) y de 1,19x en decodificación (32,13 frente a 27,08 tok/s) sobre un Apple M4 Max de 64 GB con el modelo base cuantizado a 4 bits en MLX, en modo greedy, un solo usuario y respuestas de hasta 64 tokens. La relevancia actual es que permite acelerar inferencia local en Mac sin añadir bytes de pesos adicionales al modelo base, aunque requiere un runner propio en MLX porque mlx-lm, llama.cpp, vLLM y SGLang todavía no soportan SoloSpec en este formato.

El repositorio ocupa 0,2 GB e incluye el adaptador y un runner MLX específico para Apple M4 Max. No es un modelo autónomo: depende de Qwen/Qwen3.8-27B (revisión 37561816e66b5b9153b1b64c10968c18c1e6f4a0) y se evaluó sobre mlx-community/Qwen3.8-27B-4bit (revisión b935172e4bb5dcd0543774a34748fb92422e3027).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen/Qwen3.8-27B; decodificación especulativa SoloSpec en un pase de 5 filas |
| Parametros totales | No disponible (adaptador LoRA de 176,0 MiB en BF16; el modelo base Qwen3.8-27B no se detalla en la información disponible) |
| Parametros activos | No disponible (no es MoE según la información disponible) |
| Longitud de contexto | No disponible (las pruebas se limitaron a respuestas de hasta 64 tokens nuevos; no se probaron contextos largos) |
| Tipos de cuantizacion | El adaptador se distribuye en BF16; el modelo base evaluado es 4-bit MLX (mlx-community/Qwen3.8-27B-4bit) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA), librería peft, ecosistema MLX |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA entrenado para el modelo base Qwen/Qwen3.8-27B y pensado para funcionar como drafter en decodificación especulativa bajo el método SoloSpec de NVIDIA. En lugar de mantener un modelo draft separado en memoria, el adaptador se activa únicamente en las filas de borrador y se desactiva en las filas de verificación dentro de un mismo pase de 5 filas: el modelo 4-bit propone los tres tokens siguientes con el adaptador activo y comprueba las propuestas anteriores con el adaptador inactivo. Por eso el autor advierte explícitamente de que el adaptador nunca debe fusionarse en los pesos base, ya que las filas de verificación deben ejecutarse con el adaptador desactivado.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si hubo RLHF, DPO u otras fases de alineamiento. La evaluación declarada se realizó sobre un panel retenido de 120 prompts (80 IFEval, 20 HumanEval, 20 GSM8K), con decodificación greedy, un solo usuario, modo thinking desactivado y hasta 64 tokens nuevos, en un Apple M4 Max de 64 GB con 655,91 s de enfriamiento térmico entre bloques excluidos del cómputo. El autor reporta cero diferencias entre el runner con adaptador y sin adaptador en los 120 prompts (849.973.963.509 elementos de capa y estado auditados), si bien la comparación es del runner contra sí mismo.

## Capacidades

- Aceleración de decodificación especulativa para Qwen3.8-27B en MLX sobre Apple Silicon (Apple M4 Max), con un pase único que combina borrador y verificación.
- Generación de texto en inglés heredada del modelo base Qwen3.8-27B (el adaptador no añade capacidades nuevas al base).
- Modo greedy de un solo usuario y batch 1; no se ha probado sampling, modo thinking ni contextos largos.
- No soporta tool calling, function calling ni agentes multi-paso de forma específica en este adaptador (depende del modelo base y no se documenta en la información disponible).
- No incluye capacidades de visión, audio ni multimodalidad según la información disponible.
- No es un modelo autónomo: requiere el modelo base Qwen3.8-27B en formato MLX 4-bit y el runner incluido en el repositorio.

## Casos de uso

- Aceleración de inferencia local en Mac: usar el adaptador junto con mlx-community/Qwen3.8-27B-4bit y el runner MLX incluido para obtener 26,66 tok/s extremo a extremo en un M4 Max de 64 GB, frente a 23,07 tok/s sin el adaptador, sin añadir un segundo modelo draft en memoria.
- Asistentes de código en local para un único desarrollador: el panel de evaluación incluye 20 prompts de HumanEval, de modo que el adaptador está orientado a completar código en modo greedy con respuestas cortas (hasta 64 tokens), adecuado para autocompletado en un IDE sobre Apple Silicon.
- Generación de instrucciones cortas y respuestas de formato controlado: los 80 prompts de IFEval del panel indican uso en tareas de seguimiento de instrucciones con salidas breves, donde el ahorro de latencia por token es visible en la experiencia de usuario.
- Resolución de problemas matemáticos de respuesta corta: los 20 prompts de GSM8K del panel reflejan un escenario de razonamiento numérico breve, útil en herramientas de cálculo asistido en local sin conexión.
- Prototipado de investigación en decodificación especulativa: el repositorio sirve como referencia reproducible del método SoloSpec de NVIDIA aplicado a MLX, con un runner mínimo en Apple Silicon para experimentar con borrador y verificación en un mismo pase.
- Despliegue en estaciones de trabajo Apple con 64 GB de memoria unificada: el pico de memoria MLX medido es de 16.919.292.256 bytes (modelo 4-bit de 14,96 GiB, adaptador de 176,0 MiB, KV, estado GDN y runner), lo que encaja en un M4 Max de 64 GB para uso individual.
- Evaluación comparativa de latencia en pipelines de generación: el adaptador permite medir el impacto de SoloSpec en throughput de decodificación (32,13 frente a 27,08 tok/s) manteniendo la misma salida bit a bit que el camino sin adaptador en los prompts auditados.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en decodificación especulativa, un solo usuario, greedy, Apple M4 Max con MLX, sobre un panel retenido de 120 prompts (80 IFEval, 20 HumanEval, 20 GSM8K):

| Metrica | Valor | Comparacion |
|---|---|---|
| Throughput extremo a extremo (tok/s) | 26,66 | 23,07 sin adaptador (1,1558x) |
| Throughput de decodificación (tok/s) | 32,13 | 27,08 sin adaptador (1,1862x) |
| Tokens aceptados de media por ronda | 1,5089 | No disponible |
| Diferencias de salida frente al camino sin adaptador | 0 en 120 prompts (849.973.963.509 elementos auditados) | No disponible |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K como precisión) en la información disponible; el panel de 120 prompts se usa para medir velocidad, no exactitud de tareas.

## Requisitos de hardware

- VRAM/memoria unificada estimada: pico medido de 16.919.292.256 bytes de memoria MLX en un Apple M4 Max de 64 GB, incluyendo el modelo base 4-bit (14,96 GiB), el adaptador BF16 (176,0 MiB), KV, estado GDN y el runner.
- GPU recomendadas: Apple M4 Max de 64 GB (único chip probado según la información disponible). No se han probado otros chips de Apple Silicon.
- Cabe en GPU de consumo: sí, en Apple Silicon con al menos ~17 GB de memoria unificada disponible; no hay datos para GPUs NVIDIA/AMD porque el adaptador es específico de MLX.
- Opciones de despliegue: runner MLX propio incluido en el repositorio (engine.py). mlx-lm, llama.cpp, vLLM y SGLang no soportaban SoloSpec para este layout MLX en la fecha de publicación (23 de diciembre de 2026); el autor recomienda migrar a soporte upstream cuando esté disponible.
- Latencia y throughput: 26,66 tok/s extremo a extremo y 32,13 tok/s en decodificación en un M4 Max de 64 GB, batch 1, greedy, hasta 64 tokens nuevos, con 655,91 s de enfriamiento térmico excluidos del cómputo.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3.8-27B-SoloSpec-MLX | Adaptador LoRA para decodificación especulativa (MLX) | Adaptador de 176,0 MiB BF16 sobre base 27B | No disponible | 26,66 tok/s E2E (1,16x); 32,13 tok/s decode | Apache 2.0 | Hugging Face (oneiron-dev) |
| Qwen/Qwen3.8-27B | Modelo base | 27B (según nombre) | No disponible | No disponible | No disponible | Hugging Face |
| mlx-community/Qwen3.8-27B-4bit | Modelo base cuantizado 4-bit MLX | 27B cuantizado | No disponible | 23,07 tok/s E2E; 27,08 tok/s decode (referencia del adaptador) | No disponible | Hugging Face |

El autor indica que no encontró otro adaptador ni runner MLX público de SoloSpec para Qwen/Qwen3.8-27B en Hugging Face el 23 de diciembre de 2026, por lo que no hay alternativas directas comparables en la información disponible.

## Limitaciones y advertencias

- Solo funciona con Qwen/Qwen3.8-27B en la revisión 37561816e66b5b9153b1b64c10968c18c1e6f4a0 y se evaluó sobre mlx-community/Qwen3.8-27B-4bit en la revisión b935172e4bb5dcd0543774a34748fb92422e3027; no es compatible con otros modelos.
- Nunca debe fusionarse en los pesos base: las filas de verificación requieren el adaptador desactivado.
- Solo se ha probado en modo greedy, batch 1, un único usuario, thinking desactivado y respuestas de hasta 64 tokens; no hay datos para sampling, contextos largos, modo thinking ni concurrencia.
- Solo se ha medido en un Apple M4 Max de 64 GB; no hay resultados para otros chips de Apple Silicon ni para GPUs NVIDIA/AMD.
- Requiere el runner MLX propio incluido en el repositorio, porque mlx-lm, llama.cpp, vLLM y SGLang no soportan SoloSpec para este layout MLX en la fecha de publicación.
- La verificación de "cero diferencias" compara el runner consigo mismo (con y sin adaptador), no frente a otro programa, y no garantiza nada para prompts no evaluados.
- El modelo base solo declara inglés como idioma soportado; no hay información sobre sesgos, riesgo de alucinación ni comportamiento multilingüe del adaptador.
- Licencia Apache 2.0 en el adaptador; no se especifica en la información disponible la licencia del modelo base ni del modelo 4-bit de mlx-community.
- El autor no ha verificado los benchmarks declarados (campo verified: false) y las descargas y likes son 0 en el momento de la consulta, lo que indica una publicación reciente y sin validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/oneiron-dev/Qwen3.8-27B-SoloSpec-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Modelo base cuantizado 4-bit MLX: https://huggingface.co/mlx-community/Qwen3.8-27B-4bit
- Método SoloSpec (NVIDIA): https://github.com/NVlabs/SoloSpec
- Datos de la release en JSON: https://huggingface.co/oneiron-dev/Qwen3.8-27B-SoloSpec-MLX/resolve/main/oneiron-release.json
