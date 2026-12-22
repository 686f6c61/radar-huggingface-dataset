# oneiron-dev/Qwen3-4B-SoloSpec-MLX

## Resumen

Qwen3-4B-SoloSpec-MLX es un adaptador LoRA en BF16 (aproximadamente 180 MiB) publicado por oneiron-dev que acelera la inferencia de Qwen/Qwen3-4B en Apple Silicon mediante decodificación especulativa con el método SoloSpec de NVIDIA. El adaptador se combina con la versión cuantizada a 4 bits del modelo base (mlx-community/Qwen3-4B-4bit) y actúa como "drafter" sin necesidad de cargar un segundo modelo en memoria: en una misma pasada de 4 filas, el adaptador se activa para generar las predicciones y se desactiva para verificarlas.

El resultado medido por el autor en un Apple M4 Max es un incremento de rendimiento de 1,15x de extremo a extremo (de 129,55 a 149,09 tok/s) y de 1,179x en la fase de decodificación (174,10 tok/s), con una media de 1,4115 tokens aceptados por ronda y cero diferencias en los tokens generados respecto a la decodificación sin adaptador en un panel de 120 prompts. Es relevante porque demuestra una técnica de aceleración de inferencia en local para hardware Apple sin coste adicional de memoria de pesos, aunque su alcance es muy restringido: un único usuario, decodificación greedy, respuestas de hasta 64 tokens y sin modo de razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen/Qwen3-4B, para decodificacion especulativa SoloSpec en MLX |
| Parametros totales | No disponible (adaptador LoRA; el modelo base Qwen3-4B tiene 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el autor no probo contextos largos) |
| Tipos de cuantizacion | BF16 para el adaptador; el modelo base se usa en 4 bits (mlx-community/Qwen3-4B-4bit) |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (PEFT/LoRA), libreria MLX |

## Arquitectura y entrenamiento

El adaptador es un LoRA en BF16 de 180,0 MiB que se aplica sobre Qwen/Qwen3-4B emparejado con la revision 4dcb3d101c2a062e5c1d4bb173588c54ea6c4d25 de mlx-community/Qwen3-4B-4bit. La técnica SoloSpec, desarrollada por NVIDIA, permite que el mismo modelo actúe como drafter y como verificador en una única pasada: el adaptador se activa en las filas de borrador (predicción de los dos tokens siguientes) y se desactiva en las filas de verificación, de modo que no es necesario mantener un segundo modelo en memoria. El adaptador nunca debe fusionarse con los pesos base, ya que las filas de verificación deben ejecutarse con el adaptador desactivado.

No se dispone de información sobre el proceso de entrenamiento del adaptador (número de tokens, composición del dataset, si hubo RLHF o DPO). El autor indica que SoloSpec es un método de NVIDIA y que, a fecha de 22 de diciembre de 2026, no encontró otro adaptador SoloSpec público para Qwen/Qwen3-4B en Hugging Face. La evaluación se realizó sobre un panel retenido de 120 prompts (80 de IFEval, 20 de HumanEval y 20 de GSM8K) con decodificación greedy, un solo usuario y respuestas de hasta 64 tokens nuevos, excluyendo el cooldown entre chunks.

## Capacidades

- Generación de texto en inglés sobre el modelo base Qwen3-4B.
- Aceleración de la decodificación mediante decodificación especulativa SoloSpec en MLX sobre Apple Silicon.
- Predicción de los dos tokens siguientes por ronda con el adaptador activado y verificación en la misma pasada con el adaptador desactivado.
- Mantiene la coherencia de salida: cero diferencias en los tokens generados respecto a la decodificación sin adaptador en los 120 prompts evaluados.
- No soporta sampling, ni modo de razonamiento (thinking), ni contextos largos, ni múltiples usuarios simultáneos según las limitaciones declaradas por el autor.
- No se declara soporte de tool calling, function calling ni capacidades de agente en la información disponible.
- Capacidades multilingües: solo inglés declarado.

## Casos de uso

- Aceleración de inferencia local en Mac con Apple Silicon: el adaptador permite reducir la latencia de generación de Qwen3-4B en un 15% de extremo a extremo en un M4 Max, útil para prototipos y demos interactivas en local donde la VRAM unificada es limitada y no se quiere cargar un segundo modelo drafter.
- Evaluación de técnicas de decodificación especulativa: investigadores que quieran reproducir o comparar SoloSpec frente a otros métodos (por ejemplo, drafters separados como Qwen3-4B-DFlash2-GGUF) disponen de un adaptador y un runner MLX de referencia con métricas declaradas.
- Generación de texto en inglés de longitud corta (hasta 64 tokens): tareas como clasificación, extracción de entidades, respuestas breves o completado de plantillas en un entorno de un solo usuario y decodificación greedy.
- Benchmarking de hardware Apple: el runner incluido y el panel de 120 prompts (IFEval, HumanEval, GSM8K) sirven como banco de pruebas reproducible para medir tok/s y tasas de aceptación en chips Apple.
- Integración en pipelines de CI/CD para validación de calidad de decodificación: el criterio de cero diferencias en tokens permite verificar que la aceleración no altera las salidas en un conjunto fijo de prompts.
- Base para desarrollos de adaptadores SoloSpec en otros modelos: el repositorio sirve como plantilla para crear adaptadores LoRA de draft en MLX sobre modelos Qwen3, aunque el adaptador solo funciona con la revisión concreta del modelo base indicada.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| Throughput extremo a extremo (tok/s) | 149,09 | Decodificacion especulativa, un usuario, greedy, Apple M4 Max, MLX |
| Aceleracion extremo a extremo vs decodificacion simple | 1,1508x | Mismo panel de 120 prompts |
| Throughput de decodificacion (tok/s) | 174,10 | Decodificacion especulativa |
| Aceleracion de decodificacion vs decodificacion simple | 1,1790x | Mismo panel |
| Tokens aceptados medios por ronda | 1,4115 | Panel retenido de 120 prompts (80 IFEval, 20 HumanEval, 20 GSM8K) |

