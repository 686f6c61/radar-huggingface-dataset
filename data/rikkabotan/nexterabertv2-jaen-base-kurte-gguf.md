# RikkaBotan/NexteraBERTv2-JaEn-base-kurte-gguf

## Resumen

NexteraBERTv2-JaEn-base-kurte-gguf es la version cuantizada en formato GGUF del modelo de clasificacion de secuencias RikkaBotan/NexteraBERTv2-JaEn-base-kurte, desarrollado por el investigador independiente japones RikkaBotan. Se trata de un encoder de la familia NexteraBERTv2 orientado a tareas de clasificacion de texto en japones e ingles, distribuido con licencia MIT y pensado para ejecutarse en entornos con recursos limitados gracias a la cuantizacion.

El repositorio incluye seis variantes de cuantizacion (F32, F16, Q8_0, Q6_K, Q5_K_M y Q4_K_M) generadas con NexteraBERTv2.cpp, una implementacion propia del autor que adapta el contenedor GGUF y los formatos de cuantizacion de ggml. Cada fichero es autocontenido: incluye pesos, hiperparametros, tokenizador y cabeza de clasificacion. Es relevante porque permite desplegar un encoder bilingue ja/en de clasificacion en menos de 115 MiB con la variante Q4_K_M, manteniendo una concordancia del 96 % con el modelo fp32 original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo transformer (familia NexteraBERTv2); detalles internos no disponibles |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | Japones (ja) e ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (contenedor ggml con pesos, hiperparametros, tokenizador y cabeza) |

## Arquitectura y entrenamiento

El modelo base es un encoder de clasificacion de secuencias (pipeline text-classification) perteneciente a la arquitectura NexteraBERTv2. La model card no detalla el numero de capas, dimensiones ocultas, cabezas de atencion ni el volumen de tokens de entrenamiento, por lo que esos datos deben consultarse en el repositorio del modelo base. El proceso de ajuste fino y la composicion del dataset tampoco se describen en la informacion disponible.

La innovacion tecnica destacable de esta ficha es el proceso de cuantizacion: solo se cuantizan las matrices bidimensionales de las capas lineales y la matriz de embeddings, mientras que las normalizaciones, kernels de convolucion, sesgos y tensores pequenos permanecen en float32. Los tipos K requieren filas multiplo de 256 pesos; en caso contrario se aplica el tipo uniforme mas cercano, siguiendo la regla de llama.cpp. La evaluacion de fidelidad se realizo descuantizando cada fichero y ejecutandolo en el mismo modelo PyTorch que los pesos originales, sobre 500 ejemplos de validacion.

## Capacidades

- Clasificacion de secuencias de texto (pipeline text-classification) en japones e ingles.
- Procesamiento de pares de frases, segun el ejemplo de uso (tokenizador con dos argumentos de oracion), lo que sugiere tareas de comparacion o similitud entre textos.
- Ejecucion en CPU o GPU con huella de memoria reducida gracias a las variantes cuantizadas de 4 a 8 bits.
- Carga autocontenida: cada fichero GGUF incorpora tokenizador y cabeza de clasificacion, sin necesidad de ficheros auxiliares.
- No se documentan capacidades de generacion de texto, tool calling, agentes, vision ni audio.

## Casos de uso

