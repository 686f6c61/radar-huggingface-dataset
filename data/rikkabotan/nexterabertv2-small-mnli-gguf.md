# RikkaBotan/NexteraBERTv2-small-mnli-gguf

## Resumen

NexteraBERTv2-small-mnli-gguf es la version cuantizada en formato GGUF de RikkaBotan/NexteraBERTv2-small-mnli, un modelo encoder de clasificacion de secuencias afinado para NLI (inferencia de lenguaje natural) y tareas derivadas de MNLI. Lo publica RikkaBotan, investigador independiente japones, y esta pensado para ejecutar inferencia de clasificacion textual en entornos con recursos limitados.

El modelo cuenta con 62.002.713 parametros y una arquitectura encoder (NexteraBERTv2), con ventana de contexto no especificada en la informacion disponible. Su relevancia practica radica en que ofrece seis niveles de cuantizacion (F32, F16, Q8_0, Q6_K, Q5_K_M y Q4_K_M) con una perdida de precision minima: la version Q4_K_M ocupa 44,2 MiB y mantiene un 99,00 % de acuerdo con el modelo fp32 original.

Un detalle critico es que estos archivos GGUF no son compatibles con llama.cpp: usan el contenedor GGUF y los formatos de cuantizacion de ggml, pero llama.cpp no reconoce esta arquitectura. La carga se realiza mediante el script `python/nexterabert_v2_gguf.py` del proyecto NexteraBERTv2.cpp, que descomprime los pesos y los reconstruye en el modelo PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NexteraBERTv2 (encoder, transformer bidireccional) |
| Parametros totales | 62.002.713 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | ingles (en) |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | GGUF (contenedor GGUF con tokenizer, hiperparametros y cabeza de clasificacion incluidos) |

## Arquitectura y entrenamiento

NexteraBERTv2-small-mnli es un modelo encoder de la familia NexteraBERTv2, afinado para clasificacion de secuencias (sequence classification) con la tarea MNLI. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO; esos datos no estan disponibles.

La innovacion tecnica de esta publicacion es el proceso de cuantizacion: solo se cuantizan los pesos bidimensionales de las capas lineales y la matriz de embeddings, mientras que las normas, los kernels de convolucion, los sesgos y otros tensores pequenos permanecen en float de 32 bits. Los tipos K requieren filas con un multiplo de 256 pesos; las filas que no cumplen esa condicion usan el tipo uniforme mas cercano, siguiendo la regla de llama.cpp. Cada archivo GGUF es autocontenido e incluye pesos, hiperparametros, tokenizer y cabeza del modelo.

## Capacidades

- Clasificacion de secuencias de texto en ingles (pipeline `text-classification`).
- Inferencia de lenguaje natural (NLI) en formato de par de frases o frase unica.
- Clasificacion de pares de oraciones, con soporte para entradas de una o dos frases en el tokenizer.
- Ejecucion en entornos de bajos recursos gracias a archivos desde 44,2 MiB (Q4_K_M).
- No dispone de generacion de texto, tool calling, capacidades de agente, vision ni audio: es un encoder de clasificacion.
- Capacidad multilingue no disponible: solo ingles.

## Casos de uso

- Clasificacion de pares de frases en pipelines de NLP: el modelo puede evaluar relaciones de implicacion, contradiccion o neutralidad entre dos oraciones, integrándose como etapa de un pipeline de procesamiento de lenguaje natural en ingles.
- Moderacion y filtrado de contenido: al ser un encoder de 62 millones de parametros y 44,2 MiB en Q4_K_M, puede desplegarse en CPU para clasificar textos en tiempo real sin GPU.
- Sistemas de deteccion de duplicados y parafrasis: la tarea NLI permite comparar titulos, preguntas o descripciones para detectar equivalencias semanticas en catalogos y buscadores.
- Clasificacion de intenciones en asistentes conversacionales: la cabeza de clasificacion puede adaptarse a etiquetas de intencion en ingles para enrutar consultas de usuarios.
- Evaluacion de respuestas en sistemas de QA: el modelo puede puntuar si una respuesta candidata es consistente con una pregunta o contexto, como componente de evaluacion automatica.
- Investigacion academica en NLP: su tamano reducido y su licencia cc-by-sa-4.0 permiten reproducir experimentos de NLI y clasificacion en entornos academicos con hardware modesto.
- Despliegue en dispositivos perifericos: los archivos Q4_K_M y Q5_K_M (44,2 y 49,6 MiB) caben en memoria de dispositivos embebidos o navegadores, siempre que se integre el runtime de NexteraBERTv2.cpp.

