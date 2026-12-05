# Outlier-Ai/Outlier-Quick-26B-MLX-4bit

## Resumen

Outlier Quick 26B (MLX 4-bit) es una conversión cuantizada del modelo google/gemma-4-26b-a4b-it, un transformer de tipo mezcla de expertos (MoE) con aproximadamente 25.800 millones de parámetros totales y unos 4.000 millones activos por token. La conversión la firma Outlier-Ai, el equipo detrás de la aplicación Outlier para macOS, y no introduce ningún ajuste fino ni fusión de pesos: es el modelo base pasado a 4 bits en formato MLX para su ejecución nativa sobre Apple Silicon. Su relevancia inmediata es práctica: permite correr un MoE de 26B en un Mac con 16 GB de memoria unificada, algo inviable con los pesos en precisión completa.

El modelo hereda las capacidades del Gemma 4 instruct: generación de texto, razonamiento con modo de pensamiento (etiquetas think), uso de herramientas, function calling y soporte multilingüe en quince idiomas, entre ellos el español. La licencia Apache 2.0 del modelo base se mantiene, lo que facilita su uso comercial sin las restricciones habituales de otras familias de pesos abiertos.

El repositorio ocupa 15,6 GB y se distribuye como pesos safetensors en formato MLX, consumibles con la librería mlx-lm o con la propia aplicación Outlier, que lo ofrece como nivel "Quick" dentro de su plan Pro. Es, por tanto, una pieza de infraestructura local más que un modelo nuevo: un vehículo para llevar un MoE de gama media a hardware de consumo de Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), base google/gemma-4-26b-a4b-it |
| Parametros totales | 25.805.936.206 (aprox. 25,8B) |
| Parametros activos | Aproximadamente 4B por token (variante A4B del base) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | 4-bit (unica variante publicada en este repo) |
| Idiomas soportados | en, zh, fr, es, pt, de, it, ru, ja, ko, ar, vi, th, nl, pl |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en formato MLX (4-bit), libreria mlx |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Gemma 4 26B-A4B instruct de Google: un transformer con capas de mezcla de expertos en las que cada token activa aproximadamente 4.000 millones de parámetros de los 25.800 millones totales. Este diseño reduce el coste computacional por token sin recortar la capacidad total del modelo, y es lo que hace viable su ejecución en memoria unificada de 16 GB tras la cuantización a 4 bits. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni las etapas de alineación (RLHF/DPO) del modelo base en la información proporcionada.

La conversión de Outlier-Ai es puramente de cuantización: no hay fine-tune, merge ni modificación de la arquitectura, según declara la propia model card. El resultado son pesos MLX de 4 bits que mlx-lm carga directamente y ejecuta sobre Metal en chips de la serie M de Apple. La innovación técnica relevante no está en el modelo sino en el empaquetado: un MoE de 26B comprimido a 15,6 GB que cabe en un MacBook con 16 GB de RAM unificada.

## Capacidades

- Generacion de texto conversacional y de instrucciones, en modo chat e instruct.
- Razonamiento con modo de pensamiento (etiquetas think), heredado del base Gemma 4 instruct.
- Function calling y uso de herramientas (tool-use), segun los tags del repositorio.
- Razonamiento multi-paso y flujos de agente, aunque con resultados medidos muy limitados en tareas agénticas de software (ver benchmarks).
- Capacidades multilingues en quince idiomas, incluidos espanol, frances, aleman, portugues, italiano, ruso, japones, coreano, arabe, vietnamita, tailandes, neerlandes y polaco.
- Ejecucion local y offline sobre Apple Silicon, sin llamadas a la nube.
- No se declaran capacidades de vision ni de audio en la informacion disponible.

## Casos de uso

- Asistente local en un MacBook: el modelo se carga con mlx-lm o con la app Outlier y responde conversaciones multi-turno sin conexión, con los 15,6 GB de pesos residentes en memoria unificada. Adecuado para entornos con requisitos de privacidad estrictos.
- Generación de código en el editor: con function calling y un contexto razonable, puede integrarse en asistentes de código locales que completen funciones o expliquen fragmentos, siempre que no se le exija resolución autónoma de incidencias en repositorios.
- Atención al cliente interna: conversaciones multi-turno en español y otros idiomas europeos sobre documentación corporativa, ejecutadas en el portátil del operador sin enviar datos a terceros.
- Traducción y redacción multilingüe: cobertura de quince idiomas para borradores, resúmenes y adaptaciones de tono en equipos distribuidos.
- Prototipado de agentes con herramientas: al soportar tool-use, sirve para validar pipelines de llamadas a funciones (consultas a bases de datos, APIs internas) en local antes de desplegar en infraestructura mayor.
- Procesamiento por lotes de documentos en un Mac Studio: con 43,6 tok/s de decodificación en M1 Ultra, es viable clasificar, resumir o extraer campos de lotes moderados de texto durante la noche.
- Educación e investigación: entorno reproducible y offline para experimentar con un MoE de 26B sin depender de clústeres de GPU.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo en su model card:

| Prueba | Resultado | Metodología |
|---|---|---|
| MMLU | 81,0% (162/200) | Muestra de 200 preguntas, build 1.11.804, 2026-08-24; no verificado |
| HumanEval | No medido | — |
| SWE-bench Verified (agéntico) | 0% (0/50; los 50 parches vacíos) | Muestra aleatoria de 50 tareas (semilla 42), sin test patch ni pistas de fichero, build 1.11.788 |
| Velocidad de decodificación | 43,6 tok/s (mediana de 20 ejecuciones) | M1 Ultra, app 1.11.804, 2026-08-24 |

Advertencias del propio autor: con n=200, el dato de MMLU puede desviarse hasta 7 puntos en cualquier dirección, y las cifras no se han vuelto a medir sobre la build de la app publicada posteriormente. El resultado de SWE-bench, con todos los parches vacíos, indica que el modelo no es fiable en tareas agénticas de resolución de incidencias de software.

## Requisitos de hardware

- Memoria unificada mínima: 16 GB (requisito declarado por el autor para la variante de 4 bits).
- Tamaño de descarga: 15,61 GB de pesos.
- GPU: exclusivamente Apple Silicon (M1, M2, M3, M4 y sus variantes Pro, Max y Ultra); no hay soporte CUDA ni ROCm en este repositorio.
- No cabe en GPU de consumo tipo RTX 4090 en este formato: los pesos MLX están pensados para memoria unificada de Apple, no para VRAM discreta.
- Despliegue: mlx-lm (comando `python -m mlx_lm.generate`) o la aplicación Outlier para macOS mediante `brew install --cask outlier-host/tap/outlier`.
- Rendimiento medido: 43,6 tok/s de decodificación en un M1 Ultra con la build 1.11.804 de la app. No se han publicado cifras para otros chips.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Outlier Quick 26B (MLX 4-bit) | 25,8B totales / ~4B activos | No disponible | Apache 2.0 | Hugging Face, app Outlier |
| Outlier Lite 9B (MLX 4-bit) | No disponible | No disponible | No disponible | Hugging Face, gratis en la app |
| Outlier Core 27B (MLX 4-bit) | No disponible | No disponible | No disponible | Hugging Face, plan Pro |
| Outlier Nano 4B (MLX 4-bit) | No disponible | No disponible | No disponible | Hugging Face, gratis en la app |

No se dispone de datos de rendimiento comparables entre estos niveles en la información proporcionada, salvo el MMLU del Quick 26B. Las alternativas de otros fabricantes para ejecución local en Apple Silicon no se detallan en las fuentes consultadas.

## Limitaciones y advertencias

- El resultado de SWE-bench Verified agéntico es 0% (0/50 parches), lo que desaconseja su uso en automatización de resolución de incidencias o modificación autónoma de repositorios.
- El dato de MMLU procede de una muestra de 200 preguntas con margen de error de hasta 7 puntos y no está verificado de forma independiente.
- Las cifras de velocidad y calidad se midieron sobre una build anterior de la app; no se han revalidado en la versión publicada.
- No se han publicado datos sobre sesgos, tasas de alucinación ni evaluación de seguridad del modelo base ni de la conversión.
- La longitud de contexto no está documentada en la información disponible, lo que impide planificar cargas de trabajo con ventanas largas.
- La licencia Apache 2.0 permite uso comercial, pero el autor recuerda que el mérito del modelo es de los autores del base (Google) y que la conversión es obra de Outlier-Ai.
- El modelo solo se ejecuta en Apple Silicon con MLX; no hay pesos GGUF ni soporte para CUDA en este repositorio, lo que limita su despliegue en servidores convencionales.
- El acceso a través de la app Outlier requiere plan Pro de pago único (16,99 dólares en la promoción de Black Friday hasta el 2 de diciembre, después 39 dólares), aunque los pesos son descargables libremente desde Hugging Face.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Outlier-Ai/Outlier-Quick-26B-MLX-4bit
- Modelo base: https://huggingface.co/google/gemma-4-26b-a4b-it
- Aplicación Outlier: https://outlier.host/
- Benchmarks por nivel de la app: https://outlier.host/data/outlier-tier-benchmarks-2026-08/
- Outlier Nano 4B: https://huggingface.co/Outlier-Ai/Outlier-Nano-4B-MLX-4bit
- Outlier Lite 9B: https://huggingface.co/Outlier-Ai/Outlier-Lite-9B-MLX-4bit
- Outlier Core 27B: https://huggingface.co/Outlier-Ai/Outlier-Core-27B-MLX-4bit
- Outlier Plus 397B (conversión comunitaria): https://huggingface.co/mlx-community/Qwen3.5-397B-A17B-4bit
- Outlier Vision 3.8 27B (conversión comunitaria): https://huggingface.co/mlx-community/Qwen3.8-27B-4bit
