# sthanika-ai/Sieve-31B-v2

## Resumen

Sieve-31B-v2 es un modelo de decisión desarrollado por Sthānika AI, un fine-tune completo de google/gemma-4-31B-it (revisión `842da37`) orientado a la clasificación de texto mediante preguntas tipadas. A diferencia de un modelo generativo, recibe un estado (texto o JSON) y una o varias preguntas con opciones, y devuelve una distribución de probabilidad sobre cada opción sin generar texto en ningún momento. Pertenece a la familia Sieve y se publica bajo licencia Apache 2.0.

La innovación principal es el uso de atención bidireccional en las 10 capas de atención global del backbone, mientras que las 50 capas de ventana deslizante (1.024 tokens) permanecen causales. Esto permite que el estado se lea a la luz de la pregunta y las opciones que se van a evaluar, en lugar de procesarse antes de conocer qué se pregunta. El modelo entrena 29,29B parámetros en las 60 capas del decodificador de texto.

Con un tamaño de repositorio de 58,6 GB, admite hasta 255 opciones por pregunta y 32.768 tokens por fila de prompt (estado más una pregunta). Declara una puntuación de 69,97 en el Decision Index 0.3, calculada en una ejecución propia del autor sobre 140.178 peticiones puntuadas que promedian 37 benchmarks, y todavía no figura en la tabla de clasificación pública.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Gemma-4-31B-it) con atención bidireccional en 10 capas globales y causal en 50 capas de ventana deslizante |
| Parametros totales | 31B (29,29B entrenados en las 60 capas del decodificador de texto) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens por fila de prompt (estado más una pregunta); ventana deslizante de 1.024 tokens en 50 capas |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT con `modules_to_save` para las 60 capas) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-31B-it, un transformer decoder que intercala 10 capas de atención global con 50 capas de ventana deslizante de 1.024 tokens. El fine-tune es completo sobre las 60 capas del decodificador de texto (29,29B parámetros); los embeddings de tokens, la normalización final y la capa de salida se conservan del backbone. Los pesos se almacenan como adaptador PEFT con `modules_to_save`, junto a un LoRA sobre los embeddings que es exactamente cero; la librería `sieve` 0.3.3 o superior copia las capas al backbone en el lugar, de modo que el modelo ocupa aproximadamente la misma memoria que el backbone.

La modificación arquitectónica clave es la atención bidireccional en las 10 capas globales: cada token atiende a todos los tokens del prompt en ambas direcciones, mientras que las capas de ventana deslizante siguen siendo causales. El entrenamiento se realizó con este mismo esquema de atención, registrado en `training_config.json` con el campo `"attention": "bidir_global"`. La puntuación se obtiene multiplicando el estado oculto final en la ranura de respuesta por las filas de la capa de salida correspondientes a los tokens de etiqueta de cada opción (A, B, …, hasta 255) y aplicando un softmax a temperatura fija T = 8,5495, la temperatura de entrenamiento. No se detalla en la información disponible el volumen de tokens de entrenamiento ni la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Clasificación de texto mediante decisiones tipadas: `choice` (entre 2 y 255 opciones con claves del solicitante, opcionalmente descritas), `noul` (sí/no, devuelve P(sí)) y `score` (lista ordenada de 2 a 10 niveles, devuelve el nivel esperado, una confianza y la probabilidad por nivel).
- Devuelve probabilidades calibradas por opción, no texto generado; nunca trunca, descarta ni reordena opciones.
- Procesa estados en texto plano o JSON, con una pregunta por fila de prompt para aislar cada decisión.
- Atención bidireccional sobre el prompt en las capas globales, que permite condicionar la lectura del estado a la pregunta formulada.
- No soporta tool calling ni function calling (no es un modelo generativo).
- No soporta razonamiento multi-paso ni modo thinking: el prompt se construye con la plantilla de chat de Gemma con thinking desactivado.
- Capacidades multilingües limitadas al inglés según la model card.
- Sin capacidades de visión ni audio declaradas.

## Casos de uso

