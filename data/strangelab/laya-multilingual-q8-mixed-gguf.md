# strangelab/Laya-Multilingual-Q8-mixed-GGUF

## Resumen

Laya-Multilingual-Q8-mixed-GGUF es una cuantización en formato GGUF del modelo base convaiinnovations/laya-multilingual, publicada por strangelab el 14 de diciembre de 2026. Se trata de un modelo de clasificación de texto y enrutamiento multilingüe orientado a la clasificación de intenciones y la toma de decisiones, con 321.710.593 parámetros de pesos completos según los metadatos del Hub y un repositorio de 0,3 GB.

El modelo está pensado para ejecutarse localmente con llama.cpp y Ollama en tareas de enrutamiento multilingüe (multilingual routing) y clasificación de intenciones en nueve idiomas: inglés, español, alemán, japonés, árabe, hindi, francés, portugués y turco. Su relevancia actual radica en que ofrece una alternativa compacta, de licencia Apache 2.0 y ejecutable en hardware de consumo, para pipelines de decisión y clasificación que necesitan cobertura multilingüe con latencias de decenas de milisegundos.

La variante "mixed" combina capas cuantizadas en Q8_0 y Q5_K en un único archivo de 283.138.496 bytes, lo que reduce el tamaño frente a la versión Q8_0 íntegra (356.866.496 bytes) con una pérdida mínima de precisión en las pruebas declaradas por el autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parámetros totales | 321.710.593 |
| Parámetros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q8_0 / Q5_K mixta (archivo de 283.138.496 bytes); también versión Q8_0 íntegra (356.866.496 bytes) y F16 (658.414.048 bytes) |
| Idiomas soportados | multilingüe: en, es, de, ja, ar, hi, fr, pt, tr |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base convaiinnovations/laya-multilingual: no se especifica si es un transformer denso, MoE u otra variante, ni el número de capas, dimensiones de atención o mecanismo de atención empleado. Tampoco se documentan el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

Lo que sí se documenta es el proceso de cuantización: esta publicación es una relación "quantized" respecto al modelo base y ofrece tres configuraciones —F16, Q8_0 íntegra y una mezcla Q8_0/Q5_K— evaluadas con llama.cpp b13171 sobre un Apple M4. La mezcla Q8_0/Q5_K ocupa 283.138.496 bytes frente a 356.866.496 bytes de la Q8_0 íntegra, es decir, aproximadamente un 20,7 % menos de tamaño, manteniendo una concordancia de decisión del 783/810 (96,7 %) con la Q8_0 íntegra y del 778/810 (96,0 %) con F16 en el conjunto de seis locales iniciales.

## Capacidades

- Clasificación de texto y clasificación de intenciones (intent classification) en nueve idiomas.
- Enrutamiento multilingüe (multilingual routing) y toma de decisiones de opción múltiple, con salida de probabilidades utilizable para calcular puntuaciones tipo Brier.
- Evaluación declarada sobre el dataset AmazonScience/massive con nueve intenciones de programación (scheduling intents).
- Extracción de características (feature-extraction), según los tags del repositorio.
- Ejecución local con llama.cpp y Ollama.
- Compatibilidad con endpoints (tag endpoints_compatible).
- No se documentan capacidades de generación de texto libre, razonamiento general, código, matemáticas, visión, audio, tool calling, agentes ni modo de razonamiento extendido.

## Casos de uso

- Enrutamiento de peticiones en asistentes multilingües: el modelo clasifica la intención del usuario entre un conjunto cerrado de categorías (por ejemplo, nueve intenciones de programación) en nueve idiomas, con latencias medianas declaradas de 23–35 ms por consulta en Apple M4, adecuado para decidir a qué servicio o flujo derivar cada mensaje.
- Clasificación de tickets de soporte: asignar automáticamente incidencias entrantes a departamentos o colas según la intención detectada, aprovechando la cobertura de en, es, de, fr, pt, tr, ar, hi y ja sin desplegar modelos separados por idioma.
- Enrutamiento de comandos en interfaces de voz o chatbots: determinar si una frase corresponde a una acción concreta (consulta, reserva, cancelación) antes de invocar el backend correspondiente.
- Filtrado y moderación de categorías: clasificar contenido entrante en categorías predefinidas con puntuaciones de probabilidad que permiten umbrales configurables.
- Pipelines de extracción de características: usar el modelo como extractor para alimentar clasificadores posteriores o sistemas de clustering de textos multilingües.
- Despliegue en dispositivos con recursos limitados: al ocupar 283 MB en la variante mixta y ejecutarse con llama.cpp u Ollama, puede integrarse en portátiles o equipos de desarrollador (validado en Apple M4) para tareas de clasificación en local sin GPU dedicada.
- Evaluación de sistemas de decisión: las métricas de Brier y las comparativas entre cuantizaciones permiten usar el modelo como referencia para medir la calibración de clasificadores alternativos.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados) sobre AmazonScience/massive, con llama.cpp b13171 en Apple M4. Las métricas "correct" indican aciertos sobre el total de elecciones; "brier" es el error cuadrático medio sumado de probabilidades; "bytes" es el tamaño del archivo único; "agree" es la concordancia de elección entre variantes.

Conjunto de seis locales iniciales, nueve intenciones de programación (810 elecciones):

