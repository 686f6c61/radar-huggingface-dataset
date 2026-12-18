# RikkaBotan/NexteraBERTv2-JaEn-tiny-jcola-gguf

## Resumen

NexteraBERTv2-JaEn-tiny-jcola-gguf es la version cuantizada en formato GGUF del modelo de clasificacion de secuencias RikkaBotan/NexteraBERTv2-JaEn-tiny-jcola, desarrollado por el investigador independiente japones RikkaBotan. Se trata de un encoder de arquitectura NexteraBERTv2 (familia derivada de BERT) afinado para tareas de clasificacion de texto en japones e ingles, empaquetado con pesos, hiperparametros, tokenizer y cabeza de clasificacion en un unico fichero autocontenido.

El modelo es relevante porque demuestra un flujo de cuantizacion para encoders que no son compatibles con llama.cpp: los ficheros usan el contenedor GGUF y los formatos de cuantizacion de ggml, pero se cargan mediante la libreria propia NexteraBERTv2.cpp, que descomprime los pesos a PyTorch. El repositorio ocupa 0,5 GB e incluye seis variantes que van desde F32 sin cuantizar (204,6 MiB) hasta Q4_K_M (43,1 MiB), con una perdida de acuerdo frente al modelo fp32 de solo el 2 % en el caso mas agresivo.

Al tratarse de un modelo de clasificacion (no generativo), su utilidad se centra en tareas discriminativas como deteccion de similitud, clasificacion de pares de frases o etiquetado, con soporte bilingue japones-ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NexteraBERTv2 (encoder tipo BERT) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | japones (ja), ingles (en) |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | GGUF (contenedor ggml, carga mediante NexteraBERTv2.cpp) |

## Arquitectura y entrenamiento

El modelo base es RikkaBotan/NexteraBERTv2-JaEn-tiny-jcola, un encoder de la familia NexteraBERTv2 afinado para clasificacion de secuencias (pipeline `text-classification`). La model card no detalla el numero de capas, dimensiones ocultas, numero de cabezas ni el volumen o composicion del dataset de entrenamiento, por lo que estos datos se consideran no disponibles.

La innovacion tecnica destacable de esta publicacion es el proceso de cuantizacion: solo se cuantizan los pesos bidimensionales de las capas lineales y la matriz de embeddings, mientras que las normas, kernels de convolucion, sesgos y tensores pequenos permanecen en float32. Las cuantizaciones de tipo K requieren filas multiplo de 256 pesos; en caso contrario se aplica la regla de llama.cpp de usar el tipo uniforme mas cercano. Cada fichero GGUF es autocontenido e incluye pesos, hiperparametros, tokenizer y cabeza del modelo. La carga se realiza con `python/nexterabert_v2_gguf.py` de NexteraBERTv2.cpp, que descomprime los pesos al modelo PyTorch original.

## Capacidades

- Clasificacion de secuencias de texto (pipeline `text-classification`).
- Procesamiento de pares de frases (entrada de dos sentencias, como en tareas de similitud semantica o NLI), segun el ejemplo de uso de la model card.
- Soporte bilingue japones e ingles.
- Inferencia con pesos cuantizados en el mismo modelo PyTorch que los pesos originales, con fidelidad medida frente a fp32.
- No es un modelo generativo: no produce texto libre, no soporta tool calling ni razonamiento multi-paso.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Clasificacion de pares de frases japones-ingles: el modelo acepta dos sentencias y devuelve logits, adecuado para deteccion de similitud o implicacion en sistemas de busqueda bilingue.
- Filtrado de contenido en plataformas con usuarios japoneses e ingleses: al ser un encoder ligero (43-60 MiB en cuantizacion), puede desplegarse en CPU para clasificar comentarios o mensajes en tiempo real.
- Enrutamiento de tickets de soporte: clasificacion de consultas entrantes por categoria en un pipeline de atencion al cliente con mezcla de idiomas ja/en.
- Moderacion de foros o chats: etiquetado de mensajes con un coste computacional minimo gracias a las variantes Q4_K_M y Q5_K_M.
- Analisis de sentimiento en resenas de producto: clasificacion de opiniones en japones e ingles con un modelo de menos de 60 MiB desplegable en entornos con recursos limitados.
- Investigacion en NLP japones: punto de partida cuantizado para experimentar con la arquitectura NexteraBERTv2 y el formato GGUF propio sin necesidad de GPU dedicada.

## Benchmarks y rendimiento

La model card proporciona unicamente metricas de fidelidad de la cuantizacion frente al modelo fp32 (500 ejemplos de validacion, posiciones enmascaradas para un encoder; los valores distintos del coseno se multiplican por 100):

| Tipo de fichero | Acuerdo con fp32 | Coseno con fp32 |
|---|---:|---:|
| F32 | 100.00 | 1.0000 |
| F16 | 100.00 | 1.0000 |
| Q8_0 | 99.60 | 0.9999 |
| Q6_K | 99.60 | 0.9999 |
| Q5_K_M | 98.40 | 0.9917 |
| Q4_K_M | 98.00 | 0.9919 |

No se han publicado resultados de benchmarks estandar (MMLU, GLUE, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 0,5 GB en cualquier variante; Q4_K_M ocupa 43,1 MiB de pesos y F32 204,6 MiB.
- GPU recomendadas: cualquier GPU consumer es suficiente; el modelo cabe holgadamente en CPU y en GPUs integradas.
- Cabe en consumer GPU: si, en practicamente cualquier GPU moderna (RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: no es compatible con llama.cpp (`llama-server`, `llama-embedding`) ni, por extension, con Ollama o vLLM mediante los formatos GGUF habituales; la carga se realiza con `python/nexterabert_v2_gguf.py` de NexteraBERTv2.cpp, que descomprime a PyTorch.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NexteraBERTv2-JaEn-tiny-jcola-gguf | no disponible | no disponible | Acuerdo con fp32 del 98-100 % segun cuantizacion | cc-by-sa-4.0 | GGUF via NexteraBERTv2.cpp |
| NexteraBERTv2-JaEn-tiny-jcola (base) | no disponible | no disponible | Modelo de referencia fp32 | cc-by-sa-4.0 | Hugging Face |
| Otros encoders ja/en (p. ej. familia BERT multilingual) | no disponible | no disponible | no disponible | variable | Hugging Face |

No se dispone de datos suficientes en la informacion proporcionada para una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la model card; al ser un encoder afinado, hereda los sesgos de su dataset de entrenamiento, no documentado.
- Riesgo de alucinacion: no aplica en sentido generativo, pero la clasificacion puede ser erronea en dominios fuera de la distribucion de entrenamiento.
- Limitaciones de contexto o idioma: solo japones e ingles; la longitud de contexto no esta documentada.
- Restricciones de licencia: cc-by-sa-4.0, que exige atribucion y compartir igual; puede ser restrictiva para uso comercial propietario.
- Caveat importante para produccion: los ficheros GGUF no cargan en llama.cpp ni en herramientas compatibles estandar; requieren la libreria NexteraBERTv2.cpp, lo que limita la integracion en stacks de despliegue habituales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica un modelo muy reciente y sin validacion comunitaria.
- No se documentan hiperparametros, tamano de parametros ni datos de entrenamiento, lo que dificulta evaluar su idoneidad frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-tiny-jcola-gguf
- Modelo base: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-tiny-jcola
- Repositorio NexteraBERTv2.cpp: https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- Twitter del autor: https://twitter.com/peony__snow
