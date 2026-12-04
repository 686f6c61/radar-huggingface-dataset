# SIXlabdesign/ccvox-qwen3.5-4b

## Resumen

ccvox-qwen3.5-4b es un espejo del modelo Qwen3.5-4B del equipo Qwen (Alibaba Cloud, Tongyi Lab), convertido a 4 bits para MLX por mlx-community y redistribuido sin modificaciones por SIXlabdesign para su integración en ccVox, una aplicación nativa de dictado para macOS. No se trata de un fine-tuning ni de una variante entrenada por el autor del repositorio: los pesos son idénticos byte a byte a los del commit `0e7ffd5` de mlx-community, empaquetados en un único fichero safetensors de aproximadamente 3,1 GB.

El modelo resuelve un problema muy concreto: reescribir texto dictado en local antes de insertarlo en la aplicación activa. Cuando el usuario pulsa el atajo de un modo mientras dicta, el modelo recibe la transcripción y la transforma según la instrucción de ese modo (pulido, traducción u otra tarea definida por el usuario). Es relevante ahora porque demuestra un patrón de despliegue de LLM en el escritorio: cuantización de 4 bits, ejecución sobre Apple Silicon vía MLX, sin dependencia de la nube y con latencias de entre 1,5 y 3,9 segundos en un M3.

La ficha describe las capacidades heredadas del modelo base Qwen3.5-4B tal como las expone esta distribución MLX, advirtiendo que el autor del repositorio no aporta benchmarks propios ni documentación técnica más allá de las mediciones de latencia en su aplicación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5), pesos convertidos a MLX; detalles internos de la arquitectura no disponibles en la informacion proporcionada |
| Parametros totales | 4B (según denominación del modelo base Qwen/Qwen3.5-4B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits MLX con cuantización afín (affine), grupos de 64 |
| Idiomas soportados | chino (zh) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), con `model.safetensors` y `model.safetensors.index.json` |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo Qwen3.5-4B del equipo Qwen, un transformer de 4.000 millones de parámetros. Esta distribución no aporta información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO; esos datos corresponden a la model card original de Qwen/Qwen3.5-4B, no incluida en la información proporcionada. La model card menciona la existencia de pesos de visión en los ficheros, aunque ccVox no los utiliza, lo que sugiere que el modelo base es multimodal.

La innovación técnica de este repositorio es exclusivamente de despliegue: conversión a 4 bits con cuantización afín en grupos de 64, empaquetado para MLX y ejecución mediante mlx-swift-lm, lo que permite inferencia local en Apple Silicon. En la aplicación, el modelo se ejecuta con razonamiento desactivado (`enable_thinking: false`), decodificación voraz y una penalización de presencia de 1,5 aplicada sobre los últimos 20 tokens, una combinación pensada para evitar bucles sin introducir la variabilidad del muestreo. La respuesta se limita a entre 256 y 4096 tokens, calculados como cuatro tokens por cada carácter del dictado; si se alcanza el límite, la respuesta se descarta y se inserta la transcripción original.

## Capacidades

- Generación de texto y reescritura: pulido, reorganización y transformación de texto dictado según una instrucción de modo.
- Traducción entre los idiomas soportados (chino e inglés), con mediciones de latencia específicas para esta tarea en la aplicación.
- Seguimiento de instrucciones de formato y estilo definidas por el usuario en cada modo de dictado.
- Modo de razonamiento desactivable mediante `enable_thinking`; en ccVox se mantiene desactivado para reducir latencia.
- Capacidades multimodales (visión) presentes en los pesos pero no utilizadas por esta distribución.
- Soporte de tool calling, function calling y comportamiento agente: no disponible en la información proporcionada.
- Capacidades multilingües limitadas a chino e inglés según los metadatos del repositorio.

## Casos de uso

- Dictado con pulido en local: el modelo recibe la transcripción y devuelve una versión corregida antes de insertarla en el editor activo. Es adecuado porque la latencia medida en un M3 es de 1,5 a 2,3 segundos y todo el procesamiento ocurre en el dispositivo.
- Dictado con traducción inmediata: el usuario dicta en un idioma y el texto se inserta traducido, con latencias de 1,5 a 2,1 segundos medidas en el mismo hardware.
- Organización de notas dictadas: reestructuración de contenido desordenado en listas o párrafos, con latencias de 2,3 a 3,9 segundos, la tarea más costosa de las medidas.
- Privacidad en entornos sensibles: al ejecutarse sobre MLX sin llamadas a servicios externos, encaja en flujos de trabajo donde el texto no puede salir del equipo, como documentación médica o legal.
- Herramientas de accesibilidad: asistencia a usuarios con dificultades motoras que dependen del dictado, añadiendo una capa de corrección automática antes de la inserción.
- Integración en aplicaciones macOS nativas: cualquier app que necesite reescritura de texto en local puede reutilizar estos pesos con mlx-swift-lm, dado el formato safetensors y la licencia Apache 2.0.
- Procesamiento por lotes de transcripciones: reescritura de conjuntos de transcripciones en un Mac con Apple Silicon, sin coste por token y con un modelo de 3,1 GB que cabe en memoria unificada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente aporta mediciones de latencia en la aplicación ccVox sobre un Apple M3:

