# xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-EXL3

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored-EXL3 es una cuantizacion de 3 bits publicada por el usuario xiaobaiyuan666 sobre el modelo multimodal DeepSeek V4.1 Flash 1214, en su variante "uncensored" y con empaquetado de expertos EXL3. Se trata de un derivado comunitario: parte de la cuantizacion de diffbot (3 bpw por experto, pensada para dos RTX PRO 6000 de 96 GB) y de la version sin censura de XBY, preservando el plan de memoria de host y el empaquetado de expertos de 3 bits de diffbot.

El modelo resuelve el problema de servir un modelo multimodal de 218.691.507.682 parametros (segun metadatos del Hub) en hardware de gama estacion en lugar de clusters de gran escala: el repositorio ocupa 331,8 GB y el autor reporta ejecucion en modo tensor-parallel 2 sobre dos GPU NVIDIA RTX PRO 6000 Blackwell de 96 GB, con contexto configurado de 16.384 tokens. Es relevante porque demuestra una via practica de despliegue de un modelo de ese tamano en dos tarjetas, aunque con requisitos de runtime muy especificos.

El ajuste de XBY anade 54 proyecciones almacenadas en FP8 tras verificar las escalas UE8M0 originales, y mantiene las capacidades de entrada imagen-texto del modelo base (pipeline image-text-to-text). La licencia declarada es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeepSeek V4.1 (etiqueta deepseek_v41 en el Hub); detalles internos de capas no disponibles |
| Parametros totales | 218.691.507.682 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 16.384 tokens configurados en las pruebas del autor; contexto maximo nativo no disponible |
| Tipos de cuantizacion | EXL3 de 3 bits (3 bpw por experto); 54 proyecciones XBY en FP8; escalas UE8M0 verificadas |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

Datos adicionales del repositorio: tamano aproximado de 331,79 GB, 117 descargas, 0 likes, fecha de creacion 2026-12-16 y ultima actualizacion 2026-12-24. Se incluye un archivo SHA256SUMS con sumas de verificacion.

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de la etiqueta de modelo deepseek_v41 y la calificacion multimodal (entrada image-text-to-text). El empaquetado de expertos de 3 bits sugiere un diseno con componentes de mezcla de expertos, pero el numero de expertos, la dimension de las capas, el mecanismo de atencion y el vocabulario no estan documentados en la informacion proporcionada.

En cuanto al entrenamiento, no se dispone de datos sobre volumen de tokens, composicion del dataset ni uso de RLHF o DPO. Lo que si se documenta es el proceso de post-procesado: sobre la cuantizacion comunitaria de diffbot se sustituyen 54 proyecciones XBY por versiones en FP8 tras verificar las escalas UE8M0 originales, conservando el plan de memoria de host. El runtime recomendado es la receta fijada (commit f39eeeba...) de diffbot, con compilacion personalizada de vLLM, kernels propios y dependencias con licencia. El autor menciona "DSpark" como tecnica de decodificacion especulativa empleada en las pruebas de velocidad.

## Capacidades

- Generacion de texto multimodal con entrada de imagen y texto (pipeline image-text-to-text), segun los metadatos y las pruebas del autor.
- Razonamiento aritmetico: el autor indica que la prueba de "aritmetica" paso en su banco de cinco comprobaciones.
- Extraccion de contenido en chino: prueba de "extraccion en chino" superada segun el informe del autor.
- Recuperacion y respuesta sobre informacion recuperada (prueba de "retrieval" superada).
- Analisis y generacion de argumentos de herramientas: la prueba de "parseo de parametros de tool calling" paso en el banco del autor.
- Reconocimiento de imagenes: prueba de "identificacion de imagenes" superada.
- Generacion de codigo: mencionada por el autor como caso de velocidad inferior a la de preguntas generales, pero sin metricas.
- Modo "uncensored": el ajuste elimina parte de los filtros de rechazo del modelo base, si bien el autor advierte explicitamente que el modelo "todavia puede rechazar peticiones".
- No hay informacion sobre soporte de agentes multi-paso, modo de razonamiento explicito con etiquetas think, audio u otras modalidades mas alla de imagen.

