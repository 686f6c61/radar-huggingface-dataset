# RikkaBotan/NexteraBERTv2-JaEn-base-jcomqa-gguf

## Resumen

NexteraBERTv2-JaEn-base-jcomqa-gguf es la version cuantizada en formato GGUF del modelo RikkaBotan/NexteraBERTv2-JaEn-base-jcomqa, un encoder basado en la arquitectura NexteraBERTv2 afinado para tareas de clasificacion de texto y seleccion multiple en japones e ingles. Lo publica RikkaBotan, un investigador independiente japones especializado en PLN, y resuelve el problema de ejecutar un modelo de clasificacion en entornos con recursos limitados mediante ficheros GGUF autocontenidos que incluyen pesos, hiperparametros, tokenizador y cabeza de clasificacion.

El modelo base tiene aproximadamente 110 millones de parametros (se deduce de los 633,5 MiB del fichero F32), es un encoder de tipo transformer y esta orientado a clasificacion de texto, no a generacion. Su relevancia actual es acotada: se trata de un modelo de nicho con cero descargas y cero likes en el momento de la consulta, y sus ficheros GGUF no son compatibles con llama.cpp, sino con el runtime propio NexteraBERTv2.cpp.

La cuantizacion permite reducir el modelo desde 633,5 MiB en F32 hasta 112,4 MiB en Q4_K_M manteniendo una concordancia del 99,00 % con el modelo fp32 en 500 ejemplos de validacion, lo que lo hace viable en CPU y en GPU de gama baja para tareas de inferencia de clasificacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (NexteraBERTv2) |
| Parametros totales | No disponible de forma explicita; aproximadamente 110 M (inferido del tamano F32 de 633,5 MiB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | Japones (ja) e ingles (en) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | GGUF (contenedor ggml) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de tipo BERT, segun la etiqueta `nexterabert_v2` y la clasificacion `encoder` de la model card. La tarea declarada en el pipeline es `text-classification`, y el nombre `jcomqa` sugiere un ajuste fino sobre un conjunto de seleccion multiple de comprension lectora en japones, aunque la model card no detalla el dataset, el numero de tokens de entrenamiento ni si hubo fases de RLHF o DPO. No se dispone de informacion sobre innovaciones tecnicas del entrenamiento.

La cuantizacion se realizo con la herramienta NexteraBERTv2.cpp. Solo se cuantizan las matrices bidimensionales de las capas lineales y la matriz de embeddings; las normas, los kernels de convolucion, los sesgos y los tensores pequenos permanecen en float de 32 bits. Los tipos K requieren filas con un numero de pesos multiplo de 256; las filas que no cumplen esa condicion usan el tipo uniforme mas cercano, siguiendo la regla de llama.cpp. Cada fichero GGUF es autocontenido: incluye pesos, hiperparametros, tokenizador y cabeza del modelo.

## Capacidades

- Clasificacion de texto y seleccion multiple en japones e ingles (pipeline `text-classification`).
- Procesamiento de pares de frases (el ejemplo de uso pasa dos frases al tokenizador) y de frases individuales.
- Inferencia de logits sobre posiciones enmascaradas, propio de encoders tipo BERT.
- Cuantizacion con perdida controlada: Q4_K_M mantiene un 99,00 % de concordancia con fp32.
- No soporta generacion de texto, tool calling, agentes, vision, audio ni modo de razonamiento; es un encoder de clasificacion.

## Casos de uso

- Clasificacion de preguntas de examen o comprension lectora en japones: el modelo devuelve logits sobre las opciones candidatas, lo que permite seleccionar la respuesta correcta en un sistema de evaluacion automatica.
- Moderacion y filtrado de contenido en japones e ingles: al ser un encoder ligero (112,4 MiB en Q4_K_M), puede desplegarse en CPU para clasificar comentarios o resenas en tiempo real.
- Enrutamiento de consultas en un chatbot bilingue ja/en: usar los logits de clasificacion para decidir la intencion del usuario antes de pasar la peticion a un modelo generativo mayor.
- Analisis de similitud entre pares de frases: el tokenizador admite dos frases, lo que permite tareas de comparacion o verificacion de pares en pipelines de deduplicacion.
- Prototipado e investigacion en PLN: el runtime NexteraBERTv2.cpp dequantiza los pesos a PyTorch, lo que facilita experimentar con el modelo en entornos con poca VRAM.
- Despliegue en dispositivos con recursos limitados: los ficheros de 112-174 MiB caben en memoria de CPU y en GPU integradas para clasificacion por lotes.

## Benchmarks y rendimiento

La model card publica unicamente la precision de la cuantizacion frente al modelo fp32 (500 ejemplos de validacion, posiciones enmascaradas para un encoder; las puntuaciones distintas del coseno se multiplican por 100):

| Tipo de fichero | Concordancia con fp32 | Coseno con fp32 |
|---|---:|---:|
| PyTorch fp32 | - | - |
| F32 | 100,00 | 1,0000 |
| F16 | 100,00 | 1,0000 |
| Q8_0 | 99,80 | 0,9999 |
| Q6_K | 99,60 | 0,9998 |
| Q5_K_M | 99,40 | 0,9988 |
| Q4_K_M | 99,00 | 0,9978 |

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: entre 112,4 MiB (Q4_K_M) y 633,5 MiB (F32) solo para los pesos; anadir memoria para activaciones y el runtime PyTorch tras la dequantizacion.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; el modelo cabe en GPU de gama baja y en GPU integradas.
- Cabe en consumer GPU: si, en practicamente cualquier GPU moderna (RTX 4090, RTX 3060, GTX 1650, etc.), asi como en CPU.
- Opciones de despliegue: el runtime propio `python/nexterabert_v2_gguf.py` de NexteraBERTv2.cpp, que dequantiza a PyTorch. No es compatible con llama.cpp, `llama-server` ni `llama-embedding`, que no reconocen esta arquitectura.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible: la informacion proporcionada no incluye modelos comparables de la misma categoria con datos verificables. Como referencia estructural, el modelo es un encoder BERT de aproximadamente 110 M de parametros con soporte ja/en y licencia CC-BY-SA-4.0, pero no se dispone de cifras de rendimiento de alternativas para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Compatibilidad restringida: los ficheros GGUF no cargan en llama.cpp ni en sus servidores; requieren el runtime NexteraBERTv2.cpp, lo que limita las opciones de despliegue estandar.
- Modelo de nicho: cero descargas y cero likes en el momento de la consulta; no hay evidencia comunitaria de uso en produccion.
- Riesgo de alucinacion: no aplica de forma directa al ser un clasificador, pero los logits pueden ser poco fiables fuera de la distribucion de entrenamiento.
- Idiomas limitados a japones e ingles; no hay soporte declarado para castellano.
- Licencia CC-BY-SA-4.0: permite uso comercial, pero exige atribucion y compartir derivados bajo la misma licencia (copyleft), lo que puede condicionar la integracion en productos propietarios.
- No se documentan sesgos conocidos, longitud de contexto ni datos de entrenamiento, lo que dificulta evaluar su robustez en produccion.
- La concordancia del 99,00 % en Q4_K_M se midio en 500 ejemplos de validacion; el comportamiento en dominios distintos no esta verificado.

## Enlaces

- Hugging Face: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-base-jcomqa-gguf
- Modelo base: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-base-jcomqa
- Repositorio NexteraBERTv2.cpp: https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- X (Twitter) del autor: https://twitter.com/peony__snow
