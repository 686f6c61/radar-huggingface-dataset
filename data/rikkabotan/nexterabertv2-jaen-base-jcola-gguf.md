# RikkaBotan/NexteraBERTv2-JaEn-base-jcola-gguf

## Resumen

NexteraBERTv2-JaEn-base-jcola-gguf es la version cuantizada en formato GGUF del modelo de clasificacion de secuencias NexteraBERTv2-JaEn-base-jcola, desarrollado por RikkaBotan, un investigador independiente japones especializado en procesamiento de lenguaje natural. El modelo original esta entrenado para tareas de clasificacion de texto en japones e ingles, y esta publicacion ofrece sus pesos en seis niveles de cuantizacion (desde F32 sin cuantizar hasta Q4_K_M de 4 bits) dentro de archivos autocontenidos que incluyen pesos, hiperparametros, tokenizador y cabeza de clasificacion.

La particularidad de esta publicacion es que, aunque emplea el contenedor GGUF y los formatos de cuantizacion de ggml (los mismos que usa llama.cpp), la arquitectura NexteraBERTv2 no es reconocida por llama.cpp, por lo que estos archivos no cargan en `llama-server` ni en `llama-embedding`. Se ejecutan en CPU mediante el runtime en C++ del proyecto NexteraBERTv2.cpp, sin necesidad de PyTorch, con kernels int8. Con 174,2 MiB en Q8_0 y 112,4 MiB en Q4_K_M, es un modelo base de encoder muy ligero, pensado para inferencia en CPU con baja latencia.

Su relevancia actual reside en la combinacion de un encoder japones-ingles de tamano base con un runtime C++ especializado que acelera la inferencia entre 2,3x y 5,0x respecto a PyTorch fp32 en un solo hilo de secuencia, manteniendo la precision dentro de 0,4 puntos (Q8_0) y 1,3 puntos (Q4_K_M) respecto al modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo BERT (NexteraBERTv2) con cabeza de clasificacion de secuencias |
| Parametros totales | No disponible de forma explicita; el archivo F32 pesa 633,5 MiB (aproximadamente 166 M de parametros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | Japones (ja), ingles (en) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | GGUF (contenedor ggml), pesos de capas lineales y matriz de embedding cuantizados; normas, kernels de convolucion, sesgos y tensores pequenos en float32 |

## Arquitectura y entrenamiento

El modelo base es NexteraBERTv2-JaEn-base-jcola, un encoder de la familia NexteraBERTv2 ajustado para clasificacion de secuencias en japones e ingles. No se dispone de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; la informacion disponible solo indica que es un modelo fine-tuned de clasificacion de secuencias.

La innovacion tecnica de esta publicacion es el proceso de cuantizacion, realizado con NexteraBERTv2.cpp. Solo se cuantizan los pesos bidimensionales de las capas lineales y la matriz de embedding, mientras que normas, kernels de convolucion, sesgos y otros tensores pequenos permanecen en float32. Los tipos K requieren filas multiplos de 256 pesos y, para el resto de filas, se aplica el tipo uniforme mas cercano segun la regla de llama.cpp. El runtime C++ cuantiza tambien las activaciones de los tipos cuantizados a 8 bits y ejecuta los tipos cuantizados sobre un kernel int8, lo que explica que todos los tipos cuantizados corran a la misma velocidad: el tipo solo cambia el tamano en disco y la precision.

## Capacidades

- Clasificacion de secuencias de texto en japones e ingles mediante cabeza de clasificacion incluida en el propio archivo GGUF.
- Inferencia en CPU sin dependencias de PyTorch gracias al runtime C++ `nexterabertv2-cli` y su binding de Python.
- Ejecucion con tipos cuantizados sobre kernel int8, con velocidad identica entre Q8_0, Q6_K, Q5_K_M y Q4_K_M.
- Carga alternativa en PyTorch mediante de-cuantizacion con `python/nexterabert_v2_gguf.py` del repositorio NexteraBERTv2.cpp.
- No dispone de generacion de texto, tool calling, capacidades de agente ni multimodalidad; su pipeline es exclusivamente `text-classification`.

## Casos de uso

- Clasificacion de resenas o comentarios en japones e ingles en servicios de atencion al cliente: el modelo devuelve logits por clase (por ejemplo, sentimiento o categoria) desde un archivo de 112,4 MiB en Q4_K_M que puede ejecutarse en servidores sin GPU.
- Moderacion de contenido en plataformas bilingues japones-ingles: al ser un encoder ligero y autocontenido, permite desplegar la clasificacion como microservicio en CPU con baja latencia y sin infraestructura de aceleracion.
- Enrutado de tickets de soporte por idioma y categoria: la cabeza de clasificacion incluida en el GGUF puede emitir probabilidades por clase para dirigir cada ticket al equipo adecuado.
- Clasificacion de pares de frases (tareas tipo NLI o similitud): la API `model.logits("first sentence", "second sentence")` documentada en la model card admite una segunda frase opcional, lo que permite tareas de comparacion de pares.
- Integracion en pipelines embebidos o de borde: el runtime C++ sin PyTorch y los archivos de 112-174 MiB permiten incluir el clasificador en entornos con poca memoria y sin GPU.
- Evaluacion rapida en investigacion NLP: la disponibilidad de seis niveles de cuantizacion con tablas de acuerdo con fp32 (99,6% a 100%) facilita experimentar con el compromiso entre tamano y precision.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K u otros). La unica tabla disponible es la fidelidad de cada cuantizacion frente al modelo PyTorch fp32, medida sobre 500 ejemplos de validacion:

