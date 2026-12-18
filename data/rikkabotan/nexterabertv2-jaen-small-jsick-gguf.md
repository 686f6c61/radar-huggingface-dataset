# RikkaBotan/NexteraBERTv2-JaEn-small-jsick-gguf

## Resumen

NexteraBERTv2-JaEn-small-jsick-gguf es la version cuantizada en formato GGUF del modelo de clasificacion de secuencias RikkaBotan/NexteraBERTv2-JaEn-small-jsick, desarrollado por el investigador independiente japones RikkaBotan. El modelo base es un encoder afinado para tareas de clasificacion de texto en japones e ingles, y esta variante empaqueta los pesos en el contenedor GGUF con cuantizacion de tipo ggml (la misma familia que usa llama.cpp) generada mediante la herramienta propia NexteraBERTv2.cpp.

El interes de esta ficha radica en que demuestra un flujo de cuantizacion para encoders BERT-like fuera del ecosistema llama.cpp: los ficheros son autocontenidos (pesos, hiperparametros, tokenizador y cabeza de clasificacion) pero no cargan en `llama-server` ni `llama-embedding`, sino a traves del script `python/nexterabert_v2_gguf.py` del repositorio NexteraBERTv2.cpp, que desquantiza los pesos a un modelo PyTorch. El repositorio ocupa 0,8 GB e incluye seis variantes de precision desde F32 (333,4 MiB) hasta Q4_K_M (59,5 MiB).

