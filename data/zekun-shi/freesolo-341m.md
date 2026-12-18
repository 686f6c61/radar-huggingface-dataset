# zekun-shi/FreeSolo-341M

## Resumen

FreeSolo-341M es un modelo de lenguaje de tipo transformer, sin instrucciones (base), desarrollado por zekun-shi y aceptado en ICLR 2027. Su propuesta principal es una atención de largo alcance sin RoPE (rotary position embeddings) que combina una ventana local con rotación posicional y un mecanismo de atención dispersa sobre claves medias de chunks para leer información a larga distancia sin rotar queries ni keys. El modelo se entrenó sobre FineWeb-Edu con una longitud de contexto de 4.096 tokens y está diseñado para evaluar extrapolación de longitud zero-shot, es decir, generalizar a contextos mayores que los vistos en entrenamiento.

Con 341 millones de parámetros, es un modelo de investigación orientado a estudiar mecanismos de atención eficiente y extrapolación de contexto, no un asistente listo para producción. Su relevancia radica en que propone una alternativa a las técnicas habituales de extensión de contexto (RoPE scaling, YaRN, etc.) mediante un diseño de atención que puntúa claves medias de chunks completados y lee cuatro chunks seleccionados por query y cabeza. La model card reporta resultados en RULER que decrecen a medida que crece el contexto, lo que sirve como referencia honesta del estado del arte en extrapolación a esta escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención dispersa sobre chunks y RoPE solo en ventana local (FS) |
| Parametros totales | 341.102.208 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens en entrenamiento; extrapolación zero-shot evaluada hasta 16k |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan recetas de cuantización) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | Safetensors (PyTorch); repo de 1.4 GB |

## Arquitectura y entrenamiento

FreeSolo emplea un transformer con dos componentes de atención diferenciados: una ventana local que conserva RoPE y un mecanismo de largo alcance que no rota queries ni keys. En la parte de largo alcance, el modelo calcula claves medias por chunk completado (chunk mean keys) y, para cada query y cabeza, selecciona cuatro chunks a leer. Este diseño soporta búsqueda, poda por norma (FS-L) y resumen jerárquico, y da lugar a una variante de recuperación de dos bosques (FS-B) descrita en la model card. La motivación es evitar la degradación típica de RoPE al extrapolar longitud, manteniendo la rotación solo donde aporta (el contexto local).

El entrenamiento se realizó sobre el dataset FineWeb-Edu con una ventana de 4.096 tokens. La model card no detalla el número total de tokens, la composición exacta del dataset ni si hubo fases de RLHF o DPO; se trata de un modelo base sin ajuste por instrucciones. Los detalles de entrenamiento, checksums de artefactos y citación se remiten al archivo USAGE.md del repositorio.

## Capacidades

- Generación de texto autoregresiva en inglés como modelo base.
- Extrapolación de longitud zero-shot: entrenado a 4k y evaluado hasta 16k sin ajuste específico.
- Recuperación de información en contexto largo mediante atención dispersa sobre chunks (búsqueda de hechos aislados).
- Soporte de poda por norma (FS-L) y recuperación de dos bosques (FS-B) como variantes del mecanismo de atención.
- No dispone de ajuste por instrucciones, tool calling, function calling ni modo de razonamiento explícito.
- No soporta visión, audio ni capacidades multimodales.
- Capacidades multilingües limitadas al inglés.

## Casos de uso

- Investigación en extrapolación de contexto: el modelo sirve como banco de pruebas para estudiar cómo generalizan los mecanismos de atención sin RoPE a longitudes mayores que las de entrenamiento, comparando curvas de RULER a 2k, 4k, 8k y 16k.
- Evaluación de mecanismos de atención dispersa: útil para reproducir y comparar variantes FS, FS-L y FS-B en tareas de recuperación de un solo hecho dentro de contextos largos.
- Recuperación de hechos aislados en documentos largos: la atención sobre claves medias de chunks permite localizar un dato concreto (por ejemplo, un número oculto en un texto) sin procesar toda la secuencia con atención densa.
- Punto de partida para fine-tuning: al ser un modelo base de 341M con licencia MIT, puede ajustarse para tareas específicas de dominio en inglés donde se requiera contexto moderado.
- Docencia y divulgación: su tamaño reducido y su diseño de atención explícito lo hacen adecuado para explicar conceptos de atención dispersa, chunking y extrapolación posicional en cursos o talleres.
- Experimentos de eficiencia computacional: permite medir el coste de la atención sobre chunks frente a atención densa en GPUs de gama media, dado su tamaño de 341M parámetros.