| Métrica | Valor medido |
|---|---|
| Tiempo de carga | 0,7–1,1 s |
| Pulido (10 dictados) | 1,5–2,3 s |
| Organización (10 dictados) | 2,3–3,9 s |
| Traducción (10 dictados) | 1,5–2,1 s |
| Tasa de cumplimiento | 10 de 10 tareas realizadas como se pidió, ninguna respondida o ejecutada |

## Requisitos de hardware

- VRAM o memoria unificada: aproximadamente 3,1 GB solo para los pesos en 4 bits; hay que añadir el espacio para el contexto KV y el runtime de MLX, por lo que conviene disponer de al menos 6-8 GB libres.
- GPU recomendadas: Apple Silicon es el objetivo de esta distribución (MLX). Las mediciones oficiales se hicieron en un Apple M3.
- GPU de consumo: no aplica en el sentido habitual; el modelo está pensado para memoria unificada de Mac. Para GPUs NVIDIA sería necesario reconvertir los pesos a otro formato, no incluido en este repositorio.
- Opciones de despliegue: mlx-swift-lm (usado por ccVox) y el stack MLX de Python. vLLM, llama.cpp, Ollama y TGI no se mencionan en la información disponible y requerirían conversión previa de los pesos.
- Latencia y throughput: carga de 0,7 a 1,1 segundos y generación de 1,5 a 3,9 segundos por dictado en un M3, según las mediciones del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| ccvox-qwen3.5-4b | 4B | no disponible | MLX 4 bits (safetensors) | Apache 2.0 | Espejo de Qwen3.5-4B para macOS |
| Qwen/Qwen3.5-4B | 4B | no disponible | safetensors originales | Apache 2.0 | Modelo base, sin cuantizar; requiere conversión para MLX |
| mlx-community/Qwen3.5-4B-4bit | 4B | no disponible | MLX 4 bits | Apache 2.0 | Origen byte a byte de los pesos de este repositorio |
| SIXlabdesign/ccvox-qwen3.5-2b | 2B | no disponible | MLX 4 bits | Apache 2.0 | Variante menor de la misma familia para ccVox |
| SIXlabdesign/ccvox-qwen3.5-9b | 9B | no disponible | MLX 4 bits | Apache 2.0 | Variante mayor, mayor coste de memoria y latencia |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Idiomas: los metadatos declaran únicamente chino e inglés; el rendimiento en castellano no está documentado y no debería asumirse.
- Sesgos: no se documenta ninguna evaluación de sesgos en la información disponible; al heredar el modelo base, arrastra los sesgos de sus datos de entrenamiento.
- Alucinación: la model card no reporta tasas de alucinación. El diseño de ccVox mitiga el riesgo de respuestas no deseadas descartando salidas que alcanzan el límite de tokens, pero no elimina el riesgo de reescrituras infieles.
- Contexto: la longitud de contexto no se especifica; el uso previsto son dictados cortos, con respuestas limitadas a 4096 tokens.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo es obra del equipo Qwen y la conversión de mlx-community; el repositorio es solo un espejo y no ofrece garantías propias.
- Producción: las mediciones provienen de 10 dictados en un único Apple M3 y una sola aplicación; no constituyen una evaluación sistemática. La decodificación voraz con penalización de presencia está ajustada para dictado y puede no ser adecuada para otras tareas generativas.
- Formato: los pesos están en MLX; su uso fuera de Apple Silicon requiere conversión y no está soportado por esta distribución.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SIXlabdesign/ccvox-qwen3.5-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Conversión original de mlx-community: https://huggingface.co/mlx-community/Qwen3.5-4B-4bit
- Variante 2B: https://huggingface.co/SIXlabdesign/ccvox-qwen3.5-2b
- Variante 9B: https://huggingface.co/SIXlabdesign/ccvox-qwen3.5-9b
