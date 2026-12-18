# RikkaBotan/NexteraBERTv2-tiny-rte-gguf

## Resumen

NexteraBERTv2-tiny-rte-gguf es la version cuantizada en formato GGUF del modelo de clasificacion de secuencias RikkaBotan/NexteraBERTv2-tiny-rte, un encoder basado en la arquitectura NexteraBERTv2 desarrollado por el investigador independiente japones RikkaBotan. El modelo original ha sido ajustado para la tarea RTE (Recognizing Textual Entailment), un problema de inferencia de lenguaje natural que determina si una frase implica, contradice o es neutral respecto a otra. El paquete GGUF incluye pesos, hiperparametros, tokenizer y cabeza de clasificacion en un unico archivo autocontenido.

El modelo cuenta con 34.191.124 parametros (aproximadamente 34 millones) y esta disenado para clasificacion de texto en ingles. Su relevancia actual radica en que ofrece una version compacta y cuantizada (hasta 28,8 MiB en Q4_K_M) de un encoder de clasificacion, lo que permite desplegar tareas de inferencia de texto en entornos con recursos muy limitados. Es importante senalar que estos archivos GGUF no son compatibles con llama.cpp, sino que requieren la herramienta especifica NexteraBERTv2.cpp para su carga y de-cuantizacion en PyTorch.

El modelo se distribuye bajo licencia MIT, lo que facilita su uso comercial y modificacion, y esta orientado exclusivamente al idioma ingles. Al ser un encoder de clasificacion y no un modelo generativo, su proposito es predecir etiquetas sobre pares de frases, no generar texto libre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo transformer (NexteraBERTv2) |
| Parametros totales | 34.191.124 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (contenedor ggml) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura NexteraBERTv2, un encoder de tipo transformer orientado a clasificacion de secuencias. El modelo base RikkaBotan/NexteraBERTv2-tiny-rte ha sido ajustado especificamente para la tarea RTE (Recognizing Textual Entailment), que consiste en clasificar la relacion logica entre dos frases: implicacion, contradiccion o neutralidad. Con 34,19 millones de parametros, se situa en la categoria de modelos "tiny", muy por debajo de encoders como BERT-base (110 millones) o RoBERTa-base (125 millones).

La cuantizacion se ha realizado con la herramienta NexteraBERTv2.cpp, que aplica los formatos de cuantizacion de ggml (los mismos que usa llama.cpp). Solo se cuantizan los pesos bidimensionales de las capas lineales y la matriz de embeddings; las normas, kernels de convolucion, sesgos y otros tensores pequenos permanecen en float de 32 bits. Las cuantizaciones de tipo K requieren filas con un multiplo de 256 pesos, aplicandose la regla de llama.cpp para el resto de filas. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Clasificacion de pares de frases para la tarea RTE (inferencia de lenguaje natural): implicacion, contradiccion y neutralidad.
- Clasificacion de texto en ingles (pipeline text-classification).
- Inferencia sobre pares de oraciones o frases individuales (el tokenizer admite una o dos frases como entrada).
- Ejecucion en entornos con recursos muy limitados gracias a su tamano reducido (28,8 MiB en Q4_K_M).
- No soporta generacion de texto libre, tool calling, agentes, razonamiento multi-paso ni capacidades multimodales.
- No dispone de modo de razonamiento (thinking mode) ni vision ni audio.

## Casos de uso

- Filtrado de preguntas frecuentes en atencion al cliente: el modelo puede clasificar si una consulta del usuario implica una respuesta predefinida de la base de conocimiento, permitiendo enrutar automaticamente las consultas hacia respuestas canonicas con un coste computacional minimo.
- Deteccion de contradicciones en bases de conocimiento: en un pipeline de validacion documental, el modelo puede comparar pares de afirmaciones extraidas de articulos y senalar contradicciones logicas antes de publicar contenido.
- Verificacion de coherencia en formularios y encuestas: dado un par de respuestas del usuario, el modelo puede detectar si una afirmacion contradice a otra, util en sistemas de control de calidad de datos.
- Clasificacion de relaciones en datasets de NLI: investigadores que necesitan ejecutar evaluaciones rapidas de modelos de inferencia de lenguaje natural pueden usar esta version cuantizada para pruebas de bajo coste en CPU.
- Moderacion de contenido basada en reglas semanticas: comparar comentarios de usuarios contra politicas de contenido predefinidas para detectar si un mensaje implica una violacion de normas, con un modelo de 34 millones de parametros desplegable en dispositivos edge.
- Sistemas de recuperacion aumentada con re-ranking semantico ligero: el modelo puede puntuar pares consulta-documento en un pipeline de busqueda para filtrar resultados candidatos antes de pasar a un modelo mayor, reduciendo el coste total de inferencia.
- Prototipado rapido de tareas de clasificacion en entornos sin GPU: gracias a su tamano (28,8 MiB en Q4_K_M) y a la carga en PyTorch, es adecuado para experimentos en portatiles o contenedores sin aceleracion hardware.

