# RikkaBotan/NexteraBERTv2-extratiny-mnli-gguf

## Resumen

NexteraBERTv2-extratiny-mnli-gguf es la version cuantizada en formato GGUF de NexteraBERTv2-extratiny-mnli, un modelo encoder de clasificacion de secuencias (NLI, inferencia de lenguaje natural) afinado por el autor independiente RikkaBotan. El modelo base tiene 19.558.677 parametros y esta orientado a tareas de clasificacion de texto en ingles, con la etiqueta de pipeline `text-classification`.

La relevancia de esta publicacion radica en que ofrece el modelo en seis variantes de cuantizacion (F32, F16, Q8_0, Q6_K, Q5_K_M y Q4_K_M) dentro de un contenedor GGUF autocontenido que incluye pesos, hiperparametros, tokenizer y cabeza de clasificacion. La variante mas pequena, Q4_K_M, ocupa 15,5 MiB, lo que permite ejecutar el modelo en entornos con recursos muy limitados.

Una advertencia tecnica importante: aunque los ficheros usan el contenedor GGUF y los formatos de cuantizacion de ggml, la arquitectura NexteraBERTv2 no es conocida por llama.cpp, por lo que estos ficheros no cargan en `llama-server` ni en `llama-embedding`. Se cargan mediante el script `python/nexterabert_v2_gguf.py` del repositorio NexteraBERTv2.cpp, que desquantiza los pesos a un modelo PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder (NexteraBERTv2) |
| Parametros totales | 19.558.677 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | Ingles (en) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | GGUF (contenedor ggml) |

## Arquitectura y entrenamiento

El modelo es un encoder de la familia NexteraBERTv2, segun las etiquetas del repositorio (`nexterabert_v2`, `encoder`). El modelo base es un fine-tuning para clasificacion de secuencias (MNLI), aunque la informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica destacable de esta publicacion es el proceso de cuantizacion: solo se cuantizan los pesos bidimensionales de las capas lineales y la matriz de embeddings; las normas, kernels de convolucion, biases y otros tensores pequenos permanecen en float de 32 bits. Los tipos K requieren filas de un multiplo de 256 pesos; el resto de filas usan el tipo uniforme mas cercano, siguiendo la regla de llama.cpp. El autor reporta que cada fichero se desquantiza y ejecuta en el mismo modelo PyTorch que los pesos originales, de modo que la unica diferencia es la cuantizacion.

## Capacidades

- Clasificacion de secuencias de texto en ingles (pipeline `text-classification`).
- Tareas de inferencia de lenguaje natural (NLI) derivadas del fine-tuning MNLI.
- Procesamiento de pares de frases: el tokenizer acepta dos cadenas (`"first sentence"`, `"second sentence"`) o una sola.
- Ejecucion con pesos cuantizados de 4 a 32 bits con perdida de precision controlada.
- Carga autocontenida: cada fichero GGUF incluye pesos, hiperparametros, tokenizer y cabeza del modelo.
- No se documentan capacidades de generacion de texto, tool calling, agentes, vision, audio ni modo de razonamiento.

## Casos de uso

- Clasificacion de pares de frases en pipelines de NLP: el modelo puede evaluar relaciones de inferencia o contradiccion entre dos textos, aprovechando el fine-tuning MNLI y su tamano reducido para ejecutarse en CPU.
- Filtrado de contenido en entornos embebidos: con la variante Q4_K_M (15,5 MiB) el modelo cabe en dispositivos con memoria muy limitada y puede clasificar texto en tiempo real sin GPU.
- Prototipado rapido de tareas de clasificacion: los seis niveles de cuantizacion permiten comparar el equilibrio entre precision y tamano (de 78,0 MiB en F32 a 15,5 MiB en Q4_K_M) antes de fijar una variante para produccion.
- Validacion de calidad de datos: el modelo puede usarse para etiquetar o filtrar pares de frases en conjuntos de entrenamiento en ingles, con una precision reportada de 78,80 en el conjunto de validacion para F32, F16 y Q8_0.
- Integracion en aplicaciones Python con PyTorch: mediante `nexterabert_v2_gguf.load_model` se obtiene el modelo, tokenizer y metadatos en un unico paso, lo que simplifica el despliegue en scripts de investigacion.
- Experimentacion con cuantizacion en encoders: el repositorio sirve como referencia para estudiar el impacto de Q4_K_M (97,60 de acuerdo con fp32) frente a Q8_0 (100,00 de acuerdo) en tareas de clasificacion.

