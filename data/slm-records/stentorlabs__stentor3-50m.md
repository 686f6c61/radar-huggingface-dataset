# SLM-Records/StentorLabs__Stentor3-50M

## Resumen

Stentor3-50M es un modelo de lenguaje causal base de aproximadamente 49,43 millones de parámetros desarrollado por StentorLabs (publicado bajo el perfil SLM-Records) y entrenado desde cero en una TPU v5e-8 de Google Cloud con cuota gratuita de Kaggle. Es el primer modelo de la familia Stentor3 y está pensado como artefacto de investigación y base para ajuste fino, cuantización, destilación y experimentos de infraestructura, no como asistente conversacional.

Emplea una arquitectura tipo Llama con Grouped Query Attention (8 cabezas de consulta y 2 cabezas KV, ratio 4:1), un vocabulario TokenMonster compacto de 4.096 tokens y una ventana de contexto de 4.096 tokens. Se entrenó sobre unos 8.300 millones de tokens de un currículo de web, código y matemáticas (FineWeb-HQ, finemath y un subconjunto deduplicado de The Stack v2), con parada anticipada en el paso 31.800 de los 38.147 planificados por el límite de sesión de Kaggle.

Su relevancia radica en que demuestra que una arquitectura GQA con vocabulario reducido puede entrenarse de forma estable a esta escala y en hardware gratuito, con una pérdida de validación de 2,2656 y una perplejidad de 9,64 en el split de validación de FineWeb-HQ. Se distribuye con licencia Apache 2.0 en formato safetensors, es compatible con transformers y text-generation-inference, y está orientado a despliegue en el borde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo Llama con Grouped Query Attention (8 cabezas de consulta, 2 cabezas KV; ratio 4:1) |
| Parametros totales | 49.430.016 (aproximadamente 49,43 M) |
| Parametros activos | No aplica (modelo denso, no es MoE) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

Stentor3-50M es un transformer causal denso de tipo Llama con normalizacion y atencion estandar, en el que la innovacion principal es el uso de Grouped Query Attention con 8 cabezas de consulta y 2 cabezas de clave/valor. Segun el autor, esta configuracion reduce la cache KV en un 75 % en inferencia sin inestabilidad durante el entrenamiento. El vocabulario es de 4.096 tokens con tokenizador TokenMonster, un tamano muy reducido para un modelo de su clase, lo que disminuye el coste de la capa de embeddings y de la cabeza de salida a cambio de secuencias mas largas en tokens.

El entrenamiento se realizo integramente en una TPU v5e-8 (ocho chips) con cuota gratuita de Kaggle, durante aproximadamente 8,7 horas de reloj, y cubrio unos 8.300 millones de tokens extraidos de un curriculo de web, codigo y matematicas compuesto por epfml/FineWeb-HQ, HuggingFaceTB/finemath y Cyrile/dataset-the-stack-v2-dedup-sub. La ejecucion se detuvo de forma anticipada en el paso 31.800 de un total previsto de 38.147 pasos debido al limite de tiempo de la sesion de Kaggle. La model card menciona ademas una receta especifica de estabilidad de precision y un esquema de inicializacion de pesos, aunque los detalles numericos completos de hiperparametros no estan recogidos en la informacion disponible. No consta que el modelo haya pasado por RLHF, DPO ni ningun tipo de ajuste por preferencias ni de seguridad.

## Capacidades

- Generacion de texto autoregresiva (prediccion del siguiente token) en ingles.
- Continuacion de texto en dominios web, tecnicos y cientificos, segun los ejemplos de la model card (continuacion de historia, de codigo, de texto cientifico).
- Continuacion de codigo en lenguajes presentes en The Stack v2, sin garantia de correccion sintactica ni semantica.
- Razonamiento matematico basico derivado del corpus finemath, limitado por el tamano del modelo.
- Base para ajuste fino supervisado, LoRA, cuantizacion, conversion de formato y destilacion.
- Uso como modelo borrador (draft model) en decodificacion especulativa, tal como indica la etiqueta speculative-decoding.
- No dispone de soporte documentado de tool calling ni de function calling.
- No dispone de soporte documentado de agentes ni de razonamiento multi-paso estructurado.
- No dispone de modo de razonamiento explicito (etiquetas think) ni de capacidades de vision o audio.
- No es un asistente conversacional: no sigue instrucciones de forma fiable ni tiene ajuste de seguridad.

## Casos de uso

