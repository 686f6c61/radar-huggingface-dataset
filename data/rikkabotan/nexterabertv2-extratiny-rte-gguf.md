# RikkaBotan/NexteraBERTv2-extratiny-rte-gguf

## Resumen

NexteraBERTv2-extratiny-rte-gguf es la version cuantizada en formato GGUF del modelo RikkaBotan/NexteraBERTv2-extratiny-rte, un encoder de la familia NexteraBERTv2 ajustado para clasificacion de secuencias (pipeline text-classification) sobre la tarea RTE. Lo publica RikkaBotan, un investigador independiente japones, y esta pensado para inferencia ligera de clasificacion de texto en ingles.

El modelo base tiene aproximadamente 19,56 millones de parametros y se distribuye en seis ficheros GGUF autocontenidos (pesos, hiperparametros, tokenizador y cabeza de clasificacion) que cubren desde F32 hasta Q4_K_M, con tamanos de entre 78,0 MiB y 15,5 MiB. La cuantizacion se ha validado contra el modelo original en fp32 sobre 277 ejemplos de validacion, manteniendo la precision practicamente intacta.

Su relevancia es acotada pero util: demuestra un flujo de cuantizacion reproducible para encoders BERT-like fuera del ecosistema llama.cpp, mediante la herramienta NexteraBERTv2.cpp, y ofrece un clasificador de muy bajo coste para tareas binarias de inferencia textual (RTE) en entornos con recursos minimos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo BERT (familia NexteraBERTv2), con cabeza de clasificacion de secuencias |
| Parametros totales | 19.558.420 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (contenedor ggml; pesos, hiperparametros, tokenizador y cabeza en un unico fichero) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de la familia NexteraBERTv2, derivado de RikkaBotan/NexteraBERTv2-extratiny-rte, que a su vez es un ajuste fino para clasificacion de secuencias sobre la tarea RTE (Reconocimiento de Implicacion Textual). El pipeline declarado es text-classification y el modelo procesa pares de frases (premisa e hipotesis) para producir logits de clasificacion. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica relevante esta en el proceso de cuantizacion: los ficheros GGUF se generan con NexteraBERTv2.cpp y emplean los formatos de cuantizacion de ggml (los mismos que usa llama.cpp), pero llama.cpp no reconoce esta arquitectura. La carga se realiza mediante `python/nexterabert_v2_gguf.py` de NexteraBERTv2.cpp, que descomprime los pesos al modelo PyTorch original. Solo se cuantizan los pesos bidimensionales de las capas lineales y la matriz de embeddings; normas, kernels de convolucion, sesgos y tensores pequenos permanecen en float32. Las cuantizaciones de tipo K requieren filas multiples de 256 pesos; en caso contrario se aplica el tipo uniforme mas cercano, siguiendo la regla de llama.cpp.

## Capacidades

- Clasificacion de secuencias en ingles, en concreto la tarea RTE (implicacion textual entre dos frases).
- Procesamiento de pares de frases (premisa e hipotesis) mediante el tokenizador incluido en cada fichero GGUF.
- Inferencia en precision reducida (hasta 4 bits) con degradacion minima de precision respecto a fp32.
- Carga autocontenida: cada fichero incluye pesos, hiperparametros, tokenizador y cabeza de clasificacion.
- No dispone de generacion de texto, tool calling, capacidades de agente, vision, audio ni modo de razonamiento.

## Casos de uso

- Filtrado de implicacion textual en pipelines de NLP: el modelo clasifica pares de frases para determinar si una hipotesis se sigue de una premisa, util en tareas de verificacion de afirmaciones a pequena escala.
- Clasificacion de bajo coste en CPU: con ficheros de 15,5 a 23,6 MiB en cuantizaciones Q4_K_M a Q8_0, puede ejecutarse en servidores sin GPU para tareas de inferencia textual en lote.
- Prototipado de investigacion sobre cuantizacion de encoders: sirve como caso de estudio reproducible para evaluar el impacto de Q4_K_M, Q5_K_M, Q6_K y Q8_0 frente a fp32 en un encoder BERT-like.
- Integracion en aplicaciones edge o embebidas: el tamano reducido (menos de 80 MiB incluso en F32) permite desplegar el clasificador en dispositivos con memoria limitada.
- Evaluacion comparativa de pipelines GGUF alternativos: al no cargar en llama.cpp, permite probar el flujo de NexteraBERTv2.cpp como alternativa para arquitecturas no soportadas por llama-server.
- Docencia y experimentacion con modelos de 20 millones de parametros: adecuado para demostrar el ciclo completo de ajuste fino, cuantizacion y validacion de precision en un modelo manejable.

