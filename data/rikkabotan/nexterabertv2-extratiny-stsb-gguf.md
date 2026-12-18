# RikkaBotan/NexteraBERTv2-extratiny-stsb-gguf

## Resumen

NexteraBERTv2-extratiny-stsb-gguf es la version cuantizada en formato GGUF del modelo RikkaBotan/NexteraBERTv2-extratiny-stsb, un encoder de tipo BERT afinado para clasificacion de secuencias (pipeline text-classification) y orientado al idioma ingles. Lo publica RikkaBotan, un investigador independiente japones, y su proposito principal es ofrecer una version ligera y autocontenida del modelo base para inferencia en entornos con recursos muy limitados.

El modelo cuenta con 19.558.163 parametros (aproximadamente 19,6 millones) y se distribuye en seis ficheros GGUF con distintos niveles de cuantizacion, desde F32 (78,0 MiB) hasta Q4_K_M (15,5 MiB). Cada fichero incluye pesos, hiperparametros, tokenizer y cabeza de clasificacion, lo que permite cargarlo de forma aislada.

Su relevancia radica en el ecosistema de cuantizacion especifico: los ficheros usan el contenedor GGUF y los formatos de ggml de llama.cpp, pero la arquitectura NexteraBERTv2 no es reconocida por llama.cpp, por lo que requieren el cargador propio `python/nexterabert_v2_gguf.py` del proyecto NexteraBERTv2.cpp, que descomprime los pesos en un modelo de PyTorch. La model card reporta una degradacion minima de precision frente al modelo fp32 original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo BERT (NexteraBERTv2), con cabeza de clasificacion de secuencias |
| Parametros totales | 19.558.163 (~19,6 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (contenedor ggml; pesos de capas lineales y matriz de embeddings cuantizados; normas, kernels de convolucion, sesgos y tensores pequenos en float32) |

## Arquitectura y entrenamiento

El modelo es un encoder de la familia NexteraBERTv2, derivado del modelo base RikkaBotan/NexteraBERTv2-extratiny-stsb, que a su vez es un modelo afinado para clasificacion de secuencias (sequence-classification). La arquitectura sigue el esquema de encoder de tipo BERT con atencion bidireccional, y la model card menciona explicitamente "masked positions for an encoder" en la evaluacion, lo que confirma ese caracter bidireccional.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni sobre el uso de tecnicas como RLHF o DPO. La model card tampoco detalla innovaciones tecnicas del modelo base. La contribucion de esta publicacion es la conversion a GGUF mediante NexteraBERTv2.cpp: solo se cuantizan los pesos bidimensionales de las capas lineales y la matriz de embeddings, mientras que normas, kernels de convolucion, sesgos y otros tensores pequenos permanecen en float32. Los tipos K requieren filas con un multiplo de 256 pesos; las filas restantes usan el tipo uniforme mas cercano, siguiendo la regla de llama.cpp.

## Capacidades

- Clasificacion de secuencias de texto en ingles (pipeline text-classification), con salida de logits por ejemplo.
- Procesamiento de pares de frases o frases individuales, segun la firma del tokenizer mostrada en la model card ("first sentence", "second sentence (or omit)").
- Codificacion bidireccional de contexto, adecuada para tareas de comprension del lenguaje.
- Carga autocontenida: cada fichero GGUF incluye pesos, hiperparametros, tokenizer y cabeza del modelo.
- No dispone de generacion de texto autoregresiva, tool calling, capacidades de agente, vision ni audio segun la informacion disponible.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Clasificacion de sentimiento o toxicidad en ingles: el modelo devuelve logits de clasificacion que pueden mapearse a etiquetas; su tamano de ~19,6 M de parametros permite ejecutarlo en CPU sin GPU dedicada.
- Filtrado de contenido en pipelines de datos: puede puntuar pares o frases individuales para descartar o priorizar muestras antes de entrenar otros modelos, gracias a su bajo coste de inferencia y a los ficheros Q4_K_M de 15,5 MiB.
- Deteccion de duplicados o similitud semantica de frases: el formato de entrada con dos frases ("first sentence", "second sentence") encaja con tareas de comparacion de pares, como NLI o similitud semantica.
- Servicio de clasificacion en entornos edge o embebidos: los ficheros F16 (40,9 MiB) y Q8_0 (23,6 MiB) caben en memoria de dispositivos con recursos muy reducidos, y la precision reportada se mantiene practicamente identica a fp32.
- Evaluacion academica de tecnicas de cuantizacion: la model card publica metricas de Spearman y similitud coseno frente al modelo fp32, lo que lo convierte en un caso de estudio reproducible para comparar formatos ggml.
- Prototipado rapido en notebooks: la carga mediante `load_model` de NexteraBERTv2.cpp descomprime los pesos en PyTorch, lo que facilita integrar el modelo en flujos de investigacion existentes sin reentrenar.
- Clasificacion por lotes en CPU para tareas de moderacion o etiquetado: el reducido tamano de los ficheros Q6_K (19,5 MiB) y Q5_K_M (17,4 MiB) permite procesar volumenes altos con huella de memoria minima.

## Benchmarks y rendimiento

La model card publica una tabla de precision frente al modelo fp32, evaluada sobre 500 ejemplos de validacion (posiciones enmascaradas para un encoder). Las puntuaciones distintas de la coseno estan multiplicadas por 100:

| Tipo de fichero | Spearman | Coseno con fp32 |
|---|---:|---:|
| PyTorch fp32 | 91.76 | - |
| F32 | 91.76 | 1.0000 |
| F16 | 91.76 | 1.0000 |
| Q8_0 | 91.77 | 1.0000 |
| Q6_K | 91.79 | 0.9999 |
| Q5_K_M | 91.80 | 0.9998 |
| Q4_K_M | 91.74 | 0.9994 |

No se han publicado resultados de benchmarks estandar (MMLU, GLUE, SST-2, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MiB en todos los formatos; el fichero mas grande (F32) ocupa 78,0 MiB y el mas pequeno (Q4_K_M) 15,5 MiB.
- GPU recomendadas: no se requiere GPU; cualquier GPU consumer (por ejemplo, RTX 4090) o incluso CPU es suficiente. No hay datos especificos de GPU recomendadas en la informacion disponible.
- Cabe en cualquier GPU consumer y en CPU; el cuello de botella no sera la memoria sino la latencia de carga.
- Opciones de despliegue: no es compatible con `llama-server` ni `llama-embedding` de llama.cpp, porque llama.cpp no reconoce la arquitectura NexteraBERTv2. La carga se realiza mediante `python/nexterabert_v2_gguf.py` del proyecto NexteraBERTv2.cpp, que descomprime los pesos en el modelo de PyTorch. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la informacion proporcionada; la unica comparativa disponible es frente al propio modelo fp32 original (ver seccion de benchmarks). Como referencia estructural, el modelo base RikkaBotan/NexteraBERTv2-extratiny-stsb seria la alternativa directa en formato PyTorch, pero no se han publicado sus metricas comparativas en esta ficha.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| NexteraBERTv2-extratiny-stsb-gguf | ~19,6 M | no disponible | MIT | GGUF |
| NexteraBERTv2-extratiny-stsb (base) | no disponible | no disponible | no disponible | PyTorch (safetensors presumiblemente) |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la model card; al estar entrenado solo en ingles, hereda los sesgos del corpus de entrenamiento del modelo base, no detallado.
- Riesgo de alucinacion: al ser un encoder de clasificacion, no genera texto libre; el riesgo se limita a etiquetas erroneas en casos ambiguos.
- Limitaciones de contexto o idioma: solo ingles; la longitud de contexto no esta documentada.
- Restricciones de licencia: licencia MIT, que permite uso comercial con atribucion y sin garantia.
- Caveat importante para produccion: los ficheros GGUF no cargan en llama.cpp (`llama-server`, `llama-embedding`) porque la arquitectura NexteraBERTv2 no es reconocida; es obligatorio usar el cargador `python/nexterabert_v2_gguf.py` de NexteraBERTv2.cpp, que descomprime a PyTorch. Esto anula parte de las ventajas de despliegue de GGUF en herramientas estandar.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica un modelo muy reciente y sin validacion comunitaria.
- La evaluacion de precision se basa en 500 ejemplos de validacion; no se detalla el conjunto de datos ni la tarea exacta mas alla de la metrica Spearman.

## Enlaces

- Hugging Face: https://huggingface.co/RikkaBotan/NexteraBERTv2-extratiny-stsb-gguf
- Modelo base: https://huggingface.co/RikkaBotan/NexteraBERTv2-extratiny-stsb
- Repositorio NexteraBERTv2.cpp: https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- X (Twitter) del autor: https://twitter.com/peony__snow
- Logo del autor: https://huggingface.co/RikkaBotan/NexteraBERT-Mezzoforte-220M-en/resolve/main/assets/RikkaBotan_Logo.png