## Benchmarks y rendimiento

El autor publica resultados de precision frente al modelo fp32 en 500 ejemplos de validacion (posiciones enmascaradas para un encoder). Las puntuaciones distintas del coseno estan multiplicadas por 100.

| Fichero | Precision | Acuerdo con fp32 | Coseno con fp32 |
|---|---:|---:|---:|
| PyTorch fp32 | 78,80 | - | - |
| F32 | 78,80 | 100,00 | 1,0000 |
| F16 | 78,80 | 100,00 | 1,0000 |
| Q8_0 | 78,80 | 100,00 | 1,0000 |
| Q6_K | 79,00 | 99,60 | 0,9997 |
| Q5_K_M | 78,80 | 99,40 | 0,9989 |
| Q4_K_M | 78,40 | 97,60 | 0,9923 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MiB en todas las variantes; el fichero mayor (F32) ocupa 78,0 MiB y el menor (Q4_K_M) 15,5 MiB.
- GPU recomendadas: no se especifican; por el tamano del modelo, cualquier GPU consumer es suficiente y la ejecucion en CPU es viable.
- Cabe en cualquier GPU consumer (RTX 4090, RTX 3060, etc.) y en dispositivos sin GPU.
- Opciones de despliegue: no es compatible con vLLM, llama.cpp, Ollama ni TGI, ya que llama.cpp no reconoce la arquitectura NexteraBERTv2. La carga se realiza mediante `python/nexterabert_v2_gguf.py` del repositorio NexteraBERTv2.cpp, que desquantiza a PyTorch.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Como referencia del mismo autor y familia, el modelo base sin cuantizar es RikkaBotan/NexteraBERTv2-extratiny-mnli, del que esta publicacion es la version GGUF cuantizada.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| NexteraBERTv2-extratiny-mnli-gguf | 19.558.677 | No disponible | CC-BY-SA-4.0 | GGUF |
| NexteraBERTv2-extratiny-mnli (base) | 19.558.677 | No disponible | CC-BY-SA-4.0 | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Riesgo de alucinacion: al ser un modelo de clasificacion (encoder) y no de generacion, el riesgo de alucinacion de texto no aplica del mismo modo, pero la precision reportada en validacion es de 78,80 (F32), lo que implica una tasa de error no despreciable en la tarea MNLI.
- Limitaciones de contexto o idioma: el modelo solo soporta ingles (`en`); la longitud de contexto no esta documentada.
- Restricciones de licencia: CC-BY-SA-4.0 exige atribucion y compartir bajo la misma licencia las obras derivadas; el autor indica que cuantizar los pesos no cambia sus terminos. Es necesario revisar las implicaciones para uso comercial.
- Caveat de produccion: los ficheros GGUF no cargan en llama.cpp ni en servidores compatibles (`llama-server`, `llama-embedding`); requieren el script de carga especifico de NexteraBERTv2.cpp y PyTorch.
- La cuantizacion Q4_K_M reduce el acuerdo con fp32 al 97,60 y la precision a 78,40, frente al 78,80 de las variantes F32, F16 y Q8_0.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/RikkaBotan/NexteraBERTv2-extratiny-mnli-gguf
- Modelo base: https://huggingface.co/RikkaBotan/NexteraBERTv2-extratiny-mnli
- Repositorio NexteraBERTv2.cpp: https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- Perfil del autor en X (Twitter): https://twitter.com/peony__snow
- Logo del autor: https://huggingface.co/RikkaBotan/NexteraBERT-Mezzoforte-220M-en/resolve/main/assets/RikkaBotan_Logo.png
