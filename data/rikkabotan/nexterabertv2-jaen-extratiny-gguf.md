# RikkaBotan/NexteraBERTv2-JaEn-extratiny-gguf

## Resumen

NexteraBERTv2-JaEn-extratiny-gguf es la version cuantizada en formato GGUF del encoder RikkaBotan/NexteraBERTv2-JaEn-extratiny, un modelo de tipo BERT con cabeza de masked language modeling (MLM) entrenado para japones e ingles. Lo publica RikkaBotan, investigador independiente japones, y su proposito es ofrecer una variante compacta y portable de un encoder bilingue ja/en para tareas de fill-mask y representaciones contextuales.

El modelo se distribuye en seis ficheros GGUF autocontenidos (F32, F16, Q8_0, Q6_K, Q5_K_M y Q4_K_M) que incluyen pesos, hiperparametros, tokenizador y cabeza del modelo. Aunque usan el contenedor GGUF y los formatos de cuantizacion de ggml, la arquitectura no es reconocida por llama.cpp, por lo que la carga se realiza mediante el script `python/nexterabert_v2_gguf.py` del proyecto NexteraBERTv2.cpp, que descomprime los pesos a PyTorch.

Su relevancia radica en que reduce el modelo a 24,8 MiB en Q4_K_M manteniendo un 88,43 % de acuerdo en predicciones top-1 respecto al modelo fp32, lo que permite ejecutar un encoder bilingue en entornos con recursos muy limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo BERT con cabeza de masked language modeling (NexteraBERTv2) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | japones (ja), ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (contenedor ggml), cargable via NexteraBERTv2.cpp |
| Tamano del repo | 0,3 GB |
| Pipeline | fill-mask |
| Libreria | gguf |

## Arquitectura y entrenamiento

Se trata de un encoder transformer de la familia NexteraBERTv2 con cabeza MLM, disenado para prediccion de tokens enmascarados. La model card no detalla el numero de capas, dimensiones ocultas, cabezas de atencion ni el numero de tokens de entrenamiento, la composicion del dataset o si se aplicaron tecnicas de RLHF o DPO; todos esos datos figuran como no disponibles en la informacion proporcionada.

La innovacion practica de esta publicacion es la cuantizacion: solo se cuantizan los pesos bidimensionales de las capas lineales y la matriz de embeddings, mientras que las normas, kernels de convolucion, sesgos y tensores pequenos permanecen en float32. Las cuantizaciones de tipo K requieren filas multiples de 256 pesos; en caso contrario se aplica el tipo uniforme mas cercano, siguiendo la regla de llama.cpp. Cada fichero GGUF es autocontenido (pesos, hiperparametros, tokenizador y cabeza) y se carga descomprimiendolo al modelo PyTorch original.

## Capacidades

- Prediccion de tokens enmascarados (fill-mask) en japones e ingles.
- Generacion de representaciones contextuales para tareas de encoder (clasificacion, extraccion de caracteristicas, similitud semantica).
- Procesamiento bilingue ja/en con un unico modelo.
- Inferencia con pesos cuantizados de 4 a 32 bits, con degradacion controlada respecto al modelo fp32.
- Distribucion autocontenida: el tokenizador y la cabeza MLM van incluidos en el propio fichero GGUF.
- No dispone de generacion autoregresiva, tool calling, capacidades de agente, vision ni audio, al ser un encoder con cabeza MLM.

## Casos de uso

- Relleno de huecos en textos japoneses e ingleses: el modelo predice el token enmascarado en frases como "The capital of France is [MASK]", util para autocompletado asistido o correccion de texto.
- Clasificacion de texto en entornos con recursos limitados: al ocupar 24,8 MiB en Q4_K_M, puede desplegarse en dispositivos embebidos o contenedores pequenos para tareas de moderacion o etiquetado.
- Extraccion de representaciones para busqueda semantica bilingue ja/en: el encoder produce embeddings contextuales aprovechables en pipelines de recuperacion de informacion.
- Prototipado de investigacion en NLP japones: permite experimentar con un encoder ja/en sin necesidad de GPU dedicada, usando el fichero F16 o Q8_0 como punto de partida.
- Validacion de pipelines de cuantizacion: los datos de acuerdo con fp32 (88,43 % en Q4_K_M, 99,91 % en F16) sirven para evaluar el impacto de la cuantizacion en tareas MLM.
- Analisis de texto en aplicaciones de bajo consumo: el modelo cabe en memoria RAM de cualquier portatil y puede ejecutarse en CPU mediante el script de carga de NexteraBERTv2.cpp.
- Preprocesamiento de datos bilingues: uso del modelo para filtrar o enriquecer corpus ja/en mediante puntuaciones de masked LM.

## Benchmarks y rendimiento

La model card proporciona resultados de precision de la cuantizacion frente al modelo fp32 original, evaluados sobre 2333 ejemplos de validacion (posiciones enmascaradas). Las puntuaciones distintas del coseno estan multiplicadas por 100.

| Fichero | MLM top-1 | Acuerdo con fp32 | Coseno con fp32 |
|---|---:|---:|---:|
| PyTorch fp32 | 59,07 | - | - |
| F32 | 59,11 | 99,91 | 1,0000 |
| F16 | 59,07 | 99,91 | 1,0000 |
| Q8_0 | 58,89 | 98,29 | 0,9998 |
| Q6_K | 58,81 | 95,89 | 0,9987 |
| Q5_K_M | 59,11 | 92,54 | 0,9976 |
| Q4_K_M | 58,42 | 88,43 | 0,9916 |

No se han publicado resultados de benchmarks estandar (MMLU, GLUE, JGLUE, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 24,8 MiB (Q4_K_M) y 126,4 MiB (F32) solo para los pesos; el consumo total depende del framework de ejecucion y del tamano de lote.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobrada; tambien funciona en CPU.
- Cabe en cualquier GPU consumer, incluida la gama integrada, y en dispositivos con poca RAM.
- Opciones de despliegue: no es compatible con vLLM, llama.cpp, Ollama ni TGI, porque esas herramientas no reconocen la arquitectura NexteraBERTv2. La carga se realiza con `python/nexterabert_v2_gguf.py` del repositorio NexteraBERTv2.cpp, que descomprime los pesos a PyTorch.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos comparativos con otros encoders en la informacion proporcionada. Como referencia cualitativa, el modelo se posiciona frente a alternativas como BERT multilingual o modelos tipo XLM-R por su soporte bilingue ja/en y su licencia MIT, pero no hay cifras de rendimiento comparables publicadas.

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| NexteraBERTv2-JaEn-extratiny-gguf | no disponible | no disponible | ja, en | MIT | GGUF |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es compatible con llama.cpp, llama-server, llama-embedding, Ollama ni otras herramientas basadas en ggml/GGUF estandar; requiere el cargador especifico de NexteraBERTv2.cpp.
- Al ser un encoder con cabeza MLM, no genera texto libre ni soporta conversacion, tool calling o razonamiento multi-paso.
- La cuantizacion Q4_K_M reduce el acuerdo con fp32 al 88,43 %, lo que puede afectar a tareas sensibles a la precision.
- Solo cubre japones e ingles; no hay soporte declarado para otros idiomas.
- No se han publicado datos sobre sesgos, alucinacion ni evaluaciones de seguridad.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantias ni soporte.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validacion comunitaria.
- El repositorio base (NexteraBERTv2-JaEn-extratiny) no aporta detalles de entrenamiento, dataset ni hiperparametros en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-extratiny-gguf
- Modelo base: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-extratiny
- Repositorio NexteraBERTv2.cpp: https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- Twitter del autor: https://twitter.com/peony__snow
