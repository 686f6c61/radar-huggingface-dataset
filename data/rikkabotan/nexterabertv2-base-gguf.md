# RikkaBotan/NexteraBERTv2-base-gguf

## Resumen

NexteraBERTv2-base-gguf es la version cuantizada en formato GGUF del modelo encoder RikkaBotan/NexteraBERTv2-base, un transformer tipo BERT con cabeza de masked language modeling (MLM) desarrollado por RikkaBotan, un investigador independiente japones. El paquete incluye seis ficheros GGUF autocontenidos (pesos, hiperparametros, tokenizer y cabeza del modelo) que cubren desde precision completa F32 hasta cuantizacion de 4 bits Q4_K_M. Con 128.799.126 parametros, esta orientado a tareas de fill-mask y generacion de embeddings para textos en ingles.

La particularidad tecnica es que estos GGUF no se cargan en llama.cpp, pese a usar su contenedor y sus tipos de cuantizacion ggml. El modelo requiere el runtime C++ propio del proyecto NexteraBERTv2.cpp (binario `nexterabertv2-cli` o su binding de Python), que ejecuta los tipos cuantizados sobre un kernel int8 en CPU sin necesidad de PyTorch. Es relevante para desarrolladores que quieren inferencia de un encoder BERT en entornos sin GPU y con huella de memoria reducida: el fichero Q4_K_M ocupa 90,8 MiB y se ejecuta entre 2,3x y 5,0x mas rapido que el modelo PyTorch fp32 en un Core Ultra 7 265K con 18 hilos.

El registro en el Hub tiene 525 descargas y ningun "like", fue creado el 18 de diciembre de 2026 y actualizado el 24 de diciembre de 2026. Se publica bajo licencia MIT y soporta unicamente ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer tipo BERT con cabeza de masked language modeling (MLM); detalles internos de capas y dimensiones no disponibles |
| Parametros totales | 128.799.126 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (contenedor ggml); no compatible con llama.cpp, requiere NexteraBERTv2.cpp |

## Arquitectura y entrenamiento

Se trata de un encoder denso de 128,8 millones de parametros con cabeza MLM, cuantizado a partir de RikkaBotan/NexteraBERTv2-base segun el esquema de cuantizacion de ggml que usa llama.cpp. Solo se cuantizan los pesos bidimensionales de las capas lineales y la matriz de embeddings; las normalizaciones, kernels de convolucion, sesgos y tensores pequenos permanecen en float de 32 bits. Los tipos K exigen filas de un multiplo de 256 pesos, y el resto de filas usa el tipo uniforme mas cercano siguiendo la regla de llama.cpp. Cada fichero GGUF es autocontenido: incluye pesos, hiperparametros, tokenizer y cabeza del modelo.

No se dispone de informacion sobre el corpus de entrenamiento, el numero de tokens, la composicion del dataset ni si hubo tecnicas de alineacion como RLHF o DPO en la model card consultada. La model card si documenta la metodologia de evaluacion de la cuantizacion: cada fichero se desacopla y se ejecuta en el mismo modelo PyTorch que los pesos originales, de modo que la unica diferencia sea la cuantizacion de los pesos. El runtime C++ ademas cuantiza las activaciones de los tipos cuantizados a 8 bits.

## Capacidades

- Relleno de token enmascarado (fill-mask) en ingles: dado un texto con marcas `[MASK]`, devuelve los candidatos mas probables.
- Generacion de embeddings: el binding de Python expone `encode`, con mean pooling y normalizacion L2, util para similitud semantica y recuperacion.
- Ejecucion en CPU sin PyTorch mediante el runtime C++ de NexteraBERTv2.cpp o su binding de Python.
- Carga alternativa en PyTorch mediante `python/nexterabert_v2_gguf.py`, que desacopla los pesos al modelo original.
- No soporta generacion de texto libre autoregresiva, tool calling, razonamiento multi-paso, agentes ni vision: al ser un encoder MLM no es el tipo de modelo adecuado para esas tareas.
- Capacidades multilingues limitadas al ingles segun los metadatos del propio modelo.

## Casos de uso

- Clasificacion de texto y extraccion de features: usar `encode` para obtener representaciones L2-normalizadas y alimentar un clasificador ligero en un servicio sin GPU donde el fichero Q4_K_M (90,8 MiB) cubre toda la huella de pesos.
- Busqueda semantica y recuperacion en ingles: generar embeddings de documentos y consultas con el runtime C++ en un nodo de CPU y comparar por similitud coseno, explotando que la cuantizacion mantiene coseno de 0,9983 frente a fp32 con Q4_K_M.
- Relleno de plantillas y normalizacion de texto: usar `fill_mask` para completar campos enmascarados en formularios en ingles o corregir tokens en pipelines de preprocesado.
- Inferencia en dispositivos o entornos embebidos: el formato GGUF y el kernel int8 permiten desplegar el encoder en CPU de un solo hilo o en equipos de escritorio modestos sin dependencia de PyTorch.
- Prototipado rapido de modelos aguas abajo: cargar la version F16 (250,2 MiB) en PyTorch via `nexterabert_v2_gguf.py` para afinar cabezas de clasificacion mientras se decide la version a desplegar.
- Evaluacion de precision bajo cuantizacion: usar la tabla de la model card como referencia para elegir tipo (Q8_0 con 0,4 puntos de diferencia en top-1 MLM respecto a fp32 frente a 1,3 para Q4_K_M) en produccion.
- Como baseline para comparar arquitecturas de encoder en ingles sin infraestructura GPU: los benchmarks de latencia de la model card muestran 2,3x a 5,0x de mejora en CPU frente a PyTorch fp32.

## Benchmarks y rendimiento

