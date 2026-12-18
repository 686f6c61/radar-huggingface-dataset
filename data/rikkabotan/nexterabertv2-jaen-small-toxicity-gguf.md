# RikkaBotan/NexteraBERTv2-JaEn-small-toxicity-gguf

## Resumen

NexteraBERTv2-JaEn-small-toxicity-gguf es la version cuantizada en formato GGUF del modelo RikkaBotan/NexteraBERTv2-JaEn-small-toxicity, un encoder de la familia NexteraBERTv2 ajustado para clasificacion de texto con etiqueta de toxicidad. Lo publica RikkaBotan, investigador independiente japones, y esta orientado a tareas de moderacion y filtrado de contenido en japones e ingles.

El modelo es un encoder small (repo de 0,8 GB, con pesos F32 de 333,4 MiB) con pipeline text-classification y licencia MIT. Su relevancia practica radica en que redistribuye el modelo base en seis niveles de cuantizacion (F32, F16, Q8_0, Q6_K, Q5_K_M y Q4_K_M) que caben en menos de 60 MiB en el caso mas agresivo, manteniendo una concordancia del 100,00 % con el modelo fp32 en 500 ejemplos de validacion.

Un punto critico: los ficheros usan el contenedor GGUF y los formatos de cuantizacion de ggml, pero llama.cpp no reconoce esta arquitectura, por lo que no cargan en llama-server ni en llama-embedding. Solo se cargan mediante el script python/nexterabert_v2_gguf.py del proyecto NexteraBERTv2.cpp, que descomprime los pesos a un modelo PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo BERT (NexteraBERTv2), con cabeza de clasificacion de secuencias |
| Parametros totales | No disponible (pesos F32 de 333,4 MiB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | Japones (ja) e ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (contenedor ggml, autocontenido: pesos, hiperparametros, tokenizer y cabeza) |

## Arquitectura y entrenamiento

El modelo es un encoder de la familia NexteraBERTv2, disenado para clasificacion de secuencias (pipeline text-classification). El modelo base RikkaBotan/NexteraBERTv2-JaEn-small-toxicity esta ajustado para la tarea de toxicidad en japones e ingles; la version GGUF es una conversion cuantizada de ese modelo base, con relacion base_model_relation: quantized.

La cuantizacion solo se aplica a los pesos bidimensionales de las capas lineales y a la matriz de embeddings; las normas, los kernels de convolucion, los sesgos y el resto de tensores pequenos permanecen en float de 32 bits. Los tipos K requieren filas con un numero de pesos multiplo de 256; el resto de filas usa el tipo uniforme mas cercano, siguiendo la regla de llama.cpp. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Clasificacion de texto de secuencias, con cabeza de clasificacion incluida en cada fichero GGUF.
- Deteccion de toxicidad en japones e ingles (tarea objetivo del ajuste).
- Procesamiento de pares de frases (el ejemplo de uso admite dos textos como entrada, con el segundo opcional).
- Tokenizer integrado en el propio fichero GGUF, sin necesidad de descargarlo por separado.
- Inferencia determinista por descompresion a PyTorch; la salida son logits de clasificacion.
- No dispone de generacion de texto, tool calling, capacidades de agente, vision ni audio.

## Casos de uso

- Moderacion de comentarios en plataformas japonesas: el modelo clasifica cada comentario como toxico o no toxico directamente desde el tokenizer integrado, con un coste de almacenamiento inferior a 60 MiB en Q4_K_M.
- Filtrado de resenas de producto en ingles: integrable en un pipeline de preprocesado que descarta o marca resenas antes de mostrarlas, usando el par de frases para comparar la resena con una referencia.
- Deteccion de toxicidad en foros bilingues ja/en: al soportar ambos idiomas, un unico modelo cubre comunidades mixtas sin necesidad de dos clasificadores separados.
- Clasificacion por lotes en entornos con poca memoria: las variantes Q4_K_M (59,5 MiB) y Q5_K_M (67,8 MiB) permiten ejecutar el modelo en CPU o en GPUs de gama baja.
- Experimentacion academica reproducible: la concordancia del 100,00 % con fp32 en 500 ejemplos de validacion (coseno >= 0,9998) permite usar la version cuantizada como sustituto del modelo original en estudios comparativos.
- Servicio de moderacion en un microservicio Python: el script de carga de NexteraBERTv2.cpp devuelve el modelo y el tokenizer para integrarlo en un endpoint de inferencia sin dependencias de llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card solo incluye la comparativa de fidelidad de la cuantizacion frente al modelo fp32:

| Tipo de fichero | Concordancia con fp32 (%) | Coseno con fp32 |
|---|---:|---:|
| PyTorch fp32 | - | - |
| F32 | 100,00 | 1,0000 |
| F16 | 100,00 | 1,0000 |
| Q8_0 | 100,00 | 1,0000 |
| Q6_K | 100,00 | 1,0000 |
| Q5_K_M | 100,00 | 0,9999 |
| Q4_K_M | 100,00 | 0,9998 |

Evaluado con 500 ejemplos de validacion (posiciones enmascaradas para un encoder).

## Requisitos de hardware

- VRAM estimada: inferior a 0,5 GB en cualquier variante; Q4_K_M ocupa 59,5 MiB de pesos y F32 333,4 MiB, mas el overhead de PyTorch al descomprimir.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; tambien ejecutable en CPU, dado el tamano reducido.
- Cabe en cualquier GPU de consumo (RTX 3090, RTX 4090, e incluso GPUs integradas) y en Raspberry Pi o portatiles modestos en las variantes Q4_K_M y Q5_K_M.
- Opciones de despliegue: no compatible con vLLM, llama.cpp, Ollama ni TGI para esta arquitectura; el unico camino documentado es el script python/nexterabert_v2_gguf.py de NexteraBERTv2.cpp, que descomprime a PyTorch.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NexteraBERTv2-JaEn-small-toxicity-gguf | No disponible (F32 333,4 MiB) | No disponible | Clasificacion de toxicidad ja/en | MIT | GGUF en HF, carga via NexteraBERTv2.cpp |
| NexteraBERTv2-JaEn-small-toxicity (base) | No disponible | No disponible | Clasificacion de toxicidad ja/en | MIT | Pesos originales en HF |
| Otros clasificadores de toxicidad ja/en | No disponible | No disponible | Clasificacion de toxicidad | Variable | Variable |

No se dispone de datos comparativos de rendimiento frente a alternativas concretas en la informacion proporcionada.

## Limitaciones y advertencias

- Los ficheros GGUF no cargan en llama-server, llama-embedding ni en el resto del ecosistema llama.cpp: la arquitectura no esta soportada por esa herramienta.
- La unica via de carga documentada es el script Python de NexteraBERTv2.cpp, que descomprime los pesos a PyTorch; esto anade una dependencia externa y un paso de descompresion en memoria.
- No hay datos publicados sobre sesgos, tasas de alucinacion ni metricas de precision/recall en la tarea de toxicidad.
- La longitud de contexto no esta documentada; no se puede asumir una ventana concreta para entradas largas.
- El soporte linguistico se limita a japones e ingles; el rendimiento en otros idiomas no esta evaluado.
- La licencia MIT permite uso comercial, pero no se especifican restricciones adicionales ni condiciones de atribucion mas alla de las propias de MIT.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion ni validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-small-toxicity-gguf
- Modelo base: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-small-toxicity
- Repositorio NexteraBERTv2.cpp: https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- Perfil del autor en X (Twitter): https://twitter.com/peony__snow
