# richardyoung/OLMo-2-0325-32B-Instruct-DiM-heretic-GGUF

## Resumen

`richardyoung/OLMo-2-0325-32B-Instruct-DiM-heretic-GGUF` es una cuantización en formato GGUF de un modelo derivado de OLMo 2 32B Instruct, la familia de modelos abiertos de AI2 (Allen Institute for AI). El autor del repositorio, richardyoung, aplica sobre el modelo base una técnica de "abliteration" (eliminación de la dirección de rechazo en el espacio de activaciones) combinada con un procedimiento denominado "DiM-heretic", orientado a reducir las negativas del modelo ante peticiones sensibles. El resultado es un modelo de 32.234.279.936 parámetros (~32,2 mil millones) con licencia Apache 2.0, pensado para investigación y para su despliegue en llama.cpp y Ollama.

La relevancia de esta ficha radica en que documenta una variante "uncensored" de un modelo abierto de gran tamaño, distribuida exclusivamente en GGUF con cuantizaciones generadas mediante imatrix (matriz de importancia). El repositorio está restringido (gated) en Hugging Face: es necesario aceptar las condiciones de acceso antes de descargar los pesos. No se dispone de información pública sobre benchmarks, datos de entrenamiento específicos de la variante ni detalles del procedimiento DiM-heretic más allá de las etiquetas del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de OLMo 2 32B Instruct); detalles específicos de la variante no disponibles |
| Parametros totales | 32.234.279.936 (~32,2 B) |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF con cuantizaciones generadas mediante imatrix (niveles concretos no disponibles) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp / Ollama) |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a OLMo 2 32B Instruct de AI2, un transformer decoder-only de aproximadamente 32,2 mil millones de parámetros. La variante publicada por richardyoung aplica un proceso de abliteration —eliminación de la dirección de rechazo en las activaciones— y un procedimiento adicional denominado "DiM-heretic", cuyo funcionamiento exacto no está documentado en la información disponible. El resultado se distribuye únicamente como pesos GGUF cuantizados con imatrix, lo que sugiere que el autor generó las cuantizaciones a partir del modelo en precisión completa `richardyoung/OLMo-2-0325-32B-Instruct-DiM-heretic`.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF, DPO o ajuste por instrucciones específicas en esta variante. Tampoco se documentan innovaciones técnicas propias más allá del procedimiento de abliteration y del uso de imatrix para las cuantizaciones. El repositorio referencia el paper arXiv:2611.17846, pero su contenido no está disponible en la información proporcionada.

## Capacidades