La model card publica resultados de la evaluacion de MLM con 1370 ejemplos de validacion (posiciones enmascaradas para un encoder), comparando cada fichero cuantizado con el modelo fp32 de referencia. Las puntuaciones distintas de la coseno estan multiplicadas por 100.

| Fichero | MLM top-1 | Coincidencia con fp32 | Coseno con fp32 |
|---|---:|---:|---:|
| PyTorch fp32 | 45,47 | - | - |
| F32 | 45,47 | 99,93 | 1,0000 |
| F16 | 45,47 | 100,00 | 1,0000 |
| Q8_0 | 45,40 | 99,27 | 1,0000 |
| Q6_K | 45,55 | 96,28 | 0,9997 |
| Q5_K_M | 45,33 | 94,38 | 0,9994 |
| Q4_K_M | 45,18 | 90,36 | 0,9983 |

En cuanto a velocidad, todas las variantes cuantizadas corren a la misma velocidad porque comparten el kernel int8; el tipo solo cambia tamano y precision. En un Core Ultra 7 265K con 18 hilos, Q4_K_M en el runtime C++ es entre 2,3x y 5,0x mas rapido que el modelo PyTorch fp32 en una secuencia, y entre 2,0x y 3,5x con un batch de 8. No se han publicado resultados en benchmarks estandar como MMLU, GLUE ni SQuAD en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU por diseno: el runtime C++ usa kernel int8 y no necesita GPU ni PyTorch.
- Huella de memoria de pesos segun fichero: F32 494,8 MiB; F16 250,2 MiB; Q8_0 135,6 MiB; Q6_K 112,1 MiB; Q5_K_M 101,2 MiB; Q4_K_M 90,8 MiB.
- Cabe holgadamente en cualquier equipo de escritorio o portatil moderno, incluso con CPU de gama media; con Q4_K_M la huella de pesos es inferior a 100 MiB.
- GPU: al ser un encoder pequeno y ejecutarse por CPU en NexteraBERTv2.cpp, no se publican requisitos de GPU; no se dispone de datos de throughput en GPU.
- Opciones de despliegue: NexteraBERTv2.cpp (`nexterabertv2-cli` o binding Python) por CPU; `nexterabert_v2_gguf.py` para cargar en PyTorch (desacoplado, menor en disco pero no mas rapido); vLLM, TGI, llama.cpp u Ollama no son compatibles con esta arquitectura.
- Latencia y throughput: latencia relativa por secuencia de 45 a 87 ms segun variante; throughput absoluto no disponible. En la comparativa relativa frente a PyTorch fp32, Q4_K_M es 2,3x-5,0x mas rapido en secuencia unica y 2,0x-3,5x en batch de 8.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato desplegable | Notas |
|---|---|---|---|---|---|
| NexteraBERTv2-base-gguf | 128,8 M | No disponible | MIT | GGUF (runtime propio) | Requiere NexteraBERTv2.cpp; sin soporte llama.cpp |
| BERT-base-uncased (referencia clasica) | ~110 M | 512 tokens (tipico) | Apache 2.0 | safetensors, PyTorch | Ecosistema amplio, no requiere runtime C++ |
| DistilBERT-base | ~66 M | 512 tokens (tipico) | Apache 2.0 | safetensors, PyTorch | Menor coste computacional, ecosistema estandar |
| RoBERTa-base | ~125 M | 512 tokens (tipico) | MIT | safetensors, PyTorch | Entrenamiento mas prolongado, buena precision en ingles |

Los datos de contexto y parametros de los modelos de referencia son valores tipicos de la familia BERT; no se han publicado comparativas directas entre NexteraBERTv2-base y esos modelos en la informacion disponible, por lo que no es posible afirmar superioridad ni inferioridad en benchmarks.

## Limitaciones y advertencias

- No es compatible con llama.cpp ni con los servidores y bibliotecas derivadas (`llama-server`, `llama-embedding`, Ollama, vLLM): cargarlos ahi falla. El despliegue exige compilar NexteraBERTv2.cpp o usar su binding de Python.
- Solo soporta ingles; los metadatos declaran `language: en`. Cualquier uso multilingue no esta respaldado por la model card.
- Al ser un encoder MLM no genera texto libre ni es apto para tareas conversacionales, agentes o tool calling.
- Los modelos cuantizados introducen degradacion medible: Q4_K_M baja a 45,18 frente a 45,47 en MLM top-1 y la coincidencia con fp32 cae al 90,36 %, si bien la similitud coseno se mantiene en 0,9983. Para aplicaciones sensibles a la precision conviene usar Q8_0 o F16.
- No se documenta la composicion del dataset de entrenamiento ni si hubo sesgos o filtrados; no se puede descartar la presencia de sesgos hereditarios del corpus original.
- No se publican resultados en benchmarks estandar (MMLU, GLUE, SQuAD), asi que la comparacion con otros encoders se limita a comparativas cualitativas.
- La licencia MIT permite uso comercial, pero el contrato de la version original (RikkaBotan/NexteraBERTv2-base) es la referencia legal: la model card aclara que la cuantizacion no cambia los terminos.
- Se trata de un modelo publicado por un investigador independiente, con 525 descargas y sin "likes"; el soporte y la evolucion futura no estan garantizados.

## Enlaces

- Hugging Face: https://huggingface.co/RikkaBotan/NexteraBERTv2-base-gguf
- Modelo base: https://huggingface.co/RikkaBotan/NexteraBERTv2-base
- Repositorio NexteraBERTv2.cpp: https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- Grafica de latencia: https://github.com/Rikka-Botan/NexteraBERTv2.cpp/raw/main/assets/speed.png
- Perfil del autor en X (Twitter): https://twitter.com/peony__snow
