# RafiulHaiderbro/laya-vision-verite-adapted

## Resumen

LAYA-Vision VERITE adapted es un checkpoint experimental de un modelo de visión-lenguaje de aproximadamente 201 millones de parámetros, publicado por el usuario RafiulHaiderbro como parte de un trabajo de fin de máster (CS 668) en la Universidad de Pace. El modelo parte de una base denominada laya-vision-base y se ha adaptado mediante ajuste fino supervisado (245 pasos, semilla 0, variante full/soft_ce) sobre un conjunto de 1.402 registros de un split de adaptación llamado VERITE. El repositorio tiene como objetivo principal la reproducibilidad de un experimento académico, no el despliegue en producción.

El interés de esta ficha es limitado y fundamentalmente metodológico: el propio autor documenta que el criterio de éxito registrado para esta rama no se cumplió. La precisión en el conjunto limpio de 200 elementos retenidos apenas mejora desde 0,285 de la base hasta 0,330 del modelo adaptado, y el autor advierte explícitamente que la cifra de 0,4725 en el conjunto completo está contaminada por solapamiento entre entrenamiento y ajuste (801 de 1.001 elementos) y no es un resultado válido. Cualquier evaluación debe partir de esta advertencia.

No se dispone de información sobre la arquitectura interna, los idiomas soportados, la licencia ni el pipeline de inferencia. El modelo se publica únicamente en formato safetensors, con un tamaño de repositorio de 0,9 GB, y no registra descargas ni interacciones en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de visión-lenguaje, base laya-vision-base) |
| Parámetros totales | 201.161.350 |
| Parámetros activos | no aplica (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Parámetros entrenables en el ajuste | 114.728.323 de 201M |
| Checkpoint adaptador | adapter_245/ (76.247.040 bytes) |
| Pasos de entrenamiento | 245 (full/soft_ce, semilla 0) |
| Datos de ajuste | 1.402 registros (split de adaptación VERITE) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base laya-vision-base. Por la denominación y el pipeline declarado (visión-lenguaje) y por el tamaño de 201M parámetros, se trata presumiblemente de un transformer multimodal de pequeña escala, pero no se confirma en la documentación proporcionada. El repositorio incluye el checkpoint completo en safetensors y una carpeta de adaptador (adapter_245) con 76,2 MB, lo que sugiere que el ajuste se realizó en modo full fine-tuning con una variante de pérdida soft cross-entropy.

El entrenamiento consistió en 245 pasos sobre 1.402 registros del split de adaptación VERITE, partiendo de laya-vision-base. No se documentan el número de tokens, la composición del dataset, ni si hubo RLHF o DPO. El autor incluye el hash SHA-256 del archivo de pesos (87fa35d8...) y del adaptador (51930e4e...), lo que facilita la verificación de integridad. La innovación técnica destacable es, en realidad, la transparencia metodológica: el autor publica tanto el resultado limpio como la advertencia sobre la contaminación del conjunto completo.

## Capacidades

- Generación multimodal visión-lenguaje: el pipeline declarado es de visión-lenguaje, aunque no se detallan las tareas concretas (VQA, captioning, clasificación visual).
- Razonamiento sobre evidencia visual: el split de adaptación se denomina VERITE y las métricas registradas incluyen lecturas BASE, TRANSFER, EVIDENCE y ADAPTED, lo que sugiere tareas de verificación de afirmaciones con soporte visual.
- Ajuste fino supervisado: el modelo incorpora un adaptador entrenado específicamente para el dominio VERITE.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo thinking, visión o audio: solo visión, según el nombre del modelo; no se confirman otras modalidades.

## Casos de uso

- Reproducción de experimentos académicos: el repositorio está pensado para verificar los resultados del estudio LAYA; se usaría cargando el checkpoint y evaluando sobre el conjunto limpio de 200 elementos retenidos, comparando con la base y con el adaptador.
- Investigación sobre contaminación de datos: el caso documentado de solapamiento train/tune (801 de 1.001 elementos) sirve como ejemplo práctico para diseñar protocolos de separación de conjuntos y detectar fugas de información.
- Estudio de ajuste fino de bajo presupuesto: con 245 pasos y 1.402 registros, el modelo es un caso de referencia para analizar cuánto puede mejorar un ajuste pequeño sobre una base de 201M parámetros.
- Evaluación de técnicas de adaptación (full vs. adaptador): la coexistencia del checkpoint completo y del adaptador permite comparar ambas formas de despliegue en términos de tamaño y comportamiento.
- Docencia en cursos de machine learning: el modelo y su documentación sirven como material para enseñar buenas prácticas de registro de resultados, hashes y criterios de éxito preregistrados.
- Análisis de modelos multimodales pequeños: con 201M parámetros y 0,9 GB de repositorio, es viable ejecutarlo en entornos con recursos limitados para estudiar el comportamiento de modelos compactos en tareas de verificación visual.
- No se recomienda su uso en producción, atención al cliente ni generación de código, dado que no hay evidencia de rendimiento en esas tareas y el propio autor declara que el criterio de éxito no se cumplió.

## Benchmarks y rendimiento

| Métrica (200 elementos retenidos, precisión) | Valor |
|---|---|
| BASE | 0,285 |
| TRANSFER | 0,320 |
| EVIDENCE | 0,325 |
| ADAPTED | 0,330 |
| Conjunto completo adaptado (contaminado, no válido) | 0,4725 |

El autor indica que el criterio de éxito registrado para esta rama no se cumplió. La cifra de 0,4725 corresponde al conjunto completo con solapamiento train/tune en 801 de 1.001 elementos y no debe citarse como resultado. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 201M parámetros en fp32, aproximadamente 0,8 GB de pesos; en fp16, unos 0,4 GB; en int8, unos 0,2 GB. A ello hay que sumar el coste del codificador visual y de las activaciones, no cuantificado en la documentación.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente por capacidad de memoria; no se dispone de datos de latencia ni throughput.
- Cabe en GPU consumer: sí, con amplio margen, dado el tamaño del modelo.
- Opciones de despliegue: no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI. Al publicarse solo en safetensors, sería necesario un script de carga con transformers y un procesador de imagen asociado, no incluido en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LAYA-Vision VERITE adapted | 201M | no disponible | 0,330 en 200 elementos retenidos | no disponible | Hugging Face (0 descargas) |
| laya-vision-fullft-mmfakebench | no disponible | no disponible | no disponible | no disponible | Hugging Face (modelo principal del estudio) |
| laya-vision-base | no disponible | no disponible | 0,285 en 200 elementos retenidos | no disponible | Referenciado como base del ajuste |

No se dispone de información suficiente para comparar con alternativas externas de la misma categoría (modelos visión-lenguaje de ~200M parámetros), por lo que la comparativa se limita a las variantes del propio estudio.

## Limitaciones y advertencias

- El criterio de éxito preregistrado no se cumplió: la mejora de 0,285 a 0,330 es marginal y el autor lo declara explícitamente.
- La cifra de 0,4725 en el conjunto completo está contaminada por solapamiento entre entrenamiento y ajuste y no es un resultado válido; no debe citarse.
- No se dispone de licencia, lo que impide determinar si el uso comercial está permitido; se debe contactar con el autor antes de cualquier uso fuera de investigación.
- No se documentan sesgos conocidos, pero al entrenarse sobre 1.402 registros de un dominio específico (VERITE), es probable que el modelo esté sobreajustado a ese dominio y generalice mal fuera de él.
- Riesgo de alucinación: no evaluado en la información disponible; en modelos de verificación visual de este tamaño es esperable.
- No hay datos sobre longitud de contexto ni idiomas soportados, lo que impide planificar su uso en conversaciones multi-turno o en entornos multilingües.
- El repositorio no incluye pipeline, procesador de imagen ni instrucciones de inferencia, lo que dificulta su uso directo.
- El modelo se publica para reproducibilidad académica; no hay evidencia de calidad suficiente para producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RafiulHaiderbro/laya-vision-verite-adapted
- Modelo principal del estudio (MMFakeBench winner): https://huggingface.co/RafiulHaiderbro/laya-vision-fullft-mmfakebench
- No se han encontrado en la búsqueda web papers, blogs, repositorios o demos adicionales asociados a este modelo.
