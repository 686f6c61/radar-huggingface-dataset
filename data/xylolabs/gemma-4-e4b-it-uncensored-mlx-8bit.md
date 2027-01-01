# Xylolabs/gemma-4-E4B-it-Uncensored-MLX-8bit

## Resumen

Gemma-4-E4B-it-Uncensored-MLX-8bit es una cuantizacion en 8 bits para MLX del modelo google/gemma-4-E4B-it, una variante de la familia Gemma 4 de Google con arquitectura "any-to-any" (entrada y salida multimodal). El modelo ha sido sometido a un proceso de "abliteration" para eliminar las capas de rechazo del ajuste instructivo, de modo que responde a solicitudes que el modelo original declinaría. Lo publica el usuario Xylolabs en Hugging Face bajo licencia Apache 2.0, con acceso restringido que requiere aceptar las condiciones del repositorio.

La relevancia inmediata es doble: por un lado, permite ejecutar en Apple Silicon (via MLX) un modelo multimodal de la generacion Gemma 4 en formato 8-bit, con un tamaño de repositorio de 8,9 GB; por otro, es un ejemplo de redistribucion modificada (abliterated/uncensored) de un modelo de Google, lo que plantea consideraciones de licencia y de seguridad en produccion. El pipeline declarado es any-to-any y los idiomas soportados segun la model card son ingles y coreano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (etiqueta gemma4; pipeline any-to-any multimodal) |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado; no se infiere tamano de pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8-bit (formato MLX); etiqueta "quantized" |
| Idiomas soportados | Ingles (en), coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (libreria mlx); tamano del repo 8,9 GB |

## Arquitectura y entrenamiento

No se dispone de detalles tecnicos publicados en la informacion proporcionada sobre la arquitectura interna del modelo base google/gemma-4-E4B-it. La model card del repositorio derivative únicamente indica las etiquetas "gemma4", "mlx-vlm" y "any-to-any", lo que sugiere un modelo multimodal con soporte de entrada y salida de multiples modalidades (texto, imagen u otras) ejecutable bajo el stack MLX-VLM de Apple.

En cuanto al proceso de modificacion, la etiqueta "abliterated" indica que se han suprimido o neutralizado las capas de rechazo aprendidas durante el ajuste instructivo (RLHF/DPO u otras tecnicas de alineacion del modelo original). No se especifica en la informacion disponible que metodo concreto de abliteration se ha aplicado, ni el volumen o composicion de datos de entrenamiento, ni si hubo ajuste adicional tras la abliteration. Tampoco se detalla el proceso de cuantizacion a 8 bits (group size, esquema de cuantizacion de pesos/activaciones). Existe una referencia arXiv asociada en las etiquetas (arxiv:2607.02770), aunque su contenido no se ha proporcionado.

## Capacidades

- Generacion multimodal "any-to-any": el pipeline declarado indica soporte de entrada y salida en multiples modalidades, aunque no se detalla el conjunto exacto de modalidades (texto, imagen, audio) en la informacion disponible.
- Generacion de texto en ingles y coreano.
- Comportamiento "uncensored": el proceso de abliteration elimina las negativas del modelo original ante ciertas solicitudes, ampliando el rango de respuestas generadas sin filtros de rechazo.
- Ejecucion nativa en Apple Silicon mediante MLX y MLX-VLM.
- No se especifica en la informacion disponible si el modelo conserva soporte de tool calling, function calling, uso de agentes o modos de razonamiento extendido (thinking) del modelo base.
- No se dispone de informacion sobre capacidades de codigo, matematicas o vision detalladas para esta variante concreta.

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo sirve como objeto de estudio para comparar el comportamiento de un instruct model frente a su version abliterated, evaluando tasas de rechazo, toxicidad y utilidad en tareas abiertas.
- Evaluacion de cuantizacion 8-bit en MLX: permite medir la perdida de calidad (perplejidad, exactitud en tareas) introducida por la cuantizacion a 8 bits respecto al modelo base google/gemma-4-E4B-it en hardware Apple.
- Prototipado local en macOS en Apple Silicon: despliegue de un modelo multimodal any-to-any en portatiles o equipos Mac Studio sin GPU discreta, usando MLX, con el límite de 8,9 GB de pesos.
- Generacion de contenido creativo sin restricciones editoriales: escritura de ficcion, guiones o dialogos que requieren explorar temas que el modelo original rechazaria, bajo responsabilidad del usuario.
- Clasificacion y procesamiento multimodal en idioma coreano: el soporte declarado de ko permite tareas de descripcion de imagenes o Q&A visual en este idioma, aunque sin garantias de calidad documentadas.
- Lineas base para benchmarks de modelos abliterated: uso como referencia en comparativas academicas de modelos "uncensored" frente a modelos alineados de tamano similar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No hay datos de MMLU, HumanEval, GSM8K ni de evaluaciones multimodales para esta variante cuantizada y abliterated. Tampoco se ofrecen mediciones de latencia, throughput o impacto de la cuantizacion frente al modelo base.

