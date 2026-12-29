# xiaobaiyuan666/Qwen3-8B-Uncensored-GGUF

## Resumen

XBY · Qwen3-8B Uncensored GGUF Q6_K es una cuantización en formato GGUF de un fine-tuning "sin censura" del Qwen3-8B de Alibaba, publicado por el usuario xiaobaiyuan666 bajo la marca XBY. El modelo se distribuye como un único archivo de 6,73 GB pensado para ejecutarse localmente con llama.cpp, y deriva de una versión previa en MLX de 8 bits que fue desconvertida a F16 y recuantizada a Q6_K. El checkpoint base declara 8.190.735.360 parámetros.

El interés práctico del modelo está en ofrecer una alternativa ejecutable en hardware de consumo (el autor reporta 41,39 tokens/s en un Apple M5 Max con 128 GiB de RAM) para tareas de generación de texto y conversación con menos restricciones de contenido que el Qwen3-8B original. La recuantización doble introduce pérdida de calidad respecto al checkpoint original, algo que el propio autor advierte.

La ficha se basa exclusivamente en los metadatos del Hub y en la model card del autor; no hay información publicada sobre el proceso de entrenamiento, el dataset o resultados de benchmarks estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-8B; detalles de la arquitectura base no disponibles en la model card) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card (el ejemplo de ejecución usa `-c 4096`) |
| Tipos de cuantizacion | Q6_K (GGUF); el modelo base de origen es MLX de 8 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo único `Qwen3-8B-Uncensored-Q6_K.gguf`, 6,73 GB) |

## Arquitectura y entrenamiento

El modelo es una cuantización GGUF Q6_K obtenida a partir de `xiaobaiyuan666/Qwen3-8B-Uncensored-MLX-8bit`, que a su vez procede de una conversión de Qwen3-8B-8bit de mlx-community y del Qwen3-8B original. El pipeline de conversión declarado es: checkpoint MLX de 8 bits → desconvertir a F16 → recuantizar a Q6_K. El autor advierte explícitamente de que el paso intermedio en F16 conserva el error de la primera cuantización y de que la recuantización puede alterar las respuestas generadas.

No se proporciona información sobre el entrenamiento del fine-tuning "Uncensored": no se indica el número de tokens, la composición del dataset, ni si se emplearon técnicas de alineamiento como RLHF o DPO. La model card menciona que la etiqueta "Uncensored" es un nombre de serie y que las respuestas reales pueden incluir rechazos.

## Capacidades

- Generación de texto conversacional en formato de chat, con plantilla Jinja (`--jinja`).
- Modo de razonamiento configurable en llama.cpp (`--reasoning off`, `--reasoning-format deepseek`), heredado de la arquitectura Qwen3.
- Reparación de código Python: el autor reporta 2/9 tareas de reparación estricta en su batería de pruebas.
- Resolución de preguntas cotidianas: 12/12 coincidencias de palabras clave en la prueba del autor.
- Compatible con endpoints (`endpoints_compatible`) y con el ecosistema llama.cpp.
- No se documentan capacidades de visión, audio, tool calling ni agentes en la información disponible.

## Casos de uso

- **Generación de texto local en estaciones de trabajo Apple Silicon**: con Metal en un M5 Max el autor mide 41,39 tokens/s end-to-end y 150,8 ms hasta el primer token, lo que lo hace apto para asistentes interactivos sin GPU dedicada.
- **Prototipado de chatbots conversacionales**: el formato GGUF y la plantilla Jinja permiten servir el modelo con `llama-server` en local para iterar sobre prompts y plantillas de conversación.
- **Asistencia de código en entornos sin red**: el modelo puede usarse como autocompletado o reparador de funciones Python en pipelines de desarrollo offline, aunque solo 2 de 9 tareas de reparación estricta pasaron en las pruebas del autor.
- **Evaluación de impacto de la cuantización**: como caso de estudio reproducible (Q6_K derivado de MLX 8 bits vía F16) para medir cómo la recuantización afecta a la calidad de las respuestas.
- **Investigación sobre comportamiento de rechazo**: útil para medir tasas de negativa en un modelo etiquetado como "Uncensored" frente al Qwen3-8B original.
- **Despliegue en CPU con llama.cpp**: un único archivo de 6,73 GB cabe en equipos con 16 GB de RAM para inferencia a baja concurrencia (`-np 1` en el ejemplo).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K, etc.). Las únicas métricas son las del informe local del autor:

| Prueba (llama.cpp Metal, GGUF Q6_K) | Resultado |
|---|---|
| Revisión de formato | 5/5 |
| Palabras clave en preguntas cotidianas | 12/12 |
| Reparación estricta de Python | 2/9 |
| Casos aprobados (de 576) | 200/576 |
| Velocidad end-to-end (96 tokens, mediana de 3 ejecuciones) | 41,39 tokens/s |
| Decodificación | 44,43 tokens/s |
| Tiempo hasta el primer token | 150,8 ms |

## Requisitos de hardware

- **VRAM/RAM estimada**: el archivo Q6_K pesa 6,73 GB; en inferencia con llama.cpp se recomienda al menos 8-10 GB de memoria disponible, y el ejemplo del autor usa contexto 4096.
- **GPU recomendadas**: Apple M5 Max (medición del autor); cualquier GPU compatible con Metal o CUDA de 8 GB o más debería cargar el modelo.
- **GPU de consumo**: cabe en tarjetas de 8-12 GB y en Apple Silicon de gama alta (M-series); en equipos con poca RAM hay que reducir el contexto.
- **Despliegue**: llama.cpp y `llama-server` (comando ejemplo del autor); compatible con cualquier runtime GGUF que lo soporte. No se documenta soporte en vLLM ni TGI.
- **Latencia/throughput**: 41,39 tokens/s end-to-end y 150,8 ms hasta el primer token en Apple M5 Max, decodificación 44,43 tokens/s. No hay datos para GPU NVIDIA o AMD.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| XBY Qwen3-8B Uncensored GGUF Q6_K | 8,19 B (total) | no disponible (ejemplo con 4096) | GGUF Q6_K | Apache 2.0 | 0 descargas, 0 likes |
| XBY Qwen3-8B Uncensored MLX 8-bit | no disponible | no disponible | MLX 8-bit | Apache 2.0 | modelo base, en Hub |
| mlx-community/Qwen3-8B-8bit | no disponible | no disponible | MLX 8-bit | Apache 2.0 | disponible en Hub |
| Qwen/Qwen3-8B | ~8 B | no disponible en esta ficha | safetensors | Apache 2.0 | oficial en Hub |

No se han publicado métricas que permitan comparar el rendimiento de estas variantes entre sí; las únicas cifras son las del informe local del autor.

## Limitaciones y advertencias

- **Recuantización en dos pasos**: el modelo se deriva de un checkpoint en 8 bits desconvertido a F16 y recuantizado a Q6_K; el autor advierte de que el error de la primera cuantización se conserva y de que las respuestas pueden cambiar respecto al original.
- **Calidad de código limitada**: solo 2 de 9 tareas de reparación estricta de Python pasaron en las pruebas del autor y 200 de 576 casos aprobados en total.
- **Etiqueta "Uncensored" sin garantía**: el propio autor indica que las respuestas pueden incluir rechazos; no hay medición objetiva de sesgos ni de contenido restringido.
- **Sesgos y alucinaciones**: no hay información sobre evaluación de sesgos o tasa de alucinación; el origen en Qwen3-8B y el proceso de cuantización son los únicos puntos de control conocidos.
- **Idiomas**: la model card no documenta el conjunto de idiomas soportados; la plantilla de pruebas está en chino e inglés.
- **Contexto**: la card no declara la ventana máxima; el ejemplo de servidor usa `-c 4096`, lo que conviene verificar antes de producción.
- **Licencia**: Apache 2.0 permite uso comercial, pero debe revisarse la licencia del modelo base Qwen3-8B y la cadena de conversiones.
- **Poca tracción**: 0 descargas y 0 likes en el momento de la consulta; no ha sido validado por terceros.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/xiaobaiyuan666/Qwen3-8B-Uncensored-GGUF
- Modelo base (MLX 8-bit): https://huggingface.co/xiaobaiyuan666/Qwen3-8B-Uncensored-MLX-8bit/tree/1279c39faed03f1fe548c44ebe9dacaa2e344ecd
- Qwen3-8B original: https://huggingface.co/Qwen/Qwen3-8B/tree/b968826d9c46dd6066d109eabc6255188de91218
- Conversión MLX de referencia: https://huggingface.co/mlx-community/Qwen3-8B-8bit/tree/48a0b75b1ae72503e21e1558d040bc227510ff06
- Space de modelos XBY: https://huggingface.co/spaces/xiaobaiyuan666/xby-models
- Perfil del autor: https://huggingface.co/xiaobaiyuan666
- Benchmarks, resultados y cambios: referenciados en la model card como `benchmarks/README.md`, `benchmarks/results.json`, `CHANGES.md` y `SHA256SUMS` dentro del propio repositorio.
- Licencia Apache 2.0: archivo `LICENSE` del repositorio.
