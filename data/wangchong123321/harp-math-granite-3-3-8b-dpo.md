# wangchong123321/HARP-Math-Granite-3.3-8B-DPO

## Resumen

HARP-Math-Granite-3.3-8B-DPO es un ajuste fino del modelo base IBM Granite-3.3-8B-Base, desarrollado en el marco del proyecto HARP-Math por el usuario wangchong123321. No es un modelo de resolución de problemas matemáticos, sino un generador de enunciados de problemas de matemáticas de bachillerato chino bajo restricciones explícitas: recibe cuatro condiciones (punto de conocimiento, dificultad, competencia matemática y categoría de tarea MATH) y produce un problema completo con estructura de enunciado, análisis y respuesta. El modelo se distribuye con pesos fusionados en bf16, listos para cargar directamente con transformers.

La cadena de entrenamiento parte de Granite-3.3-8B-Base, pasa por un SFT mixto de 25.021 ejemplos y culmina en una fase de optimización por preferencias directas (DPO) sobre 1.501 pares de preferencia, donde la respuesta elegida es una versión revisada del problema y la rechazada es un candidato defectuoso. Con 8.170.835.968 parámetros y licencia Apache 2.0, el modelo está orientado principalmente al idioma chino y a un dominio muy específico.

Su relevancia actual es acotada pero concreta: cubre una tarea de generación condicionada de contenido educativo que los modelos generalistas no abordan con el formato y las restricciones requeridas. La información pública sobre benchmarks es inexistente y el modelo cuenta con cero descargas, por lo que debe tratarse como un artefacto de investigación más que como un componente listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia IBM Granite 3.3) |
| Parametros totales | 8.170.835.968 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | pesos publicados en bf16; el entrenamiento DPO uso 4bit NF4 (LoRA); no se documentan GGUF ni otras cuantizaciones |
| Idiomas soportados | chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers), bf16 fusionado |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del transformer decoder-only de IBM Granite 3.3-8B-Base, sin modificaciones estructurales. El ajuste se realizó en dos fases: primero un SFT mixto sobre 25.021 ejemplos del proyecto HARP-Math, y después una fase DPO sobre 1.501 pares de preferencia. Cada par se construye a partir de una misma condición de problema: la respuesta elegida es la versión revisada que cumple los criterios, y la rechazada es un candidato original con defectos. Las condiciones de cada par provienen del propio backbone, de modo que los conjuntos de los tres backbones empleados en el proyecto son disjuntos.

La configuración DPO emplea LoRA con r=16 y alpha=32 sobre cuantización 4bit NF4, beta=0.1, pérdida sigmoide y pref_ftx=0, con learning rate 1e-6 durante una época (188 pasos) en una única A100 de 40 GB, en 31 minutos y 26 segundos. La pérdida de entrenamiento final fue 0.5205 (último paso 0.4023) y la precisión de recompensa alcanzó 1.0. Los adaptadores LoRA se fusionaron posteriormente con el modelo base para publicar pesos bf16 completos. El filtrado de preferencias se apoya en una evaluación de siete dimensiones realizada con qwen-plus, lo que introduce ruido de juicio documentado por el propio autor.

## Capacidades

- Generación de enunciados de problemas de matemáticas de bachillerato chino condicionados por cuatro restricciones: punto de conocimiento, dificultad, competencia matemática y categoría de tarea MATH.
- Producción de salida estructurada en tres bloques (enunciado, análisis y respuesta) terminada con el marcador `【命题结束】`.
- Generación de texto conversacional mediante la plantilla de chat de Granite 3.
- Especialización en contenido educativo en chino; no se documenta soporte multilingüe más allá del chino.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso autónomo.
- No se documenta modo de razonamiento explícito (thinking), visión ni audio.
- No es un modelo de resolución de problemas matemáticos; su función es la generación de enunciados bajo condiciones.

## Casos de uso

