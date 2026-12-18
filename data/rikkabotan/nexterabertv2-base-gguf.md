# RikkaBotan/NexteraBERTv2-base-gguf

## Resumen

NexteraBERTv2-base-gguf es la version cuantizada en formato GGUF del encoder RikkaBotan/NexteraBERTv2-base, un modelo de tipo BERT con cabeza de masked language modeling (MLM) desarrollado por el investigador independiente japones RikkaBotan. El modelo original tiene 128.799.126 parametros (aproximadamente 129 millones) y esta orientado a tareas de comprension del lenguaje en ingles, con pipeline `fill-mask`.

La relevancia de este repositorio es que ofrece los pesos del encoder en el contenedor GGUF con los formatos de cuantizacion propios de ggml (los mismos que usa llama.cpp), desde F32 hasta Q4_K_M, permitiendo reducir el espacio en disco de 494,8 MiB a 90,8 MiB con una perdida de precision medida y documentada. Es importante senalar que llama.cpp no reconoce esta arquitectura, por lo que los ficheros no cargan en `llama-server` ni en `llama-embedding`; la carga se realiza mediante el script `python/nexterabert_v2_gguf.py` del proyecto NexteraBERTv2.cpp, que descompone los pesos a un modelo de PyTorch.

El modelo se publica bajo licencia MIT y esta orientado exclusivamente al idioma ingles. El repositorio tiene, en el momento de la consulta, 0 descargas y 0 likes, y fue creado el 18 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo BERT con cabeza de masked language modeling (MLM) |
| Parametros totales | 128.799.126 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (contenedor GGUF con cuantizacion ggml) |

Tamano de los ficheros publicados:

| Fichero | Tipo | Pesos | Tamano |
|---|---|---|---|
| `NexteraBERTv2-base-F32.gguf` | F32 | sin cuantizar | 494,8 MiB |
| `NexteraBERTv2-base-F16.gguf` | F16 | media precision | 250,2 MiB |
| `NexteraBERTv2-base-Q8_0.gguf` | Q8_0 | 8 bits | 135,6 MiB |
| `NexteraBERTv2-base-Q6_K.gguf` | Q6_K | 6 bits | 112,1 MiB |
| `NexteraBERTv2-base-Q5_K_M.gguf` | Q5_K_M | 5 bits, proyecciones de salida a 6 bits | 101,2 MiB |
| `NexteraBERTv2-base-Q4_K_M.gguf` | Q4_K_M | 4 bits, proyecciones de salida a 6 bits | 90,8 MiB |

## Arquitectura y entrenamiento

La model card describe el modelo base como un encoder preentrenado con su cabeza de masked-LM. Se trata, por tanto, de una arquitectura de tipo transformer bidireccional orientada a representaciones contextuales y a la prediccion de tokens enmascarados, no a generacion autoregresiva. El repositorio GGUF es una conversion cuantizada del modelo original RikkaBotan/NexteraBERTv2-base, realizada con la herramienta NexteraBERTv2.cpp.

Cada fichero GGUF es autocontenido: incluye los pesos, los hiperparametros, el tokenizador y la cabeza del modelo. Solo se cuantizan los pesos bidimensionales de las capas lineales y la matriz de embeddings; las normalizaciones, los kernels de convolucion, los sesgos y el resto de tensores pequenos permanecen en coma flotante de 32 bits. Los tipos K requieren filas con un numero de pesos multiplo de 256; en el resto de filas se aplica el tipo uniforme mas cercano, siguiendo la regla de llama.cpp.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de ajuste como RLHF o DPO en el modelo base.

## Capacidades

- Relleno de mascaras (masked language modeling): predice el token enmascarado en una secuencia de texto en ingles.
- Generacion de representaciones contextuales bidireccionales, aprovechables como encoder para tareas posteriores de clasificacion, extraccion de entidades o similitud semantica.
- Procesamiento de texto en ingles exclusivamente.
- No dispone de soporte documentado de tool calling ni de function calling.
- No dispone de soporte documentado de agentes ni de razonamiento multi-paso.
- No dispone de capacidades de vision, audio ni modo de razonamiento extendido.
- El tokenizador y los hiperparametros van incluidos en cada fichero GGUF, lo que facilita la carga autocontenida.

## Casos de uso

