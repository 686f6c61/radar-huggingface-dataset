# RikkaBotan/NexteraBERTv2-extratiny-sst2-gguf

## Resumen

NexteraBERTv2-extratiny-sst2-gguf es la version cuantizada en formato GGUF del modelo de clasificacion de secuencias RikkaBotan/NexteraBERTv2-extratiny-sst2, desarrollado por el investigador independiente japones RikkaBotan. Se trata de un encoder de la familia NexteraBERTv2 afinado sobre la tarea SST-2 (analisis de sentimiento en ingles), con 19.558.420 parametros totales y una licencia MIT permisiva.

El modelo resuelve la clasificacion de texto en ingles (sentimiento binario sobre SST-2) y su principal particularidad es que los archivos GGUF no son compatibles con llama.cpp: usan el contenedor GGUF y los formatos de cuantizacion de ggml, pero la arquitectura es desconocida para llama.cpp, por lo que deben cargarse mediante el script `python/nexterabert_v2_gguf.py` del proyecto NexteraBERTv2.cpp, que descomprime los pesos a un modelo PyTorch. Cada archivo es autocontenido e incluye pesos, hiperparametros, tokenizador y cabeza de clasificacion.

Es relevante para desarrolladores que necesitan un clasificador de sentimiento muy pequeno (desde 15,5 MiB en Q4_K_M) con perdida de precision minima respecto al modelo fp32 (92,20 % de accuracy frente a 91,80 % en Q4_K_M), aunque su ecosistema de despliegue es limitado al no funcionar en los runners habituales de llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo BERT (familia NexteraBERTv2) con cabeza de clasificacion de secuencias |
| Parametros totales | 19.558.420 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (contenedor ggml; requiere NexteraBERTv2.cpp para cargar) |

## Arquitectura y entrenamiento

El modelo es un encoder de la familia NexteraBERTv2, derivado del modelo base RikkaBotan/NexteraBERTv2-extratiny-sst2, que a su vez es un ajuste fino para clasificacion de secuencias sobre la tarea SST-2. La arquitectura concreta del encoder (numero de capas, dimensiones, atencion) no se detalla en la informacion disponible; los metadatos indican que es un encoder con cabeza de clasificacion y que el tokenizador va incluido en cada archivo GGUF.

En cuanto a la cuantizacion, solo se cuantizan los pesos bidimensionales de las capas lineales y la matriz de embeddings; las normas, kernels de convolucion, biases y otros tensores pequenos permanecen en float32. Los tipos K requieren filas de un multiplo de 256 pesos, y el resto de filas usan el tipo uniforme mas cercano (la regla de llama.cpp). No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo tecnicas de RLHF o DPO.

## Capacidades

- Clasificacion de texto en ingles (tarea SST-2, analisis de sentimiento binario).
- Inferencia con cabeza de clasificacion incluida en el archivo GGUF.
- Soporte de tokenizador integrado en el propio archivo.
- Carga mediante el script Python de NexteraBERTv2.cpp, que descomprime los pesos a PyTorch.
- No soporta generacion de texto, tool calling, agentes, vision ni audio.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Analisis de sentimiento en resenas de productos: el modelo clasifica resenas en ingles como positivas o negativas con un 92 % de accuracy en validacion, y su tamano de 15,5 MiB en Q4_K_M permite desplegarlo en entornos con recursos muy limitados.
- Moderacion de comentarios: puede filtrar comentarios toxicos o negativos en foros y redes sociales en ingles, procesando lotes grandes gracias a su bajo coste computacional.
- Clasificacion de tickets de soporte: para separar quejas de felicitaciones o feedback neutro en ingles, integrándose en pipelines de procesamiento batch.
- Enrutamiento de correos o mensajes: como clasificador previo que decide si un mensaje entrante es positivo o negativo antes de pasarlo a un sistema de atencion al cliente.
- Investigacion academica en NLP: como baseline ligero para experimentos de clasificacion de sentimiento o para estudiar el efecto de la cuantizacion en modelos encoder pequenos.
- Despliegue en dispositivos edge: su tamano minimo de 15,5 MiB y la licencia MIT permiten incluirlo en aplicaciones locales o embebidas que requieran clasificacion de sentimiento sin conexion.

## Benchmarks y rendimiento

Los datos de accuracy frente al modelo fp32 (500 ejemplos de validacion, posiciones enmascaradas para un encoder; las puntuaciones distintas del coseno se multiplican por 100):

| Archivo | Accuracy | Concordancia con fp32 | Coseno con fp32 |
|---|---:|---:|---:|
| PyTorch fp32 | 92.20 | - | - |
| F32 | 92.20 | 100.00 | 1.0000 |
| F16 | 92.20 | 100.00 | 1.0000 |
| Q8_0 | 92.00 | 99.80 | 0.9998 |
| Q6_K | 92.00 | 99.80 | 0.9993 |
| Q5_K_M | 92.00 | 99.80 | 0.9990 |
| Q4_K_M | 91.80 | 99.20 | 0.9883 |

No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en cualquier cuantizacion (el archivo mas grande, F32, ocupa 78,0 MiB; el mas pequeno, Q4_K_M, 15,5 MiB).
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo cabe en CPU y en GPUs integradas.
- Cabe en consumer GPU: si, en practicamente cualquier GPU (RTX 4090, RTX 3060, incluso iGPU).
- Opciones de despliegue: no es compatible con llama.cpp (`llama-server`, `llama-embedding` no reconocen la arquitectura). Se carga mediante `python/nexterabert_v2_gguf.py` de NexteraBERTv2.cpp, que descomprime los pesos a PyTorch.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NexteraBERTv2-extratiny-sst2-gguf | 19,56 M | no disponible | 92,20 % accuracy SST-2 (fp32) | MIT | GGUF via NexteraBERTv2.cpp |
| RikkaBotan/NexteraBERTv2-extratiny-sst2 | 19,56 M | no disponible | 92,20 % accuracy SST-2 | MIT | PyTorch (modelo base) |
| Otros clasificadores SST-2 de ~20 M | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes sobre modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: al ser un clasificador, no genera texto; el riesgo se limita a clasificaciones erroneas (aproximadamente 8 % de error en validacion).
- Limitaciones de contexto o idioma: solo soporta ingles; la longitud de contexto no esta documentada.
- Restricciones de licencia: licencia MIT, permite uso comercial sin restricciones significativas.
- Caveat importante para produccion: los archivos GGUF no cargan en llama.cpp ni en los runners habituales; el despliegue depende del script Python de NexteraBERTv2.cpp, lo que limita las opciones de infraestructura.
- El proyecto tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere poca validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/RikkaBotan/NexteraBERTv2-extratiny-sst2-gguf
- Modelo base: https://huggingface.co/RikkaBotan/NexteraBERTv2-extratiny-sst2
- Repositorio NexteraBERTv2.cpp: https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- X (Twitter) del autor: https://twitter.com/peony__snow
