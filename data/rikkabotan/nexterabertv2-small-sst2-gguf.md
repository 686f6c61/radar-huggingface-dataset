# RikkaBotan/NexteraBERTv2-small-sst2-gguf

## Resumen

NexteraBERTv2-small-sst2-gguf es la distribucion cuantizada en formato GGUF del modelo de clasificacion de secuencias RikkaBotan/NexteraBERTv2-small-sst2, un encoder de arquitectura NexteraBERTv2 afinado para la tarea SST-2 (analisis de sentimiento binario en ingles). Lo publica RikkaBotan, investigador independiente japones, y cuenta con 62.002.200 parametros totales en el checkpoint base. El repositorio ocupa 0,6 GB e incluye seis variantes de cuantizacion (de F32 a Q4_K_M) junto con el tokenizador, los hiperparametros y la cabeza de clasificacion embebidos en cada fichero.

Su relevancia tecnica radica en que propone un contenedor GGUF para un encoder que no es compatible con llama.cpp: los ficheros usan el formato ggml del ecosistema llama.cpp, pero la arquitectura NexteraBERTv2 no la conoce el runtime de llama.cpp, de modo que la inferencia se ejecuta con el runtime C++ propio del proyecto NexteraBERTv2.cpp (CLI o binding de Python), sin PyTorch y con kernels int8 para los tipos cuantizados. Esto reduce el consumo de memoria a 44,2 MiB en Q4_K_M y acelera la CPU entre 2,3 y 5,0 veces respecto a PyTorch fp32 segun los datos del autor.

El modelo esta pensado para clasificacion de texto en ingles de baja latencia y bajo coste, no para generacion. Con 478 descargas y actualizacion el 24 de diciembre de 2026, es una pieza util para quien necesite un clasificador de sentimiento pequeno que corra en CPU sin dependencias de PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NexteraBERTv2 (encoder tipo BERT, tag `nexterabert_v2`), tarea de clasificacion de secuencias |
| Parametros totales | 62.002.200 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | en (ingles) |
| Licencia | mit |
| Formato de pesos | GGUF (contenedor ggml; pesos, hiperparametros, tokenizador y cabeza en cada fichero) |

Tamano de los ficheros disponibles en el repositorio:

| Fichero | Tipo | Pesos | Tamano |
|---|---|---:|---:|
| `NexteraBERTv2-small-sst2-F32.gguf` | F32 | sin cuantizar | 240,0 MiB |
| `NexteraBERTv2-small-sst2-F16.gguf` | F16 | media precision | 122,3 MiB |
| `NexteraBERTv2-small-sst2-Q8_0.gguf` | Q8_0 | 8 bits | 67,1 MiB |
| `NexteraBERTv2-small-sst2-Q6_K.gguf` | Q6_K | 6 bits | 55,3 MiB |
| `NexteraBERTv2-small-sst2-Q5_K_M.gguf` | Q5_K_M | 5 bits, proyecciones de salida a 6 bits | 49,6 MiB |
| `NexteraBERTv2-small-sst2-Q4_K_M.gguf` | Q4_K_M | 4 bits, proyecciones de salida a 6 bits | 44,2 MiB |

## Arquitectura y entrenamiento

Se trata de un encoder transformer (familia NexteraBERTv2) afinado para clasificacion de secuencias sobre el conjunto SST-2, con una cabeza de clasificacion que queda incluida en cada fichero GGUF. El pipeline declarado en el Hub es `text-classification` y el modelo base es RikkaBotan/NexteraBERTv2-small-sst2, del que esta publicacion es una cuantizacion (`base_model_relation: quantized`). No se detallan en la informacion disponible el numero de capas, dimensiones ocultas, numero de tokens de entrenamiento ni la composicion del dataset de afinado.

La innovacion principal es el pipeline de cuantizacion desarrollado en NexteraBERTv2.cpp: solo se cuantizan los pesos bidimensionales de las capas lineales y la matriz de embeddings, mientras que las normalizaciones, los kernels de convolucion, los sesgos y los tensores pequenos se mantienen en float de 32 bits. Los tipos K requieren filas multiplos de 256 pesos, y el resto de filas usa el tipo uniforme mas cercano, siguiendo la regla de llama.cpp. El runtime en C++ cuantiza tambien las activaciones de los tipos cuantizados a 8 bits. No hay datos sobre RLHF, DPO ni otras fases de alineamiento; al ser un encoder discriminativo, no aplican.

## Capacidades

- Clasificacion de secuencias en ingles, en concreto analisis de sentimiento binario (negativo/positivo) sobre SST-2.
- Soporte de pares de secuencias: la API de ejemplo (`model.logits("first sentence", "second sentence (or omit)")`) admite dos textos o uno solo.
- Inferencia en CPU con el runtime C++ `nexterabertv2-cli` o su binding de Python, sin PyTorch.
- Ejecucion de los tipos cuantizados sobre kernel int8, con velocidad identica entre tipos cuantizados (solo cambian tamano y precision).
- Carga alternativa en PyTorch mediante `python/nexterabert_v2_gguf.py`, que descomprime los pesos al modelo original.
- No soporta generacion de texto, tool calling, agentes, vision, audio ni razonamiento multiturno: es un clasificador puro.

## Casos de uso

