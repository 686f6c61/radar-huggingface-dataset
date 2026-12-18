# RikkaBotan/NexteraBERTv2-JaEn-small-jsts-gguf

## Resumen

NexteraBERTv2-JaEn-small-jsts-gguf es la version cuantizada en formato GGUF de RikkaBotan/NexteraBERTv2-JaEn-small-jsts, un modelo encoder de la familia NexteraBERTv2 afinado para clasificacion de secuencias (pipeline text-classification) en japones e ingles. Lo publica RikkaBotan, investigador independiente japones, y la cuantizacion se ha generado con la herramienta propia NexteraBERTv2.cpp.

El paquete ofrece seis ficheros GGUF autocontenidos (pesos, hiperparametros, tokenizer y cabeza de clasificacion) que cubren desde F32 sin cuantizar (333,4 MiB) hasta Q4_K_M de 4 bits (59,5 MiB). La relevancia practica esta en que reduce el modelo a menos de 60 MiB con una perdida de calidad minima: el coeficiente de Spearman frente al modelo fp32 pasa de 88,60 a 88,58 en Q4_K_M, con una similitud coseno de 0,9995 sobre 500 ejemplos de validacion.

Es importante senalar que estos GGUF no son compatibles con llama.cpp: la arquitectura NexteraBERTv2 no esta registrada en esa libreria, por lo que los ficheros no cargan en `llama-server` ni en `llama-embedding`. La carga se realiza mediante el script `python/nexterabert_v2_gguf.py` del repositorio NexteraBERTv2.cpp, que descomprime los pesos a un modelo PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder NexteraBERTv2 con cabeza de clasificacion de secuencias |
| Parametros totales | no disponible (el fichero F32 ocupa 333,4 MiB, lo que sugiere del orden de 80-90 M de parametros, dato no confirmado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | japones (ja), ingles (en) |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | GGUF (contenedor ggml) |

## Arquitectura y entrenamiento

El modelo base es un encoder de la familia NexteraBERTv2, una arquitectura BERT-like propia del autor, afinada para clasificacion de secuencias (pipeline text-classification). La model card no detalla la configuracion interna (numero de capas, dimensiones ocultas, cabezas de atencion) ni el proceso de entrenamiento del modelo base: no se indica el numero de tokens de preentrenamiento, la composicion del dataset ni si se aplicaron tecnicas de ajuste como RLHF o DPO.

La innovacion tecnica de esta publicacion reside en la cuantizacion: solo se cuantizan los pesos bidimensionales de las capas lineales y la matriz de embeddings, mientras que las normas, los kernels de convolucion, los sesgos y demas tensores pequenos permanecen en float de 32 bits. Los tipos K exigen filas con un numero de pesos multiplo de 256; el resto de filas usa el tipo uniforme mas cercano, siguiendo la regla de llama.cpp. Cada fichero GGUF es autocontenido e incluye pesos, hiperparametros, tokenizer y cabeza del modelo.

## Capacidades

- Clasificacion de secuencias de texto en japones e ingles (pipeline text-classification).
- Procesamiento de pares de secuencias opcionales: el ejemplo de uso del tokenizer acepta dos frases ("first sentence", "second sentence (or omit)"), lo que permite tareas de comparacion o inferencia entre pares.
- Salida de logits por ejemplo, apta para tareas de clasificacion binaria o multiclase segun la cabeza afinada.
- Ejecucion como encoder enmascarado (masked positions) para validacion, segun la metodologia descrita en la model card.
- No se documentan capacidades de generacion de texto, tool calling, agentes, vision ni audio: es un encoder de clasificacion, no un modelo generativo.
- No se documenta un modo de razonamiento ni etiquetas think.

## Casos de uso

- Clasificacion de resenas o comentarios en japones e ingles: el modelo emite logits de clasificacion directamente; con los ficheros Q4_K_M (59,5 MiB) o Q5_K_M (67,8 MiB) puede desplegarse en entornos con memoria muy limitada manteniendo una correlacion de Spearman practicamente identica al modelo fp32 (88,58 frente a 88,60).
- Filtrado de contenido en pipelines de moderacion: al ser un encoder pequeno y bilingue ja/en, permite clasificar lotes de textos en CPU o GPU de gama baja antes de pasar a etapas mas costosas.
- Deteccion de similitud o relacion entre pares de frases: el tokenizer admite dos secuencias ("first sentence", "second sentence"), lo que encaja con tareas de natural language inference o comparacion de pares.
- Clasificacion en el edge o en dispositivos con poca memoria: el fichero Q4_K_M ocupa 59,5 MiB, viable en moviles, Raspberry Pi o contenedores con limites estrictos de RAM.
- Evaluacion academica y reproduccion de resultados: los ficheros F32 y F16 reproducen exactamente el comportamiento del modelo PyTorch fp32 (Spearman 88,61 y 88,60; coseno 1,0000), utiles como referencia en experimentos de cuantizacion.
- Integracion en pipelines PyTorch existentes: el script `load_model` de NexteraBERTv2.cpp devuelve el modelo, el tokenizer y los metadatos, de modo que la inferencia se ejecuta en el mismo modelo PyTorch que los pesos originales, sin reescribir el codigo de servicio.

## Benchmarks y rendimiento

La model card proporciona una tabla de fidelidad de la cuantizacion frente al modelo fp32, evaluada sobre 500 ejemplos de validacion (posiciones enmascaradas para un encoder). Las puntuaciones distintas del coseno estan multiplicadas por 100.

| Fichero | Spearman | Coseno con fp32 | Tamano |
|---|---:|---:|---:|
| PyTorch fp32 | 88,60 | - | - |
| F32 | 88,61 | 1,0000 | 333,4 MiB |
| F16 | 88,60 | 1,0000 | 170,3 MiB |
| Q8_0 | 88,62 | 1,0000 | 93,8 MiB |
| Q6_K | 88,64 | 1,0000 | 76,5 MiB |
| Q5_K_M | 88,46 | 0,9999 | 67,8 MiB |
| Q4_K_M | 88,58 | 0,9995 | 59,5 MiB |

No se han publicado resultados de benchmarks estandar (MMLU, GLUE, JGLUE, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero mas grande (F32) ocupa 333,4 MiB en disco; Q4_K_M ocupa 59,5 MiB. Al descomprimir a PyTorch, el consumo de memoria se aproxima al del modelo en precision de trabajo (del orden de cientos de MiB), no disponible con exactitud.
- GPU recomendadas: al tratarse de un encoder pequeno, cualquier GPU consumer es suficiente; no se requieren A100 ni H100. Una RTX 4090 o incluso una GPU integrada pueden ejecutarlo con holgura.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer y tambien en CPU.
- Opciones de despliegue: la carga se hace con `python/nexterabert_v2_gguf.py` de NexteraBERTv2.cpp, que descomprime los pesos a PyTorch. No es compatible con llama.cpp (`llama-server`, `llama-embedding`), y no se documenta soporte para vLLM, TGI, Ollama ni otros servidores.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la informacion proporcionada. Como referencia estructural, los encoders BERT multilingues o bilingues de tamano base (del orden de 110 M de parametros) ocupan un espacio similar en F32, pero no se dispone de resultados de benchmarks de este modelo frente a ellos para establecer una comparacion cuantitativa.

| Modelo | Parametros | Contexto | Licencia | Formato GGUF propio |
|---|---|---|---|---|
| NexteraBERTv2-JaEn-small-jsts-gguf | no disponible | no disponible | cc-by-sa-4.0 | Si (requiere NexteraBERTv2.cpp) |
| Alternativas BERT bilingues ja/en | no disponible | no disponible | variable | no disponible |

## Limitaciones y advertencias

- No es compatible con llama.cpp: aunque usa el contenedor GGUF y los formatos de cuantizacion de ggml, la arquitectura NexteraBERTv2 no esta soportada por llama.cpp, por lo que los ficheros no cargan en `llama-server` ni en `llama-embedding`. La unica via de carga documentada es el script de NexteraBERTv2.cpp.
- Licencia cc-by-sa-4.0: permite uso comercial, pero exige atribucion y compartir las obras derivadas bajo la misma licencia (share-alike). La cuantizacion no cambia los terminos del modelo base.
- Cobertura linguistica limitada a japones e ingles; no se documenta soporte para otros idiomas, incluido el espanol.
- Es un encoder de clasificacion, no un modelo generativo: no sirve para generacion de texto, chat, tool calling ni tareas de razonamiento multi-paso.
- No se documentan sesgos conocidos, tasas de alucinacion ni evaluaciones de robustez; al ser un modelo afinado para clasificacion, los riesgos se limitan a errores de clasificacion y sesgos heredados de los datos de entrenamiento, no detallados.
- La model card no especifica la longitud de contexto soportada ni la configuracion interna del encoder, lo que dificulta planificar el despliegue.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026; se trata de una publicacion reciente y sin validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-small-jsts-gguf
- Modelo base: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-small-jsts
- Repositorio NexteraBERTv2.cpp: https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- Perfil del autor en X (Twitter): https://twitter.com/peony__snow
- Logo del autor: https://huggingface.co/RikkaBotan/NexteraBERT-Mezzoforte-220M-en/resolve/main/assets/RikkaBotan_Logo.png