La relevancia practica es acotada pero concreta: permite desplegar un clasificador japones-ingles en entornos con poca memoria (por debajo de 100 MiB en Q8_0) manteniendo una concordancia con el modelo fp32 superior al 99 % en las variantes de 4 y 5 bits. La licencia es CC BY-SA 4.0, lo que impone obligaciones de atribucion y share-alike en usos derivados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo BERT (NexteraBERTv2), con cabeza de clasificacion de secuencias |
| Parametros totales | no disponible (el modelo base se denomina "small"; el fichero F32 pesa 333,4 MiB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | japones (ja) e ingles (en) |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | GGUF (contenedor ggml; pesos, hiperparametros, tokenizador y cabeza incluidos) |

Tamano de cada fichero:

| Fichero | Tipo | Pesos | Tamano |
|---|---|---|---:|
| `NexteraBERTv2-JaEn-small-jsick-F32.gguf` | F32 | sin cuantizar | 333,4 MiB |
| `NexteraBERTv2-JaEn-small-jsick-F16.gguf` | F16 | media precision | 170,3 MiB |
| `NexteraBERTv2-JaEn-small-jsick-Q8_0.gguf` | Q8_0 | 8 bits | 93,8 MiB |
| `NexteraBERTv2-JaEn-small-jsick-Q6_K.gguf` | Q6_K | 6 bits | 76,5 MiB |
| `NexteraBERTv2-JaEn-small-jsick-Q5_K_M.gguf` | Q5_K_M | 5 bits, proyecciones de salida a 6 bits | 67,8 MiB |
| `NexteraBERTv2-JaEn-small-jsick-Q4_K_M.gguf` | Q4_K_M | 4 bits, proyecciones de salida a 6 bits | 59,5 MiB |

## Arquitectura y entrenamiento

El modelo base es un encoder de la familia NexteraBERTv2 afinado para clasificacion de secuencias (probablemente sobre el dataset JSICK, dado el sufijo `jsick` del nombre, aunque la model card no lo detalla). La model card de esta variante cuantizada no describe la arquitectura interna, el numero de capas, la dimension del modelo ni el regimen de entrenamiento (tokens, composicion del dataset, RLHF/DPO); toda esa informacion corresponde al modelo base RikkaBotan/NexteraBERTv2-JaEn-small-jsick y no se reproduce aqui.

La innovacion tecnica de esta publicacion es el pipeline de cuantizacion: solo se cuantizan las matrices bidimensionales de las capas lineales y la matriz de embeddings; las normas, kernels de convolucion, biases y tensores pequenos se mantienen en float de 32 bits. Las cuantizaciones de tipo K requieren filas con un numero de pesos multiplo de 256; las filas que no cumplen esa condicion usan el tipo uniforme mas cercano, siguiendo la regla de llama.cpp. Cada fichero GGUF es autocontenido y se carga desquantizando a PyTorch mediante `python/nexterabert_v2_gguf.py` de NexteraBERTv2.cpp, no mediante llama.cpp.

## Capacidades

- Clasificacion de texto (pipeline `text-classification`) sobre pares de frases o frases sueltas, segun la firma de uso de la model card (`tokenizer("first sentence", "second sentence (or omit)")`).
- Soporte bilingue japones-ingles en la misma sesion de inferencia.
- Inferencia por lotes mediante PyTorch tras la desquantizacion.
- No es un modelo generativo: no produce texto, no hace razonamiento multi-paso, no soporta tool calling ni agentes.
- No dispone de modo de razonamiento ni etiquetas think.
- No soporta vision, audio ni multimodalidad.
- La cabeza de clasificacion va incluida en el propio fichero GGUF, lo que evita tener que reanadirla tras cargar los pesos.

## Casos de uso

- Clasificacion de similitud semantica entre pares de frases en japones e ingles: el modelo se invoca con dos frases y devuelve logits de clasificacion; es el uso natural dado el sufijo `jsick` y la firma de ejemplo de la model card.
- Filtrado de contenido en foros o comentarios bilingues: con Q8_0 (93,8 MiB) se puede ejecutar en CPU o en GPU de gama baja para etiquetar comentarios en japones e ingles en tiempo casi real.
- Deteccion de duplicados o near-duplicates en catalogos bilingues: se comparan titulos o descripciones por pares y se decide si son equivalentes, aprovechando que el modelo maneja ambos idiomas sin cambiar de instancia.
- Moderacion de resenas de producto: clasificacion binaria o multiclase de resenas japonesas e inglesas con un coste de memoria inferior a 100 MiB en Q8_0.
- Enrutado de tickets de soporte: clasificar la categoria de un ticket a partir de su texto en japones o ingles antes de derivarlo al equipo correspondiente.
- Clasificacion de intenciones en asistentes conversacionales: usar el encoder como componente de un pipeline mayor (por ejemplo, un LLM generativo que delega la etiqueta de intencion en este clasificador ligero).
- Evaluacion de calidad de traducciones: comparar frase original y traduccion con el modelo para detectar desviaciones semanticas en pares ja-en.
- Prototipado en entornos sin GPU: la variante Q4_K_M (59,5 MiB) permite cargar el modelo en portatiles o contenedores con poca RAM para experimentar con clasificacion bilingue.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar (MMLU, GLUE, JGLUE, etc.). Lo unico que reporta es la concordancia de cada fichero cuantizado frente al modelo fp32, evaluada sobre 500 ejemplos de validacion con posiciones enmascaradas para un encoder. Las puntuaciones distintas del coseno estan multiplicadas por 100.

| Tipo de fichero | Concordancia con fp32 | Coseno con fp32 |
|---|---:|---:|
| PyTorch fp32 | - | - |
| F32 | 100,00 | 1,0000 |
| F16 | 100,00 | 1,0000 |
| Q8_0 | 100,00 | 1,0000 |
| Q6_K | 100,00 | 0,9999 |
| Q5_K_M | 99,80 | 0,9998 |
| Q4_K_M | 99,40 | 0,9994 |

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: entre 60 MiB (Q4_K_M) y 334 MiB (F32) solo para los pesos; hay que sumar el overhead de PyTorch y del proceso de desquantizacion, que carga el modelo en precision completa en memoria.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente; el modelo cabe holgadamente en RTX 3060, RTX 4090, A100, H100 y similares. En la practica la GPU no es el cuello de botella.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer de los ultimos diez anos, e incluso en CPU.
- Opciones de despliegue: no es compatible con vLLM, llama.cpp (`llama-server`, `llama-embedding`), Ollama ni TGI, porque esas herramientas no reconocen la arquitectura NexteraBERTv2. El unico camino documentado es el script `python/nexterabert_v2_gguf.py` del repositorio NexteraBERTv2.cpp, que desquantiza a PyTorch.
- Latencia y throughput estimados: no disponibles. Al ser un encoder pequeno, se espera una latencia muy baja por lote en CPU moderna, pero la model card no aporta mediciones.

## Comparativa con modelos similares

No hay datos de benchmarks del modelo en la informacion proporcionada, por lo que la comparativa se limita a caracteristicas estructurales frente a alternativas plausibles de la misma categoria (encoders de clasificacion bilingues ja-en de tamano pequeno).

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| NexteraBERTv2-JaEn-small-jsick-gguf | no disponible (small) | no disponible | ja, en | cc-by-sa-4.0 | GGUF (6 variantes) |
| RikkaBotan/NexteraBERTv2-JaEn-small-jsick (base) | no disponible (small) | no disponible | ja, en | cc-by-sa-4.0 | safetensors/PyTorch (no confirmado) |
| Encoders BERT-base multilingues (p. ej. bert-base-multilingual-cased) | 110 M aprox. | 512 tokens tipicos | multilingue | Apache 2.0 en la mayoria | safetensors, GGUF via terceros |

La comparativa con modelos concretos de terceros no puede cerrarse con datos de la informacion disponible: no se han publicado cifras de rendimiento del modelo en esta ficha.

## Limitaciones y advertencias

- Solo cubre japones e ingles; cualquier otro idioma queda fuera de su ambito declarado.
- Es un encoder de clasificacion, no un modelo generativo: no debe usarse para generar texto, razonar ni mantener conversaciones.
- La cuantizacion introduce una perdida medible: Q4_K_M baja al 99,40 % de concordancia con fp32 y Q5_K_M al 99,80 %; para tareas sensibles conviene usar Q6_K, Q8_0 o F16.
- Los ficheros GGUF no son interoperables con llama.cpp, vLLM, Ollama ni TGI; el unico loader documentado es el script de NexteraBERTv2.cpp, lo que limita las opciones de despliegue en produccion.
- La licencia CC BY-SA 4.0 obliga a atribucion y a compartir bajo la misma licencia cualquier obra derivada; conviene revisar implicaciones antes de uso comercial.
- No se documentan sesgos conocidos, riesgos de alucinacion (no aplica en un encoder de clasificacion) ni limitaciones de contexto, pero tampoco se aportan evaluaciones de robustez o sesgo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no existe validacion comunitaria del artefacto.
- La fecha de creacion del repositorio (2026-12-18) es posterior a la fecha actual; conviene verificar la integridad y procedencia de los ficheros antes de usarlos en produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-small-jsick-gguf
- Modelo base: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-small-jsick
- Repositorio de la herramienta de cuantizacion: https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- Perfil del autor en X (Twitter): https://twitter.com/peony__snow
- Logo del autor: https://huggingface.co/RikkaBotan/NexteraBERT-Mezzoforte-220M-en/resolve/main/assets/RikkaBotan_Logo.png
