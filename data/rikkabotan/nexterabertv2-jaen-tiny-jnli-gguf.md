# RikkaBotan/NexteraBERTv2-JaEn-tiny-jnli-gguf

## Resumen

NexteraBERTv2-JaEn-tiny-jnli-gguf es la version cuantizada en formato GGUF del modelo RikkaBotan/NexteraBERTv2-JaEn-tiny-jnli, un encoder de la familia NexteraBERTv2 afinado para clasificacion de secuencias (pipeline text-classification) sobre el corpus JNLI, que evalua inferencia de lenguaje natural en japones. Lo publica el investigador independiente RikkaBotan y esta pensado para tareas de clasificacion de texto en japones e ingles.

El valor de este repositorio no esta en el modelo base, sino en el empaquetado: cada fichero GGUF es autocontenido (pesos, hiperparametros, tokenizador y cabeza de clasificacion) y usa los formatos de cuantizacion de ggml, con tamanos que van de 204,6 MiB en F32 a 43,1 MiB en Q4_K_M. Esto permite ejecutar un encoder de clasificacion en entornos con poca memoria.

Es relevante como ejemplo de cuantizacion de encoders fuera del ecosistema llama.cpp: aunque el contenedor es GGUF, la arquitectura NexteraBERTv2 no es reconocida por `llama-server` ni `llama-embedding`, y los ficheros solo se cargan mediante el script `python/nexterabert_v2_gguf.py` del proyecto NexteraBERTv2.cpp, que descomprime los pesos en el modelo PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NexteraBERTv2 (encoder, segun tags del repo; detalles internos no disponibles) |
| Parametros totales | no disponible (la variante se denomina "tiny"; no se indica cifra) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | japones (ja) e ingles (en) |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | GGUF (contenedor ggml), con pesos, hiperparametros, tokenizador y cabeza incluidos |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna de NexteraBERTv2 mas alla de identificarla como encoder y etiquetarla con `nexterabert_v2`. El modelo base RikkaBotan/NexteraBERTv2-JaEn-tiny-jnli es un modelo de clasificacion de secuencias afinado sobre JNLI (inferencia de lenguaje natural en japones). No se dispone de datos sobre numero de tokens de entrenamiento, composicion del dataset, uso de RLHF/DPO ni innovaciones tecnicas del entrenamiento.

En cuanto al proceso de cuantizacion, si hay informacion detallada: solo se cuantizan las matrices bidimensionales de las capas lineales y la matriz de embeddings; normas, kernels de convolucion, sesgos y tensores pequenos permanecen en float de 32 bits. Los tipos K requieren filas con un numero de pesos multiplo de 256, y las filas que no cumplen esa condicion usan el tipo uniforme mas cercano, siguiendo la regla de llama.cpp. Cada fichero se descomprime y se ejecuta en el mismo modelo PyTorch que los pesos originales, de modo que la unica diferencia medida es la derivada de la cuantizacion.

## Capacidades

- Clasificacion de secuencias de texto (pipeline `text-classification`), con soporte para pares de frases segun el ejemplo de uso de la model card (`tokenizer("first sentence", "second sentence")`).
- Evaluacion de inferencia de lenguaje natural en japones, tarea para la que se afino el modelo base (JNLI).
- Procesamiento bilingue japones-ingles.
- Carga autocontenida: el fichero GGUF incluye tokenizador y cabeza de clasificacion, sin necesidad de descargar artefactos adicionales.
- No dispone de generacion de texto, tool calling, capacidades de agente, vision, audio ni modo de razonamiento: es un encoder de clasificacion, no un modelo generativo.

## Casos de uso

- Clasificacion de pares de frases en japones: el modelo devuelve logits para decidir relaciones de inferencia entre dos oraciones, aprovechando el afinado sobre JNLI y el tokenizador incluido en el GGUF.
- Filtrado de contenido en pipelines bilingues: al ocupar 43,1 MiB en Q4_K_M, puede desplegarse como clasificador ligero en servicios con memoria limitada para descartar o etiquetar textos en japones e ingles.
- Enrutado de consultas en sistemas de atencion al cliente: clasificar la relacion o intencion de un par de frases antes de decidir si se escala a un modelo generativo mayor.
- Evaluacion de calidad de traduccion o parafrasis: comparar una frase original con su traduccion mediante la cabeza de clasificacion para detectar pares incoherentes.
- Clasificacion en entornos sin GPU: las variantes Q4_K_M y Q5_K_M (43,1 y 45,8 MiB) permiten inferencia en CPU con el script de NexteraBERTv2.cpp.
- Investigacion sobre cuantizacion de encoders: el repositorio sirve como referencia reproducible para medir el impacto de F16, Q8_0, Q6_K, Q5_K_M y Q4_K_M frente a fp32 con los datos de concordancia y coseno publicados.

