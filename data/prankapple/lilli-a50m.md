# Prankapple/Lilli-A50M

## Resumen

Lilli-A50M (también denominado Lilli-50M-ELM en la model card) es un modelo de lenguaje causal de código abierto desarrollado por el usuario Prankapple y publicado en Hugging Face. Se trata de un modelo pequeño, de aproximadamente 49,8 millones de parámetros activos y 77,5 millones de parámetros totales, entrenado desde cero sobre un subconjunto de FineWeb-Edu de 57,5 millones de tokens.

Su principal particularidad es la arquitectura `ExpertLayerModel` (ELM), una variante de mezcla de expertos (MoE) que incorpora un embudo de expertos jerárquico: la capa 1 selecciona 4 de 6 expertos y la capa 2 ramifica hacia 16 de 30 expertos hijos, con jueces de estrechamiento sucesivos (16 -> 8 -> 4 -> 2 -> 1). El modelo emplea 6 capas, dimensión de modelo 512, 8 cabezas de atención con 4 cabezas KV y un vocabulario de 16.384 tokens.

Es relevante como ejemplo didáctico y experimental de arquitectura MoE compacta entrenada con recursos mínimos, distribuida en formato GGUF y con la librería `elm` como dependencia para su carga. Su ventana de contexto de 512 tokens y su volumen de entrenamiento lo sitúan en el ámbito de la investigación y la experimentación, no en aplicaciones de producción exigentes.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ExpertLayerModel (ELM), transformer causal con MoE jerárquico |
| Parámetros totales | 77.517.568 (~77,5M) |
| Parámetros activos | ~49,8M |
| Longitud de contexto | 512 tokens |
| Tipos de cuantización | GGUF (se referencia lilli_q8_0.gguf; el repo incluye formato GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (librería elm) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura `ExpertLayerModel` (ELM), un transformer causal con 6 capas, dimensión de modelo 512, 8 cabezas de atención y 4 cabezas KV (atención agrupada), con un vocabulario de 16.384 tokens. La innovación principal es el "expert funnel": en la capa 1 se seleccionan 4 de 6 expertos con una dimensión de feed-forward de 160, y en la capa 2 se ramifica hacia 16 de 30 expertos hijos con una dimensión de feed-forward de 192. Posteriormente, unos jueces de estrechamiento reducen progresivamente la selección (16 -> 8 -> 4 -> 2 -> 1), lo que reduce el coste computacional respecto a una MoE convencional manteniendo capacidad de especialización.

El entrenamiento se realizó desde cero sobre un subconjunto de FineWeb-Edu de 57,5 millones de tokens, un corpus educativo filtrado. No se documenta en la información disponible el uso de RLHF, DPO u otras técnicas de alineación, ni detalles sobre la composición multiplicativa del dataset. La pérdida de lenguaje de prueba en held-out es de 4,2938, con una perplejidad de 73,24.

## Capacidades

- Generación de texto causal en inglés (corpus de entrenamiento en inglés; idiomas no detallados en la model card).
- Modelado de lenguaje base con perplejidad de 73,24 en held-out.
- Ejecución de un bucle de generación con seguimiento de trazas de expertos (`traces` devuelto por `model.generate`), útil para inspeccionar el enrutamiento del embudo de expertos.
- Cuantización en formato GGUF para despliegue ligero.
- No se documentan capacidades de tool calling, razonamiento multi-paso, visión, audio ni modo de razonamiento explicito.

## Casos de uso

- Experimentación educativa con arquitecturas MoE: el modelo sirve para estudiar el comportamiento del embudo de expertos, inspeccionando las trazas de enrutamiento que devuelve `model.generate` en cada paso.
- Prototipado rápido de pipelines de generación de texto en un equipo de investigación: su tamaño (~0,3 GB de repo) permite iterar y probar hipótesis en minutos en una sola GPU consumer.
- Pruebas de cuantización GGUF: al publicarse pesos GGUF (lilli_q8_0.gguf), es un banco de pruebas para comparar precisión y latencia entre cuantizaciones en hardware modesto.
- Investigación en eficiencia de datos: entrenado con solo 57,5 millones de tokens, sirve como referencia para estudiar regímenes de datos ultra-bajos y sobreajuste.
- Generación de texto corto en dispositivos embebidos o entornos sin GPU dedicada: sus 49,8M parámetros activos y contexto de 512 tokens encajan en aplicaciones de texto muy acotado.
- Docencia y exploración de la librería `elm`: el flujo de carga con `load_gguf` y generación con `model.generate` documenta un caso de uso mínimo reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El único dato de rendimiento reportado es la pérdida de lenguaje de prueba en held-out y la perplejidad asociada:

| Métrica | Valor |
|---|---|
| Held-out Test LM Loss | 4,2938 |
| Perplexity (held-out) | 73,24 |

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de ~77,5M de parámetros totales en GGUF Q8_0, los pesos ocupan del orden de decenas de megabytes; en la práctica cabe holgadamente en cualquier GPU consumer, incluso en memoria de CPU.
- GPU recomendadas: cualquier GPU con al menos unos pocos cientos de MB libres; desde integradas hasta RTX 4090 o A100/H100 sin problema. El modelo es de tamaño reducido y no requiere GPU de gama alta.
- Cabe en GPU consumer: sí, en la práctica totalidad de tarjetas disponibles actualmente.
- Opciones de despliegue: carga mediante la librería `elm` (`load_gguf`) del propio autor, ejecutable en CPU o CUDA; al distribuirse en GGUF, es susceptible de herramientas compatibles con ese formato, aunque la carga documentada en la model card usa el runtime `elm`.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos comparativos de benchmarks en la información proporcionada, por lo que la comparativa se limita a características estructurales y de licencia frente a alternativas conceptuales de tamaño similar.

| Modelo | Parámetros | Contexto | Licencia | Formato | Benchmark publicado |
|---|---|---|---|---|---|
| Lilli-A50M / ELM | ~77,5M totales, ~49,8M activos | 512 | MIT | GGUF | No (solo perplejidad 73,24) |
| Modelos pequeños tipo GPT-2 / TinyLlama | no disponible en esta ficha | no disponible | MIT u Apache 2.0 según variante | safetensors, GGUF | no disponible en esta ficha |
| Otros ELM de la misma librería | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Ventana de contexto muy corta (512 tokens), insuficiente para tareas que requieran conversaciones largas o documentos extensos.
- Entrenado con 57,5 millones de tokens y sobre un único corpus en inglés (FineWeb-Edu); los idiomas soportados no están declarados, por lo que el rendimiento en castellano u otros idiomas es desconocido y probablemente pobre.
- Riesgo elevado de alucinación y de generar texto incoherente por el bajo volumen de entrenamiento y el tamaño reducido de parámetros.
- Perplejidad de referencia de 73,24 en held-out, propia de un modelo muy pequeño; su calidad no es comparable a la de modelos de varios miles de millones de parámetros.
- Licencia MIT, por lo que el uso comercial está permitido sin restricciones personalizadas, siempre que se mantenga el aviso de licencia correspondiente.
- No se documentan evaluaciones de sesgos, toxicidad ni alineación; en producción serían necesarias capas de moderación adicionales.
- El modelo depende para su carga de la librería `elm` (no incluida en el repo de Hugging Face según la información disponible); verificar compatibilidad de versiones antes de integrarlo.
- El nombre del modelo difiere entre el ID del Hub ("Lilli-A50M") y la model card ("Lilli-50M-ELM"), lo que puede causar confusión en la gestión de artefactos.

## Enlaces

- Hugging Face: https://huggingface.co/Prankapple/Lilli-A50M