## Benchmarks y rendimiento

Datos de precision de la model card sobre 277 ejemplos de validacion (posiciones enmascaradas para un encoder). Las puntuaciones distintas del coseno estan multiplicadas por 100.

| Fichero | Precision | Concordancia con fp32 | Coseno con fp32 |
|---|---:|---:|---:|
| PyTorch fp32 | 72,56 | - | - |
| F32 | 72,56 | 100,00 | 1,0000 |
| F16 | 72,56 | 100,00 | 1,0000 |
| Q8_0 | 72,56 | 100,00 | 0,9995 |
| Q6_K | 72,92 | 98,92 | 0,9784 |
| Q5_K_M | 73,29 | 99,28 | 0,9843 |
| Q4_K_M | 72,92 | 98,19 | 0,9637 |

No se han publicado resultados de benchmarks estandar (MMLU, GLUE, SuperGLUE, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MiB en F32 (78,0 MiB de pesos) y de 15,5 a 23,6 MiB en cuantizaciones Q4_K_M a Q8_0, mas el overhead de PyTorch y del tokenizador.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente; no requiere A100, H100 ni RTX 4090. Funciona en CPU sin problema.
- Cabe en cualquier GPU consumer, incluidas integradas, y en Raspberry Pi o dispositivos similares.
- Opciones de despliegue: no es compatible con llama.cpp, llama-server ni llama-embedding; la carga se realiza con `python/nexterabert_v2_gguf.py` de NexteraBERTv2.cpp, que descomprime los pesos a PyTorch. No se indica soporte para vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NexteraBERTv2-extratiny-rte-gguf | 19,56 M | No disponible | Clasificacion RTE (en) | MIT | GGUF via NexteraBERTv2.cpp |
| RikkaBotan/NexteraBERTv2-extratiny-rte | 19,56 M | No disponible | Clasificacion RTE (en) | MIT | Pesos PyTorch (modelo base) |
| DistilBERT-base-uncased-finetuned-rte | ~66 M | 512 tokens | Clasificacion RTE (en) | Apache 2.0 | Pesos PyTorch, ampliamente soportado |
| BERT-tiny (2 capas, 2 cabezas) | ~4,4 M | 512 tokens | Clasificacion generica (en) | Apache 2.0 | Pesos PyTorch |

La comparativa con DistilBERT y BERT-tiny se ofrece como referencia de categoria (encoders pequenos para clasificacion en ingles); no se dispone de datos de rendimiento comparativos publicados para este modelo.

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues.
- El modelo esta especializado en la tarea RTE; su uso fuera de esa tarea de clasificacion no esta validado.
- La precision absoluta es moderada (72,56 en fp32 sobre 277 ejemplos), por lo que no es adecuado para aplicaciones que requieran alta exactitud.
- Los ficheros GGUF no cargan en llama.cpp, llama-server ni llama-embedding; requieren el cargador especifico de NexteraBERTv2.cpp, lo que limita la portabilidad frente a otros formatos.
- Las cuantizaciones Q6_K y Q4_K_M reducen la concordancia con fp32 por debajo del 99 % (98,92 y 98,19 respectivamente) y el coseno a 0,9784 y 0,9637.
- No se dispone de informacion sobre sesgos, datos de entrenamiento ni evaluaciones de robustez o alucinacion.
- La licencia MIT permite uso comercial, pero el modelo base y el codigo de carga deben verificarse por separado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion externa conocida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RikkaBotan/NexteraBERTv2-extratiny-rte-gguf
- Modelo base: https://huggingface.co/RikkaBotan/NexteraBERTv2-extratiny-rte
- Repositorio NexteraBERTv2.cpp: https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- Perfil del autor en X (Twitter): https://twitter.com/peony__snow