## Benchmarks y rendimiento

La model card publica unicamente metricas de fidelidad de la cuantizacion frente al modelo fp32: concordancia (en porcentaje) y coseno, calculados sobre 500 ejemplos de validacion con posiciones enmascaradas por tratarse de un encoder.

| Tipo de fichero | Concordancia con fp32 | Coseno con fp32 |
|---|---:|---:|
| PyTorch fp32 | - | - |
| F32 | 100,00 | 1,0000 |
| F16 | 100,00 | 1,0000 |
| Q8_0 | 100,00 | 1,0000 |
| Q6_K | 100,00 | 1,0000 |
| Q5_K_M | 99,40 | 0,9984 |
| Q4_K_M | 99,60 | 0,9995 |

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K, exactitud en JNLI, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 43,1 MiB (Q4_K_M) y 204,6 MiB (F32) solo para los pesos; el modelo se descomprime a PyTorch, por lo que el consumo real en memoria es el de la representacion descomprimida, no disponible en la model card.
- GPU recomendadas: no se especifican; por tamano de pesos, cualquier GPU consumer moderna es sobrada, y la ejecucion en CPU es viable.
- Cabe en GPU consumer: si, en cualquier GPU con al menos unos cientos de MiB libres, dado el tamano de los ficheros.
- Opciones de despliegue: exclusivamente mediante `python/nexterabert_v2_gguf.py` del repositorio NexteraBERTv2.cpp, que carga el GGUF y lo descomprime en el modelo PyTorch. No es compatible con `llama-server`, `llama-embedding`, vLLM, TGI ni Ollama, segun advierte la propia model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| NexteraBERTv2-JaEn-tiny-jnli-gguf | no disponible ("tiny") | no disponible | GGUF (carga via NexteraBERTv2.cpp) | cc-by-sa-4.0 | Clasificacion JNLI, ja/en |
| NexteraBERTv2-JaEn-tiny-jnli (base) | no disponible ("tiny") | no disponible | PyTorch (safetensors no confirmado) | cc-by-sa-4.0 | Version sin cuantizar del mismo modelo |
| Otros clasificadores JNLI ja/en | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion proporcionada |

No se dispone de datos de rendimiento de tarea del modelo ni de alternativas comparables en la informacion proporcionada, por lo que la comparativa se limita a parametros, formato y licencia.

## Limitaciones y advertencias

- No es compatible con llama.cpp, vLLM, TGI ni Ollama: los ficheros GGUF solo se cargan con el script `nexterabert_v2_gguf.py` de NexteraBERTv2.cpp, lo que limita las opciones de despliegue en produccion.
- El proceso de carga descomprime los pesos a PyTorch, de modo que el ahorro de memoria del GGUF se pierde en tiempo de ejecucion; la ventaja principal es el almacenamiento y la distribucion.
- Licencia cc-by-sa-4.0: permite uso comercial, pero exige atribucion y compartir derivados bajo la misma licencia; conviene revisar las obligaciones antes de integrarlo en productos propietarios.
- Modelo afinado especificamente sobre JNLI en japones: su comportamiento fuera de esa tarea y de los idiomas ja/en no esta documentado.
- No se han publicado benchmarks de exactitud de la tarea, por lo que no hay evidencia publicada del rendimiento real en clasificacion mas alla de las metricas de fidelidad de cuantizacion.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de clasificaciones erroneas en entradas fuera de dominio; no se documentan sesgos conocidos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin senales de validacion por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-tiny-jnli-gguf
- Modelo base: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-tiny-jnli
- Proyecto NexteraBERTv2.cpp: https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- Perfil del autor en X (Twitter): https://twitter.com/peony__snow
