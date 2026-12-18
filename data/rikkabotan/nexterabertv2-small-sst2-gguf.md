# RikkaBotan/NexteraBERTv2-small-sst2-gguf

## Resumen

NexteraBERTv2-small-sst2-gguf es la version cuantizada en formato GGUF del modelo RikkaBotan/NexteraBERTv2-small-sst2, un encoder de la familia NexteraBERTv2 afinado para clasificacion de secuencias (text-classification) sobre el conjunto SST-2. Lo desarrolla RikkaBotan, un investigador independiente japones, y se publica bajo licencia MIT con soporte exclusivo para ingles. El modelo cuenta con 62.002.200 parametros y se distribuye en seis ficheros GGUF que van desde F32 (240,0 MiB) hasta Q4_K_M (44,2 MiB).

Su relevancia radica en que demuestra un flujo de cuantizacion GGUF aplicado a un encoder de clasificacion, no a un modelo generativo. Cada fichero es autocontenido (pesos, hiperparametros, tokenizer y cabeza de clasificacion) y se carga mediante el script `python/nexterabert_v2_gguf.py` del proyecto NexteraBERTv2.cpp, que descomprime los pesos a PyTorch. Es importante senalar que, aunque el contenedor es GGUF y usa los formatos de cuantizacion de ggml, llama.cpp no reconoce esta arquitectura, por lo que estos ficheros no se cargan en `llama-server` ni en `llama-embedding`.