- Generación de bancos de ejercicios para preparación de exámenes de acceso a la universidad en China: el modelo produce problemas etiquetados por punto de conocimiento y dificultad, lo que permite construir conjuntos de práctica filtrables sin intervención manual del profesorado.
- Creación de material didáctico diferenciado: dado un nivel de dificultad y una competencia matemática concreta, el modelo genera variantes de problemas para adaptar el material a distintos perfiles de alumnado.
- Alimentación de plataformas de práctica adaptativa: la salida estructurada en enunciado, análisis y respuesta facilita la integración automática en bases de datos de ejercicios con solución y explicación asociadas.
- Evaluación de currículos y cobertura de temario: al condicionar la generación por punto de conocimiento y categoría MATH, permite generar muestras representativas para auditar qué áreas del temario están bien cubiertas por un banco de ejercicios existente.
- Investigación en generación condicionada de contenido educativo: el par SFT más DPO y el conjunto de 1.501 pares de preferencia con evaluación en siete dimensiones constituyen un material útil para estudiar alineación en dominios especializados.
- Generación de problemas con formato consistente para pipelines de evaluación automática: el marcador de cierre y la estructura fija enunciado/análisis/respuesta simplifican el parseo y la validación automática de la salida.
- Prototipado de asistentes de creación de problemas para docentes: un profesor introduce las cuatro condiciones y obtiene un borrador completo que puede revisar y ajustar, reduciendo el tiempo de preparación de material.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 16,3 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica se recomienda al menos 20-24 GB de VRAM para secuencias de salida largas (max_new_tokens 4096).
- GPU profesionales recomendadas: A100 40 GB (la empleada en el entrenamiento), A100 80 GB, H100.
- GPU de consumo: en bf16 no cabe en tarjetas de 16 GB; en cuantización de 8 bits podría ajustarse en una RTX 4090 (24 GB) con margen limitado; en 4 bits cabría en tarjetas de 12-16 GB, aunque no se publican pesos cuantizados oficiales.
- Opciones de despliegue: transformers con `device_map="auto"` es la vía documentada; vLLM, TGI, llama.cpp u Ollama no están documentados por el autor y requerirían conversión propia de pesos.
- Latencia y throughput: no disponible. El autor recomienda temperature 0.8 y max_new_tokens 4096, lo que implica generaciones largas y coste de inferencia considerable por petición.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HARP-Math-Granite-3.3-8B-DPO | 8,17 B | no disponible | Generación condicionada de problemas de matemáticas (zh) | Apache 2.0 | Hugging Face, ModelScope |
| IBM Granite-3.3-8B-Base | 8 B | no disponible | Modelo base generalista | Apache 2.0 | Hugging Face |
| Modelos generalistas de 7-8 B (p. ej. Qwen, Llama) | 7-8 B | variable | Propósito general, resolución y generación | variable | Hugging Face |

La comparación con alternativas de la misma categoría es limitada: no se dispone de datos de benchmarks del modelo ni de modelos comparables específicos de generación condicionada de problemas en chino con los que contrastar rendimiento. La comparación con el modelo base es directa en arquitectura y licencia, pero no en comportamiento, ya que el ajuste especializa el modelo en una tarea muy concreta.

## Limitaciones y advertencias

- El modelo está diseñado exclusivamente para la generación de problemas de matemáticas de bachillerato chino bajo condiciones; no es un solucionador de problemas matemáticos y su uso fuera de ese dominio no está validado.
- El filtrado de preferencias durante el DPO dependió de evaluaciones en siete dimensiones realizadas con qwen-plus, lo que introduce ruido de juicio reconocido por el autor; la calidad de la alineación está acotada por ese evaluador.
- El modelo solo declara soporte de chino; el rendimiento en otros idiomas no está documentado y probablemente sea deficiente.
- Riesgo de alucinación en el contenido matemático: los enunciados, análisis y respuestas generados pueden contener errores matemáticos o inconsistencias, especialmente en problemas de dificultad alta; requiere revisión humana antes de uso educativo.
- La longitud de contexto no está documentada, lo que dificulta planificar despliegues con entradas largas o conversaciones multi-turno extensas.
- El modelo tiene cero descargas y cero likes en el momento de la ficha, sin benchmarks publicados; debe considerarse un artefacto de investigación sin validación externa.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de garantías y de evaluación independiente hace desaconsejable su uso en producción sin validación propia.
- El formato de salida depende del marcador `【命题结束】`; variaciones en la plantilla de chat o en los parámetros de generación pueden romper la estructura esperada.

## Enlaces

- Hugging Face: https://huggingface.co/wangchong123321/HARP-Math-Granite-3.3-8B-DPO
- Modelo base: https://huggingface.co/ibm-granite/granite-3.3-8b-base
- Dataset de preferencias y puntuaciones (ModelScope): https://www.modelscope.cn/datasets/tjnu_edu_community/HARP-Math-Dataset_qwen3-8B
- Repositorio ModelScope del modelo: `tjnu_edu_community/harp-math-granite-dpo-8B` (referenciado en la model card)