- Moderacion de contenido en japones e ingles: el modelo puede clasificar comentarios o publicaciones en categorias definidas por la cabeza de clasificacion, con un consumo de memoria inferior a 175 MiB en Q8_0, adecuado para servicios de moderacion de alto volumen.
- Analisis de sentimiento bilingue en reseñas de producto: al soportar ja y en en un mismo modelo, permite unificar pipelines de analisis de opiniones para mercados japones y anglosajon sin mantener dos clasificadores.
- Deteccion de pares de frases relacionadas: el ejemplo de uso con dos oraciones indica que puede emplearse para tareas de similitud o entailment entre frases, util en busqueda semantica ligera o deduplicacion de registros.
- Clasificacion de tickets de soporte en entornos sin GPU: la variante Q4_K_M (112,4 MiB) puede ejecutarse en servidores CPU modestos o incluso en dispositivos embebidos, clasificando incidencias por categoria o prioridad.
- Etiquetado de corpus para investigacion NLP: con la variante F32 o F16 y una concordancia del 100 % con el modelo original, se puede usar para generar etiquetas de entrenamiento o evaluar modelos mayores en japones e ingles.
- Filtrado previo en pipelines de datos: clasificar documentos web o registros de un dataset antes de alimentar un LLM, descartando contenido irrelevante con un coste computacional minimo.
- Despliegue en entornos con restricciones de licencia: la licencia MIT permite integrar el modelo en productos comerciales sin obligaciones de atribucion mas alla de incluir el aviso de copyright.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de la cuantizacion frente al modelo fp32, evaluadas sobre 500 ejemplos de validacion (posiciones enmascaradas para un encoder). La columna de concordancia esta multiplicada por 100.

| Tipo de fichero | Concordancia con fp32 | Coseno con fp32 | Tamano |
|---|---:|---:|---:|
| PyTorch fp32 | - | - | - |
| F32 | 100,00 | 1,0000 | 633,5 MiB |
| F16 | 100,00 | 1,0000 | 320,8 MiB |
| Q8_0 | 99,60 | 0,9999 | 174,2 MiB |
| Q6_K | 99,20 | 0,9994 | 142,5 MiB |
| Q5_K_M | 98,20 | 0,9964 | 127,0 MiB |
| Q4_K_M | 96,00 | 0,9894 | 112,4 MiB |

No se han publicado resultados de benchmarks de tareas (MMLU, GLUE, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 112,4 MiB (Q4_K_M) y 633,5 MiB (F32) para los pesos; el modelo descuantiza a PyTorch, por lo que el pico de memoria sera mayor que el tamano del fichero.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente; no se requiere hardware de gama alta.
- Cabe en GPU de consumo: si, en cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: la carga se realiza mediante `python/nexterabert_v2_gguf.py` del repositorio NexteraBERTv2.cpp, que descuantiza los pesos al modelo PyTorch. No es compatible con `llama-server` ni `llama-embedding`, ya que llama.cpp no reconoce esta arquitectura.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas del modelo base que permitan una comparativa cuantitativa fiable con alternativas como BERT multilingual o modelos de clasificacion bilingues ja/en. La informacion disponible no incluye parametros totales, contexto ni puntuaciones de tareas.

| Modelo | Parametros | Contexto | Licencia | Formato GGUF |
|---|---|---|---|---|
| NexteraBERTv2-JaEn-base-kurte-gguf | No disponible | No disponible | MIT | Si (via NexteraBERTv2.cpp) |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Los ficheros GGUF no cargan en llama.cpp (`llama-server`, `llama-embedding`); requieren el script de carga especifico de NexteraBERTv2.cpp, lo que limita la portabilidad frente a otros GGUF.
- La carga implica descuantizar a PyTorch, por lo que el ahorro de memoria en ejecucion es menor que el tamano del fichero sugiere.
- La variante Q4_K_M pierde un 4 % de concordancia con el modelo fp32; en tareas sensibles a la calibracion de probabilidades conviene usar Q8_0 o superior.
- Solo se soportan japones e ingles; no hay datos sobre el comportamiento en otros idiomas.
- No se documentan sesgos conocidos, riesgo de alucinacion (es un modelo de clasificacion, no generativo) ni limitaciones de contexto, al no estar disponibles esos datos.
- La licencia MIT permite uso comercial sin restricciones, pero se recomienda verificar la licencia y condiciones del modelo base RikkaBotan/NexteraBERTv2-JaEn-base-kurte.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-base-kurte-gguf
- Modelo base: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-base-kurte
- Repositorio NexteraBERTv2.cpp: https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- Twitter del autor: https://twitter.com/peony__snow