- Decodificacion especulativa en produccion: el modelo actua como borrador de bajo coste (49 M de parametros, cache KV reducida un 75 % por GQA) para acelerar la generacion de un modelo mayor que comparte tokenizador o vocabulario compatible; su perfil de memoria minimo permite ejecutarlo junto al modelo objetivo en la misma GPU.
- Ajuste fino de dominio con LoRA: al ser un modelo base con licencia Apache 2.0 y solo 49 M de parametros, es viable reentrenarlo en una unica GPU de consumo sobre corpus especializados (legal, medico, documentacion interna) y publicar los adaptadores resultantes.
- Destilacion y compresion: se puede emplear como alumno en destilacion de conocimiento de modelos mayores o como referencia para estudiar el efecto del vocabulario de 4.096 tokens en el rendimiento de modelos pequenos.
- Clasificacion y etiquetado de texto mediante ajuste fino: la cabeza de lenguaje permite adaptar el modelo a tareas de continuacion condicionada (por ejemplo, puntuacion o categorizacion) con coste de inferencia muy bajo en CPU.
- Despliegue en el borde (edge): con 0,2 GB de repositorio y 49 M de parametros, cabe en dispositivos con poca memoria, lo que permite prototipos de autocompletado o generacion local sin conexion.
- Investigacion academica sobre escalado y curriculum: el modelo sirve como punto de comparacion reproducible de una arquitectura GQA con vocabulario TokenMonster entrenada unicamente con presupuesto gratuito.
- Generacion de texto para pruebas de infraestructura: util para validar pipelines de vLLM, TGI, llama.cpp u Ollama sin consumir recursos significativos de GPU.

## Benchmarks y rendimiento

Los unicos resultados publicados por el autor son metricas de validacion sobre el split de validacion de FineWeb-HQ:

| Modelo | Dataset | Metrica | Valor | Verificado |
|---|---|---|---|---|
| Stentor3-50M | FineWeb-HQ (validation split) | Best Validation Loss | 2,2656 | No (declarado por el autor) |
| Stentor3-50M | FineWeb-HQ (validation split) | Best Perplexity | 9,64 | No (declarado por el autor) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, HellaSwag u otros) en la informacion disponible, ni comparativas numericas con modelos de la misma categoria.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: en torno a 0,2 GB solo para pesos, mas cache KV; con la ventana completa de 4.096 tokens y 2 cabezas KV el sobrecoste de cache es minimo.
- VRAM estimada en FP16/BF16: aproximadamente 0,1 GB para pesos, mas cache KV.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; funciona en A100, H100, L4, T4 y tambien en CPU.
- Cabe holgadamente en GPU de consumo: RTX 4090, RTX 3090, RTX 3060, GTX 1650 e incluso iGPU con suficiente memoria compartida.
- Opciones de despliegue: transformers, text-generation-inference (etiqueta endpoints_compatible), vLLM, llama.cpp y Ollama, sujeto a que la arquitectura Llama con GQA y el tokenizador TokenMonster esten soportados por la herramienta concreta.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El autor documenta un tiempo de entrenamiento de aproximadamente 8,7 horas en TPU v5e-8, pero no cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento publicado | Disponibilidad |
|---|---|---|---|---|---|
| Stentor3-50M | 49,43 M | 4.096 tokens | Apache 2.0 | Perplejidad 9,64 y perdida 2,2656 en FineWeb-HQ (no verificado) | Hugging Face (SLM-Records) |
| Modelos comparables de ~50 M | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la informacion proporcionada de datos verificables de modelos alternativos de la misma categoria (aproximadamente 50 M de parametros con contexto de 4.096 tokens) que permitan una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Es un predictor de siguiente token base: no sigue instrucciones de forma fiable y no debe desplegarse en aplicaciones orientadas al usuario sin ajuste fino previo.
- Carece por completo de ajuste de seguridad o de alineacion (sin RLHF ni DPO), por lo que puede generar contenido indeseado a partir de la distribucion del corpus web.
- Riesgo alto de alucinacion y de incoherencia en razonamientos largos, propio de un modelo de 49 M de parametros.
- Contexto limitado a 4.096 tokens y vocabulario de solo 4.096 tokens, lo que reduce la longitud efectiva de texto cubierta y puede fragmentar vocabulario especializado.
- Soporte exclusivo de ingles; no hay capacidades multilingues documentadas.
- La cuantizacion no esta documentada oficialmente; cualquier conversion a GGUF o a 4/8 bits debe validarse por el usuario antes de usarla en produccion.
- El entrenamiento se interrumpio de forma anticipada (paso 31.800 de 38.147), por lo que el modelo no completo el plan de entrenamiento previsto.
- Las metricas publicadas no estan verificadas y proceden unicamente del autor.
- Aunque la licencia Apache 2.0 permite uso comercial, el estado de modelo base sin alineacion hace que cualquier uso comercial requiera evaluacion y ajuste propios.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SLM-Records/StentorLabs__Stentor3-50M
- Perfil del autor en Hugging Face: https://huggingface.co/StentorLabs
- Dataset epfml/FineWeb-HQ: https://huggingface.co/datasets/epfml/FineWeb-HQ
- Dataset HuggingFaceTB/finemath: https://huggingface.co/datasets/HuggingFaceTB/finemath
- Dataset Cyrile/dataset-the-stack-v2-dedup-sub: https://huggingface.co/datasets/Cyrile/dataset-the-stack-v2-dedup-sub
- Referencias citadas en las etiquetas del modelo: arXiv 2001.08361, arXiv 2203.15556, arXiv 2305.13245, arXiv 2104.09864, arXiv 2302.13971, arXiv 2304.01373, arXiv 2211.17192
- Paper de Grouped Query Attention (arXiv 2305.13245): https://arxiv.org/abs/2305.13245
- Paper de LLaMA (arXiv 2302.13971): https://arxiv.org/abs/2302.13971