La publicacion tiene un uso practico claro: reducir el peso de un clasificador de sentimiento de 240 MiB a 44,2 MiB con una perdida de precision minima (acuerdo del 99,00 % con el modelo fp32 en Q4_K_M y del 99,80 % en Q8_0, Q6_K y Q5_K_M).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo BERT (NexteraBERTv2), con cabeza de clasificacion de secuencias |
| Parametros totales | 62.002.200 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (contenedor ggml; carga via NexteraBERTv2.cpp, no compatible con llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un encoder de la familia NexteraBERTv2, una arquitectura derivada de BERT con 62 millones de parametros, afinada para clasificacion de secuencias sobre SST-2 (tarea de analisis de sentimiento en dos clases). La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de ajuste como RLHF o DPO; esa informacion figura como no disponible.

La innovacion tecnica destacable esta en el proceso de cuantizacion, realizado con NexteraBERTv2.cpp. Solo se cuantizan los pesos bidimensionales de las capas lineales y la matriz de embeddings; las normas, los kernels de convolucion, los sesgos y el resto de tensores pequenos permanecen en float de 32 bits. Los tipos K requieren filas con un numero de pesos multiplo de 256; las filas que no cumplen esa condicion usan el tipo uniforme mas cercano, siguiendo la regla de llama.cpp. Cada fichero GGUF incluye pesos, hiperparametros, tokenizer y cabeza del modelo, de modo que es autocontenido.

## Capacidades

- Clasificacion de secuencias de texto en ingles (tarea SST-2, analisis de sentimiento binario).
- Inferencia de pares de frases (el tokenizer admite dos oraciones, con la segunda opcional).
- Ejecucion como encoder enmascarado (masked positions) segun la model card.
- Carga mediante descompresion a PyTorch con `nexterabert_v2_gguf.load_model`.
- No dispone de generacion de texto, tool calling, razonamiento multi-paso ni capacidades multimodales, al ser un encoder de clasificacion.

## Casos de uso

- Clasificacion de sentimiento en resenas y comentarios en ingles: el modelo puntua pares de frases o textos individuales con la cabeza de clasificacion; al ser un encoder de 62 M de parametros, la inferencia es rapida y el fichero Q4_K_M de 44,2 MiB cabe en entornos con recursos muy limitados.
- Filtrado de contenido en pipelines de datos: permite etiquetar grandes volumenes de texto en ingles antes de entrenar otros modelos, usando la variante Q8_0 (67,1 MiB) para mantener un acuerdo del 99,80 % con fp32.
- Despliegue en dispositivos edge o entornos sin GPU: los ficheros Q4_K_M y Q5_K_M (44,2 y 49,6 MiB) permiten ejecutar la clasificacion en CPU y en memoria reducida.
- Moderacion de comentarios en foros y aplicaciones: la clasificacion binaria de sentimiento sirve como primera capa de triaje para derivar casos negativos a revision humana.
- Investigacion sobre cuantizacion de encoders: el repositorio incluye una tabla de acuerdo y coseno frente a fp32 por tipo de cuantizacion, util para estudiar el impacto de la cuantizacion en tareas de clasificacion.
- Evaluacion comparativa de clasificadores: al ser autocontenido y ligero, sirve como baseline reproducible en estudios de sentiment analysis en ingles.

## Benchmarks y rendimiento

La model card publica la precision frente al modelo fp32 (500 ejemplos de validacion, posiciones enmascaradas para un encoder; puntuaciones multiplicadas por 100 salvo el coseno):

| Fichero | Precision | Acuerdo con fp32 | Coseno con fp32 |
|---|---:|---:|---:|
| PyTorch fp32 | 94,20 | - | - |
| F32 | 94,20 | 100,00 | 1,0000 |
| F16 | 94,20 | 100,00 | 1,0000 |
| Q8_0 | 94,40 | 99,80 | 0,9999 |
| Q6_K | 94,40 | 99,80 | 0,9994 |
| Q5_K_M | 94,40 | 99,80 | 0,9993 |
| Q4_K_M | 94,40 | 99,00 | 0,9870 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en todos los formatos; el fichero Q4_K_M ocupa 44,2 MiB en disco y el F32, 240,0 MiB.
- GPU recomendadas: no se especifican; por tamano, cualquier GPU consumer (por ejemplo, RTX 4090 o gamas inferiores) es mas que suficiente, y la carga se realiza a traves de PyTorch tras descomprimir los pesos.
- Cabe en GPU consumer y tambien en CPU, dado el reducido tamano del modelo (62 M de parametros).
- Opciones de despliegue: no es compatible con vLLM, llama.cpp, Ollama ni TGI, ya que llama.cpp no reconoce la arquitectura. El unico camino documentado es `python/nexterabert_v2_gguf.py` de NexteraBERTv2.cpp, que descomprime los pesos a PyTorch.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Compatibilidad de despliegue |
|---|---|---|---|---|---|
| NexteraBERTv2-small-sst2-gguf | 62.002.200 | no disponible | GGUF (carga via NexteraBERTv2.cpp) | MIT | Solo NexteraBERTv2.cpp (no llama.cpp) |
| RikkaBotan/NexteraBERTv2-small-sst2 (modelo base) | no disponible | no disponible | PyTorch | MIT | PyTorch / Transformers |
| Alternativas de clasificacion de sentimiento en ingles | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento de modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a parametros, formato y licencia.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en ingles; no soporta otros idiomas.
- Tarea limitada a clasificacion de secuencias (SST-2); no genera texto ni ejecuta razonamiento multi-paso.
- Riesgo de alucinacion no aplica en sentido generativo, pero si existe riesgo de clasificaciones erroneas en dominios distintos al de entrenamiento.
- La cuantizacion Q4_K_M reduce el acuerdo con fp32 al 99,00 % y el coseno a 0,9870, la mayor degradacion de la tabla; para tareas sensibles conviene usar Q8_0 o superior.
- Los ficheros GGUF no cargan en llama.cpp, `llama-server` ni `llama-embedding`; el despliegue depende del script de NexteraBERTv2.cpp y de PyTorch.
- Licencia MIT: permite uso comercial, pero conviene revisar los terminos del modelo base y del dataset SST-2 en caso de redistribucion.
- No se documentan sesgos conocidos ni longitud de contexto; en produccion habria que validar ambos extremos.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/RikkaBotan/NexteraBERTv2-small-sst2-gguf
- Modelo base: https://huggingface.co/RikkaBotan/NexteraBERTv2-small-sst2
- Repositorio NexteraBERTv2.cpp: https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- Perfil del autor en X (Twitter): https://twitter.com/peony__snow
