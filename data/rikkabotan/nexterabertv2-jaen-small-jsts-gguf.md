# RikkaBotan/NexteraBERTv2-JaEn-small-jsts-gguf

## Resumen

NexteraBERTv2-JaEn-small-jsts-gguf es la distribucion en formato GGUF de NexteraBERTv2-JaEn-small-jsts, un modelo encoder de clasificacion de secuencias afinado para japones e ingles. Lo publica RikkaBotan, investigador independiente japones, y la cuantizacion la genera la herramienta propia NexteraBERTv2.cpp, un runtime en C++ para esta arquitectura con kernels int8.

El modelo resuelve tareas de text-classification (por ejemplo, puntuacion de similitud entre pares de frases) sobre una arquitectura encoder tipo BERTv2. El repo pesa 0,8 GB e incluye seis archivos GGUF autocontenidos: pesos, hiperparametros, tokenizador y cabeza de clasificacion, desde F32 (333,4 MiB) hasta Q4_K_M (59,5 MiB).

Es relevante ahora porque permite ejecutar el encoder en CPU sin PyTorch: segun el autor, Q4_K_M corre entre 2,3x y 5,0x mas rapido que el modelo PyTorch fp32 en un Core Ultra 7 265K (18 hilos), con una caida de точно alidad inferior a 1,3 puntos. No obstante, los GGUF no son compatibles con llama.cpp, lo que limita su integracion a un runtime especifico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo NexteraBERTv2 (sequence classification) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | Japones (ja), ingles (en) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | GGUF (contenedor propio, kernels ggml) |

Tamanos de los archivos disponibles: F32 333,4 MiB; F16 170,3 MiB; Q8_0 93,8 MiB; Q6_K 76,5 MiB; Q5_K_M 67,8 MiB; Q4_K_M 59,5 MiB. Solo se cuantizan los pesos bidimensionales de las capas lineales y la matriz de embeddings; normas, kernels de convolucion, sesgos y tensores pequenos permanecen en float32.

## Arquitectura y entrenamiento

El modelo es un encoder de clasificacion de secuencias afinado (fine-tuned sequence-classification model) sobre la familia NexteraBERTv2. La cabeza de clasificacion ocupa paralelamente el mismo archivo GGUF, junto con tokenizador e hiperparametros. En la informacion disponible no consta el numero de capas, dimensiones ocultas, atencion, datos de entrenamiento, numero de tokens ni si hubo RLHF, DPO u otro ajuste posterior.

La innovacion principal de esta publicacion es el formato: GGUF akin al de llama.cpp, pero con una arquitectura que llama.cpp no reconoce. Los pesos cuantizados se ejecutan en CPU mediante un kernel int8 del runtime NexteraBERTv2.cpp (CLI o binding Python), sin necesidad de PyTorch. El autor reporta que todos los tipos cuantizados se ejecutan a la misma velocidad, ya que comparten el kernel int8; el tipo solo cambia tamano y precision. Las activaciones de los tipos cuantizados se cuantizan tambien a 8 bits en el runtime C++.

## Capacidades

- Clasificacion de secuencias (pipeline text-classification) en japones e ingles.
- Puntuacion de similitud entre dos frases mediante `model.logits`, con salida utilizable como puntuacion o para tareas de emparejamiento.
- Encoder bidireccional con representaciones contextuales.
- Ejecucion en CPU mediante runtime C++ con binding Python; no requiere PyTorch.
- Carga mediante Hugging Face Hub (`hf_hub_download`) o de forma local.
- Compatibilidad con el modulo `python/nexterabert_v2_gguf.py` para descomprimir los pesos a PyTorch (mas lento, no objetivo principal).
- No soporta tool calling, generacion de texto, agentes, vision ni audio segun la informacion disponible.

## Casos de uso

- Deteccion de duplicados y similitud semantica de articulos en japones e ingles: usar `model.logits` sobre pares de frases para filtrar contenido duplicado en pipelines editoriales o de moderacion, aprovechando el bajo coste de ejecucion en CPU.
- Clasificacion de intenciones en chatbots: etiquetar consultas de usuario en japones/ingles con el encoder afinado, antes de enrutar a un modelo de generacion mas pesado, reduciendo coste y latencia global.
- Moderacion de contenido en foros: clasificar comentarios como apropiados o inapropiados ejecutando la version Q8_0 en un servidor CPU sin GPU.
- Deteccion de spam o phishing en correos bilingues: servir el clasificador en un contenedor C++ con el runtime NexteraBERTv2.cpp, usando el modelo Q4_K_M (59,5 MiB) para despliegues ligeros en edge o Raspberry/Alpine.
- Reranking de resultados de busqueda: puntuar pares (consulta, documento) para reordenar los top-k de un buscador en japones e ingles, con latencia reducida gracias al kernel int8 en CPU.
- Analisis de opiniones o sentimiento en reseñas: clasificar textos de producto o servicio en dos idiomas con el encoder, integrable en un pipeline de procesamiento por lotes.
- Evaluacion academica de robustez de cuantizacion: usar los archivos F32 vs Q4_K_M como referencia para medir el impacto de la cuantizacion en tareas downstream sobre datos propios.