## Casos de uso

- Analisis de imagenes en flujo de trabajo local: el modelo acepta imagen y texto y puede describir o extraer informacion de capturas y documentos escaneados; su empaquetado de 3 bits permite ejecutarlo en dos GPU de 96 GB en lugar de un nodo multi-GPU grande.
- Procesamiento de documentacion en chino: el autor reporta que la prueba de extraccion en chino fue superada, por lo que resulta adecuado para tareas de extraccion estructurada sobre textos en ese idioma.
- Asistentes tecnicos con tool calling: el parseo de argumentos de herramientas paso las pruebas del autor, lo que lo hace util para pipelines que requieren invocar funciones con parametros generados por el modelo, siempre que se valide la salida.
- Sistemas de preguntas y respuestas sobre corpus recuperado: la prueba de recuperacion superada permite integrarlo en arquitecturas RAG con recuperacion previa, usando la ventana de 16.384 tokens configurada para insertar varios fragmentos.
- Prototipado de investigacion sin restricciones de estilo: la variante uncensored resulta util para explorar respuestas sobre temas sensibles en entornos controlados de investigacion, con evaluacion humana obligatoria de la salida.
- Evaluacion de cuantizacion EXL3 a 3 bpw: el repositorio sirve como referencia practica para quien quiera medir la perdida de calidad de un empaquetado de 3 bits por experto frente al modelo base, gracias a los informes de rendimiento y sumas SHA256 incluidos.
- Generacion de codigo asistida en entornos con GPU estacion: el autor indica que la generacion de codigo es mas lenta que las preguntas generales, pero el modelo sigue siendo funcional para autocompletado y explicacion de codigo en despliegues de dos tarjetas.

## Benchmarks y rendimiento

El autor publica un informe de rendimiento (benchmarks/report.md) con mediciones de velocidad en un sistema concreto: dos NVIDIA RTX PRO 6000 Blackwell de 96 GB en tensor-parallel 2, contexto configurado de 16.384 tokens, peticion corta de una sola via y 64 tokens generados por ronda, con decodificacion especulativa DSpark activa. Los datos de tres ejecuciones (mediana de 3) son:

| Metrica (peticion corta, una via) | Valor |
|---|---|
| Primera respuesta (latencia) | 192,57 ms |
| Tasa estimada tras la primera respuesta | 159,99 tokens/s |
| Generacion extremo a extremo (mediana de 3) | 109,01 tokens/s |
| Velocidades de las tres rondas | 19,80 / 109,01 / 112,65 tokens/s |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K ni equivalentes) en la informacion disponible. Las cinco comprobaciones funcionales del autor (aritmetica, extraccion en chino, recuperacion, parseo de parametros de herramientas e identificacion de imagenes) se reportan como superadas, sin puntuaciones numericas.

## Requisitos de hardware

- VRAM estimada: el repositorio pesa 331,79 GB, por lo que la inferencia exige al menos ~166 GB de VRAM sumando dos tarjetas; las pruebas del autor se hicieron con dos RTX PRO 6000 Blackwell de 96 GB (192 GB totales) en tensor-parallel 2.
- GPU recomendadas: dos NVIDIA RTX PRO 6000 Blackwell de 96 GB, que es la configuracion verificada. No hay datos sobre A100, H100 ni otras GPU en la informacion proporcionada.
- GPU de consumo: el modelo no cabe en tarjetas de consumo (RTX 4090, 3090, etc.) con los requisitos documentados; no se ha verificado ningun modo de descarga a RAM/CPU.
- Despliegue: requiere la receta fijada de diffbot (commit f39eeeba...) con compilacion personalizada de vLLM, kernels propios y dependencias con licencia; el autor indica que hay que apuntar la variable PACK a la carpeta descargada. No se documenta soporte para llama.cpp, Ollama ni TGI.
- Latencia y throughput: 192,57 ms hasta la primera respuesta, 109,01 tokens/s extremo a extremo en la mediana de 3 ejecuciones y 159,99 tokens/s estimados tras la primera respuesta, con decodificacion especulativa DSpark y prompts cortos de conteo. El autor advierte de que las preguntas generales y la generacion de codigo pueden ser mas lentas, y que la primera de las tres ejecuciones fue notablemente mas lenta (19,80 tokens/s).
- Memoria de host: se conserva el plan de memoria de host de diffbot, dato relevante para dimensionar la RAM del servidor; la cifra concreta no esta disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Uncensored-EXL3 (este) | 218.691.507.682 | 16.384 configurados en pruebas | EXL3 3 bpw + 54 proyecciones FP8 | MIT | Publico en Hugging Face, 331,8 GB, 117 descargas |
| xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-uncensored | no disponible | no disponible | no disponible | no disponible | Publico en Hugging Face |
| diffbot/DeepSeek-V4.1-Flash-1214-EXL3-3bpw-2x-RTX-PRO-6000 | no disponible | no disponible | EXL3 3 bpw | no disponible | Publico en Hugging Face |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | no disponible | no disponible | sin cuantizar | no disponible | Publico en Hugging Face |