| Tipo de archivo | Acuerdo con fp32 | Coseno con fp32 |
|---|---:|---:|
| F32 | 100,00 | 1,0000 |
| F16 | 100,00 | 1,0000 |
| Q8_0 | 99,80 | 1,0000 |
| Q6_K | 99,60 | 0,9998 |
| Q5_K_M | 100,00 | 0,9995 |
| Q4_K_M | 100,00 | 0,9987 |

Ademas, en latencia de CPU (Core Ultra 7 265K, 18 hilos) sobre encoders ingleses extratiny/small/base, Q4_K_M en el runtime C++ es entre 2,3x y 5,0x mas rapido que PyTorch fp32 (2,0x a 3,5x con batch de 8).

## Requisitos de hardware

- VRAM: no aplica; el modelo esta pensado para inferencia en CPU. En caso de ejecutarlo en PyTorch de-cuantizado, el archivo F32 ocupa 633,5 MiB en memoria ademas de la activacion y el overhead del framework.
- Tamanos en disco por cuantizacion: F32 633,5 MiB, F16 320,8 MiB, Q8_0 174,2 MiB, Q6_K 142,5 MiB, Q5_K_M 127,0 MiB, Q4_K_M 112,4 MiB.
- GPU recomendadas: no aplica al runtime C++ (orientado a CPU); en PyTorch cualquier GPU con al menos 1-2 GB de VRAM puede ejecutar el modelo F32 o F16.
- Consumidor: cabe en cualquier equipo, incluidos portatiles y sistemas embebidos, gracias a los archivos de 112-174 MiB.
- Opciones de despliegue: `nexterabertv2-cli` y binding de Python del repositorio NexteraBERTv2.cpp; alternativa en PyTorch con `python/nexterabert_v2_gguf.py`. No es compatible con vLLM, llama.cpp, llama-server, llama-embedding, Ollama ni TGI, porque estas herramientas no reconocen la arquitectura NexteraBERTv2.
- Latencia y throughput: el runtime C++ con kernel int8 es entre 2,3x y 5,0x mas rapido que PyTorch fp32 en un solo hilo de secuencia (Core Ultra 7 265K, 18 hilos); todos los tipos cuantizados tienen la misma velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NexteraBERTv2-JaEn-base-jcola-gguf | ~166 M (estimado por 633,5 MiB en F32) | no disponible | GGUF + runtime C++ propio | CC-BY-SA-4.0 | Hugging Face (978 descargas) |
| NexteraBERTv2-JaEn-base-jcola | no disponible en la informacion | no disponible | PyTorch / safetensors (no confirmado) | CC-BY-SA-4.0 | Hugging Face |
| Modelos BERT base bilingues ja-en | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo con otros modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Los archivos GGUF no cargan en llama.cpp ni en herramientas basadas en el (llama-server, llama-embedding, Ollama); requieren el runtime C++ de NexteraBERTv2.cpp o la ruta de de-cuantizacion en PyTorch.
- El modelo solo cubre japones e ingles; no hay soporte declarado para otros idiomas.
- Al ser un modelo de clasificacion de secuencias, no genera texto ni admite tool calling ni razonamiento multi-paso.
- La licencia CC-BY-SA-4.0 es de tipo copyleft: el uso comercial y derivado es posible, pero obliga a atribuir y a compartir las obras derivadas bajo la misma licencia.
- No se han publicado datos sobre sesgos, tasas de alucinacion (menos aplicable al ser un clasificador) ni evaluaciones de seguridad.
- La cuantizacion Q4_K_M introduce una desviacion maxima de 1,3 puntos respecto a fp32 en los modelos comprobados; en aplicaciones sensibles a la precision conviene usar Q8_0 o F16.
- La longitud maxima de contexto no se documenta en la informacion disponible; debe verificarse antes de desplegar sobre textos largos.
- El repositorio tiene 0 likes y 978 descargas, lo que indica un uso limitado y escasa validacion externa de la comunidad.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-base-jcola-gguf
- Modelo base original: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-base-jcola
- Repositorio del runtime C++: https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- Grafica de latencia del runtime C++ frente a PyTorch: https://github.com/Rikka-Botan/NexteraBERTv2.cpp/raw/main/assets/speed.png
- Perfil del autor en X (Twitter): https://twitter.com/peony__snow
- Logo del autor: https://huggingface.co/RikkaBotan/NexteraBERT-Mezzoforte-220M-en/resolve/main/assets/RikkaBotan_Logo.png
