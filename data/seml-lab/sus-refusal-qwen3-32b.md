# SEML-Lab/sus-refusal-qwen3-32b

## Resumen

SEML-Lab/sus-refusal-qwen3-32b es una variante del modelo Qwen3-32B de Alibaba Qwen sobre la que se ha aplicado una técnica de *activation steering* (*steering vectors*) orientada a modular el comportamiento de rechazo (refusal) en el espacio de activaciones internas del transformer. En lugar de reentrenar los pesos, este tipo de intervención añade o sustrae direcciones vectoriales durante la inferencia para aumentar o disminuir la probabilidad de que el modelo se niegue a responder a determinadas peticiones. El modelo se publica con licencia MIT, pero el acceso al repositorio está restringido (gated), por lo que es necesario aceptar condiciones en Hugging Face antes de descargarlo.

El interés práctico y de investigación de esta variante reside en dos frentes: por un lado, como herramienta de estudio del mecanismo interno de refusal y de los sesgos de seguridad en modelos de 32 mil millones de parámetros; por otro, como base para experimentos de control conductual en producción sin necesidad de reentrenar. El repositorio, sin embargo, aparece vacío en el momento de la consulta (tamaño 0.0 GB, cero descargas y cero likes), lo que indica que la model card y los artefactos pueden no estar aún disponibles para el público general.

El contexto de uso más razonable es investigación en seguridad y alineamiento de LLMs, evaluación de robustez frente a *jailbreaks* y experimentos de interpretabilidad mecanicista; no se trata de un modelo nuevo desde el punto de vista arquitectónico, sino de Qwen3-32B con una capa de control adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, heredada de Qwen3-32B, con activation steering aplicado (detalles de la variante no disponibles) |
| Parametros totales | 32 mil millones (32B, según el modelo base) |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | no disponible en la información proporcionada (heredada del base Qwen3-32B) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | MIT |
| Formato de pesos | safetensors presuntamente (repositorio no disponible para verificación); no disponible |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-32B, un transformer denso de 32 mil millones de parámetros desarrollado por Alibaba Qwen. Sobre ese modelo, SEML-Lab aplica *activation steering*: se identifica una dirección en el espacio de activaciones asociada al comportamiento de rechazo (refusal) y se suma o resta de forma controlada durante el *forward pass*, modificando la conducta del modelo sin alterar los pesos. Este enfoque permite modular la tendencia a rechazar peticiones (por ejemplo, escalando la intensidad del vector de steering) sin necesidad de fine-tuning ni de RLHF adicional.

No se dispone de información pública sobre la composición del dataset original de Qwen3-32B, el proceso de RLHF/DPO heredado ni los detalles concretos del procedimiento de extracción del vector de steering en este repositorio. Tampoco se ha podido confirmar si el modelo se distribuye con los pesos modificados, con los vectores de steering por separado o con ambos, dado que el repositorio figura con tamaño 0.0 GB y acceso restringido.

## Capacidades

- Generación de texto y razonamiento general, heredadas de Qwen3-32B.
- Comportamiento de rechazo modulable mediante steering de activaciones, útil para experimentar con la calibración de negativas del modelo.
- Soporte de tool calling y function calling (como modelo base Qwen3).
- Capacidad de agentes y razonamiento multi-paso (hereda las del base).
- Capacidades multilingües del modelo base (no constan idiomas declarados en el repositorio).
- No se declaran capacidades específicas de visión ni audio.

## Casos de uso

- Investigación en seguridad y misalignment: permite estudiar el mecanismo de refusal en un LLM de 32B modificando un vector en activaciones y observando el cambio conductual, lo que ayuda a comprender cómo se representa la negación internamente.
- Evaluación de robustez frente a jailbreaks: al ajustar la intensidad del steering se pueden generar variantes del modelo con umbrales de refusal distintos y medir la estabilidad del comportamiento de seguridad en cada configuración.
- Experimentos de interpretabilidad mecanicista: comparar activaciones internas entre Qwen3-32B original y esta variante para localizar direcciones asociadas a refusals.
- Prototipado de modelos más permisivos en entornos controlados de investigación, siempre dentro de las condiciones de acceso gated del repositorio.
- Benchmarking de tradeoffs seguridad-capacidad: evaluar cuánta capacidad general (razonamiento, código) se degrada al forzar cambios en la política de negativas.
- Análisis de políticas de proveedores: un equipo de investigación puede usar esta variante como referencia para estudiar cómo distintas implementaciones de steering afectan al filtrado de contenido.
- Formación docente o de divulgación: usar el caso para explicar activation steering y sus implicaciones éticas en un LLM de escala 32B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no se dispone de cifras específicas para esta variante; partiendo de 32B parámetros, en cuantización FP16 se requieren aproximadamente 64 GB de VRAM más overhead, y en int8/int4 las cifras habituales rondan los 32 GB y 16-18 GB respectivamente (estimaciones genéricas basadas en el tamaño del modelo, no verificadas en el repositorio).
- GPU recomendadas (orientativas): A100 80GB o H100 usadas en producción, y posiblemente A100 40GB en cuantizaciones bajas; para consumer GPU, 2xRTX 4090 en cuantización int4 o un único RTX 4090 con cuantizaciones agresivas (estimación no confirmada para esta variante).
- Compatibilidad con consumer GPU: no verificada en la información disponible.
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama son los habituales para modelos Qwen3 de 32B, pero la disponibilidad de GGUF para esta variante no está confirmada en el repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SEML-Lab/sus-refusal-qwen3-32b | 32B (base Qwen3-32B) | no disponible | No publicado | MIT | Gated, repo 0.0 GB |
| Qwen/Qwen3-32B (base) | 32B | No disponible en la ficha | Benchmark publicados por Qwen | Variante de QwQ/Qwen (según repo) | Público en Hugging Face |
| Otras variantes de activation steering sobre Qwen3 | no disponible | no disponible | no disponible | variable | variable |

Este modelo se compara principalmente con su base (Qwen3-32B); no se han identificado en la información proporcionada otros modelos de refusal steering con los que hacer una comparativa cuantitativa.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face para descargar y usar el modelo.
- Repositorio sin artefactos (tamaño 0.0 GB) en el momento de la consulta, lo que impide verificar pesos o vectores reales.
- Sin datos de idiomas, contexto, cuantizaciones ni benchmarks publicados.
- La modulación del comportamiento de refusal puede degradar la seguridad del modelo; si se reduce el refusal de forma agresiva aumenta el riesgo de respuestas inapropiadas o dañinas en producción.
- La implementación de activation steering puede no estar integrada en librerías habituales (vLLM, TGI), requiriendo código específico; no se detalla el procedimiento en la información disponible.
- Riesgo de alucinación: heredado de Qwen3-32B; el steering no corrige la propensión a inventar información.
- Licencia MIT permite uso comercial, pero las condiciones gated pueden imponer restricciones adicionales que habrá que revisar antes de usar el modelo en producción.
- Ausencia de documentación sobre sesgos y comportamiento diferencial por idiomas.

## Enlaces

- Hugging Face: https://huggingface.co/SEML-Lab/sus-refusal-qwen3-32b
- Paper referenciado en las etiquetas (arXiv:2612.27282): https://arxiv.org/abs/2612.27282
- Modelo base (Qwen3-32B): https://huggingface.co/Qwen/Qwen3-32B
