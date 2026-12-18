# RikkaBotan/NexteraBERTv2-base-mnli-gguf

## Resumen

NexteraBERTv2-base-mnli-gguf es la version cuantizada en formato GGUF del modelo RikkaBotan/NexteraBERTv2-base-mnli, un encoder de la familia NexteraBERTv2 ajustado para clasificacion de secuencias (pipeline text-classification) sobre la tarea MNLI. Lo publica RikkaBotan, investigador independiente japones, y su relevancia radica en que ofrece el modelo en seis niveles de cuantizacion (de F32 a Q4_K_M) con perdida de precision minima respecto al original en fp32.

El modelo cuenta con 128.752.601 parametros y esta orientado a tareas de comprension de lenguaje en ingles. Cada archivo GGUF es autocontenido: incluye pesos, hiperparametros, tokenizador y cabeza de clasificacion. Un detalle tecnico importante es que estos archivos no cargan en llama.cpp ni en `llama-server` o `llama-embedding`, porque llama.cpp no reconoce esta arquitectura; deben cargarse mediante el script `python/nexterabert_v2_gguf.py` del repositorio NexteraBERTv2.cpp, que descomprime los pesos a PyTorch.

La ficha describe un modelo de nicho, con 0 descargas y 0 likes en el momento de la consulta, pero tecnicamente bien documentado en cuanto a fidelidad de cuantizacion y uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo transformer (familia NexteraBERTv2) |
| Parametros totales | 128.752.601 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | en |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | GGUF (contenedor ggml, autocontenido con tokenizador y cabeza) |

## Arquitectura y entrenamiento

El modelo es un encoder de la familia NexteraBERTv2, segun las etiquetas del repositorio (`nexterabert_v2`, `encoder`). Se trata de un modelo base (128,75 M de parametros) ajustado para clasificacion de secuencias, concretamente sobre MNLI (inferencia de lenguaje natural con multiples generos). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; estos datos no aparecen en la model card proporcionada.

La innovacion tecnica destacable de esta publicacion no esta en el entrenamiento sino en la cuantizacion: solo se cuantizan los pesos bidimensionales de las capas lineales y la matriz de embeddings, mientras que las normas, los kernels de convolucion, los sesgos y otros tensores pequenos permanecen en float de 32 bits. Los tipos K requieren filas con un numero de pesos multiplo de 256; el resto de filas usan el tipo uniforme mas cercano, siguiendo la regla de llama.cpp. Esto explica la alta fidelidad respecto al modelo en fp32.

## Capacidades

- Clasificacion de secuencias de texto en ingles (pipeline text-classification).
- Inferencia de relacion entre pares de frases (tarea MNLI: entailment, contradiction, neutral), segun el ajuste del modelo base.
- Procesamiento de entradas de una o dos frases mediante el tokenizador incluido en el archivo GGUF.
- Ejecucion en PyTorch tras descomprimir los pesos con el loader de NexteraBERTv2.cpp.
- No dispone de generacion de texto, tool calling, capacidades de agente, vision ni audio.
- Capacidades multilingues: solo ingles (idioma declarado: en).

## Casos de uso

- Clasificacion de pares de frases en pipelines de NLP: el modelo permite evaluar si una hipotesis se sigue de una premisa (MNLI) en tareas de verificacion de afirmaciones o deteccion de contradicciones, cargando el GGUF Q4_K_M con el loader de NexteraBERTv2.cpp.
- Moderacion y filtrado de contenido basado en reglas de inferencia: se puede usar para comprobar si un texto de usuario contradice una politica definida como premisa, aprovechando la salida de logits de la cabeza de clasificacion.
- Deteccion de duplicados semanticos y relaciones entre documentos: comparando pares de frases con el tokenizador y extrayendo la clase predicha, util en deduplicacion de corpus en ingles.
- Etiquetado automatico de datasets para entrenamiento: el modelo puede anotar pares de frases con etiquetas de inferencia para construir conjuntos de datos de mayor tamano, dado su bajo coste de inferencia (90,6 MiB en Q4_K_M).
- Despliegue en entornos con memoria muy limitada: la version Q4_K_M (90,6 MiB) permite ejecutar clasificacion en CPU o en GPUs de gama baja, con una precision de 88,60 frente a 89,00 del modelo fp32.
- Evaluacion de fidelidad de cuantizacion en investigacion: los archivos permiten reproducir la comparativa de precision y acuerdo con fp32 documentada por el autor, util para estudiar el impacto de la cuantizacion en encoders pequenos.
- Integracion en sistemas de recuperacion aumentada (RAG) para reordenar o validar respuestas: comprobar si un fragmento recuperado implica o contradice la pregunta del usuario antes de pasarlo al generador.

