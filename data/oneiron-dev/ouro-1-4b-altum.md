# oneiron-dev/Ouro-1.4B-Altum

## Resumen

Ouro-1.4B-Altum es una edición de pesos de Ouro-1.4B, un transformer con arquitectura de bucle recurrente (looped transformer) desarrollado originalmente por ByteDance. El modelo base ejecuta sus capas compartidas varias veces por token (profundidad recurrente) y se entrenó para 4 iteraciones (loops). Altum aplica una reescritura de pesos sin entrenamiento ni parámetros adicionales que reduce la pérdida de precisión cuando se ejecuta a una profundidad mayor que la de entrenamiento.

La edición la publica el usuario oneiron-dev y se deriva del paper arXiv:2611.38273. Es relevante como material de estudio para investigadores interesados en escalado en tiempo de test (test-time scaling) mediante profundidad recurrente: permite analizar el comportamiento de un transformer en bucle más allá de la profundidad de entrenamiento con un coste computacional marginal (el modelo ocupa 2,9 GB en safetensors con 1.434.652.673 parámetros).

El autor advierte explícitamente de que, para uso cotidiano, conviene ejecutar el Ouro-1.4B original a 4 loops, ya que Altum no supera al modelo base en su profundidad de entrenamiento; su utilidad es experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer en bucle con profundidad recurrente (looped transformer, recurrent-depth) |
| Parametros totales | 1.434.652.673 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; el autor reporta ejecución en BF16) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 2,9 GB) |

## Arquitectura y entrenamiento

Ouro-1.4B es un transformer en bucle: sus capas compartidas se ejecutan repetidamente para cada token, con un número de iteraciones configurable mediante `model.config.total_ut_steps`. El modelo base se entrenó para 4 loops. Altum no añade entrenamiento ni parámetros nuevos: aplica una reescritura de pesos (weight-rewriting) que reescala dos grupos pequeños de pesos, según el método descrito en arXiv:2611.38273.

El autor indica que no se ejecutaron los controles que permitirían determinar cuál de las dos ediciones de pesos es responsable del efecto observado. El repositorio incluye `apply_altum_edit.py`, que reproduce los mismos pesos a partir de ByteDance/Ouro-1.4B en unos segundos en CPU.

## Capacidades

- Generación de texto autoregresiva con decodificación greedy y muestreo (el autor solo midió greedy).
- Razonamiento matemático y de sentido común evaluado en GSM8K y ARC-Challenge.
- Profundidad de cómputo configurable en tiempo de inferencia (T = 3, 4, 5, 6, 8) mediante `total_ut_steps`, lo que habilita experimentos de escalado en tiempo de test.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Capacidades especiales: no disponibles (sin visión, audio ni modo de razonamiento explícito documentado).

## Casos de uso

- Investigación sobre escalado en tiempo de test: ejecutar el modelo a T = 5, 6 y 8 con `total_ut_steps` para estudiar cómo degrada la precisión al aumentar la profundidad recurrente más allá de la de entrenamiento, comparando con el Ouro-1.4B original bajo el mismo código PyTorch BF16.
- Estudio de reescritura de pesos sin entrenamiento: reproducir la edición con `apply_altum_edit.py` sobre ByteDance/Ouro-1.4B y analizar el efecto de reescalar los dos grupos de pesos identificados en el paper.
- Evaluación de trade-offs de longitud de respuesta: el modelo genera respuestas hasta el doble de largas (244,3 vs 482,9 tokens de media a T = 6) y alcanza más a menudo el límite de 768 tokens (7,42 % vs 22,66 %), lo que sirve para estudiar el coste en tokens del escalado por profundidad.
- Reproducción de benchmarks en hardware de consumo: el autor ejecutó las pruebas en una única RTX 4090 en BF16, por lo que el modelo es viable para experimentos de investigación en un solo equipo.
- Docencia y divulgación sobre transformers recurrentes: el modelo permite ilustrar cómo un transformer comparte capas y reutiliza cómputo en lugar de añadir profundidad estática.
- Base para adaptadores alternativos: el autor remite a Ouro-1.4B-VarLoop5Plus-STARS-v1 como otra aproximación al mismo objetivo (mejorar el rendimiento a más de 5 loops), aunque advierte de que los números de ambos no son comparables por haberse medido en problemas distintos.