## Benchmarks y rendimiento

La model card publica la precision del modelo cuantizado frente al modelo fp32 original sobre 500 ejemplos de validacion (posiciones enmascaradas para un encoder). Las puntuaciones distintas del coseno estan multiplicadas por 100.

| Tipo de archivo | Precision | Acuerdo con fp32 | Coseno con fp32 |
|---|---:|---:|---:|
| PyTorch fp32 | 85,40 | - | - |
| F32 | 85,40 | 100,00 | 1,0000 |
| F16 | 85,40 | 100,00 | 1,0000 |
| Q8_0 | 85,40 | 99,80 | 1,0000 |
| Q6_K | 85,20 | 99,60 | 0,9997 |
| Q5_K_M | 85,40 | 99,20 | 0,9993 |
| Q4_K_M | 84,80 | 99,00 | 0,9979 |

No se han publicado resultados de benchmarks estandar (MMLU, GLUE, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en todos los formatos; Q4_K_M ocupa 44,2 MiB de pesos y Q8_0 67,1 MiB. El proceso de carga descomprime los pesos a PyTorch, por lo que el pico de memoria en RAM/VRAM sera mayor que el tamano del archivo (del orden de unos cientos de MB).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; el modelo tambien funciona en CPU.
- Cabe en consumer GPU y en CPU: si, con amplio margen en ambos casos.
- Opciones de despliegue: no es compatible con llama.cpp (`llama-server`, `llama-embedding`). La carga se realiza con `python/nexterabert_v2_gguf.py` del repositorio NexteraBERTv2.cpp, que descomprime los pesos en el modelo PyTorch, por lo que el despliegue requiere Python y PyTorch.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| NexteraBERTv2-small-mnli-gguf | 62,0 M | no disponible | en | cc-by-sa-4.0 | GGUF | Cuantizado, requiere runtime propio |
| NexteraBERTv2-small-mnli (base) | 62,0 M | no disponible | en | cc-by-sa-4.0 | safetensors/PyTorch | Modelo original sin cuantizar |
| Alternativas tipo BERT-base NLI | no disponible | no disponible | en | no disponible | no disponible | No se dispone de datos comparables en la informacion proporcionada |

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidad multilingue.
- Es un modelo de clasificacion, no de generacion: no puede usarse para tareas generativas.
- Los archivos GGUF no cargan en llama.cpp ni en `llama-server`/`llama-embedding`; requieren el runtime de NexteraBERTv2.cpp.
- La licencia cc-by-sa-4.0 impone atribucion y compartir igual: cualquier obra derivada debe distribuirse bajo la misma licencia, lo que puede ser restrictivo para uso comercial propietario.
- Riesgo de alucinacion no aplica en el sentido generativo, pero la clasificacion puede ser erronea en dominios fuera de la distribucion de MNLI.
- La model card no documenta sesgos conocidos ni datos de entrenamiento; no hay garantias de robustez fuera del dominio NLI.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion comunitaria del rendimiento en produccion.
- La cuantizacion Q4_K_M reduce ligeramente la precision (84,80 frente a 85,40 en fp32); para maxima fidelidad se recomienda F16 o Q8_0.

## Enlaces

- Hugging Face: https://huggingface.co/RikkaBotan/NexteraBERTv2-small-mnli-gguf
- Modelo base: https://huggingface.co/RikkaBotan/NexteraBERTv2-small-mnli
- Repositorio NexteraBERTv2.cpp: https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- X (Twitter) del autor: https://twitter.com/peony__snow
