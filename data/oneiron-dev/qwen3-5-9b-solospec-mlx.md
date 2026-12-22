# oneiron-dev/Qwen3.5-9B-SoloSpec-MLX

## Resumen

Qwen3.5-9B-SoloSpec-MLX es un adaptador LoRA en precisión FP32 (128,0 MiB) desarrollado por oneiron-dev que acelera la inferencia de Qwen/Qwen3.5-9B mediante decodificación especulativa con el método SoloSpec de NVIDIA, implementado sobre MLX en Apple Silicon. El adaptador se aplica sobre la variante cuantizada a 4 bits lmstudio-community/Qwen3.5-9B-MLX-4bit y permite que un único modelo genere y verifique tokens candidatos en una misma pasada, sin necesidad de cargar un segundo modelo drafter en memoria.

El problema que resuelve es el coste de memoria y latencia de la decodificación especulativa clásica, que exige un modelo auxiliar adicional. SoloSpec activa el adaptador LoRA únicamente en las filas de borrador y lo desactiva en las de verificación dentro de un pase de 4 filas. Según el autor, esto eleva el rendimiento extremo a extremo de 69,95 a 82,37 tok/s (1,18x) en un Apple M4 Max con decodificación greedy, con cero bytes extra de pesos y cero diferencias de tokens en 120 prompts.

Es relevante ahora porque demuestra una vía práctica para acelerar modelos de 9B en hardware de consumo Apple sin duplicar el modelo, aunque con limitaciones importantes: solo funciona con una configuración concreta de modelo base y cuantización, un único usuario, decodificación greedy y respuestas de hasta 64 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) para decodificación especulativa SoloSpec sobre Qwen3.5-9B |
| Parametros totales | No disponible (adaptador de 128,0 MiB en FP32; modelo base de 9B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (el autor no probó contextos largos) |
| Tipos de cuantizacion | Adaptador en FP32; modelo base en 4 bits (MLX) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA), librería peft, ecosistema MLX |

## Arquitectura y entrenamiento

El adaptador implementa el método SoloSpec de NVIDIA sobre el modelo Qwen3.5-9B. En lugar de mantener un modelo drafter separado, un único modelo cuantizado a 4 bits utiliza el adaptador LoRA (128,0 MiB en FP32) activado en las filas de borrador y desactivado en las filas de verificación, todo dentro de un pase de 4 filas. El modelo "adivina" los dos tokens siguientes con el adaptador activo y verifica los tokens previos con el adaptador desactivado en la misma pasada.

El adaptador está entrenado específicamente para emparejarse con lmstudio-community/Qwen3.5-9B-MLX-4bit en la revisión b455506b0f574c74616dbcd56879bde38fafcff3 y no funciona con otros modelos. El autor advierte explícitamente que no debe fusionarse (merge) en los pesos base, porque las filas de verificación deben ejecutarse con el adaptador desactivado. No se dispone de información sobre el dataset de entrenamiento del adaptador, número de tokens ni si hubo técnicas de alineación como RLHF o DPO.

## Capacidades

- Generación de texto con decodificación especulativa acelerada sobre Qwen3.5-9B en Apple Silicon (MLX).
- Decodificación greedy determinista con hasta 64 tokens nuevos por respuesta.
- Aceleración extremo a extremo (incluyendo prefill) de 1,18x y de decodificación de 1,22x frente a decodificación plana en Apple M4 Max.
- Aceptación media de 1,34 tokens por ronda de decodificación especulativa.
- Compatibilidad con instrucciones (IFEval) y tareas de código y matemáticas del modelo base (evaluado en 80 prompts IFEval, 20 HumanEval y 20 GSM8K).
- No soporta: sampling, múltiples usuarios simultáneos, contextos largos, imágenes ni modo thinking (no probados o explícitamente excluidos por el autor).
- No incluye soporte de tool calling ni function calling propio; hereda las capacidades del modelo base no verificadas en esta ficha.

## Casos de uso

- Inferencia local acelerada en Mac: desarrolladores que ejecutan Qwen3.5-9B en un Apple M4 Max pueden obtener un 18% más de throughput extremo a extremo sin cargar un segundo modelo drafter, reduciendo el uso de memoria a 5.811.871.591 bytes pico en MLX.
- Evaluación de técnicas de decodificación especulativa: investigadores que estudian SoloSpec o variantes de LoRA como drafter pueden reproducir el experimento con el runner incluido y el panel de 120 prompts (IFEval, HumanEval, GSM8K).
- Generación de código en local con respuestas cortas: tareas de autocompletado o generación de fragmentos de hasta 64 tokens en las que la decodificación greedy es aceptable y se prioriza la latencia en hardware Apple.
- Prototipado de asistentes personales de un solo usuario: aplicaciones de escritorio en Mac donde un único usuario interactúa con el modelo y las respuestas son breves, aprovechando la aceleración sin infraestructura adicional.
- Benchmarking de adaptadores LoRA para decodificación especulativa: comparar el rendimiento de este adaptador frente a otras aproximaciones (por ejemplo, Qwen3.5-9B-DFlash-GGUF con llama.cpp, que el autor reporta en 2,462x en una prueba separada).
- Investigación en eficiencia de memoria: el enfoque de "0 bytes extra de pesos" sirve como referencia para diseñar adaptadores que se activan y desactivan por filas dentro de un mismo pase de verificación.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en un Apple M4 Max con MLX, decodificación especulativa greedy de un solo usuario, panel retenido de 120 prompts (80 IFEval, 20 HumanEval, 20 GSM8K), hasta 64 tokens nuevos:

| Metrica | Valor |
|---|---|
| Throughput extremo a extremo (tok/s) | 82,37 |
| Aceleración extremo a extremo vs decodificación plana | 1,1775x |
| Throughput de decodificación (tok/s) | 96,59 |
| Aceleración de decodificación vs decodificación plana | 1,2152x |
| Tokens aceptados medios por ronda | 1,3403 |
| Throughput de referencia sin adaptador (tok/s) | 69,95 |
| Diferencias de tokens en los 120 prompts | 0/120 |

## Requisitos de hardware

- VRAM/memoria unificada estimada: el modelo base de 9B en 4 bits más el adaptador de 128,0 MiB alcanzaron un pico de 5.811.871.591 bytes (aproximadamente 5,4 GiB) de memoria MLX en el test del autor.
- GPU recomendadas: Apple M4 Max (único chip probado por el autor). No se probaron otros chips de Apple Silicon.
- Cabe en GPU de consumo: sí, en Apple Silicon con memoria unificada suficiente (el autor solo validó M4 Max).
- Opciones de despliegue: el repositorio incluye un runner MLX propio para Apple Silicon (`engine.py`). El autor indica que mlx-lm, llama.cpp, vLLM y SGLang no soportan SoloSpec para este layout MLX a fecha de 22 de diciembre de 2026.
- Latencia y throughput: 82,37 tok/s extremo a extremo y 96,59 tok/s en decodificación en M4 Max con decodificación greedy y respuestas de hasta 64 tokens; se excluyó el cooldown entre chunks.
- Requiere descargar por separado lmstudio-community/Qwen3.5-9B-MLX-4bit (revisión b455506b0f574c74616dbcd56879bde38fafcff3) y verificar SHA256SUMS.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3.5-9B-SoloSpec-MLX | Adaptador LoRA SoloSpec (MLX) | 128,0 MiB FP32 sobre base 9B 4-bit | No disponible | 82,37 tok/s E2E, 1,18x en M4 Max | Apache-2.0 | Hugging Face (oneiron-dev) |
| Qwen/Qwen3.5-9B (base) | Modelo de texto | 9B | No disponible | 69,95 tok/s E2E sin adaptador (referencia del autor) | No disponible en esta ficha | Hugging Face (Qwen) |
| Qwen3.5-9B-DFlash-GGUF | Drafter GGUF para llama.cpp | No disponible | No disponible | 2,462x reportado en prueba separada (no head-to-head) | No disponible en esta ficha | Hugging Face (oneiron-dev) |

## Limitaciones y advertencias

- Solo funciona emparejado con lmstudio-community/Qwen3.5-9B-MLX-4bit en la revisión b455506b0f574c74616dbcd56879bde38fafcff3; no es compatible con otros modelos ni cuantizaciones.
- Nunca debe fusionarse (merge) en los pesos base: las filas de verificación requieren el adaptador desactivado.
- No soporta sampling, múltiples usuarios simultáneos, contextos largos, imágenes ni modo thinking; el autor lo desaconseja explícitamente en esos casos.
- Solo se ha probado en Apple M4 Max con MLX; no hay datos para otros chips de Apple Silicon ni para GPU NVIDIA.
- Las mediciones son de un único usuario con batch 1, decodificación greedy y respuestas de hasta 64 tokens, excluyendo el cooldown entre chunks.
- Las métricas están marcadas como no verificadas (verified: false) en el model-index.
- "Cero diferencias" significa que el runner con adaptador generó los mismos tokens que el runner sin adaptador en esos 120 prompts; no se comparó con otro programa ni garantiza nada fuera de esos prompts.
- El runner MLX incluido es temporal hasta que mlx-lm, llama.cpp, vLLM o SGLang incorporen soporte de SoloSpec para este layout.
- La licencia Apache-2.0 del adaptador no exime de comprobar la licencia del modelo base Qwen/Qwen3.5-9B antes de uso comercial.
- El adaptador está orientado a inglés (en); no hay datos sobre otros idiomas.

## Enlaces

- Hugging Face: https://huggingface.co/oneiron-dev/Qwen3.5-9B-SoloSpec-MLX
- Modelo base Qwen/Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Variante 4-bit MLX: https://huggingface.co/lmstudio-community/Qwen3.5-9B-MLX-4bit
- Alternativa GGUF (DFlash): https://huggingface.co/oneiron-dev/Qwen3.5-9B-DFlash-GGUF
- Repositorio de NVIDIA SoloSpec: https://github.com/NVlabs/SoloSpec
- Metadatos de la release: https://huggingface.co/oneiron-dev/Qwen3.5-9B-SoloSpec-MLX/resolve/main/oneiron-release.json