Las alternativas listadas son los modelos base y las cuantizaciones de las que deriva este repositorio; los datos de parametros, contexto, licencia y calidad de esas variantes no estan disponibles en la informacion proporcionada, por lo que la comparativa se limita a la relacion de dependencia entre ellas.

## Limitaciones y advertencias

- El autor advierte explicitamente de que el modelo puede rechazar peticiones, dar respuestas incorrectas y producir salida insegura. La etiqueta "uncensored" no garantiza la ausencia de filtros de rechazo.
- El informe de rendimiento se limita a comprobar funcionalidad y generacion corta en el sistema indicado; no hay evaluacion de calidad a gran escala.
- Los numeros de velocidad (109,01 tokens/s extremo a extremo) se obtuvieron con prompts cortos de conteo y decodificacion especulativa; el propio autor indica que las preguntas generales y el codigo pueden ser mas lentos.
- La primera de las tres ejecuciones medidas fue mucho mas lenta (19,80 tokens/s frente a 109,01 y 112,65), lo que sugiere variabilidad en el arranque o en la carga de pesos.
- Idiomas soportados no documentados; solo se menciona una prueba de extraccion en chino.
- La cuantizacion de 3 bits por experto implica perdida de precision frente al modelo sin cuantizar; no hay datos cuantitativos de esa perdida.
- La inferencia depende de una receta fijada a un commit concreto de diffbot, una compilacion personalizada de vLLM, kernels propios y dependencias con licencia: no es un despliegue estandar y puede romperse con cambios de version.
- Licencia MIT declarada en el repositorio, pero el modelo base y la cuantizacion intermedia tienen campos de licencia no disponibles; conviene verificar las condiciones de uso comercial de toda la cadena antes de emplearlo en produccion.
- El modelo esta marcado como "uncensored"; en produccion con usuarios finales debe revisarse la salida y aplicarse filtros adicionales.
- No hay datos sobre sesgos conocidos ni sobre comportamiento fuera de los cinco tests funcionales realizados por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-EXL3
- Modelo base "uncensored" (XBY): https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-uncensored/tree/235ae66309a0371858760a95bf97a6f946a053df
- Cuantizacion de diffbot: https://huggingface.co/diffbot/DeepSeek-V4.1-Flash-1214-EXL3-3bpw-2x-RTX-PRO-6000/tree/f39eeeba84861e62350d19ed7f9152e7db93fd4a
- Receta de despliegue (runtime): https://huggingface.co/diffbot/DeepSeek-V4.1-Flash-1214-EXL3-3bpw-2x-RTX-PRO-6000/tree/f39eeeba84861e62350d19ed7f9152e7db93fd4a/recipe
- Modelo original: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Informe de rendimiento (relativo al repositorio): benchmarks/report.md
- Muestras de resultados (relativo al repositorio): benchmarks/results.json
- Sumas de verificacion: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-EXL3/blob/main/SHA256SUMS
- Licencia: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-EXL3/blob/main/LICENSE
