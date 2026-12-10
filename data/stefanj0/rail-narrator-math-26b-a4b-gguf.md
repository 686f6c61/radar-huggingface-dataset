# stefanj0/rail-narrator-math-26b-a4b-GGUF

## Resumen

rail-narrator-math-26b-a4b-GGUF es una cuantización GGUF de un ajuste fino del modelo google/gemma-4-26B-A4B-it, publicada por el usuario stefanj0. El modelo base es un transformer MoE de 25.233.142.046 parámetros totales (26B nominales, con 4B activos según el sufijo A4B) desarrollado por Google. El ajuste fino está especializado en una tarea muy concreta: convertir expresiones matemáticas de documentos académicos en texto hablado, es decir, describir verbalmente lo que una ecuación significa para que un lector de PDF pueda pronunciarla en voz alta.

El modelo se integra en rail-narrator, una aplicación de código abierto que lee documentos PDF en voz alta, incluidas las fórmulas matemáticas. El ajuste fino se entrenó para el prompt `math-interpret/8` de la versión 0.1.18 de la aplicación y espera una entrada multimodal: recortes de la página como imágenes más el texto circundante, devolviendo palabras llanas sin símbolos ni LaTeX, aptas para un motor de síntesis de voz.

La relevancia de esta ficha radica en que documenta una cuantización práctica con matriz de importancia (imatrix) que, según el autor, no pierde calidad medible frente al modelo sin cuantizar, y que iguala en tasa de error al modelo profesor (DeepSeek) en la tarea específica. El repositorio ocupa 88,5 GB e incluye pesos en Q4_K_M y Q8_0, además del proyector multimodal original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Gemma 4), multimodal con proyector de visión |
| Parametros totales | 25.233.142.046 |
| Parametros activos | 4B (sufijo A4B del modelo base) |
| Longitud de contexto | 32.768 tokens (configuración de servicio recomendada) |
| Tipos de cuantizacion | Q4_K_M con imatrix (16,80 GB), Q8_0 (26,86 GB), proyector multimodal BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) de Google, con 25.233.142.046 parámetros totales y 4B activos por token, e incluye capacidades multimodales mediante un proyector de visión que se distribuye aparte en el repositorio (`mmproj-gemma-4-26B-A4B-it-BF16.gguf`). El ajuste fino se realizó sobre el checkpoint instruct `google/gemma-4-26B-A4B-it` y se orientó a una única tarea de interpretación matemática para narración hablada, entrenado específicamente para el prompt `math-interpret/8` de rail-narrator v0.1.18.

El autor indica que la cuantización Q4_K_M se generó con una matriz de importancia derivada de las conversaciones de entrenamiento y que, según sus mediciones, no perdió calidad apreciable. La pérdida en el conjunto de validación retenido es de 0,3475. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Interpretación de matemáticas para narración: convierte ecuaciones y expresiones en frases habladas que explican qué cantidad se define, de qué depende y qué condición impone.
- Descripción de notación: nombra símbolos con subíndices y marcas significativas ("L sub c" frente a "L sub r", "alpha one" frente a "alpha two") y omite los índices que solo cuentan ("sub t", "sub i").
- Entrada multimodal: acepta recortes de página como imágenes junto al texto circundante, lo que le permite leer la notación exacta aunque la capa de texto esté corrupta.
- Salida apta para síntesis de voz: produce texto plano sin símbolos, letras griegas, guiones bajos, circunflejos ni LaTeX.
- Comprensión de documentos académicos: usa el contexto del documento para nombrar cantidades con los términos que emplea el propio texto.
- Conversación de un solo turno con mensaje de sistema: el formato esperado es un turno de usuario con las imágenes primero y el texto después.
- Modo de razonamiento desactivado en el uso previsto ("thinking off").
- Capacidades generales del modelo base (generación de texto, código, matemáticas) no están documentadas en la información disponible para este ajuste.

## Casos de uso

- Lectura accesible de artículos científicos: la aplicación rail-narrator usa el modelo para sustituir cada ecuación de un PDF por una frase hablada, de modo que una persona con discapacidad visual o que escucha mientras camina pueda seguir el argumento sin ver la notación.
- Audiolibros técnicos y materiales docentes: un pipeline que procese apuntes o libros de texto universitarios y genere narración con las fórmulas explicadas en palabras, usando los recortes de página como entrada visual.
- Revisión de accesibilidad de publicaciones: integrado en un flujo editorial que detecte pasajes con matemáticas y genere automáticamente una descripción hablada para la versión accesible del documento.
- Asistentes de estudio con salida de voz: un tutor que lea un paper al estudiante y explique cada expresión en el momento, aprovechando la ventana de 32.768 tokens para mantener el contexto del documento.
- Generación de transcripciones habladas de material matemático para podcasts o cursos en audio, donde el modelo convierte la notación en descripciones breves y naturales.
- Preprocesado de corpus científicos para TTS: uso por lotes con llama-server y cuatro peticiones en paralelo para convertir secciones enteras de papers en guiones de narración antes de pasarlos al motor de voz.
- Evaluación comparativa de calidad de narración: servir el modelo como referencia en pruebas ciegas de lectura de matemáticas frente a otros modelos o al profesor DeepSeek, gracias a su formato de salida controlado.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card, sobre 298 pasajes retenidos (300 pasajes, Q4_K_M, con el verificador de la aplicación):

