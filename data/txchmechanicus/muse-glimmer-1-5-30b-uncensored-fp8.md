# txchmechanicus/Muse-Glimmer-1.5-30B-Uncensored-FP8

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-FP8 es un modelo de la familia Muse-Glimmer, publicado en Hugging Face por el usuario txchmechanicus bajo licencia Apache 2.0. Por el nombre se infiere que se trata de una variante de 30.000 millones de parámetros, con ajuste "uncensored" (orientado a reducir los rechazos de contenido) y cuantizada en FP8 (coma flotante de 8 bits). El repositorio se creó el 25 de diciembre de 2026 y, en el momento de la consulta, no registra ninguna descarga ni ningún "like".

La relevancia de esta ficha es limitada y debe leerse con cautela: la model card no contiene más que la declaración de licencia (`license: apache-2.0`), sin descripción, arquitectura, datos de entrenamiento, benchmarks ni instrucciones de uso. Tampoco se declaran idiomas soportados ni pipeline. Por tanto, todo lo que no figure en este documento debe considerarse no disponible y no verificable a partir de la información pública del repositorio.

Se recomienda a desarrolladores e investigadores tratar este repositorio como un artefacto sin documentación de referencia hasta que el autor publique una model card completa con arquitectura, origen de los pesos base y resultados reproducibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre sugiere un transformer de ~30B, no confirmado) |
| Parametros totales | 30B (inferido del nombre del repositorio; no confirmado en la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (inferido del sufijo "-FP8"; no confirmado en la model card) |
| Idiomas soportados | no disponible (la model card no declara idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (probablemente safetensors por el tag region:us, no confirmado) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura en la model card: no se indica si es un transformer denso, un modelo MoE o una arquitectura híbrida, ni el número de capas, cabezas de atención o dimensión de embeddings. Tampoco se documenta el mecanismo de cuantización empleado para el formato FP8 (por ejemplo, si es per-tensor, per-channel o con escalas dinámicas), dato crítico para evaluar la pérdida de precisión frente a los pesos originales.

No hay datos sobre el corpus de entrenamiento, el número de tokens, la composición del dataset, ni sobre si se aplicó RLHF, DPO o algún método de alineación. El sufijo "Uncensored" sugiere un ajuste fino dirigido a eliminar rechazos de contenido, pero no se especifica la técnica (abliteración, fine-tuning con datos sin filtro, activaciones modificadas) ni el modelo base sobre el que se ha derivado. Tampoco se documenta ninguna innovación técnica como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto: presuntamente disponible, aunque no documentada en la model card.
- Razonamiento, código y matemáticas: no documentado.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (no se declaran idiomas).
- Capacidades especiales (modo thinking, visión, audio): no disponible. El nombre no indica modalidad distinta de texto.
- Comportamiento "uncensored": el etiquetado del repositorio sugiere un ajuste para reducir negativas a peticiones, pero no se describe su alcance ni sus límites.

## Casos de uso

Dado que no existe documentación funcional, los casos de uso deben considerarse hipotéticos y sujetos a verificación empírica por parte del usuario:

- Evaluación comparativa de cuantizaciones FP8: el repositorio puede servir para medir la degradación de calidad frente a los pesos originales de 30B en tareas de generación y código, siempre que el usuario localice el modelo base para disponer de referencia.
- Investigación sobre ajustes "uncensored": útil para estudios de alineación y rechazo de contenido, comparando tasas de negativa frente a variantes alineadas del mismo tamaño.
- Despliegue en GPU con formato FP8 nativo: en hardware que soporte FP8 (por ejemplo, H100/H200 o L40S), permite servir un modelo de 30B con menor huella de memoria que en BF16.
- Prototipado de asistentes conversacionales en entornos internos: si el modelo funciona, podría desplegarse con vLLM o TGI si se dispone de una versión compatible con FP8, siempre con validación previa de calidad.
- Generación de código en pipelines internos: viable únicamente tras validar con HumanEval o un conjunto interno, porque no hay benchmarks publicados.
- Experimentación académica con modelos de 30B en una sola GPU: en una A100 80GB o H100 80GB, un modelo de 30B en FP8 ocupa del orden de 30 GB de pesos, lo que deja margen para el KV cache, aunque el tamaño exacto de este no se conoce.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: del orden de 30 GB solo para pesos en FP8; habría que sumar el KV cache, cuyo tamaño no puede calcularse sin conocer el contexto y las dimensiones de la arquitectura. Incluyendo overhead, una estimación práctica estaría entre 35 y 45 GB para contextos moderados, aunque es una aproximación no confirmada.
- GPU recomendadas: H100 80GB, H200, L40S (48GB, ajustado para contextos largos) o A100 80GB (FP8 no nativo en Ampere, requeriría emulación o la versión BF16 del modelo base).
- GPU de consumo: una RTX 4090 (24GB) o RTX 5090 (32GB) no cuentan con memoria suficiente para los pesos FP8 de 30B más el KV cache; sería necesario recurrir a offload a RAM o a una versión cuantizada a 4 bits del modelo base.
- Opciones de despliegue: vLLM y TGI soportan FP8 en GPUs compatibles; llama.cpp no usa FP8 al ser formato orientado a GPU, y requeriría una conversión a GGUF del modelo base.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored-FP8 | 30B (inferido del nombre) | no disponible | FP8 (inferido) | Apache 2.0 | Hugging Face, sin descargas |
| Alternativas de 30B (p. ej. familias tipo Qwen, Llama 30B+) | ~30B | no disponible | GGUF, AWQ, GPTQ | variables | no disponible |
| Alternativas "uncensored" derivadas de modelos 30B+ | ~30B | no disponible | GGUF, FP8 | variables | no disponible |

No se dispone de datos suficientes para construir una comparativa cuantitativa fiable: la model card no declara arquitectura, contexto, benchmarks ni modelo base de derivación, de modo que no es posible emparejarlo rigurosamente con alternativas de la misma categoría.

## Limitaciones y advertencias

- Riesgo elevado de alucinación y de comportamiento impredecible: no hay benchmarks, ni evaluación de seguridad, ni descripción del ajuste realizado.
- El sufijo "Uncensored" sugiere una reducción deliberada de los mecanismos de rechazo, lo que puede derivar en contenido inapropiado o inseguro para uso en producción sin filtros adicionales.
- Licencia Apache 2.0: permite uso comercial y modificación, pero obliga a conservar avisos de licencia y atribución; la responsabilidad sobre el uso recae en el usuario.
- El repositorio tiene 0 descargas y 0 likes y se creó y actualizó el 25 de diciembre de 2026, lo que indica que no ha sido validado por la comunidad.
- No se declara el modelo base ni la procedencia de los pesos, lo que impide auditar sesgos, datos de entrenamiento o cumplimiento normativo.
- No se documenta el soporte multilingüe: asumir castellano de España como idioma fiable sería una hipótesis no respaldada.
- La cuantización FP8 no garantiza paridad de calidad con los pesos originales, y no se publica ninguna métrica de degradación.
- El tamaño de contexto y el número de capas son desconocidos, por lo que el KV cache y los requisitos de memoria reales no pueden calcularse con precisión.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/txchmechanicus/Muse-Glimmer-1.5-30B-Uncensored-FP8
- Model card del autor: no contiene más información que la licencia
- Papers, blogs, demos o repositorios asociados: no disponibles