## Benchmarks y rendimiento

Los unicos datos de rendimiento publicados corresponden a la precision del modelo y su fidelidad respecto al original en fp32, medidos sobre 500 ejemplos de validacion (posiciones enmascaradas para un encoder). Las puntuaciones distintas del coseno estan multiplicadas por 100.

| Tipo de archivo | Precision | Acuerdo con fp32 | Coseno con fp32 |
|---|---:|---:|---:|
| PyTorch fp32 | 89,00 | - | - |
| F32 | 89,00 | 100,00 | 1,0000 |
| F16 | 89,00 | 100,00 | 1,0000 |
| Q8_0 | 89,00 | 100,00 | 1,0000 |
| Q6_K | 89,20 | 99,80 | 0,9999 |
| Q5_K_M | 88,60 | 99,20 | 0,9998 |
| Q4_K_M | 88,60 | 99,20 | 0,9993 |

No se han publicado resultados de benchmarks estandar (MMLU, GLUE, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 90,6 MiB (Q4_K_M) y 494,6 MiB (F32) solo para los pesos; hay que sumar la memoria de activaciones y del runtime de PyTorch.
- GPU recomendadas: cualquier GPU consumer con al menos 1-2 GB de VRAM libre es suficiente; el modelo cabe en RTX 4090, RTX 3090, RTX 3060 y GPUs integradas modestas. Tambien es viable en CPU.
- Cabe en consumer GPU: si, practicamente en cualquier GPU moderna, dado su tamano inferior a 0,5 GB en F32.
- Opciones de despliegue: no es compatible con llama.cpp, `llama-server` ni `llama-embedding` (llama.cpp no reconoce la arquitectura). Debe cargarse con `python/nexterabert_v2_gguf.py` del repositorio NexteraBERTv2.cpp, que descomprime los pesos a un modelo PyTorch. No se mencionan integraciones con vLLM, TGI, Ollama ni otros servidores.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NexteraBERTv2-base-mnli-gguf | 128,75 M | no disponible | 89,00 de precision en MNLI (fp32); 88,60 en Q4_K_M | cc-by-sa-4.0 | Hugging Face (GGUF) |
| RikkaBotan/NexteraBERTv2-base-mnli | 128,75 M | no disponible | 89,00 de precision en MNLI | cc-by-sa-4.0 | Hugging Face (pesos originales) |
| RikkaBotan/NexteraBERT-Mezzoforte-220M-en | 220 M (segun nombre) | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos suficientes para comparar con alternativas externas de la misma categoria (por ejemplo, encoders BERT-base ajustados a MNLI) en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues declaradas.
- La licencia cc-by-sa-4.0 impone compartir-al-igual: cualquier obra derivada debe distribuirse bajo la misma licencia, lo que puede ser restrictivo para uso comercial propietario.
- Los archivos GGUF no cargan en llama.cpp ni en sus herramientas estandar (`llama-server`, `llama-embedding`); requieren el loader especifico de NexteraBERTv2.cpp, lo que limita el ecosistema de despliegue disponible.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion (es un clasificador, no un generador) ni sobre datos de entrenamiento que permitan evaluar su robustez fuera de MNLI.
- La longitud de contexto no esta documentada en la model card, por lo que no se puede garantizar el comportamiento con entradas largas.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.
- La cuantizacion Q4_K_M reduce ligeramente la precision (88,60 frente a 89,00) y el acuerdo con fp32 (99,20); para tareas sensibles conviene usar Q8_0 o F16, que mantienen el 100,00 de acuerdo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/RikkaBotan/NexteraBERTv2-base-mnli-gguf
- Modelo base: https://huggingface.co/RikkaBotan/NexteraBERTv2-base-mnli
- Repositorio NexteraBERTv2.cpp: https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- Perfil X (Twitter) del autor: https://twitter.com/peony__snow
- Logo del autor: https://huggingface.co/RikkaBotan/NexteraBERT-Mezzoforte-220M-en/resolve/main/assets/RikkaBotan_Logo.png