- Relleno de huecos en plantillas y formularios en ingles: dado un texto con un token de mascara, el modelo devuelve la palabra mas probable en esa posicion; es util para autocompletar frases en herramientas editoriales o de asistencia a la redaccion.
- Etiquetado y clasificacion de texto: usando las representaciones del encoder como entrada de una cabeza de clasificacion ajustada, se pueden construir clasificadores de resenas, tickets de soporte o documentos en ingles con un coste de inferencia muy bajo gracias a los 90,8 MiB del fichero Q4_K_M.
- Extraccion de entidades nombradas (NER): el encoder bidireccional proporciona contexto completo a cada token, lo que lo hace adecuado para tareas de etiquetado de secuencias en ingles.
- Busqueda semantica y similitud de frases: las representaciones del encoder pueden indexarse para recuperacion de documentos; el modelo es pequeno y cabe en CPU, por lo que es viable en entornos sin GPU.
- Filtrado de calidad de datos en pipelines de preprocesado: el modelo puede puntuar la probabilidad de tokens enmascarados para detectar texto corrupto o anomalo en corpus en ingles.
- Prototipado e investigacion en entornos con recursos limitados: al ser un modelo de 129 millones de parametros cuantizado a 4 bits y con licencia MIT, sirve para experimentar con encoders BERT en portatiles o en contenedores sin GPU.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye metricas de precision frente al modelo fp32, lo que permite estudiar el impacto de cada formato de cuantizacion en una tarea MLM concreta.

## Benchmarks y rendimiento

La model card publica resultados de precision de la cuantizacion frente al modelo original en fp32, evaluados sobre 1370 ejemplos de validacion (posiciones enmascaradas para un encoder). Las puntuaciones distintas del coseno estan multiplicadas por 100.

| Tipo de fichero | MLM top-1 | Concordancia con fp32 | Coseno con fp32 |
|---|---:|---:|---:|
| PyTorch fp32 | 45,47 | - | - |
| F32 | 45,47 | 99,93 | 1,0000 |
| F16 | 45,47 | 100,00 | 1,0000 |
| Q8_0 | 45,40 | 99,27 | 1,0000 |
| Q6_K | 45,55 | 96,28 | 0,9997 |
| Q5_K_M | 45,33 | 94,38 | 0,9994 |
| Q4_K_M | 45,18 | 90,36 | 0,9983 |

No se han publicado en la informacion disponible resultados de benchmarks estandar como MMLU, HumanEval o GSM8K, ni comparativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 129 millones de parametros, el fichero Q4_K_M ocupa 90,8 MiB en disco; tras la descompresion a PyTorch en memoria, el modelo ocupa del orden de cientos de MiB en funcion del formato de precision en el que se ejecute.
- GPU recomendadas: cualquier GPU consumer reciente es suficiente; no requiere A100 ni H100. El modelo cabe holgadamente en tarjetas como RTX 3060, RTX 4060 o superiores, e incluso en GPUs integradas.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer con al menos 1-2 GB de VRAM libre, y tambien en CPU.
- Opciones de despliegue: los ficheros GGUF no cargan en llama.cpp, `llama-server` ni `llama-embedding` porque la arquitectura no es reconocida. La carga se realiza con `python/nexterabert_v2_gguf.py` del proyecto NexteraBERTv2.cpp, que descomprime los pesos a un modelo de PyTorch. No hay soporte documentado para vLLM, TGI, Ollama ni llama.cpp.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos en la informacion proporcionada para comparar este modelo con alternativas concretas. Como referencia de categoria, el modelo se situa en la familia de encoders BERT de ~110-130 millones de parametros (como BERT-base), pero no se han publicado comparativas con ellos en la model card.

| Modelo | Parametros | Contexto | Licencia | Formato GGUF | Notas |
|---|---|---|---|---|---|
| NexteraBERTv2-base-gguf | 128.799.126 | no disponible | MIT | Si (propio, no compatible con llama.cpp) | Encoder MLM en ingles |
| Alternativas BERT-base | no disponible | no disponible | no disponible | no disponible | No se han aportado datos comparativos |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al ser un modelo entrenado en ingles, cabe esperar sesgos propios del corpus de entrenamiento, que no se detalla.
- Riesgo de alucinacion: al ser un modelo de relleno de mascaras y no un generador autoregresivo, el riesgo se manifiesta como predicciones de token plausibles pero incorrectas en el contexto; la concordancia con fp32 cae al 90,36 % en Q4_K_M.
- Limitaciones de contexto o idioma: el modelo solo soporta ingles; la longitud de contexto no esta documentada.
- Restricciones de licencia: licencia MIT, que permite uso comercial con atribucion y sin garantias; no se especifican restricciones adicionales.
- Caveat importante para produccion: los ficheros GGUF no son compatibles con llama.cpp ni con sus servidores; cualquier despliegue en produccion debe integrar el cargador de NexteraBERTv2.cpp y PyTorch, lo que anade dependencias y complejidad frente a una carga directa en llama.cpp.
- Los tipos K solo se aplican a filas con un numero de pesos multiplo de 256; el resto de filas usan el tipo uniforme mas cercano, lo que puede introducir diferencias de precision segun la capa.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion ni de validacion por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/RikkaBotan/NexteraBERTv2-base-gguf
- Modelo base: https://huggingface.co/RikkaBotan/NexteraBERTv2-base
- Proyecto NexteraBERTv2.cpp: https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- Perfil del autor en X (Twitter): https://twitter.com/peony__snow
