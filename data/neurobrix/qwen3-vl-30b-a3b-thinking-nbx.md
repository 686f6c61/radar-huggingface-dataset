# Neurobrix/Qwen3-VL-30B-A3B-Thinking-nbx

## Resumen

Qwen3-VL-30B-A3B-Thinking-nbx es una conversión del modelo multimodal Qwen/Qwen3-VL-30B-A3B-Thinking al formato nbx, un runtime de inferencia local basado en Triton desarrollado por Neurobrix. El modelo original procede de la familia Qwen3-VL de Alibaba, un modelo de visión y lenguaje de tipo mixture-of-experts (MoE) con 30 000 millones de parámetros totales y aproximadamente 3 000 millones activos por token, diseñado específicamente para tareas que requieren razonamiento previo antes de generar la respuesta ("thinking").

La variante nbx mantiene la licencia Apache 2.0 del modelo base y se publica en Hugging Face con acceso restringido (gated), lo que exige aceptar las condiciones del repositorio antes de descargarlo. El repositorio ocupa 62,2 GB y se distribuye con la librería `neurobrix`, orientada a despliegue local con kernels Triton.

Su relevancia práctica radica en que ofrece una vía de ejecución local alternativa para un modelo multimodal de razonamiento de gran tamaño, sin depender de API propietarias y con pesos descargables. No obstante, la información pública disponible sobre esta conversión es escasa: no se detallan tipos de cuantización, idiomas soportados ni benchmarks específicos de la variante nbx.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (visión-lenguaje), arquitectura derivada de Qwen3-VL; detalles internos no disponibles para la conversión nbx |
| Parametros totales | 30B (según nombre del modelo) |
| Parametros activos | 3B (según nombre del modelo, sufijo A3B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | NBX (runtime basado en Triton); formato base probablemente safetensors, no confirmado en la ficha |
| Pipeline | image-text-to-text |
| Librería | neurobrix |
| Tamaño del repositorio | 62,2 GB |
| Descargas / likes | 832 descargas / 0 likes |
| Acceso | Restringido (gated) en Hugging Face |
| Fecha de creación / actualización | 2026-11-13 / 2026-12-28 |

## Arquitectura y entrenamiento

La ficha pública no detalla la arquitectura interna de esta conversión. Por el nombre y el modelo base, se trata de un transformer multimodal con mezcla de expertos (MoE) de la familia Qwen3-VL: 30 000 millones de parámetros totales con unos 3 000 millones activos por token, lo que reduce el coste computacional respecto a un modelo denso de tamaño equivalente. El sufijo "Thinking" del modelo base indica que está optimizado para razonamiento en varios pasos antes de emitir la respuesta final, empleando etiquetas think en el formato de conversación.

El componente de visión del modelo base Qwen3-VL permite procesar imágenes junto a texto (pipeline image-text-to-text). Esta variante concreta, sin embargo, es una conversión de pesos y runtime: Neurobrix empaqueta el modelo base para ejecutarlo localmente con kernels Triton, con la librería `neurobrix` como dependencia. No se han publicado en la información disponible datos sobre tokens de entrenamiento, composición del dataset, procesos de RLHF o DPO, ni sobre la estrategia de conversión aplicada (si los pesos se mantienen en precisión completa o se reempaquetan en otro formato). Tampoco hay información sobre innovaciones técnicas específicas de esta variante.

## Capacidades

- Generación de texto con modo de razonamiento explícito, optimizado para multi-step reasoning (atributo "Thinking" del modelo base).
- Procesamiento multimodal de imagen y texto (image-text-to-text), incluyendo preguntas sobre contenido visual.
- Razonamiento complejo y análisis en cadena, orientado a tareas que requieren planificación previa.
- Ejecución local con backend Triton a través de la librería `neurobrix`, lo que permite inferencia sin conexión a servicios en la nube.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes: no confirmado para la variante nbx.

## Casos de uso

- Análisis de documentos escaneados en local: el modelo puede recibir imágenes de facturas, formularios o páginas de PDF y responder preguntas sobre su contenido sin enviar datos a terceros, algo crítico en entornos con requisitos de privacidad.
- Asistentes de razonamiento técnico con contexto visual: integración en herramientas de soporte donde el usuario adjunta capturas de pantalla y el modelo razona sobre el error antes de proponer soluciones.
- Automatización de catálogos y e-commerce: generar descripciones textuales de productos a partir de fotografías y atributos, aprovechando el formato multimodal del pipeline.
- Prototipado de agentes visuales en investigación: su naturaleza open weights y la ejecución local mediante Triton facilitan experimentos reproducibles con modelos de razonamiento multimodal sin costes por token.
- Sistemas de accesibilidad: describir imágenes o responder preguntas sobre contenido visual en aplicaciones locales para usuarios con discapacidad visual.
- Evaluación comparativa de runtimes: la variante nbx permite medir el rendimiento de un modelo MoE multimodal de 30B bajo el backend de Neurobrix frente a otras rutas de despliegue (vLLM, llama.cpp), dentro de pipelines de benchmarking interno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. No hay datos de MMLU, HumanEval, GSM8K ni métricas de visión para esta variante nbx ni para el modelo base en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Con 30B parámetros totales, los pesos en bf16/fp16 ocuparían aproximadamente 60 GB, coherente con el tamaño de 62,2 GB del repositorio; en cuantizaciones de 8 bits o 4 bits (si estuvieran disponibles) bajaría a rangos de 30 GB y 15–17 GB respectivamente, pero no se confirma qué cuantizaciones ofrece esta variante.
- GPU recomendadas: no disponibles en la información proporcionada. Por tamaño, un despliegue sin cuantizar requeriría GPU de 80 GB (A100, H100) o múltiples GPU.
- ¿Cabe en GPU de consumo? No confirmado; probablemente requeriría cuantización para GPUs de 24–48 GB (RTX 4090, RTX 6000 Ada) y no cabría en tarjetas de 12–16 GB sin cuantización agresiva.
- Opciones de despliegue: la ficha indica compatibilidad con la librería `neurobrix` (runtime Triton). Compatibilidad con vLLM, llama.cpp, Ollama o TGI no disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3-VL-30B-A3B-Thinking-nbx (este) | 30B totales / 3B activos | No disponible | Apache 2.0 | Gated en HF, runtime nbx | Conversión local con Triton |
| Qwen/Qwen3-VL-30B-A3B-Thinking (modelo base) | 30B totales / 3B activos | No disponible | Apache 2.0 | Repositorio oficial de Qwen | Formato estándar de HF |
| Otros 30B MoE multimodales (p. ej. variantes de la familia Qwen2.5-VL/Mixtral) | No disponible | No disponible | No disponible | No disponible | Datos no verificados en la información proporcionada |

Dado que no se dispone de benchmarks ni de fichas comparables verificadas en la información suministrada, la comparativa cuantitativa no está disponible; la diferencia principal de esta variante frente al modelo base es el formato de empaquetado (nbx/Triton) y la disponibilidad gated.

## Limitaciones y advertencias

- Riesgo de alucinación: inherente a modelos generativos multimodales; el modo "thinking" puede amplificar respuestas plausibles pero incorrectas si el razonamiento intermedio es erróneo.
- Sesgos: no disponibles en la información proporcionada; pueden existir sesgos heredados del modelo base Qwen3-VL.
- Idiomas y cobertura: no se detallan idiomas soportados en esta ficha; el uso en castellano u otros idiomas no está verificado para esta variante.
- Licencia: Apache 2.0, permisiva para uso comercial, pero el acceso está restringido (gated), por lo que es obligatorio aceptar condiciones y cumplir los términos del repositorio.
- Dependencia de librería: requiere la librería `neurobrix` y kernels Triton; puede haber incompatibilidades con GPUs no NVIDIA o entornos sin soporte Triton.
- Falta de documentación técnica: sin datos públicos sobre cuantización, contexto efectivo, latencia o compatibilidad con frameworks estándar (vLLM, llama.cpp), el riesgo en producción es alto y requiere validación propia.
- Repositorio con 0 likes y 832 descargas: poca validación comunitaria; conviene auditar los pesos y la procedencia antes de usarlo en entornos críticos.
- Tamaño del repositorio (62,2 GB): implica requisitos elevados de almacenamiento y ancho de banda para descarga.

## Enlaces

- Hugging Face: https://huggingface.co/Neurobrix/Qwen3-VL-30B-A3B-Thinking-nbx
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-30B-A3B-Thinking
- Librería neurobrix: no disponible en la información proporcionada
- Paper, blog o demo: no disponibles en la información proporcionada