| Métrica | Mixta Q8_0/Q5_K | Q8_0 íntegra | F16 |
|---|---|---|---|
| Aciertos (de 810) | 412 | 405 | 407 |
| Brier medio | 0,641787 | 0,642681 | 0,640865 |
| Tamaño (bytes) | 283.138.496 | 356.866.496 | 658.414.048 |
| Concordancia con mixta | — | 783/810 | 778/810 |

Conjunto de tres locales de confirmación, nueve intenciones (405 elecciones):

| Métrica | Mixta Q8_0/Q5_K | Q8_0 íntegra | F16 |
|---|---|---|---|
| Aciertos (de 405) | 224 | 223 | 226 |
| Brier medio | 0,584504 | 0,582428 | 0,576497 |
| Concordancia con mixta | — | 391/405 | 388/405 |

Primeros 135 IDs compartidos en nueve locales, nueve intenciones (1215 elecciones):

| Métrica | Mixta Q8_0/Q5_K | Q8_0 íntegra |
|---|---|---|
| Elección única correcta (de 1215) | 636 | 628 |
| Ambas elecciones correctas (de 1215) | 773 | 776 |
| Característica correcta (de 1215) | 1030 | 1034 |
| Acción correcta (de 1215) | 911 | 909 |
| Mediana por pregunta única (ms) | 23,79 | 23,66 |
| Mediana por par de preguntas (ms) | 33,64 | 35,12 |

54 IDs compartidos adicionales en nueve locales, nueve intenciones (486 elecciones):

| Métrica | Mixta Q8_0/Q5_K | Q8_0 íntegra |
|---|---|---|
| Elección única correcta (de 486) | 235 | 236 |
| Ambas elecciones correctas (de 486) | 284 | 284 |
| Característica correcta (de 486) | 416 | 413 |
| Acción correcta (de 486) | 328 | 331 |
| Mediana por pregunta única (ms) | 25,3 | 25,2 |
| Mediana por par de preguntas (ms) | 34,39 | 34,13 |

La model card menciona también una evaluación con Ollama 0.40.22 en Apple M4 sobre los mismos 54 IDs adicionales, pero los resultados numéricos de esa prueba no aparecen completos en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el archivo mixto ocupa 283.138.496 bytes (unos 270 MiB); la versión Q8_0 íntegra, 356.866.496 bytes (unos 340 MiB); F16, 658.414.048 bytes (unos 628 MiB). Con 321,7 M de parámetros, la inferencia cabe holgadamente en memoria de cualquier equipo moderno.
- GPU recomendadas: no se especifican; las pruebas declaradas se realizaron en CPU/GPU integrada de Apple M4 con llama.cpp.
- Compatibilidad con GPU de consumo: sí, cabe en cualquier GPU de consumo actual e incluso en CPU; no requiere VRAM dedicada significativa.
- Opciones de despliegue: llama.cpp (probado con b13171), Ollama (probado con 0.40.22) y formatos GGUF compatibles con el ecosistema llama.cpp.
- Latencia y throughput: medianas declaradas en Apple M4 de 23,79–25,3 ms por pregunta única y 33,64–35,12 ms por par de preguntas, sobre lotes de 486 a 1215 elecciones. No se documenta throughput agregado ni latencias en otras plataformas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Laya-Multilingual-Q8-mixed-GGUF | 321.710.593 | no disponible | 412/810 en MASSIVE (6 locales, 9 intenciones) | Apache 2.0 | GGUF en Hugging Face, llama.cpp, Ollama |
| Laya-Multilingual (base, convaiinnovations) | no disponible | no disponible | no disponible | no disponible | Hugging Face (modelo base) |
| Laya-Multilingual Q8_0 íntegra (misma familia) | 321.710.593 | no disponible | 405/810; 356.866.496 bytes | Apache 2.0 | GGUF |
| Laya-Multilingual F16 (misma familia) | 321.710.593 | no disponible | 407/810; 658.414.048 bytes | Apache 2.0 | GGUF |

No se dispone de datos de modelos comparables de otras familias en la información proporcionada, por lo que la comparativa se limita a las variantes de cuantización de la misma familia.

## Limitaciones y advertencias

- Modelo especializado en clasificación de texto y enrutamiento de intenciones: no está diseñado para generación de texto libre, razonamiento abierto ni tareas generativas.
- Los benchmarks declarados son métricas propias del autor (elecciones correctas, Brier, concordancia) sobre subconjuntos de AmazonScience/massive; no son comparables directamente con métricas estándar como MMLU o HumanEval, y figuran como no verificados.
- No se documenta la longitud de contexto soportada, lo que impide garantizar el comportamiento con entradas largas.
- No se documentan sesgos conocidos, composición del entrenamiento ni riesgos específicos de alucinación; al ser un clasificador de opción cerrada, el riesgo principal es la clasificación errónea de intenciones fuera de la distribución evaluada.
- La cobertura de idiomas declarada es de nueve idiomas; no hay información sobre el rendimiento fuera de ellos.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de licencia; conviene revisar la licencia del modelo base convaiinnovations/laya-multilingual, no disponible en la información proporcionada.
- La arquitectura interna y los detalles de entrenamiento no están documentados, lo que dificulta auditar el comportamiento en producción.
- Las latencias declaradas corresponden a Apple M4 con llama.cpp b13171; el rendimiento en otras plataformas puede diferir.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/strangelab/Laya-Multilingual-Q8-mixed-GGUF
- Modelo base: https://huggingface.co/convaiinnovations/laya-multilingual
- Dataset de evaluación: https://huggingface.co/datasets/AmazonScience/massive
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
