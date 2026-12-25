# RikkaBotan/NexteraBERTv2-tiny-mnli-gguf

## Resumen

NexteraBERTv2-tiny-mnli-gguf es la version cuantizada en formato GGUF de NexteraBERTv2-tiny-mnli, un modelo encoder de clasificacion de secuencias afinado sobre MNLI (inferencia de lenguaje natural en ingles). Lo publica el investigador independiente japones RikkaBotan bajo licencia CC BY-SA 4.0 y esta pensado para ejecutarse en CPU mediante el runtime C++ propio NexteraBERTv2.cpp, sin depender de PyTorch.

El modelo cuenta con 34.191.509 parametros y una arquitectura encoder de la familia NexteraBERTv2. Se distribuye en seis variantes de cuantizacion (F32, F16, Q8_0, Q6_K, Q5_K_M y Q4_K_M) que ocupan entre 133,9 MiB y 28,8 MiB, lo que permite desplegarlo en entornos con recursos muy limitados.

Su relevancia radica en que demuestra un flujo de cuantizacion para encoders que no sigue el ecosistema llama.cpp: los ficheros usan el contenedor GGUF y los formatos de cuantizacion de ggml, pero la arquitectura no es reconocida por llama-server ni llama-embedding, por lo que requiere el runtime especifico del proyecto. Es un caso de interes para quienes necesitan inferencia de clasificacion textual en CPU con huella minima.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo NexteraBERTv2 (familia BERT-like, segun tags del modelo) |
| Parametros totales | 34.191.509 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | Ingles (en) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | GGUF (contenedor con pesos, hiperparametros, tokenizer y cabeza de clasificacion) |

## Arquitectura y entrenamiento

Es un modelo encoder de clasificacion de secuencias de 34,2 millones de parametros, derivado de RikkaBotan/NexteraBERTv2-tiny-mnli, que a su vez es un ajuste fino para MNLI. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO; unicamente indica que el modelo base esta afinado para clasificacion de secuencias en ingles.

La innovacion tecnica de esta publicacion es el proceso de cuantizacion: solo se cuantizan los pesos bidimensionales de las capas lineales y la matriz de embeddings, mientras que las normalizaciones, los kernels de convolucion, los sesgos y otros tensores pequenos permanecen en float32. Las cuantizaciones de tipo K exigen filas de un multiplo de 256 pesos; el resto de filas usan el tipo uniforme mas cercano, siguiendo la regla de llama.cpp. El runtime C++ ademas cuantiza las activaciones a 8 bits para los tipos cuantizados.

## Capacidades

- Clasificacion de secuencias y pares de frases (pipeline text-classification), orientada a tareas de inferencia de lenguaje natural en ingles.
- Inferencia sobre CPU mediante el runtime C++ NexteraBERTv2.cpp (CLI o binding de Python), sin necesidad de PyTorch.
- Ejecucion con kernel int8 para todos los tipos cuantizados, con velocidad homogenea entre ellos.
- Carga opcional en PyTorch mediante `python/nexterabert_v2_gguf.py`, que descomprime los pesos al cargarlos.
- No soporta generacion de texto, tool calling, agentes, vision ni audio: es un encoder de clasificacion, no un modelo generativo.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Clasificacion de pares de frases en ingles (NLI): el modelo devuelve logits para determinar si una premisa implica, contradice o es neutral respecto a una hipotesis, que es la tarea para la que fue afinado sobre MNLI. Uso directo en sistemas de verificacion de afirmaciones o moderacion semantica.
- Filtrado de contenido en pipelines de datos: al ejecutarse en CPU con un fichero de 28,8 MiB (Q4_K_M), permite clasificar grandes volumenes de pares de texto en servidores sin GPU.
- Deteccion de duplicados semanticos o relaciones entre documentos: la cabeza de clasificacion puede adaptarse a tareas de similitud textual en ingles, procesando pares de frases con bajo coste computacional.
- Triaje de tickets o correos: clasificar la relacion entre una consulta y una respuesta o plantilla para automatizar el enrutado en sistemas de atencion al cliente en ingles.
- Componente embebido en aplicaciones de escritorio o edge: el runtime C++ sin dependencias de PyTorch facilita integrar el clasificador en herramientas locales, con ficheros de decenas de MiB.
- Evaluacion e investigacion sobre cuantizacion de encoders: sirve como referencia reproducible para medir el impacto de cuantizaciones de 4 a 8 bits en modelos BERT-like, con datos de acuerdo y coseno frente a fp32 publicados.
- Clasificacion por lotes en entornos CI/CD: el binding de Python permite ejecutar pruebas o clasificaciones automaticas dentro de pipelines sin infraestructura GPU.

## Benchmarks y rendimiento

La model card publica una comparativa de precision frente al modelo en fp32, evaluada sobre 500 ejemplos de validacion (posiciones enmascaradas para el encoder). Las puntuaciones distintas del coseno estan multiplicadas por 100.