| Modelo | Lectura erronea | Omisiones | Naturalidad (1-3) | Demasiado largo |
|---|---|---|---|---|
| Gemma-4-26B-A4B-it sin ajustar | 10% | 14% | 2,41 | 8% |
| Gemma-4-E4B ronda 6 | 12% | 8% | 2,43 | 6% |
| **26B-A4B ronda 6 (este modelo)** | **4%** | 11% | **2,63** | **2%** |
| DeepSeek (profesor) | 3% | 9% | 2,60 | 4% |

| Metrica | Sin ajustar | Este ajuste |
|---|---|---|
| Lectura erronea (jueces ciegos, pasajes retenidos) | 10% | 4% (Q4_K_M) |
| El verificador de la app acepta la primera respuesta | 91,0% | 98,0% |
| Perdida en validacion retenida | no disponible | 0,3475 |

El autor señala que la diferencia en lecturas erróneas frente al profesor no es estadísticamente significativa (4% frente a 3%, p = 0,45). El verificador acepta la primera respuesta en el 98,3% de los pasajes. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: unos 17-18 GB para Q4_K_M (16,80 GB de pesos más overhead de contexto y proyector) y unos 27-28 GB para Q8_0 (26,86 GB).
- GPU recomendadas: A100, H100 o L40S para Q8_0 con contexto completo; RTX 4090 (24 GB) o RTX 3090 para Q4_K_M.
- Cabe en GPU de consumo: sí, Q4_K_M en tarjetas de 24 GB; también se ha probado en GPU integrada con Vulkan.
- Despliegue: llama.cpp mediante llama-server con `--jinja -ngl 99 --flash-attn on -c 32768 --parallel 4` y el proyector multimodal cargado con `--mmproj`. El autor recomienda servir un modelo por GPU y cuatro peticiones en paralelo.
- Rendimiento medido por el autor: aproximadamente 26 tokens/s por petición en GPU integrada con Vulkan y 30,6 tokens/s con el borrador MTP (decodificación especulativa).
- Formato de API: compatible con el endpoint de OpenAI, con las imágenes enviadas como partes `image_url` en base64 antes del texto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rail-narrator-math-26b-a4b (este) | 25,2B totales, 4B activos | 32.768 | Narración hablada de matemáticas | Apache 2.0 | GGUF en Hugging Face |
| google/gemma-4-26B-A4B-it | 25,2B totales, 4B activos | no disponible | Modelo instruct multimodal general | Apache 2.0 | Pesos originales en Hugging Face |
| Gemma-4-E4B ronda 6 | no disponible | no disponible | Narración hablada de matemáticas | no disponible | GGUF en Hugging Face |
| DeepSeek (profesor) | no disponible | no disponible | Modelo general usado como referencia de calidad | no disponible | no disponible |

La comparación relevante es con el modelo base sin ajustar: este ajuste reduce las lecturas erróneas del 10% al 4% y las respuestas excesivamente largas del 8% al 2%, con una naturalidad media superior (2,63 frente a 2,41). Frente a la variante Gemma-4-E4B de la misma ronda, el modelo de 26B-A4B obtiene menos errores (4% frente a 12%) y mayor naturalidad (2,63 frente a 2,43).

## Limitaciones y advertencias

- Especialización estrecha: el modelo está entrenado para el prompt `math-interpret/8` de rail-narrator v0.1.18; fuera de ese formato de entrada y salida su comportamiento no está documentado.
- Tasa de error no nula: un 4% de lecturas erróneas y un 11% de omisiones en pasajes retenidos, según los jueces ciegos del autor.
- Dependencia del proyector multimodal: sin el archivo `mmproj` no puede procesar los recortes de página, lo que degrada la interpretación cuando la capa de texto está corrupta.
- Riesgo de alucinación: el propio prompt pide no añadir resultados ni motivación, pero no hay garantía de que el modelo no introduzca interpretaciones incorrectas en notación ambigua.
- Idiomas: no se documenta qué idiomas soporta el ajuste; el prompt de sistema está en inglés y la salida esperada también.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base de Google y de los datos de entrenamiento del ajuste.
- Sin datos de benchmarks generales: no hay resultados publicados de MMLU, HumanEval u otras pruebas estándar para este ajuste.
- Fecha de creación futura en los metadatos (2026-12-02) y ausencia de likes: la información de la model card es la única fuente disponible y no se ha validado de forma independiente.
- El uso previsto desactiva el modo de razonamiento; activarlo puede alterar el formato de salida esperado por la aplicación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/stefanj0/rail-narrator-math-26b-a4b-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Adaptador del ajuste fino: https://huggingface.co/stefanj0/rail-narrator-math-26b-a4b
- Aplicación rail-narrator: https://sjvrensburg.github.io/rail-narrator/
- llama.cpp: https://github.com/ggerganov/llama.cpp
