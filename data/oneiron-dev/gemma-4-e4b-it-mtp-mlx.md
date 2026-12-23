# oneiron-dev/gemma-4-E4B-it-MTP-MLX

## Resumen

Gemma-4-E4B-it-MTP-MLX es un modelo "drafter" (borrador) de decodificacion especulativa para Gemma 4 E4B, publicado por oneiron-dev. No es un modelo generativo autonomo: es un asistente ligero de 45,2 MB en cuantizacion 4-bit que propone hasta cuatro tokens por paso mientras el modelo objetivo (Gemma 4 E4B) los verifica en una sola pasada, acelerando la generacion en Apple Silicon con MLX.

El drafter parte del asistente sin cuantizar de Google, congela la tabla de embeddings y un router de 2048 centroides, y destila un cuerpo de 4 capas directamente contra el objetivo 4-bit de MLX. Segun el autor, alcanza 128,721 tok/s en un M4 Max de 64 GB (2,15x frente a decodificacion plana y 1,03x frente al asistente 4-bit de mlx-community), con una longitud media aceptada de 2,9 tokens por ronda.

Su relevancia actual es practica: permite acelerar inferencia local de Gemma 4 E4B en Mac sin cambiar el modelo base ni la calidad de salida en decodificacion greedy (0 diferencias en 32 prompts de prueba). Requiere un runner Python especifico incluido en el repositorio, ya que un cargador MLX generico no interpreta el layout del router.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer destilado de 4 capas con router de 2048 centroides y embeddings congelados (drafter de decodificacion especulativa MTP) |
| Parametros totales | no disponible (peso en disco: 45,2 MB en 4-bit) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (probado hasta 256 tokens incluyendo prefill) |
| Tipos de cuantizacion | 4-bit |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria MLX) |

## Arquitectura y entrenamiento

El modelo es un drafter de prediccion multi-token (MTP) disenado para decodificacion especulativa. Propone hasta cuatro tokens por ronda; el objetivo Gemma 4 E4B los verifica en un solo paso y conserva el prefijo coincidente. La arquitectura consta de un cuerpo de 4 capas, una tabla de embeddings congelada y un router de 2048 centroides tambien congelado, todo en 4-bit y con un peso total de 45,2 MB.

El entrenamiento se realizo por destilacion on-policy contra el objetivo 4-bit de MLX, partiendo del asistente sin cuantizar de Google. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO. El autor indica que el drafter solo funciona con Gemma 4 E4B y que requiere el runner Python incluido en el repositorio (example_mlx.py o run_drafter.py), porque un cargador MLX generico no usa el layout del router.

## Capacidades

- Decodificacion especulativa: propone hasta 4 tokens por ronda para acelerar Gemma 4 E4B en MLX sobre Apple Silicon.
- Generacion de texto en ingles (heredada del modelo objetivo Gemma 4 E4B).
- Verificacion de prefijos coincidentes por parte del objetivo, con 0 diferencias en salida greedy frente a decodificacion plana en 32 prompts de prueba.
- Soporte de decodificacion greedy; no se probo muestreo no greedy.
- No es un modelo autonomo: no genera texto por si mismo sin el objetivo emparejado.
- No se probaron contextos largos ni entradas multimodales.
- No se documenta soporte de tool calling, agentes ni capacidades multilingues propias del drafter.

## Casos de uso

- Aceleracion de inferencia local en Mac: usar el drafter junto con Gemma 4 E4B 4-bit en MLX para reducir la latencia de generacion en un factor de 2,15x en M4 Max, manteniendo la calidad en decodificacion greedy.
- Asistentes de codigo en Apple Silicon: integrar el par objetivo+drafter en editores o CLIs locales para completado de codigo con respuesta mas rapida.
- Prototipado de aplicaciones de texto en Mac: desplegar un chatbot local en ingles con menor tiempo por token sin depender de GPU dedicada.
- Evaluacion de decodificacion especulativa: usar el repositorio como referencia para medir accept length, accept rate y speedup en distintos chips Apple Silicon.
- Pipelines de generacion por lotes en local: reducir el coste por token en tareas de generacion corta (hasta 256 tokens) con un solo usuario.
- Comparacion de drafters: emplear el runner incluido para comparar este drafter frente al asistente 4-bit de mlx-community en el mismo hardware y configuracion.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados), decodificacion especulativa, un usuario, greedy, Apple M4 Max, MLX, panel de 32 prompts held-out, hasta 256 tokens incluyendo prefill:

