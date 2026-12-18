# RikkaBotan/NexteraBERTv2-JaEn-base-jsick-gguf

## Resumen

NexteraBERTv2-JaEn-base-jsick-gguf es la version cuantizada en formato GGUF del modelo RikkaBotan/NexteraBERTv2-JaEn-base-jsick, un encoder de tipo BERT v2 afinado para clasificacion de secuencias (sequence classification) en japones e ingles sobre el conjunto jsick. Lo publica el investigador independiente RikkaBotan y esta pensado para tareas de inferencia de clasificacion de texto, no para generacion.

El repositorio contiene seis archivos GGUF con distintos niveles de cuantizacion (F32, F16, Q8_0, Q6_K, Q5_K_M y Q4_K_M), cada uno autocontenido con pesos, hiperparametros, tokenizador y cabeza de clasificacion. La particularidad tecnica es que estos GGUF no se cargan con llama.cpp, sino con el script `python/nexterabert_v2_gguf.py` del proyecto NexteraBERTv2.cpp, que descomprime los pesos a PyTorch.

Su relevancia practica es que permite desplegar un encoder bilingue ja/en de clasificacion en apenas 112 MiB (Q4_K_M) con una fidelidad respecto al modelo fp32 del 100 % en acuerdo y 0,9983 de coseno, lo que reduce drasticamente los requisitos de memoria frente al original en fp32 (633,5 MiB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo BERT v2 (NexteraBERTv2) con cabeza de clasificacion de secuencias |
| Parametros totales | no disponible (el repo pesa 1,6 GB en total; el archivo F32 es de 633,5 MiB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | japones (ja) e ingles (en) |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | GGUF (contenedor GGUF con cuantizacion de ggml) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de la familia NexteraBERTv2, afinado para clasificacion de secuencias sobre jsick (un dataset de inferencia de implicacion textual en japones). La model card no detalla el numero de capas, dimensiones ocultas, numero de cabezas ni el volumen de tokens de preentrenamiento, por lo que esos datos figuran como no disponibles.

La innovacion relevante de esta publicacion es el proceso de cuantizacion: solo se cuantizan los pesos bidimensionales de las capas lineales y la matriz de embeddings; las normas, kernels de convolucion, sesgos y tensores pequenos permanecen en float de 32 bits. Los tipos K requieren filas multiplos de 256 pesos y, cuando no se cumple, se aplica el tipo uniforme mas cercano siguiendo la regla de llama.cpp. Cada archivo GGUF es autocontenido (pesos, hiperparametros, tokenizador y cabeza) y se carga mediante el script `python/nexterabert_v2_gguf.py` de NexteraBERTv2.cpp, que descomprime a PyTorch.

## Capacidades

- Clasificacion de secuencias de texto (pipeline `text-classification`), incluyendo tareas de inferencia de implicacion textual (NLI) por el afinado sobre jsick.
- Procesamiento bilingue japones-ingles.
- Entrada de pares de frases (el ejemplo de uso admite dos frases o una sola).
- Inferencia en modo encoder con posiciones enmascaradas (masked positions), segun la evaluacion de la model card.
- No soporta generacion de texto, tool calling, agentes ni razonamiento multi-paso: es un encoder de clasificacion.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Clasificacion de pares de frases en japones e ingles para NLI (implicacion, contradiccion, neutralidad): el modelo esta afinado sobre jsick, por lo que se puede usar directamente para etiquetar pares de frases en pipelines de evaluacion de coherencia textual.
- Moderacion de contenido en foros bilingues ja/en: al pesar solo 112 MiB en Q4_K_M, se puede desplegar en CPU o en GPU de gama baja para clasificar comentarios en tiempo real.
- Enrutado de tickets de soporte: clasificar la intencion o categoria de mensajes de usuario en japones e ingles antes de derivarlos a un sistema experto.
- Deteccion de duplicados o relaciones semanticas entre documentos: comparar pares de textos para decidir si son equivalentes o contradictorios en un indice de busqueda.
- Filtrado previo en pipelines de RAG: usar el encoder para validar si una respuesta candidata es coherente con la pregunta antes de mostrarla al usuario.
- Evaluacion automatica de datasets: puntuar pares de frases de validacion en japones e ingles con un modelo ligero y reproducible, integrable en scripts de CI.

## Benchmarks y rendimiento

La model card proporciona unicamente metricas de fidelidad de la cuantizacion frente al modelo fp32 original (500 ejemplos de validacion, posiciones enmascaradas para un encoder; los valores distintos del coseno se multiplican por 100):

| Tipo de archivo | Acuerdo con fp32 | Coseno con fp32 | Tamano |
|---|---:|---:|---:|
| PyTorch fp32 | - | - | - |
| F32 | 100,00 | 1,0000 | 633,5 MiB |
| F16 | 100,00 | 1,0000 | 320,8 MiB |
| Q8_0 | 100,00 | 1,0000 | 174,2 MiB |
| Q6_K | 99,80 | 0,9995 | 142,5 MiB |
| Q5_K_M | 100,00 | 0,9996 | 127,0 MiB |
| Q4_K_M | 100,00 | 0,9983 | 112,4 MiB |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 112,4 MiB (Q4_K_M) y 633,5 MiB (F32) solo para los pesos; el runtime en PyTorch anade algo de memoria para activaciones, por lo que el total es inferior a 1 GB en todos los casos.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente; el modelo cabe en GPUs de gama baja e incluso en CPU.
- Cabe en GPU consumer: si, en practicamente todas (RTX 3050, RTX 4090, etc.).
- Opciones de despliegue: no se puede cargar con `llama-server` ni `llama-embedding` de llama.cpp porque llama.cpp no conoce esta arquitectura; debe cargarse con `python/nexterabert_v2_gguf.py` de NexteraBERTv2.cpp, que descomprime los pesos a PyTorch.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de tareas para comparar con alternativas; la tabla siguiente recoge solo los datos disponibles del propio modelo y deja las alternativas como no disponibles.

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| NexteraBERTv2-JaEn-base-jsick-gguf | no disponible | no disponible | cc-by-sa-4.0 | GGUF cuantizado | Hugging Face (0 descargas) |
| RikkaBotan/NexteraBERTv2-JaEn-base-jsick (base) | no disponible | no disponible | cc-by-sa-4.0 | safetensors (presumible) | Hugging Face |
| Alternativas de clasificacion ja/en | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Al ser un encoder de clasificacion, no genera texto ni soporta chat, tool calling o razonamiento multi-paso.
- El alcance linguistico se limita a japones e ingles; no se ha verificado su comportamiento en castellano ni en otros idiomas.
- La longitud de contexto no esta documentada, por lo que no se puede garantizar el tratamiento de entradas largas.
- La licencia cc-by-sa-4.0 impone atribucion y compartir-igual: las obras derivadas deben publicarse bajo la misma licencia, lo que puede ser restrictivo para uso comercial propietario.
- Los archivos GGUF no son compatibles con llama.cpp pese a usar su contenedor y formato de cuantizacion; el despliegue requiere el script especifico de NexteraBERTv2.cpp.
- No hay benchmarks de tareas publicados en la informacion disponible; el rendimiento real en NLI u otras tareas no esta cuantificado.
- El repositorio registra 0 descargas y 0 likes, por lo que no hay evidencia de uso en produccion ni validacion comunitaria.
- Riesgo de sesgos y alucinacion propio de un clasificador entrenado sobre un dataset concreto (jsick); no se documentan analisis de sesgo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-base-jsick-gguf
- Modelo base: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-base-jsick
- Repositorio NexteraBERTv2.cpp: https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- Perfil del autor en X (Twitter): https://twitter.com/peony__snow
- Logo del autor: https://huggingface.co/RikkaBotan/NexteraBERT-Mezzoforte-220M-en/resolve/main/assets/RikkaBotan_Logo.png
