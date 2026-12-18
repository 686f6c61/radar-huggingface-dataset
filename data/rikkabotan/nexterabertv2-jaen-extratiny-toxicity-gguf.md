# RikkaBotan/NexteraBERTv2-JaEn-extratiny-toxicity-gguf

## Resumen

NexteraBERTv2-JaEn-extratiny-toxicity-gguf es la version cuantizada en formato GGUF del modelo RikkaBotan/NexteraBERTv2-JaEn-extratiny-toxicity, un encoder de tipo BERT v2 afinado para clasificacion de secuencias (text-classification) en japones e ingles, orientado a la deteccion de toxicidad. Lo desarrolla RikkaBotan, un investigador independiente japones, y se publica bajo licencia MIT.

El modelo es de tamano "extratiny" (el repositorio completo ocupa 0,3 GB y el fichero F32 pesa 126 MiB, lo que situa el modelo en el orden de decenas de millones de parametros), lo que lo hace apto para inferencia en CPU y en GPU de consumo. Su relevancia practica reside en que ofrece una alternativa ligera y cuantizada para moderacion de contenido bilingue ja/en, con ficheros autocontenidos que incluyen pesos, hiperparametros, tokenizador y cabeza de clasificacion.

Es importante senalar que estos ficheros GGUF no son compatibles con llama.cpp: usan el contenedor GGUF y los formatos de cuantizacion de ggml, pero la arquitectura NexteraBERTv2 solo se carga mediante el script `python/nexterabert_v2_gguf.py` del proyecto NexteraBERTv2.cpp, que descomprime los pesos al modelo PyTorch original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo BERT (NexteraBERTv2), sequence-classification |
| Parametros totales | No disponible (tamano "extratiny"; F32 = 126,0 MiB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | Japones (ja), ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (contenedor GGUF + cuantizacion ggml) |

## Arquitectura y entrenamiento

El modelo base es un encoder de la familia NexteraBERTv2 con cabeza de clasificacion de secuencias, afinado sobre la variante extratiny para la tarea de toxicidad en japones e ingles. La model card no detalla el numero exacto de capas, dimensiones ocultas, cabezas de atencion ni el numero de tokens de entrenamiento; tampoco indica si se emplearon tecnicas de ajuste como RLHF o DPO, por lo que estos datos deben considerarse no disponibles.

La innovacion tecnica de esta publicacion es el proceso de cuantizacion: solo se cuantizan los pesos bidimensionales de las capas lineales y la matriz de embeddings, mientras que las normas, los kernels de convolucion, los sesgos y el resto de tensores pequenos permanecen en float de 32 bits. Los tipos K requieren filas con un numero de pesos multiplo de 256; las filas que no cumplen esa condicion usan el tipo uniforme mas cercano, siguiendo la regla de llama.cpp. La model card reporta una concordancia del 100,00 % con el modelo fp32 en 500 ejemplos de validacion para todas las variantes (F32, F16, Q8_0, Q6_K, Q5_K_M y Q4_K_M), con cosenos de 1,0000 hasta Q6_K y de 0,9999 (Q5_K_M) y 0,9997 (Q4_K_M).

## Capacidades

- Clasificacion de texto (text-classification) sobre pares de frases o frases individuales, con salida de logits por clase.
- Deteccion de toxicidad en contenido en japones e ingles.
- Soporte bilingue ja/en.
- Encoder de representaciones contextuales utilizable para tareas de clasificacion derivadas.
- No dispone de generacion de texto, razonamiento generativo, codigo, matematicas ni vision.
- No soporta tool calling ni function calling.
- No esta disenado para agentes ni razonamiento multi-paso.
- No incluye modo de pensamiento ni capacidades de audio.

## Casos de uso

- Moderacion de comentarios en plataformas bilingues ja/en: el modelo clasifica cada mensaje y devuelve logits de toxicidad, lo que permite aplicar umbrales configurables en un pipeline de moderacion previo a la publicacion.
- Filtrado de resenas de usuario en comercio electronico: al ser un encoder extratiny, puede ejecutarse en CPU por peticion y descartar resenas toxicas antes de almacenarlas o mostrarlas.
- Clasificacion por lotes de corpus para investigacion: su bajo coste computacional permite procesar grandes volumenes de texto en japones e ingles para construir datasets etiquetados o analizar tendencias de toxicidad.
- Pre-filtrado en sistemas de atencion al cliente: se integra como primera capa que descarta mensajes abusivos antes de pasarlos a un modelo generativo o a un agente humano.
- Servicio de API ligero de moderacion: los ficheros Q4_K_M (24,4 MiB) y Q5_K_M (27,8 MiB) permiten desplegar el clasificador en contenedores pequenos o en entornos sin GPU.
- Evaluacion comparativa de cuantizaciones: al ofrecer seis variantes con metricas de concordancia frente a fp32, sirve para medir el impacto real de la cuantizacion en una tarea de clasificacion concreta.
- Deteccion de toxicidad en foros y chats de comunidades japonesas: el soporte nativo de japones evita depender de modelos multilingues genericos de mayor tamano.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.). Solo se reportan metricas de fidelidad de la cuantizacion frente al modelo fp32 original:

| Fichero | Tipo | Concordancia con fp32 (%) | Coseno con fp32 |
|---|---|---:|---:|
| F32 | F32 | 100,00 | 1,0000 |
| F16 | F16 | 100,00 | 1,0000 |
| Q8_0 | Q8_0 | 100,00 | 1,0000 |
| Q6_K | Q6_K | 100,00 | 1,0000 |
| Q5_K_M | Q5_K_M | 100,00 | 0,9999 |
| Q4_K_M | Q4_K_M | 100,00 | 0,9997 |

Las metricas se calcularon descomprimiendo cada fichero y ejecutandolo en el mismo modelo PyTorch que los pesos originales, sobre 500 ejemplos de validacion (posiciones enmascaradas para un encoder). No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el fichero Q4_K_M ocupa 24,4 MiB y el F32 126,0 MiB; el modelo cabe holgadamente en cualquier GPU de consumo y tambien en CPU.
- GPU recomendadas: cualquier GPU consumer (por ejemplo, RTX 3060, RTX 4090) es mas que suficiente; tambien funciona en CPU sin requisitos especiales.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer y en CPU.
- Opciones de despliegue: no es compatible con `llama-server` ni `llama-embedding` de llama.cpp, porque llama.cpp no reconoce esta arquitectura. La carga se realiza mediante `python/nexterabert_v2_gguf.py` del proyecto NexteraBERTv2.cpp, que descomprime los pesos al modelo PyTorch.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo en benchmarks publicos, por lo que la comparativa se limita a caracteristicas estructurales frente a alternativas genericas de moderacion de toxicidad.

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| NexteraBERTv2-JaEn-extratiny-toxicity-gguf | No disponible (extratiny; F32 = 126 MiB) | No disponible | ja, en | MIT | GGUF |
| NexteraBERTv2-JaEn-extratiny-toxicity (base) | No disponible | No disponible | ja, en | MIT | safetensors (PyTorch) |
| Modelos de toxicidad tipo BERT multilingues | No disponible | No disponible | multi | variable | variable |

No se identifican en la informacion proporcionada modelos comparables concretos con datos verificables; la comparativa con alternativas queda como no disponible.

## Limitaciones y advertencias

- No es compatible con llama.cpp: los ficheros GGUF no cargan en `llama-server` ni `llama-embedding`; es obligatorio usar el script de NexteraBERTv2.cpp.
- Solo cubre japones e ingles; no hay soporte declarado para otros idiomas.
- Es un clasificador de toxicidad, no un modelo generativo: no debe usarse para generacion de texto ni tareas fuera de la clasificacion.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de falsos positivos y falsos negativos en la deteccion de toxicidad, agravado por la ausencia de benchmarks publicados.
- La model card no documenta sesgos conocidos ni composicion del dataset de entrenamiento, por lo que no se puede evaluar su comportamiento en dominios concretos.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones del modelo base y de los datos de entrenamiento, no detallados.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y se creo el 18 de diciembre de 2026; se trata de una publicacion muy reciente y sin validacion externa.
- El autor es un investigador independiente; no hay garantias de mantenimiento ni soporte.

## Enlaces

- Hugging Face: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-extratiny-toxicity-gguf
- Modelo base: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-extratiny-toxicity
- Repositorio NexteraBERTv2.cpp: https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- Twitter del autor: https://twitter.com/peony__snow