- Generación de texto conversacional en inglés, heredada del ajuste de instrucciones de OLMo 2 32B Instruct.
- Razonamiento y resolución de problemas de complejidad media-alta, condicionado por el tamaño del modelo (32 B).
- Generación de código y matemáticas, en la medida en que el modelo base las soporte; no hay benchmarks publicados para esta variante.
- Comportamiento "uncensored": el proceso de abliteration reduce las negativas del modelo ante peticiones que el modelo original rechazaría.
- Compatibilidad con llama.cpp y Ollama, lo que habilita su uso en entornos locales y con endpoints compatibles con la API de OpenAI (etiqueta `endpoints_compatible`).
- Capacidades multilingües limitadas al inglés según la etiqueta de idioma del repositorio.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito (etiquetas think) en la información disponible.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar cómo la abliteration afecta a la tasa de rechazo, la calidad de las respuestas y los sesgos residuales, comparando directamente con OLMo 2 32B Instruct.
- Evaluación de cuantizaciones GGUF con imatrix: útil para medir la degradación de calidad entre niveles de cuantización en un modelo de 32 B y calibrar qué nivel es aceptable para producción.
- Despliegue local en estaciones de trabajo con GPU de consumo: al estar en GGUF, puede ejecutarse con llama.cpp u Ollama en equipos con 24 GB de VRAM usando cuantizaciones de 4 bits, sin depender de infraestructura en la nube.
- Generación de texto creativo sin filtros editoriales: el comportamiento "uncensored" lo hace adecuado para experimentación con ficción, guiones o contenido que el modelo base rechazaría, siempre bajo responsabilidad del operador.
- Prototipado de asistentes conversacionales en inglés: el formato GGUF y la compatibilidad con endpoints permiten integrarlo en prototipos rápidos con la API de OpenAI como interfaz.
- Análisis de robustez frente a jailbreaks: al ser un modelo ya abliterated, sirve como referencia para comparar la eficacia de técnicas de ataque y defensa en modelos abiertos.
- Reproducción de experimentos académicos: el paper referenciado (arXiv:2611.17846) y la disponibilidad de pesos permiten replicar resultados en entornos de investigación con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; para un modelo de 32,2 B en GGUF, las cuantizaciones de 4 bits suelen requerir del orden de 18-20 GB de VRAM, las de 5-6 bits entre 22 y 26 GB, y las de 8 bits alrededor de 34 GB. Estas cifras son estimaciones basadas en el tamaño del modelo, no datos publicados en el repositorio.
- GPU recomendadas: no disponibles en la información proporcionada. Por tamaño, cabría esperar buen rendimiento en A100 40/80 GB, H100 y RTX 4090 (24 GB) con cuantizaciones de 4 bits.
- Cabe en GPU de consumo: previsiblemente sí en RTX 4090 (24 GB) y RTX 3090 (24 GB) con cuantizaciones de 4 bits; en GPUs de 16 GB requeriría cuantizaciones más agresivas o descarga parcial a CPU.
- Opciones de despliegue: llama.cpp, Ollama y servidores compatibles con la API de OpenAI (etiqueta `endpoints_compatible`). No se mencionan vLLM ni TGI, que habitualmente requieren pesos en safetensors.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| richardyoung/OLMo-2-0325-32B-Instruct-DiM-heretic-GGUF | 32,2 B | No disponible | Apache 2.0 | GGUF | Variante abliterated, acceso restringido |
| OLMo 2 32B Instruct (AI2) | ~32 B | No disponible en esta ficha | Apache 2.0 | Safetensors | Modelo base oficial, sin abliteration |
| richardyoung/OLMo-2-0325-32B-Instruct-DiM-heretic | 32,2 B | No disponible | Apache 2.0 | No disponible | Modelo del que deriva esta cuantización GGUF |
| Otras variantes abliterated de 32 B (p. ej. derivadas de Qwen o Llama) | ~32 B | Variable | Variable | GGUF | No disponibles en la información proporcionada |

La comparativa se limita a los modelos mencionados en la información disponible; no se dispone de datos de rendimiento para establecer comparaciones cuantitativas.

## Limitaciones y advertencias

- La abliteration elimina la dirección de rechazo, pero no garantiza la ausencia de contenido dañino ni de sesgos; el modelo puede producir respuestas inapropiadas o incorrectas con mayor frecuencia que el modelo base.
- Riesgo de alucinación inherente a un modelo de 32 B sin benchmarks publicados que lo caractericen.
- Idioma limitado al inglés según la etiqueta del repositorio; el rendimiento en castellano no está garantizado.
- La longitud de contexto no está documentada en la información disponible, lo que impide planificar cargas de trabajo con ventanas largas.
- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar los pesos, lo que puede limitar su uso en pipelines automatizados.
- La licencia Apache 2.0 permite uso comercial, pero el operador asume la responsabilidad sobre el contenido generado por un modelo sin filtros de seguridad.
- No se documentan niveles de cuantización concretos ni métricas de perplejidad para cada uno, por lo que la elección de cuantización debe validarse empíricamente.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.
- El paper referenciado (arXiv:2611.17846) no está disponible en la información proporcionada; su contenido no puede verificarse.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/richardyoung/OLMo-2-0325-32B-Instruct-DiM-heretic-GGUF
- Modelo base de la cuantización: https://huggingface.co/richardyoung/OLMo-2-0325-32B-Instruct-DiM-heretic
- Paper referenciado: https://arxiv.org/abs/2611.17846
- OLMo 2 (AI2): no se proporciona enlace en la información disponible.