## Benchmarks y rendimiento

Resultados en 256 problemas no vistos (160 GSM8K + 96 ARC-Challenge), decodificación greedy, `max_new_tokens=768`, una ronda, BF16 en una RTX 4090, comparados con ByteDance/Ouro-1.4B sin modificar:

| Loops T | Stock Overall | Altum Overall | Diferencia emparejada |
|---|---|---|---|
| 3 | No disponible en el extracto | No disponible en el extracto | Dentro del ruido |
| 4 | No disponible en el extracto | No disponible en el extracto | Dentro del ruido |
| 5 | No disponible en el extracto | No disponible en el extracto | Dentro del ruido |
| 6 | 67,58 % | 78,12 % | Única diferencia estadísticamente clara |
| 8 | No disponible en el extracto | No disponible en el extracto | Dentro del ruido |

Métricas adicionales a T = 6 (stock vs Altum): longitud media de respuesta 244,3 vs 482,9 tokens; porcentaje de respuestas que alcanzan el límite de longitud 7,42 % vs 22,66 %.

El autor señala que el Ouro original a 4 loops puntuó por encima de Altum a 5, 6 y 8 loops, y que no se midieron muestreo ni problemas matemáticos más largos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 1,43 mil millones de parámetros, en BF16 los pesos ocupan aproximadamente 2,9 GB, a lo que hay que sumar la caché KV y activaciones.
- GPU recomendadas: el autor ejecutó las pruebas en una RTX 4090 en BF16 con decodificación greedy.
- Cabe en GPU de consumo: sí, según la ejecución reportada en RTX 4090; no se documentan pruebas en GPUs de gama inferior.
- Opciones de despliegue: Transformers con `trust_remote_code=True` (requiere los archivos `configuration_ouro.py` y `modeling_ouro.py` del repositorio). No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento a T = 6 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| oneiron-dev/Ouro-1.4B-Altum | 1.434.652.673 | No disponible | 78,12 % (GSM8K + ARC-C, n=256) | Apache 2.0 | Hugging Face |
| ByteDance/Ouro-1.4B | 1.434.652.673 (según modelo base) | No disponible | 67,58 % (mismo conjunto) | No disponible en la información | Hugging Face |
| oneiron-dev/Ouro-1.4B-VarLoop5Plus-STARS-v1 | No disponible | No disponible | No comparable (problemas distintos) | No disponible en la información | Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no evaluado; el autor solo midió precisión en GSM8K y ARC-Challenge con decodificación greedy.
- La mejora solo es estadísticamente clara a 6 loops; a 3, 4, 5 y 8 loops las diferencias con el modelo original están dentro del ruido.
- Las respuestas son hasta el doble de largas y alcanzan mucho más a menudo el límite de 768 tokens (22,66 % frente a 7,42 % a T = 6), lo que aumenta el coste en tokens y puede truncar respuestas.
- No se ejecutaron los controles que aislarían cuál de las dos ediciones de pesos produce el efecto.
- No se midieron muestreo ni problemas matemáticos más largos; los resultados se limitan a 256 problemas con greedy.
- Para uso cotidiano el autor recomienda el Ouro-1.4B original a 4 loops, ya que puntúa más alto que Altum a 5, 6 u 8 loops.
- Requiere `trust_remote_code=True`, lo que ejecuta código Python descargado del repositorio; el autor recomienda revisar `configuration_ouro.py` y `modeling_ouro.py` antes de cargarlo.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y el código personalizado deben verificarse por separado.
- Idiomas soportados no documentados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oneiron-dev/Ouro-1.4B-Altum
- Modelo base: https://huggingface.co/ByteDance/Ouro-1.4B
- Paper del método Altum: https://arxiv.org/abs/2611.38273
- Adaptador alternativo: https://huggingface.co/oneiron-dev/Ouro-1.4B-VarLoop5Plus-STARS-v1
- Metadatos de la release en JSON: https://huggingface.co/oneiron-dev/Ouro-1.4B-Altum/resolve/main/oneiron-release.json
