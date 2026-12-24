# turkishai/gpt-oss-120b

## Resumen

`turkishai/gpt-oss-120b` es un espejo de la comunidad del modelo `openai/gpt-oss-120b`, publicado por OpenAI como parte de su familia de modelos abiertos gpt-oss. El repositorio de Turkish AI no modifica los pesos originales: solo añade la atribución y la documentación de licencia, y cita como origen el commit `b5c939de8f754692c1647ca79fbf85e8c1e70f8a` del repositorio oficial.

El modelo es un transformer de mezcla de expertos (MoE) con 117.000 millones de parámetros totales y 5.100 millones de parámetros activos, diseñado para razonamiento de alta capacidad, tareas agénticas y casos de uso generales en producción. Su relevancia radica en que puede ejecutarse en una única GPU de 80 GB (NVIDIA H100 o AMD MI300X) gracias a la cuantización MXFP4 de los pesos del MoE aplicada durante el post-entrenamiento, bajo licencia Apache 2.0.

La model card destaca el control configurable del esfuerzo de razonamiento (bajo, medio, alto), la exposición completa de la cadena de pensamiento (etiquetas think, no pensada para mostrarse al usuario final), la posibilidad de ajuste fino y capacidades nativas de llamada a funciones, navegación web, ejecución de código Python y salidas estructuradas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE) |
| Parametros totales | 117.000 millones |
| Parametros activos | 5.100 millones |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MXFP4 en los pesos del MoE (post-entrenamiento); etiqueta de 8 bits en el repositorio |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tambien distribuible en GGUF mediante Ollama/LM Studio) |

## Arquitectura y entrenamiento

La model card describe el modelo como un transformer de mezcla de expertos con 117.000 millones de parámetros totales y 5.100 millones activos por token (ratio de activación aproximada del 4,4 %). El post-entrenamiento se realizó con cuantización MXFP4 de los pesos del MoE, lo que permite ejecutar el modelo en una sola GPU de 80 GB; todas las evaluaciones citadas se realizaron con esta misma cuantización.

Ambos modelos de la familia gpt-oss se entrenaron sobre el formato de respuesta Harmony (`openai/harmony`) y deben utilizarse únicamente con ese formato, ya que de lo contrario no funcionan correctamente. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. Tampoco especifica la longitud máxima de contexto. La referencia bibliográfica asociada es el arXiv 2508.10925.

## Capacidades

- Generación de texto y razonamiento de alta capacidad, con esfuerzo de razonamiento configurable en tres niveles (bajo, medio y alto).
- Cadena de pensamiento completa accesible mediante etiquetas think, pensada para depuración y no para mostrarse al usuario final.
- Llamada a funciones (function calling) nativa.
- Ejecución de código Python y navegación web como capacidades agénticas.
- Salidas estructuradas (Structured Outputs).
- Razonamiento agéntico de múltiples pasos.
- Ajuste fino completo mediante fine-tuning de parámetros.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Visión y audio: no disponibles en la información proporcionada.

## Casos de uso

- Atención al cliente automatizada: el modelo puede sostener conversaciones multi-turno con llamadas a herramientas para consultar sistemas internos, aprovechando su capacidad de function calling nativa y el nivel de razonamiento ajustable para equilibrar latencia y calidad.
- Generación y revisión de código en producción: puede integrarse en pipelines de revisión o generación automática de código y ejecutar pruebas mediante su soporte de ejecución de Python.
- Agentes de automatización con acceso a herramientas: la combinación de navegación web, ejecución de código y salidas estructuradas permite construir agentes de multi-step reasoning que consultan fuentes externas y devuelven resultados en JSON.
- Sistemas de razonamiento matemático y analítico: con el esfuerzo de razonamiento en nivel alto y la cadena de pensamiento completa, es adecuado para problemas de varias etapas donde se requiere depurar el proceso de decisión.
- Extracción estructurada de información: las salidas estructuradas permiten procesar documentos y devolver esquemas JSON validados para alimentar bases de datos o pipelines ETL.
- Asistentes internos de empresa con despliegue propio: la licencia Apache 2.0 y la ejecución en una GPU H100 permiten alojar el modelo en infraestructura privada sin riesgo de copyleft ni de patentes.
- Depuración de razonamiento en investigación: la exposición completa de la cadena de pensamiento facilita el análisis de errores y la evaluación de estrategias de razonamiento en entornos de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el modelo en MXFP4 está diseñado para caber en una única GPU de 80 GB (NVIDIA H100 o AMD MI300X), según la model card.
- GPU recomendadas: NVIDIA H100 y AMD MI300X (80 GB) para inferencia en producción.
- GPU de consumo: la model card indica que para hardware de consumo se utilice Ollama, pero no detalla qué GPUs concretas soportan el modelo de 120b; el modelo de 20b de la misma familia está pensado para ejecutarse en 16 GB de memoria.
- Opciones de despliegue: transformers (pipeline y `transformers serve`), vLLM (versión 0.10.1+gptoss con servidor compatible con OpenAI), Ollama (`ollama pull gpt-oss:120b`), LM Studio y las implementaciones de referencia en PyTorch/Triton del repositorio gpt-oss.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Despliegue |
|---|---|---|---|---|---|
| gpt-oss-120b (este, via turkishai) | 117.000 millones | 5.100 millones | No disponible | Apache 2.0 | 1 GPU de 80 GB |
| gpt-oss-20b | 21.000 millones | 3.600 millones | No disponible | Apache 2.0 | 16 GB de memoria |
| Otros modelos de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

Dentro de la propia familia gpt-oss, el 20b está orientado a menor latencia y uso local o especializado, mientras que el 120b apunta a producción y razonamiento de alta capacidad. No se dispone de datos de benchmarks que permitan comparar con modelos de terceros.

## Limitaciones y advertencias

- El modelo está entrenado sobre el formato Harmony y solo debe usarse con ese formato; en caso contrario, no funciona correctamente.
- La cadena de pensamiento completa no está pensada para mostrarse a los usuarios finales.
- Riesgo de alucinación inherente a los modelos de lenguaje; la model card no aporta tasas de alucinación ni evaluaciones al respecto.
- No se detallan los idiomas soportados, el contexto máximo ni los sesgos conocidos.
- Este repositorio es un espejo de la comunidad (Turkish AI) de `openai/gpt-oss-120b`, con solo atribución y licencia añadidas; conviene citar a los autores originales y verificar la integridad de los pesos frente al repositorio oficial.
- La licencia Apache 2.0 permite uso comercial sin restricciones de copyleft, pero deben mantenerse la atribución y los avisos de licencia.
- Antes de producción, evaluar el comportamiento en el dominio concreto, ya que no hay benchmarks publicados en la información disponible.

## Enlaces

- Repositorio espejo: https://huggingface.co/turkishai/gpt-oss-120b
- Repositorio original: https://huggingface.co/openai/gpt-oss-120b
- Commit de origen citado: https://huggingface.co/openai/gpt-oss-120b/tree/b5c939de8f754692c1647ca79fbf85e8c1e70f8a
- Modelo hermano: https://huggingface.co/openai/gpt-oss-20b
- Sitio del proyecto: https://gpt-oss.com
- Guías: https://cookbook.openai.com/topic/gpt-oss
- Paper / model card: https://arxiv.org/abs/2508.10925
- Blog de OpenAI: https://openai.com/index/introducing-gpt-oss/
- Repositorio GitHub gpt-oss: https://github.com/openai/gpt-oss
- Formato Harmony: https://github.com/openai/harmony
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Ollama: https://ollama.com/download
- LM Studio: https://lmstudio.ai/