## Benchmarks y rendimiento

El autor compara cada archivo GGUF con el modelo PyTorch fp32 en la misma arquitectura, midiendo correlacion Spearman (x100) y coseno con fp32 sobre 500 ejemplos de validacion con posiciones enmascaradas:

| Modelo | Spearman | Coseno con fp32 |
|---|---:|---:|
| PyTorch fp32 | 88,60 | - |
| F32 | 88,61 | 1,0000 |
| F16 | 88,60 | 1,0000 |
| Q8_0 | 88,62 | 1,0000 |
| Q6_K | 88,64 | 1,0000 |
| Q5_K_M | 88,46 | 0,9999 |
| Q4_K_M | 88,58 | 0,9995 |

Rendimiento en el runtime C++ (Core Ultra 7 265K, 18 hilos, encoders de ejemplo en ingles extratiny/small/base): Q4_K_M es entre 2,3x y 5,0x mas rapido que PyTorch fp32 en una secuencia, y entre 2,0x y 3,5x con batch de 8. No hay resultados de benchmarks estandar publicados (MMLU, GLUE, JSTS u otros) en la informacion disponible.

## Requisitos de hardware

- Ejecucion en CPU con NexteraBERTv2.cpp (`nexterabertv2-cli` o binding Python); no requiere GPU ni PyTorch.
- VRAM/RAM orientativa segun archivo: F32 333,4 MiB, F16 170,3 MiB, Q8_0 93,8 MiB, Q6_K 76,5 MiB, Q5_K_M 67,8 MiB, Q4_K_M 59,5 MiB, mas overhead de activaciones y tokenizador.
- GPU: no disponible; el runtime disponible es CPU con kernel int8. No se documenta backend CUDA/Metal.
- Cabe en GPUs de consumo o entornos sin GPU; para ejecucion en CPU es suficiente un portatil o servidor modesto.
- Despliegue: NexteraBERTv2.cpp (CLI o Python); los GGUF no cargan en llama.cpp (`llama-server`, `llama-embedding`) ni en Ollama/TGI/vLLM segun el autor.
- Latencia y throughput: cifras concretas no publicadas; se indica la grafica del repositorio NexteraBERTv2.cpp (assets/speed.png) y las cifras relativas del apartado de benchmarks.

## Comparativa con modelos similares

No hay modelos directamente equivalentes documentados en la informacion disponible. Como referencia de posicionamiento:

| Modelo | Tamano / formato | Contexto | Licencia | Compatibilidad |
|---|---|---|---|---|
| NexteraBERTv2-JaEn-small-jsts-gguf | 59,5-333,4 MiB, GGUF | no disponible | CC-BY-SA-4.0 | Solo NexteraBERTv2.cpp |
| RikkaBotan/NexteraBERTv2-JaEn-small-jsts | no disponible, pesos PyTorch | no disponible | CC-BY-SA-4.0 | PyTorch |
| Otros encoders japones-ingles (BERT, RoBERTa) | no disponible en la info | no disponible | variable | llama.cpp/PyTorch segun formato |

## Limitaciones y advertencias

- Incompatibilidad critica: los GGUF usan el formato GGUF pero no la arquitectura que conoce llama.cpp; no cargan en `llama-server`, `llama-embedding`, Ollama ni otras herramientas basadas en llama.cpp.
- Dependencia de un runtime concreto: requiere compilar NexteraBERTv2.cpp o usar su binding Python; no es un ecosistema mainstream.
- Licencia CC-BY-SA-4.0: exige atribucion y compartir-igual; puede resultar problematica para uso comercial cerrado. La licencia proviene del modelo base.
- Idiomas: solo japones e ingles; no se documenta soporte multilingue fuera de esos dos idiomas.
- Contexto, datos de entrenamiento y sesgos no documentados; riesgo de alucinacion no aplica directamente al ser un encoder de clasificacion, pero si el posible sesgo en los datos de afinado.
- La cuantizacion int8 de activaciones en el runtime C++ introduce error adicional; se reportan diferencias de hasta 1,3 puntos en Q4_K_M.
- No apto para generacion de texto, tool calling, agentes ni tareas generativas; es exclusivamente un clasificador.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-small-jsts-gguf
- Modelo base: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-small-jsts
- Runtime C++: https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- Grafica de latencia: https://github.com/Rikka-Botan/NexteraBERTv2.cpp/raw/main/assets/speed.png
- Perfil del autor en X: https://twitter.com/peony__snow
