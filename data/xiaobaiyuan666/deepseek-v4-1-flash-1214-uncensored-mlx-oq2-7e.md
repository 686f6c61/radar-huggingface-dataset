# xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-MLX-oQ2.7e

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored-MLX-oQ2.7e es una cuantizacion en formato MLX del modelo DeepSeek V4.1 Flash 1214, una variante "sin censura" (uncensored) del modelo original de DeepSeek, publicada por el usuario xiaobaiyuan666. El checkpoint completo pesa 354,04 GB y se distribuye en 57 shards, e incluye los pesos de vision, Engram, MTP y el tokenizador. Esta pensado para ejecutarse en Mac con Apple silicon mediante la libreria oMLX.

Se trata de un modelo multimodal (pipeline image-text-to-text) con arquitectura de mezcla de expertos (mixture-of-experts) y 105.264.523.058 parametros totales segun los metadatos del Hub. El modelo es relevante porque, segun el autor, combina 54 proyecciones editadas del modelo XBY Uncensored (cuantizadas en 8 bits con grupos afines de 64) con el layout de cuantizacion de mlx-community oQ2.7e-mtp, y permite ejecutar un modelo de este tamano en un Mac con 128 GiB de memoria unificada mediante la descarga a SSD de expertos MoE y Engram.

La model card reporta una tasa de decodificacion de 9,52 tokens/s en un Apple M5 Max con 128 GiB, un primer token de 1.809,86 ms y un pico de memoria MLX de 26,84 GiB en configuracion con un 6,25 % de expertos residentes (24 de 384).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), multimodal, con modulo Engram, MTP y vision |
| Parametros totales | 105.264.523.058 (segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ2.7e (MLX) con proyecciones editadas en 8 bits afines en grupos de 64 |
| Idiomas soportados | zh, en |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), 57 shards, 354,04 GB |

## Arquitectura y entrenamiento

El modelo parte de DeepSeek V4.1 Flash 1214 y se presenta como una mezcla de expertos multimodal: la model card menciona explicitamente pesos de vision, Engram y MTP (multi-token prediction), y un reparto de expertos de 384 por capa, con un 6,25 % (24 de 384) residentes en memoria cuando se activa la descarga a SSD. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo ajuste por RLHF o DPO.

La innovacion tecnica principal de esta publicacion es el proceso de cuantizacion y "uncensoring": se empaquetaron 54 proyecciones editadas del modelo XBY Uncensored en 8 bits con grupos afines de 64, y el resto de tensores sigue el layout de cuantizacion de mlx-community oQ2.7e-mtp. El autor indica que se compararon los 27 shards editados contra los bytes originales y de reemplazo. La configuracion conserva los nombres de dos rutas de calibracion, que no se usan en la inferencia.

## Capacidades

- Generacion de texto multimodales (image-text-to-text): acepta imagenes y texto como entrada.
- Capacidades verificadas en la model card: aritmetica, chino, recuperacion, parametros de herramientas y procesamiento de imagen (5 de 5 en las pruebas del autor).
- Generacion de codigo en Python (medida en las pruebas de velocidad).
- Soporte de idioma chino e ingles.
- Razonamiento multi-paso y pensamiento extendido presumiblemente presentes por ser un DeepSeek con MTP/Engram, aunque no se detallan en la model card.
- Etiquetas think mencionadas en modelos de la familia DeepSeek, aunque la model card de esta publicacion no las describe.

## Casos de uso

- Asistente local en Mac: ejecucion en un Apple M5 Max con 128 GiB usando oMLX, activando la descarga a SSD de expertos y Engram, con un pico de 26,84 GiB en la configuracion reportada.
- Analisis de imagenes y documentos: el pipeline image-text-to-text permite describir, resumir o responder preguntas sobre imagenes en un flujo local sin desplegar servidores GPU.
- Generacion de codigo en local: adecuado para tareas de autocompletado y generacion de scripts en Python ejecutadas offline en una estacion de trabajo Apple silicon.
- Prototipado de agentes con herramientas: la model card verifica parametros de llamada a herramientas en las pruebas iniciales, lo que permite construir agentes locales con function calling.
- Recuperacion y sintesis sobre corpus en chino e ingles: el modelo se distribuye para ambos idiomas y fue validado en tarea de recuperacion.
- Investigacion con restricciones de censura: al ser una variante uncensored, resulta util para estudios sobre comportamiento de modelos y evaluacion de respuestas sin filtros, siempre que se respete la licencia MIT y se advierta de riesgos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye mediciones de velocidad y de aciertos en una prueba propia del autor, que se reproducen a continuacion:

| Metrica | Valor |
|---|---|
| Metal decodificacion (mediana de 3) | 9,52 token/s |
| Primer token (mediana de 3) | 1.809,86 ms |
| Generacion de codigo Python (unica) | 6,54 token/s |
| Explicacion en chino (unica) | 7,13 token/s |
| Pico de memoria MLX | 26,84 GiB |
| Pruebas de aritmetica, chino, recuperacion, parametros de herramientas e imagen | 5 / 5 |

El autor indica que la velocidad se midio con llamada directa a Metal en local, en ejecuciones cortas de 64 tokens de conteo, sin incluir el tokenizado ni HTTP. Las pruebas de conversaciones largas, concurrencia, correccion en programacion y tasa de rechazo no fueron evaluadas.

## Requisitos de hardware

- VRAM/memoria unificada: el checkpoint completo son 354,04 GB en disco; en la configuracion reportada el pico de memoria MLX durante la inferencia es de 26,84 GiB con un 6,25 % de expertos residentes y descarga a SSD.
- GPU recomendadas: Apple silicon exclusivamente, ya que el formato es MLX; el autor ha probado en un Apple M5 Max con 128 GiB de memoria unificada.
- Consumer GPU: no es compatible con GPU NVIDIA consumer al estar empaquetado en MLX; en Mac es necesario disponer de suficiente memoria unificada y espacio en SSD (al menos 354 GB libres) para los shards y la caché.
- Opciones de despliegue: oMLX 0.8.6rc2, con Engram y descarga de expertos MoE a SSD activada, 6,25 % de expertos residentes (24/384) y sin decodificacion especulativa (MTP/DSpark desactivado).
- Latencia y throughput: 9,52 token/s de decodificacion Metal, primer token de 1.809,86 ms y pico de 26,84 GiB segun el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Uncensored-MLX-oQ2.7e | 105.264.523.058 totales (MoE) | no disponible | safetensors MLX | MIT | Hub de Hugging Face |
| xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-uncensored | no disponible | no disponible | no disponible | no disponible | Hub de Hugging Face |
| mlx-community/DeepSeek-V4.1-Flash-1214-oQ2.7e-mtp | no disponible | no disponible | MLX | no disponible | Hub de Hugging Face |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | no disponible | no disponible | no disponible | no disponible | Hub de Hugging Face |

No hay datos publicos en la informacion proporcionada para comparar rendimiento o contexto con otras alternativas fuera de la familia DeepSeek V4.1.

## Limitaciones y advertencias

- El modelo es una variante uncensored: la model card advierte de que aun puede rechazar peticiones, cometer errores o generar contenido inseguro, y que el nombre de la publicacion no garantiza que se responda a todos los prompts.
- La licencia MIT permite uso comercial, pero la procedencia de los pesos editados (XBY Uncensored) y la falta de documentacion sobre el dataset de entrenamiento limitan la trazabilidad para entornos regulados.
- Solo estan soportados el chino y el ingles; no hay datos sobre rendimiento en otros idiomas.
- La longitud de contexto no esta documentada en la informacion disponible.
- El formato MLX restringe el despliegue a Apple silicon; no se puede cargar directamente en vLLM, TGI, llama.cpp u Ollama sin conversion.
- La configuracion de inferencia reportada requiere descarga a SSD de expertos y Engram, lo que introduce latencia dependiente del disco y no es adecuada para cargas de alta concurrencia.
- El autor no ha evaluado conversaciones largas, concurrencia, correccion de codigo ni tasa de rechazo.
- La cuantizacion oQ2.7e y la edicion en 8 bits de 54 proyecciones pueden introducir degradacion respecto al modelo original.
- Las capacidades de razonamiento, tool calling y agentes no estan validadas con benchmarks publicos.
- Es un modelo de pocas descargas y likes (0 en el momento de la ficha), sin evidencia comunitaria de uso en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-MLX-oQ2.7e
- Informe de rendimiento en Mac: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-MLX-oQ2.7e/blob/main/benchmarks/M5-Max.md
- Resultados de las pruebas: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-MLX-oQ2.7e/blob/main/benchmarks/results.json
- Sumas de verificacion SHA256: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-MLX-oQ2.7e/blob/main/SHA256SUMS
- Version completa XBY: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-uncensored
- Modelo original DeepSeek: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Base mlx-community: https://huggingface.co/mlx-community/DeepSeek-V4.1-Flash-1214-oQ2.7e-mtp
- Licencia: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-MLX-oQ2.7e/blob/main/LICENSE
- Revision XBY Uncensored empaquetada: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-uncensored/tree/235ae66309a0371858760a95bf97a6f946a053df
- Revision mlx-community: https://huggingface.co/mlx-community/DeepSeek-V4.1-Flash-1214-oQ2.7e-mtp/tree/9876f36f6c1b941f4eeedf68bf29419fe5089718