## Benchmarks y rendimiento

Los unicos datos de rendimiento publicados corresponden a la comparacion de precision entre las versiones cuantizadas y el modelo fp32 original, evaluados sobre 277 ejemplos de validacion (posiciones enmascaradas para el encoder):

| Tipo de archivo | Precision | Concordancia con fp32 | Coseno con fp32 |
|---|---:|---:|---:|
| PyTorch fp32 | 79,42 | - | - |
| F32 | 79,42 | 100,00 | 1,0000 |
| F16 | 79,06 | 99,64 | 0,9961 |
| Q8_0 | 79,06 | 99,64 | 0,9934 |
| Q6_K | 79,06 | 99,64 | 0,9934 |
| Q5_K_M | 78,70 | 98,56 | 0,9719 |
| Q4_K_M | 79,42 | 99,28 | 0,9844 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en todos los formatos; el archivo Q4_K_M ocupa 28,8 MiB en disco y el F32 133,9 MiB. La carga se realiza en PyTorch, por lo que el consumo real dependera del framework y del batch.
- GPU recomendadas: cualquier GPU consumer es sobrada para este modelo; tambien es viable en CPU. No se requiere A100, H100 ni RTX 4090.
- Cabe en cualquier GPU consumer (GTX 1050, RTX 3060, RTX 4090, etc.) e incluso en Raspberry Pi o dispositivos edge.
- Opciones de despliegue: no es compatible con llama.cpp, llama-server ni llama-embedding. La carga se realiza mediante `python/nexterabert_v2_gguf.py` del repositorio NexteraBERTv2.cpp, que de-cuantiza los pesos al modelo PyTorch. No hay soporte conocido para vLLM, TGI, Ollama ni llama.cpp.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| NexteraBERTv2-tiny-rte-gguf | 34,19 M | no disponible | MIT | GGUF | Encoder de clasificacion RTE, solo ingles |
| BERT-tiny (prajjwal1/bert-tiny) | ~4,4 M | 512 | Apache 2.0 | safetensors | Encoder generico, requiere fine-tuning para RTE |
| DistilBERT-base | ~66 M | 512 | Apache 2.0 | safetensors | Encoder generico, ampliamente soportado |
| RoBERTa-base | ~125 M | 512 | MIT | safetensors | Encoder generico, mayor capacidad |

Nota: no se dispone de datos de rendimiento comparativo directo entre estos modelos y NexteraBERTv2-tiny-rte-gguf en la informacion proporcionada. La comparativa se basa en parametros, contexto y licencia; los modelos alternativos no estan especializados en RTE de forma nativa y requeririan ajuste fino.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en la tarea RTE; no es un modelo generativo ni sirve para tareas fuera de la clasificacion de pares de frases.
- Solo soporta ingles; no hay capacidades multilingues.
- No es compatible con llama.cpp ni con las herramientas estandar del ecosistema GGUF (llama-server, llama-embedding, Ollama). Requiere la herramienta especifica NexteraBERTv2.cpp.
- La cuantizacion introduce pequenas perdidas de precision: Q5_K_M baja la precision a 78,70 frente a 79,42 del fp32, y la concordancia con fp32 es del 98,56%.
- Riesgo de alucinacion: al ser un clasificador, no genera texto, pero puede producir etiquetas incorrectas en pares de frases ambiguos o fuera de dominio.
- Licencia MIT: permite uso comercial, modificacion y redistribucion con atribucion; no impone restricciones adicionales conocidas.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.
- No se dispone de informacion sobre sesgos conocidos, datos de entrenamiento ni evaluaciones externas.
- La longitud de contexto no esta documentada; no se debe asumir un valor concreto sin verificacion.

## Enlaces

- Hugging Face: https://huggingface.co/RikkaBotan/NexteraBERTv2-tiny-rte-gguf
- Modelo base: https://huggingface.co/RikkaBotan/NexteraBERTv2-tiny-rte
- Repositorio NexteraBERTv2.cpp: https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- Perfil del autor en X (Twitter): https://twitter.com/peony__snow