## Benchmarks y rendimiento

La model card reporta resultados de RULER (media de tareas) a distintas longitudes de contexto, con 100 ejemplos por tarea y semilla 42. A 2k y 4k se evalúan 12 tareas; a 8k y 16k, 13 tareas (se añade QA-2).

| Contexto | 2k | 4k | 8k | 16k |
|---|---:|---:|---:|---:|
| RULER mean | 30,70 | 23,26 | 16,45 | 11,84 |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar. Los datos anteriores son resultados de evaluación del checkpoint, no de la comparativa de familia de modelos que aparece en las figuras del paper.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 0,7 GB solo para pesos (341M parámetros), más overhead de activaciones y caché KV; en la práctica, menos de 2 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: alrededor de 0,35 GB de pesos; en 4 bits, alrededor de 0,2 GB (no se documentan recetas oficiales de cuantización).
- GPU recomendadas: cualquier GPU consumer con CUDA es suficiente, incluidas RTX 3060, RTX 4060, RTX 4090; también A100, H100 o L4 para despliegue en servidor.
- Cabe holgadamente en GPU consumer de gama media y baja.
- Opciones de despliegue: el autor indica PyTorch con CUDA y un paquete propio (`freesolo-source.zip`) con el comando `freesolo-generate`. No se documenta soporte oficial para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FreeSolo-341M | 341M | 4k entrenamiento; extrapolación evaluada a 16k | Atención dispersa sobre chunks, sin RoPE en largo alcance | MIT | Hugging Face (zekun-shi/FreeSolo-341M) |
| Alternativas de tamaño similar | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la información proporcionada de modelos comparables concretos de la misma categoría (transformer base de ~300-400M orientado a extrapolación de contexto) con datos verificables de parámetros, contexto y licencia. La comparativa queda, por tanto, limitada al propio modelo.

## Limitaciones y advertencias

- Es un modelo base sin ajuste por instrucciones: no sigue instrucciones de forma fiable ni está pensado para uso conversacional directo.
- El rendimiento en RULER cae de forma marcada al aumentar el contexto (de 30,70 a 2k hasta 11,84 a 16k), por lo que la extrapolación zero-shot es limitada en la práctica.
- La recuperación es dependiente de la tarea, especialmente cuando hay que combinar varios hechos o valores, según advierte la propia model card.
- Solo soporta inglés; no hay evidencia de capacidades multilingües.
- Riesgo de alucinación propio de un modelo base de 341M entrenado sobre FineWeb-Edu, sin fases de alineación documentadas.
- Sesgos conocidos: no disponibles en la información proporcionada; cabe esperar los sesgos del corpus FineWeb-Edu.
- La licencia MIT permite uso comercial, pero el modelo no está validado para producción y su inferencia oficial depende de un paquete propio con PyTorch y CUDA.
- No se documentan recetas de cuantización ni soporte en motores de inferencia estándar (vLLM, llama.cpp, Ollama, TGI), lo que limita su despliegue fuera del flujo del autor.
- El repositorio tiene pocas descargas (30) y ningún like en el momento de la consulta, lo que refleja su carácter de artefacto de investigación reciente.

## Enlaces

- Hugging Face: https://huggingface.co/zekun-shi/FreeSolo-341M
- Paper (arXiv): https://arxiv.org/abs/2610.17191
- GitHub: https://github.com/zekun-shi/freesolo
- Colección de modelos FreeSolo: https://huggingface.co/collections/zekun-shi/freesolo-6acf9578abafcae91b20b368
- Guía de uso (USAGE.md): https://huggingface.co/zekun-shi/FreeSolo-341M/blob/main/USAGE.md
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
