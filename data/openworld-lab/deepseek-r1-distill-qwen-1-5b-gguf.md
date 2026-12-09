# Openworld-lab/DeepSeek-R1-Distill-Qwen-1.5B-GGUF

## Resumen

DeepSeek-R1-Distill-Qwen-1.5B-GGUF es una conversión al formato GGUF del modelo DeepSeek-R1-Distill-Qwen-1.5B, un modelo de lenguaje de 1.777 millones de parámetros desarrollado originalmente por DeepSeek a partir del Qwen2.5-1.5B y destilado con datos de razonamiento del modelo DeepSeek-R1. Esta versión concreta la publica el usuario Openworld-lab mediante el conversor de su proyecto Open-LLMs, manteniendo los pesos originales y la licencia MIT del modelo base.

El modelo está pensado para tareas de razonamiento paso a paso (matemáticas, lógica, código) en entornos con recursos limitados, ya que su tamaño reducido permite ejecución en CPU y en GPUs de consumo. La conversión a GGUF facilita su despliegue con herramientas como llama.cpp u Ollama, aunque la model card no detalla los niveles de cuantización incluidos ni los idiomas soportados.

La relevancia de esta ficha radica en que se trata de una reproducción comunitaria de un modelo de razonamiento pequeño y con licencia permisiva, útil para prototipado local, pero con información técnica muy escasa en la propia publicación: no hay benchmarks, no se especifican cuantizaciones y no se documentan idiomas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-1.5B) |
| Parámetros totales | 1.777.088.000 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (repo GGUF de 1,2 GB) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base es DeepSeek-R1-Distill-Qwen-1.5B, una destilación del modelo de razonamiento DeepSeek-R1 sobre la arquitectura Qwen2.5-1.5B. Se trata de un transformer decoder-only con atención causal estándar, sin mezcla de expertos ni mecanismos híbridos SSM. El proceso de destilación consiste en entrenar el modelo pequeño con trazas de razonamiento generadas por el modelo grande, de modo que aprenda a producir cadenas de pensamiento antes de la respuesta final.

La model card de esta conversión no aporta detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. Tampoco documenta innovaciones técnicas adicionales más allá de la propia destilación. La conversión a GGUF se realizó con el conversor del proyecto Open-LLMs y, según el autor, los pesos son los del modelo original sin modificaciones.

## Capacidades

- Generación de texto y razonamiento paso a paso, con producción de cadenas de pensamiento antes de la respuesta (etiquetas think en el modelo original).
- Resolución de problemas matemáticos y de lógica, gracias a la destilación desde DeepSeek-R1.
- Generación y explicación de código en lenguajes habituales.
- Conversación multi-turno en formato chat (etiqueta conversational en el repo).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado explícitamente, aunque el formato de cadena de pensamiento lo hace viable.
- Capacidades multilingües: no disponibles; la model card está en portugués pero no declara idiomas del modelo.
- Capacidades especiales (visión, audio): no disponibles.

## Casos de uso

- Asistente de razonamiento local en equipos sin GPU dedicada: al ser un GGUF de 1,2 GB, puede ejecutarse en CPU con llama.cpp para resolver problemas matemáticos y de lógica en entornos de escritorio.
- Prototipado de pipelines de razonamiento en investigación: útil para experimentar con cadenas de pensamiento y comparar el comportamiento de un modelo destilado pequeño frente a modelos mayores, sin coste de API.
- Generación de código en entornos de desarrollo integrado: el modelo puede integrarse en asistentes locales que sugieran funciones o expliquen errores, aprovechando su tamaño reducido para respuesta rápida.
- Educación y tutoría automatizada: puede desglosar problemas paso a paso, lo que encaja en herramientas de apoyo al estudio de matemáticas y programación.
- Filtrado y clasificación con razonamiento: en tareas donde se requiere justificar una decisión (por ejemplo, moderación con explicación), el formato de cadena de pensamiento aporta trazabilidad.
- Despliegue en dispositivos de borde: su tamaño permite incluirlo en aplicaciones de escritorio o servidores pequeños con recursos limitados, siempre que se acepte la latencia de CPU.
- Base para fine-tuning ligero: al tener licencia MIT y pesos abiertos, sirve como punto de partida para ajustes específicos de dominio en equipos de una sola GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; para un modelo de 1,77 mil millones de parámetros, una cuantización de 4 bits requeriría del orden de 1-1,5 GB y una de 8 bits en torno a 2 GB, aunque el repo no detalla las variantes incluidas.
- GPU recomendadas: no documentadas por el autor; por tamaño, cabría en GPUs de consumo como RTX 3060, RTX 4060 o superiores.
- ¿Cabe en GPU de consumo? Sí, previsiblemente en la mayoría de GPUs con 4 GB o más de VRAM, y en CPU mediante llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama y cualquier runtime compatible con GGUF; el autor menciona además su propia aplicación Open-LLMs.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| DeepSeek-R1-Distill-Qwen-1.5B-GGUF (este) | 1,77 B | no disponible | MIT | GGUF | Conversión comunitaria |
| DeepSeek-R1-Distill-Qwen-1.5B (original) | 1,77 B | no disponible en esta ficha | MIT | safetensors | Pesos originales de DeepSeek |
| Qwen2.5-1.5B | 1,5 B | no disponible en esta ficha | no disponible en esta ficha | safetensors, GGUF | Modelo base sin destilación de razonamiento |

No se dispone de datos de rendimiento comparado en la información proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos; al derivar de Qwen2.5 y de datos de destilación de DeepSeek-R1, es previsible que herede sesgos de ambos, pero no hay evidencia publicada en esta ficha.
- Riesgo de alucinación inherente a los modelos de lenguaje pequeños; el tamaño reducido puede aumentar la frecuencia de errores en dominios especializados.
- No se especifican los idiomas soportados ni la calidad en castellano; el uso en producción multilingüe requiere validación previa.
- No se documenta la longitud de contexto efectiva de esta conversión GGUF.
- La licencia MIT del modelo base permite uso comercial, pero conviene verificar los términos del proyecto Open-LLMs y del modelo Qwen2.5 subyacente antes de desplegar.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria de la calidad de la conversión.
- No se detallan los niveles de cuantización incluidos, lo que dificulta planificar el despliegue.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Openworld-lab/DeepSeek-R1-Distill-Qwen-1.5B-GGUF
- Modelo base en Hugging Face: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Proyecto Open-LLMs: https://github.com/OpenWorld-lab/Open-LLMs