## Requisitos de hardware

- VRAM/ memoria unificada: el repositorio ocupa 8,9 GB, por lo que se necesita al menos ese espacio en memoria unificada para cargar los pesos en 8-bit. No se dispone de cifras oficiales de pico de memoria con contexto activo.
- GPU recomendadas: al tratarse de MLX, el objetivo son chips Apple Silicon (serie M). No se especifica compatibilidad con NVIDIA A100, H100 o RTX 4090; MLX esta disenado para Apple Silicon.
- Consumer GPU: en el ecosistema Apple, un Mac con 16 GB de memoria unificada puede ser ajustado (8,9 GB de pesos mas overhead); 32 GB o mas resulta comodo. No hay datos para GPUs de consumo x86.
- Opciones de despliegue: MLX y mlx-vlm son las librerias indicadas por las etiquetas. No se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI, y al ser un formato MLX y un modelo multimodal any-to-any no se espera soporte directo en esas herramientas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Estado | Comentario |
|---|---|---|---|---|---|---|
| Xylolabs/gemma-4-E4B-it-Uncensored-MLX-8bit | no disponible | no disponible | any-to-any (declarado) | Apache 2.0 | gated, 292 descargas | Derivado abliterated y cuantizado 8-bit en MLX |
| google/gemma-4-E4B-it | no disponible | no disponible | any-to-any (inferido del pipeline base) | Apache 2.0 | modelo base | Version oficial alineada de Google; no abliterated |
| Otras variantes uncensored de modelos pequenos (p. ej., Llama o Qwen abliterated) | no disponible en esta informacion | no disponible | no disponible | variable | no disponible | No hay datos concretos verificables en la informacion suministrada |

No se dispone de datos suficientes para comparar rendimiento numerico (benchmarks) con alternativas; la unica comparacion verificable es cualitativa: esta variante modifica el modelo base eliminando capas de rechazo y lo cuantiza a 8-bit para MLX.

## Limitaciones y advertencias

- Modelo abliterated: la supresion de las capas de rechazo aumenta el riesgo de generar contenido perjudicial, sensible o no adecuado. No hay evaluaciones de seguridad publicadas para esta variante.
- Riesgo de alucinacion incrementado: la cuantizacion a 8-bit y la modificacion de pesos pueden degradar la exactitud respecto al modelo base; no se aportan metricas que cuantifiquen esta perdida.
- Cobertura idiomatica limitada: solo se declaran ingles y coreano; no hay soporte documentado de castellano.
- Contexto no documentado: se desconoce la longitud maxima de contexto soportada, lo que impide planificar tareas de contexto largo.
- Acceso restringido (gated): su uso exige aceptar condiciones en Hugging Face, lo que puede limitar su distribucion y automatizacion.
- Licencia Apache 2.0 aplicada al repositorio derivado: aunque la licencia nominal es permisiva, se recomienda revisar las condiciones de la licencia de Gemma de Google y las obligaciones de atribucion antes de un uso comercial. La model card no detalla restricciones adicionales.
- Exclusivo de MLX: no es desplegable de forma directa en infraestructura x86/NVIDIA; requiere Apple Silicon.
- Cantidad de parametros sin verificar: la ficha advierte que el recuento oficial no esta confirmado, por lo que no debe inferirse el tamano del modelo a partir de el.
- Sin soporte de tool calling documentado: no se puede asumir la capacidad de function calling o agentes del modelo base tras la abliteration y cuantizacion.
- Repositorio con 0 likes y 292 descargas: disponibilidad y mantenimiento no garantizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E4B-it-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Referencia arXiv asociada en las etiquetas: https://arxiv.org/abs/2607.02770
- Libreria MLX-VLM: no se proporciona URL en la informacion disponible
- Repositorio MLX de Apple: no se proporciona URL en la informacion disponible