- Enrutamiento de tickets de soporte: dado el texto de una incidencia como estado y una pregunta `choice` con las categorías del sistema de ticketing, el modelo devuelve la categoría más probable con su confianza, lo que permite derivar automáticamente al equipo adecuado.
- Moderación de contenido con umbrales: usando preguntas `noul` sobre el texto de un comentario, se obtiene P(sí) para cada política y se aplican umbrales configurables antes de escalar a revisión humana.
- Puntuación de calidad en pipelines de datos: con preguntas `score` de 2 a 10 niveles sobre pares pregunta-respuesta o documentos, se obtiene el nivel esperado y su distribución, útil para filtrar corpus de entrenamiento.
- Evaluación automática de respuestas de modelos: dado un estado con la pregunta, la respuesta de referencia y la respuesta candidata, el modelo emite una decisión `choice` o `score` sobre la calidad, sin necesidad de un juez generativo que produzca texto.
- Clasificación de intenciones en asistentes conversacionales: con hasta 255 opciones por pregunta, se pueden cubrir catálogos amplios de intenciones en una sola llamada y obtener la probabilidad de cada una para desambiguar.
- Extracción de etiquetas estructuradas sobre JSON: al recibir un objeto JSON como estado, el modelo responde a preguntas tipadas sobre sus campos (por ejemplo, si un registro cumple una condición) y devuelve probabilidades que se integran en reglas de negocio.
- Anotación asistida con calibración: las probabilidades por opción permiten seleccionar automáticamente los casos de alta confianza y derivar los de baja confianza a anotadores humanos, reduciendo el coste de etiquetado.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo en el model-index de la model card. La puntuación corresponde a una ejecución propia y no está verificada en la tabla de clasificación pública.

| Benchmark | Metrica | Resultado | Notas |
|---|---|---|---|
| Decision Index 0.3 public suite | decision_index | 69,97 | Corregido por azar; 140.178 peticiones puntuadas; promedia 37 benchmarks; ejecución propia, no verificada |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 84 GB en bf16, incluyendo la caché de PyTorch; el pico medido es de 86.348 MiB sobre 400 peticiones públicas.
- GPU recomendadas: una GPU de 96 GB (por ejemplo, H100 96GB o A100 80GB no es suficiente para el pico declarado) o dos GPU con la opción `split`.
- No cabe en GPU de consumo: el modelo completo en bf16 exige alrededor de 84-86 GB, por encima de los 24 GB de una RTX 4090 o los 48 GB de una RTX 6000 Ada.
- Opciones de despliegue: la librería `sieve` (versión 0.3.3 o superior) con transformers 5.17.0, peft 0.21.0, accelerate 1.15.0 y torch 2.8.0 con CUDA 12.8; se sirve mediante FastAPI y uvicorn según las instrucciones de instalación de la model card. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Gestión de memoria: si se produce un fallo por memoria, el fragmento de forward se reduce a la mitad y la petición se reintenta; una fila individual que no cabe genera un error ordinario para que una ejecución reanudada la reintente.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sieve-31B-v2 | 31B (29,29B entrenados) | 32.768 tokens por fila de prompt | Modelo de decisión con atención bidireccional en capas globales; no genera texto | Apache 2.0 | Hugging Face (73 descargas) |
| google/gemma-4-31B-it | 31B | No disponible en la información proporcionada | Modelo generativo base del que deriva Sieve-31B-v2 | No disponible en la información proporcionada | Hugging Face |
| Modelos de clasificación tipo encoder (por ejemplo, DeBERTa o ModernBERT) | No disponible | No disponible | Clasificación discriminativa clásica con cabeza de clasificación | No disponible | Hugging Face |

No se dispone de datos de rendimiento comparables de las alternativas en la información proporcionada, por lo que no se puede establecer una comparación cuantitativa con Sieve-31B-v2.

## Limitaciones y advertencias

- Solo admite inglés según la model card; el rendimiento en otros idiomas no está documentado.
- No genera texto: no sirve para tareas de generación, resumen, traducción ni diálogo abierto.
- Límites declarados: máximo 255 opciones por pregunta y 32.768 tokens por fila de prompt (estado más una pregunta); las peticiones mayores se rechazan como `Unsupported`.
- La puntuación del Decision Index 0.3 (69,97) procede de una ejecución propia del autor y no está verificada ni publicada en la tabla de clasificación; debe tratarse como un dato no confirmado.
- La temperatura está fijada en 8,5495 (la de entrenamiento); no se documenta la posibilidad de ajustarla.
- El modelo requiere la librería `sieve` para cargarse correctamente con atención bidireccional; una versión sin el campo `attention` en la configuración carga con atención causal, lo que altera el comportamiento.
- No se documentan sesgos conocidos, tasas de alucinación ni evaluaciones de robustez en la información disponible.
- El uso comercial está permitido por la licencia Apache 2.0, pero debe verificarse la licencia del modelo base google/gemma-4-31B-it, no disponible en la información proporcionada.
- El tamaño del repositorio (58,6 GB) y los requisitos de memoria (unos 84-86 GB en bf16) limitan el despliegue a hardware de gama alta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sthanika-ai/Sieve-31B-v2
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Colección de la familia Sieve: https://huggingface.co/collections/sthanika-ai/sieve-6abb93a61dd495f69811c586
- Repositorio de código: https://github.com/sthanika-ai/Sieve
- Sitio de Sthānika AI: https://sthanika.ai/
- Sitio de Sieve: https://sieve.one/