| Tipo de fichero | Precision | Acuerdo con fp32 | Coseno con fp32 |
|---|---:|---:|---:|
| PyTorch fp32 | 80.40 | - | - |
| F32 | 80.40 | 100.00 | 1.0000 |
| F16 | 80.40 | 100.00 | 1.0000 |
| Q8_0 | 80.40 | 99.60 | 1.0000 |
| Q6_K | 80.40 | 99.60 | 1.0000 |
| Q5_K_M | 80.60 | 98.60 | 0.9985 |
| Q4_K_M | 80.80 | 98.80 | 0.9984 |

En cuanto a velocidad, la model card indica que Q4_K_M en el runtime C++ es entre 2,3 y 5,0 veces mas rapido que el modelo PyTorch fp32 para una secuencia (2,0 a 3,5 veces para un lote de 8), medido en un Core Ultra 7 265K con 18 hilos sobre los encoders extratiny, small y base en ingles. Todos los tipos cuantizados corren a la misma velocidad porque comparten el kernel int8. No se han publicado resultados de benchmarks estandar (MMLU, GLUE completo, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el runtime C++ esta disenado para CPU. El fichero mas grande (F32) ocupa 133,9 MiB y el mas pequeno (Q4_K_M) 28,8 MiB, por lo que cabe en cualquier equipo moderno.
- GPU recomendadas: no aplica segun la documentacion; la ejecucion es sobre CPU con kernel int8.
- Consumer GPU: si, cualquier GPU es innecesaria; el modelo cabe en cualquier CPU, incluso en dispositivos embebidos o Raspberry Pi.
- Opciones de despliegue: exclusivamente el runtime NexteraBERTv2.cpp (`nexterabertv2-cli` o su binding de Python). No es compatible con llama.cpp, llama-server, llama-embedding, vLLM, Ollama ni TGI, ya que llama.cpp no reconoce esta arquitectura.
- Latencia y throughput: no degradados por tipo de cuantizacion; segun la model card, Q4_K_M es 2,3-5,0x mas rapido que PyTorch fp32 en un Core Ultra 7 265K con 18 hilos. No se publican cifras absolutas de latencia o tokens/segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NexteraBERTv2-tiny-mnli-gguf | 34.191.509 | No disponible | NLI en ingles | CC BY-SA 4.0 | Hugging Face (GGUF) |
| NexteraBERTv2-tiny-mnli (original) | 34.191.509 (pesos completos) | No disponible | NLI en ingles | CC BY-SA 4.0 | Hugging Face (PyTorch) |
| MiniLM-L6-H384-uncased (referencia de categoria) | Otro tamano | Depende | NLI/clasificacion general | Depende | No confirmado en esta ficha |
| DistilBERT-base-uncased (referencia de categoria) | 66 millones aprox. | 512 | Clasificacion general | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento de los modelos de referencia en la informacion proporcionada; la comparativa se limita a tamano, tarea y licencia. La disponibilidad de alternativas GGUF compatibles con llama.cpp para NLI es limitada, ya que esta arquitectura requiere un runtime propietario.

## Limitaciones y advertencias

- El modelo solo cubre ingles; no se garantiza rendimiento multilingue.
- Al ser un modelo derivado de MNLI, puede heredar sesgos de ese dataset y de los datos de entrenamiento del modelo base.
- Riesgo de alucinacion no aplica como tal al ser un clasificador, pero si puede producir etiquetas erroneas con distribuciones fuera de dominio.
- Licencia CC BY-SA 4.0: el uso comercial esta permitido pero obliga a compartir obras derivadas bajo la misma licencia y a atribuir al autor; no es una licencia permisiva sin condiciones.
- Los ficheros GGUF no cargan en llama.cpp ni en herramientas basadas en el, por lo que no son intercambiables con el ecosistema habitual de GGUF.
- La cuantizacion del runtime comprime activaciones a 8 bits, con perdidas de precision pequenas pero presentes (hasta 1,4 puntos de acuerdo con fp32 en Q5_K_M/Q4_K_M).
- La model card no documenta la longitud de contexto, el proceso de entrenamiento ni la composicion del dataset, lo que dificulta evaluar robustez fuera de MNLI.
- El autor indica que tiene una personalidad reservada y que el modelo se mantiene por un investigador independiente; no hay garantia de soporte o mantenimiento a largo plazo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RikkaBotan/NexteraBERTv2-tiny-mnli-gguf
- Modelo base: https://huggingface.co/RikkaBotan/NexteraBERTv2-tiny-mnli
- Runtime NexteraBERTv2.cpp: https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- Grafico de latencia: https://github.com/Rikka-Botan/NexteraBERTv2.cpp/raw/main/assets/speed.png
- Modelo relacionado (logo): https://huggingface.co/RikkaBotan/NexteraBERT-Mezzoforte-220M-en
- Twitter del autor: https://twitter.com/peony__snow