| Metrica | Valor |
|---|---|
| Decode speed (tok/s) | 128,721 |
| Speed-up vs decodificacion plana | 2,1502x |
| Speed-up vs asistente 4-bit de mlx-community | 1,0326x |
| Longitud media aceptada por ronda | 2,9 tokens |
| Tasa de aceptacion | 47,87% |
| Diferencias greedy vs plana | 0/32 |

Referencia de comparacion en la misma prueba: decodificacion plana 59,866 tok/s; asistente de mlx-community 124,653 tok/s. Memoria pico del objetivo y drafter juntos: 6810,9 MiB MLX (7044,6 MiB RSS).

## Requisitos de hardware

- VRAM/memoria unificada: el drafter pesa 45,2 MB en 4-bit; el objetivo Gemma 4 E4B 4-bit se descarga aparte. Memoria pico conjunta medida: 6810,9 MiB MLX (7044,6 MiB RSS) en M4 Max de 64 GB.
- GPU recomendadas: Apple Silicon con MLX (medido en Apple M4 Max de 64 GB). No se probaron otros chips Apple Silicon.
- Cabe en consumer GPU: si, en Mac con memoria unificada suficiente; no aplica a GPU NVIDIA/AMD porque el formato es MLX.
- Opciones de despliegue: MLX con el runner incluido (example_mlx.py o run_drafter.py); requiere Python 3.12, mlx==0.33.0, numpy==2.5.3, tokenizers==0.22.2 y huggingface_hub. Existe una version GGUF para llama.cpp en oneiron-dev/gemma-4-E4B-it-MTP-GGUF.
- Latencia y throughput: 128,721 tok/s en M4 Max con greedy, un usuario, hasta 256 tokens incluyendo prefill.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto | Rendimiento | Licencia |
|---|---|---|---|---|---|
| oneiron-dev/gemma-4-E4B-it-MTP-MLX | Drafter MTP 4-bit MLX | 45,2 MB | no disponible | 128,721 tok/s (2,15x vs plana) | apache-2.0 |
| mlx-community/gemma-4-E4B-it-qat-assistant-4bit | Asistente 4-bit MLX | no disponible | no disponible | 124,653 tok/s | no disponible |
| oneiron-dev/gemma-4-E4B-it-MTP-GGUF | Drafter MTP GGUF (llama.cpp) | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo funciona con Gemma 4 E4B; no es compatible con otros modelos.
- Requiere el runner Python incluido; un cargador MLX generico no interpreta el layout del router.
- Probado unicamente con un usuario, texto, decodificacion greedy y hasta 256 tokens incluyendo prefill en un M4 Max de 64 GB.
- No se probaron muestreo no greedy, contextos largos, imagenes ni otros chips Apple Silicon.
- La equivalencia de salida greedy (0/32 diferencias) es valida para esa prueba y no garantiza el mismo resultado en todos los prompts.
- Los resultados de benchmarks son declarados por el autor y no estan verificados.
- El modelo esta orientado a ingles; no se documentan capacidades multilingues.
- No es un modelo autonomo: sin el objetivo emparejado no genera texto.

## Enlaces

- Hugging Face: https://huggingface.co/oneiron-dev/gemma-4-E4B-it-MTP-MLX
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Asistente 4-bit de mlx-community: https://huggingface.co/mlx-community/gemma-4-E4B-it-qat-assistant-4bit
- Version GGUF para llama.cpp: https://huggingface.co/oneiron-dev/gemma-4-E4B-it-MTP-GGUF
- Metadatos de release: https://huggingface.co/oneiron-dev/gemma-4-E4B-it-MTP-MLX/resolve/main/oneiron-release.json