- Analisis de sentimiento en reseñas de producto: clasificar en lote resenas en ingles con el fichero Q4_K_M (44,2 MiB) en una CPU, aprovechando que no requiere PyTorch ni GPU y que el coste por inferencia es minimo.
- Moderacion de comentarios en tiempo real: usar la variante Q8_0, que mantiene un 99,80 % de acuerdo con el modelo fp32, para marcar comentarios negativos o abusivos en un servicio de baja latencia.
- Clasificacion de pares de frases con la API de dos textos: escenarios de parafraseo o similitud onde el encoder admita pares de secuencias, segun la firma `logits(texto1, texto2)`.
- Procesado offline de grandes corpus en un portatil: con Q4_K_M en runtime C++ y hasta 5,0 veces la velocidad de PyTorch fp32 en un Core Ultra 7 265K de 18 hilos, se pueden clasificar millones de frases sin GPU.
- Integracion embebida en aplicaciones C++: el contenedor GGUF incluye tokenizador, hiperparametros y cabeza en un unico fichero, lo que simplifica el despliegue en binarios standalone que no pueden cargar un stack de Python.
- Validacion de modelos por cuantizacion: usar los seis ficheros F32 a Q4_K_M para medir degradacion de precision y elegir el punto de equilibrio tamano/accuracy antes de pasar a produccion.
- Prototipado academico de clasificadores deducidos: partir del checkpoint NexteraBERTv2-small-sst2 y reutilizar las herramientas de cuantizacion de NexteraBERTv2.cpp para otros conjuntos de la misma arquitectura.

## Benchmarks y rendimiento

El autor publica comparativas de precision de las cuantizaciones contra el modelo fp32, con 500 ejemplos de validacion (posiciones enmascaradas para un encoder). Las puntuaciones distintas de la coseno estan multiplicadas por 100.

| Tipo | Accuracy | Acuerdo con fp32 (%) | Coseno con fp32 |
|---|---:|---:|---:|
| PyTorch fp32 | 94,20 | - | - |
| F32 | 94,20 | 100,00 | 1,0000 |
| F16 | 94,20 | 100,00 | 1,0000 |
| Q8_0 | 94,40 | 99,80 | 0,9999 |
| Q6_K | 94,40 | 99,80 | 0,9994 |
| Q5_K_M | 94,40 | 99,80 | 0,9993 |
| Q4_K_M | 94,40 | 99,00 | 0,9870 |

Segun el autor, el runtime C++ cuantiza tambien las activaciones a 8 bits, y en los modelos comprobados Q8_0 se queda a menos de 0,4 puntos del fp32 y Q4_K_M a menos de 1,3. No se publican resultados frente a otros modelos (MMLU, GLUE completo, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; la inferencia documentada es en CPU. En disco y memoria, los ficheros van de 44,2 MiB (Q4_K_M) a 240,0 MiB (F32), con el repositorio completo en 0,6 GB.
- GPU recomendadas: no disponible; el autor no documenta ejecucion en GPU. El runtime de referencia (`nexterabertv2-cli` y su binding de Python) usa las CPU.
- Cabe en GPU consumer: si, pero no esta soportado por la informacion proporcionada; no se describe backend CUDA.
- Cabe en cualquier CPU: si, con el runtime C++ de NexteraBERTv2.cpp, sin PyTorch.
- Despliegue: `nexterabertv2-cli` o binding Python de NexteraBERTv2.cpp (compilado con `cmake -B build && cmake --build build --config Release -j`); para PyTorch, `python/nexterabert_v2_gguf.py`. No carga en `llama-server` ni `llama-embedding` porque llama.cpp no conoce la arquitectura.
- Latencia y throughput: el autor reporta que Q4_K_M en el runtime C++ es entre 2,3 y 5,0 veces mas rapido que PyTorch fp32 en CPU (Core Ultra 7 265K, 18 hilos) para una secuencia, y entre 2,0 y 3,5 veces para un lote de 8. Todos los tipos cuantizados corren a la misma velocidad por compartir el kernel int8. No se dan milisegundos absolutos en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NexteraBERTv2-small-sst2-gguf (este) | 62.002.200 | no disponible | 94,40 accuracy SST-2 (cuantizado, 500 ejemplos); 2,3-5,0x fp32 en CPU | MIT | GGUF, runtime C++ propio; 478 descargas |
| RikkaBotan/NexteraBERTv2-small-sst2 (base) | 62.002.200 (mismos pesos en fp32) | no disponible | 94,20 accuracy SST-2 en PyTorch fp32 | MIT | Pesos PyTorch |
| Otras variantes NexteraBERTv2 (extratiny, base) | no disponible | no disponible | referencia de velocidad del autor; sin datos de accuracy | no disponible | no disponible |

No se dispone de datos de otros clasificadores BERT-small de sentimiento comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo ingles (`language: en`); el rendimiento fuera de ingles no esta soportado ni documentado.
- Tarea restringida a clasificacion de sentimiento SST-2: no genera texto, no hace tool calling ni razonamiento multiturno.
- No es compatible con llama.cpp: pese al formato GGUF, no carga en `llama-server` ni `llama-embedding` por arquitectura desconocida.
- La longitud de contexto no se documenta; los ejemplos de evaluacion usan 500 ejemplos con posiciones enmascaradas.
- Riesgo de sesgo de dominio: al estar afinado sobre SST-2, puede degradar en textos fuera de dominio (tecnico, legal, social media).
- Las metricas de precision provienen de 500 ejemplos de validacion, una muestra pequena; el intervalo de confianza es amplio.
- La licencia MIT permite uso comercial sin restricciones adicionales; cuantizar los pesos no altera los terminos, segun el autor.
- No hay soporte GPU documentado; para produccion de alto throughput habra que medir el coste de CPU por peticion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/RikkaBotan/NexteraBERTv2-small-sst2-gguf
- Modelo base: https://huggingface.co/RikkaBotan/NexteraBERTv2-small-sst2
- Runtime C++: https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- Grafica de latencia: https://github.com/Rikka-Botan/NexteraBERTv2.cpp/raw/main/assets/speed.png
- X (Twitter) del autor: https://twitter.com/peony__snow