Nota: todos los resultados son declarados por el autor (verified: false) y comparan su propio runner con y sin el adaptador, no con otro programa. El autor menciona además que Qwen3-4B-DFlash2-GGUF alcanzó 1,91x en una prueba anterior cronometrada por separado, no cara a cara.

## Requisitos de hardware

- VRAM/unified memory estimada: el modelo base de 4 bits más el adaptador alcanzaron un pico de 3.275.818.847 bytes (aproximadamente 3,05 GiB) de memoria MLX en la prueba del autor.
- GPU recomendadas: Apple M4 Max (único chip probado). El autor no probó otros chips Apple Silicon.
- Cabe en GPU de consumo: sí, en Apple Silicon con memoria unificada suficiente (aproximadamente 3 GiB de pico en la configuración probada). No está pensado para GPUs NVIDIA.
- Opciones de despliegue: el repositorio incluye un runner MLX propio para Apple Silicon (infer_mlx.py). mlx-lm, llama.cpp, vLLM y SGLang no soportan SoloSpec para este modelo a fecha de 22 de diciembre de 2026.
- Latencia y throughput estimados: 149,09 tok/s de extremo a extremo y 174,10 tok/s en decodificación en Apple M4 Max, con decodificación greedy, un usuario y hasta 64 tokens nuevos.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3-4B-SoloSpec-MLX | Adaptador LoRA SoloSpec sobre Qwen3-4B (MLX) | Adaptador ~180 MiB; base 4B | No disponible | 1,15x E2E / 1,179x decode en M4 Max | Apache 2.0 | Hugging Face (4 descargas) |
| Qwen3-4B-DFlash2-GGUF | Adaptador drafter separado para llama.cpp | No disponible | No disponible | 1,91x (prueba separada, no cara a cara) | No disponible | Hugging Face (mismo autor) |
| Qwen/Qwen3-4B | Modelo base | 4B | No disponible en esta ficha | Sin adaptador (129,55 tok/s en el mismo panel) | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Solo funciona con Qwen/Qwen3-4B emparejado con la revisión 4dcb3d101c2a062e5c1d4bb173588c54ea6c4d25 de mlx-community/Qwen3-4B-4bit; no es compatible con otros modelos ni revisiones.
- Nunca debe fusionarse el adaptador con los pesos base: las filas de verificación deben ejecutarse con el adaptador desactivado.
- Solo se midió un usuario, batch 1, decodificación greedy, modo de razonamiento desactivado y respuestas de hasta 64 tokens nuevos; no se probaron sampling, contextos largos ni modo thinking.
- Solo se probó en Apple M4 Max; no hay datos para otros chips Apple Silicon ni para GPUs NVIDIA.
- La aceleración es modesta (1,15x E2E, 1,179x decode) y el autor recomienda Qwen3-4B-DFlash2-GGUF para llama.cpp si se dispone de espacio para un drafter separado (1,91x en prueba separada).
- El criterio de "cero diferencias" se refiere únicamente a la comparación del runner del autor consigo mismo en 120 prompts; no se comparó con otro programa ni garantiza nada para prompts no probados.
- Los resultados de benchmarks están declarados por el autor y no están verificados (verified: false).
- No hay soporte upstream en mlx-lm, llama.cpp, vLLM ni SGLang; el runner incluido es temporal.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen3-4B también debe cumplir su propia licencia Apache 2.0.
- Sesgos y riesgo de alucinación: no se documentan en la model card; hereda los del modelo base Qwen3-4B.

## Enlaces

- Hugging Face: https://huggingface.co/oneiron-dev/Qwen3-4B-SoloSpec-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Modelo base cuantizado: mlx-community/Qwen3-4B-4bit (revisión 4dcb3d101c2a062e5c1d4bb173588c54ea6c4d25)
- Método SoloSpec (NVIDIA): https://github.com/NVlabs/SoloSpec
- Alternativa GGUF del mismo autor: https://huggingface.co/oneiron-dev/Qwen3-4B-DFlash2-GGUF
- Datos de release en JSON: https://huggingface.co/oneiron-dev/Qwen3-4B-SoloSpec-MLX/resolve/main/oneiron-release.json
