# RikkaBotan/NexteraBERTv2-JaEn-base-jnli-gguf

## Resumen

NexteraBERTv2-JaEn-base-jnli-gguf es la version cuantizada en formato GGUF del modelo RikkaBotan/NexteraBERTv2-JaEn-base-jnli, un encoder basado en la arquitectura NexteraBERTv2 afinado para clasificacion de secuencias (text-classification) y, segun el nombre del checkpoint, orientado a tareas de inferencia de lenguaje natural (JNLI) en japones e ingles. Lo publica el investigador independiente RikkaBotan bajo licencia CC BY-SA 4.0.

El repositorio contiene seis ficheros GGUF autocontenidos (F32, F16, Q8_0, Q6_K, Q5_K_M y Q4_K_M) que incluyen pesos, hiperparametros, tokenizador y cabeza de clasificacion. La particularidad tecnica es que, aunque usan el contenedor GGUF y los formatos de cuantizacion de ggml, llama.cpp no reconoce esta arquitectura: los ficheros no cargan en `llama-server` ni en `llama-embedding`, sino a traves del script `python/nexterabert_v2_gguf.py` del proyecto NexteraBERTv2.cpp, que desecuantiza los pesos y los carga en el modelo PyTorch original.

Es relevante porque permite ejecutar un encoder de clasificacion bilingue ja/en en entornos con recursos muy limitados (desde 112,4 MiB en Q4_K_M) manteniendo una fidelidad practicamente identica al modelo fp32, con un 100 % de acuerdo en todas las cuantizaciones salvo Q4_K_M (98,80 %).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo BERT (NexteraBERTv2), modelo de clasificacion de secuencias |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | japones (ja), ingles (en) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | GGUF (contenedor ggml, cuantizacion tipo llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un encoder de la familia NexteraBERTv2, una variante de la arquitectura BERT orientada a tareas de clasificacion de secuencias. El checkpoint base, RikkaBotan/NexteraBERTv2-JaEn-base-jnli, es un modelo afinado sobre una base bilingue ja/en para JNLI (inferencia de lenguaje natural en japones, equivalente a MNLI/XNLI). La informacion disponible no detalla el numero de capas, dimensiones ocultas, cabezas de atencion ni el numero de tokens de entrenamiento ni la composicion del dataset.

La innovacion destacable de esta publicacion es el pipeline de cuantizacion implementado en NexteraBERTv2.cpp: solo se cuantizan los pesos bidimensionales de las capas lineales y la matriz de embeddings, mientras que las normas, los kernels de convolucion, los sesgos y los tensores pequenos permanecen en float32. Las cuantizaciones de tipo K requieren filas con un multiplo de 256 pesos; en caso contrario se aplica el tipo uniforme mas cercano, siguiendo la regla de llama.cpp. Cada fichero GGUF es autocontenido e incluye tokenizador, hiperparametros y cabeza de clasificacion, y se carga desecuantizando los pesos en el modelo PyTorch original.

## Capacidades

- Clasificacion de secuencias de texto (pipeline `text-classification`).
- Inferencia de lenguaje natural (JNLI) en japones e ingles, segun el nombre del checkpoint.
- Procesamiento de pares de frases (entrada de dos sentencias, como en NLI) o de una sola frase.
- Soporte bilingue ja/en.
- Inferencia en CPU o GPU con requisitos de memoria reducidos gracias a la cuantizacion (desde 112,4 MiB).
- No es un modelo generativo: no soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto libre.
- No dispone de modo de razonamiento (thinking), vision ni audio.

## Casos de uso

- Clasificacion de pares de frases en japones e ingles: el modelo recibe dos sentencias y devuelve logits de clasificacion, adecuado para tareas de inferencia textual (implicacion, contradiccion, neutralidad) en pipelines de procesamiento de lenguaje natural.
- Filtrado de contenido en entornos con pocos recursos: con el fichero Q4_K_M (112,4 MiB) se puede desplegar en una CPU modesta o en un dispositivo embebido para clasificar textos en japones o ingles sin necesidad de GPU.
- Moderacion y deteccion de relaciones semanticas: util para verificar si dos frases de un ticket o comentario son contradictorias o equivalentes, con una fidelidad del 98,80 % respecto al modelo fp32 en Q4_K_M.
- Investigacion academica en NLI japones: el modelo sirve como punto de partida reproducible para experimentos de inferencia de lenguaje natural en japones, con cuantizaciones que permiten ejecutar barridos de hiperparametros en hardware limitado.
- Servicios de busqueda y recuperacion: como clasificador de relevancia entre consulta y documento en corpus bilingues ja/en, integrándose en un pipeline de re-ranking.
- Prototipado rapido de clasificadores: al ser un encoder pequeno y cuantizado, permite iterar en local sobre tareas de clasificacion de texto antes de escalar a modelos mayores.
- Analisis de resenas y opiniones: clasificacion de pares de frases para detectar consistencia o contradiccion en resenas de producto en japones e ingles.

## Benchmarks y rendimiento

La model card publica una tabla de fidelidad de cada cuantizacion frente al modelo fp32 original, evaluada sobre 500 ejemplos de validacion (posiciones enmascaradas para un encoder). Las puntuaciones distintas del coseno estan multiplicadas por 100.

| Tipo de fichero | Acuerdo con fp32 | Coseno con fp32 |
|---|---:|---:|
| PyTorch fp32 | - | - |
| F32 | 100,00 | 1,0000 |
| F16 | 100,00 | 1,0000 |
| Q8_0 | 100,00 | 1,0000 |
| Q6_K | 100,00 | 0,9999 |
| Q5_K_M | 100,00 | 0,9998 |
| Q4_K_M | 98,80 | 0,9995 |

No se han publicado resultados de benchmarks estandar (MMLU, GLUE, JNLI accuracy, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 112,4 MiB (Q4_K_M) y 633,5 MiB (F32) solo para los pesos; el consumo real depende del runtime PyTorch y del tamano de lote.
- GPU recomendadas: cualquier GPU consumer (RTX 3060, RTX 4090, etc.) es sobrada; el modelo cabe incluso en GPU integradas o en CPU.
- Cabe en consumer GPU: si, en practicamente cualquier GPU con al menos 1 GB de memoria disponible, y tambien en CPU.
- Opciones de despliegue: no es compatible con vLLM, llama.cpp (`llama-server`, `llama-embedding`), Ollama ni TGI, porque estas herramientas no reconocen la arquitectura NexteraBERTv2. El unico runtime documentado es `python/nexterabert_v2_gguf.py` del proyecto NexteraBERTv2.cpp, que desecuantiza los pesos y los carga en PyTorch.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de modelos comparables en la informacion proporcionada para realizar una comparativa cuantitativa fiable.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NexteraBERTv2-JaEn-base-jnli-gguf | no disponible | no disponible | CC BY-SA 4.0 | GGUF en Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo generativo: solo produce logits de clasificacion; no debe usarse para generacion de texto, chat ni razonamiento.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero la clasificacion puede ser erronea en dominios fuera de la distribucion de entrenamiento; no se han publicado metricas de exactitud en JNLI.
- Limitaciones de contexto: la longitud maxima de contexto no esta documentada; los modelos BERT suelen estar limitados a 512 tokens, pero este dato no se confirma en la informacion disponible.
- Cobertura de idiomas limitada a japones e ingles; el rendimiento en otros idiomas no esta garantizado.
- Restricciones de licencia: CC BY-SA 4.0 exige atribucion y compartir bajo la misma licencia las obras derivadas; para uso comercial es necesario revisar las obligaciones de share-alike.
- Incompatibilidad con llama.cpp, Ollama, vLLM y TGI: los ficheros GGUF no cargan en estas herramientas; el despliegue requiere el runtime especifico NexteraBERTv2.cpp.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: proyecto muy reciente y sin validacion comunitaria publica.
- El modelo base es un checkpoint afinado para JNLI; su uso en otras tareas de clasificacion puede requerir reentrenamiento de la cabeza.

## Enlaces

- Repositorio GGUF: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-base-jnli-gguf
- Modelo base: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-base-jnli
- Proyecto NexteraBERTv2.cpp: https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- Perfil del autor en X (Twitter): https://twitter.com/peony__snow
- Logo del autor: https://huggingface.co/RikkaBotan/NexteraBERT-Mezzoforte-220M-en/resolve/main/assets/RikkaBotan_Logo.png
