# RikkaBotan/NexteraBERTv2-extratiny-mnli-gguf

## Resumen

NexteraBERTv2-extratiny-mnli-gguf es la version cuantizada en formato GGUF del clasificador de secuencias RikkaBotan/NexteraBERTv2-extratiny-mnli, un modelo encoder de la familia NexteraBERTv2 afinado para NLI (inferencia de lenguaje natural) sobre pares de frases en ingles. Lo publica RikkaBotan, investigador independiente japones, y resuelve el problema de ejecutar un clasificador BERT-like en CPU sin depender de PyTorch, mediante un runtime C++ propio (NexteraBERTv2.cpp) que consume los pesos GGUF.

El modelo tiene 19.558.677 parametros (aproximadamente 19,6 M), un tamano propio de la gama "extratiny", y se distribuye en seis variantes de cuantizacion (F32, F16, Q8_0, Q6_K, Q5_K_M y Q4_K_M) que ocupan entre 15,5 MiB y 78,0 MiB. Es relevante porque demuestra un caso poco habitual: pesos en contenedor GGUF con cuantizacion ggml que no cargan en llama.cpp —su arquitectura es desconocida para ese runtime— sino en el runtime C++ especifico del autor, con kernels int8 sobre CPU.

La ficha corresponde a una publicacion reciente (creada el 18 de diciembre de 2026, actualizada el 24 de diciembre de 2026) con 404 descargas y 0 likes en el momento de la consulta. La licencia es CC BY-SA 4.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo transformer (familia NexteraBERTv2), tarea de clasificacion de secuencias (sequence-classification) |
| Parametros totales | 19.558.677 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | ingles (en) |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | GGUF (contenedor GGUF con cuantizacion ggml; runtime propietario NexteraBERTv2.cpp) |

Detalle de artefactos publicados:

| Fichero | Tipo | Peso | Tamano |
|---|---|---:|---:|
| `NexteraBERTv2-extratiny-mnli-F32.gguf` | F32 | sin cuantizar | 78,0 MiB |
| `NexteraBERTv2-extratiny-mnli-F16.gguf` | F16 | media precision | 40,9 MiB |
| `NexteraBERTv2-extratiny-mnli-Q8_0.gguf` | Q8_0 | 8 bits | 23,6 MiB |
| `NexteraBERTv2-extratiny-mnli-Q6_K.gguf` | Q6_K | 6 bits | 19,5 MiB |
| `NexteraBERTv2-extratiny-mnli-Q5_K_M.gguf` | Q5_K_M | 5 bits, proyecciones de salida a 6 bits | 17,4 MiB |
| `NexteraBERTv2-extratiny-mnli-Q4_K_M.gguf` | Q4_K_M | 4 bits, proyecciones de salida a 6 bits | 15,5 MiB |

## Arquitectura y entrenamiento

El modelo es un encoder de la familia NexteraBERTv2 afinado para clasificacion de secuencias en la tarea MNLI. La model card no detalla el numero de capas, dimensiones ocultas, cabezas de atencion ni la composicion del dataset de entrenamiento, ni si se emplearon tecnicas de RLHF o DPO; esa informacion figura en la card del modelo base RikkaBotan/NexteraBERTv2-extratiny-mnli, no en esta.

La innovacion tecnica destacable esta en el empaquetado y la ejecucion. Cada fichero GGUF es autocontenido: incluye pesos, hiperparametros, tokenizador y la cabeza de clasificacion. Solo se cuantizan las matrices bidimensionales de las capas lineales y la matriz de embeddings; las normalizaciones, kernels de convolucion, sesgos y tensores pequenos permanecen en float de 32 bits. Las cuantizaciones de tipo K requieren filas con un numero de pesos multiplo de 256, y el resto de filas usan el tipo uniforme mas cercano (la regla de llama.cpp). En el runtime C++, las activaciones de los tipos cuantizados se cuantizan adicionalmente a 8 bits.

## Capacidades

- Clasificacion de secuencias en ingles: inferencia de relacion entre dos frases (NLI) y clasificacion de una frase (el ejemplo de uso permite omitir la segunda frase).
- Devuelve logits de clasificacion mediante la API del runtime (`model.logits(...)`).
- Ejecucion en CPU sin PyTorch, con kernels int8 para los tipos cuantizados.
- Carga autocontenida del tokenizador, hiperparametros y cabeza dentro del propio fichero GGUF.
- No dispone de generacion de texto, razonamiento generativo, codigo, matematicas, vision, tool calling ni capacidades de agente: es un encoder discriminativo.
- Sin capacidades multilingues mas alla del ingles declarado.

## Casos de uso

- Filtrado de pares de frases en pipelines de deduplicacion de corpus: el modelo evalua si dos frases en ingles son equivalentes o se contradicen y permite descartar pares redundantes antes de indexarlos, con un coste de CPU minimo.
- Clasificacion de intenciones o etiquetado ligero en servicios de backend: al pesar 15,5 MiB en Q4_K_M y no requerir PyTorch, se puede embeber en microservicios sin GPU.
- Moderacion basica de contenidos en ingles: clasificacion binaria de pares (consulta, respuesta) para detectar contradicciones o incoherencias en pipelines de atencion automatizada.
- Verificacion de consistencia en bases de conocimiento: comprobacion de que una afirmacion y un fragmento documental mantienen una relacion de entailment antes de almacenar la respuesta.
- Preprocesado de datasets de entrenamiento en entornos sin GPU ni aceleracion: los ficheros Q4_K_M y Q5_K_M se ejecutan solo con CPU y ocupan menos de 20 MiB en disco.
- Integracion en aplicaciones de escritorio o embebidas: al ser C++ con bindings de Python y no depender de frameworks pesados, encaja en herramientas locales de revision de texto.
- Experimentacion comparativa de cuantizacion: los seis formatos publicados permiten medir la perdida de exactitud frente a fp32 en la misma tarea.

## Benchmarks y rendimiento

La model card publica una comparativa de exactitud frente al modelo en fp32, medida sobre 500 ejemplos de validacion (posiciones enmascaradas para un encoder) y des-cuantizando cada fichero en el mismo modelo PyTorch. Las puntuaciones distintas del coseno estan multiplicadas por 100.

| Tipo de fichero | Exactitud | Concordancia con fp32 | Coseno con fp32 |
|---|---:|---:|---:|
| PyTorch fp32 | 78,80 | - | - |
| F32 | 78,80 | 100,00 | 1,0000 |
| F16 | 78,80 | 100,00 | 1,0000 |
| Q8_0 | 78,80 | 100,00 | 1,0000 |
| Q6_K | 79,00 | 99,60 | 0,9997 |
| Q5_K_M | 78,80 | 99,40 | 0,9989 |
| Q4_K_M | 78,40 | 97,60 | 0,9923 |

La model card indica ademas que, en el runtime C++ (con activaciones cuantizadas a 8 bits), Q8_0 se mantiene a menos de 0,4 puntos del fp32 y Q4_K_M a menos de 1,3 puntos en los modelos comprobados.

No se publican resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, al no ser tareas de generacion.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo se ejecuta en CPU. El peso en disco va de 15,5 MiB (Q4_K_M) a 78,0 MiB (F32).
- GPU recomendadas: no disponible; la model card describe ejecucion en CPU con el runtime C++.
- Cabe en cualquier equipo consumer: incluso en Raspberry Pi o sistemas embebidos, por el tamano de los ficheros y la ausencia de dependencias de framework.
- Opciones de despliegue: runtime C++ de NexteraBERTv2.cpp (`nexterabertv2-cli` o su binding de Python `nexterabertv2_cpp`). Los ficheros no cargan en `llama-server` ni en `llama-embedding`, porque llama.cpp no reconoce esta arquitectura. La propia card indica que `python/nexterabert_v2_gguf.py` permite cargar el fichero en el modelo PyTorch, pero des-cuantizado (menor en disco, no mas rapido).
- Latencia y throughput: la model card mide con un Core Ultra 7 265K y 18 hilos, en los encoders en ingles extratiny/small/base. Q4_K_M en el runtime C++ es 2,3x a 5,0x mas rapido que el modelo de PyTorch fp32 (2,0x a 3,5x para un lote de 8). Todos los tipos cuantizados corren a la misma velocidad, porque comparten el kernel int8; el tipo solo cambia tamano y exactitud.

## Comparativa con modelos similares

La informacion disponible no proporciona comparativas con otros modelos; se incluyen como referencia los mismos modelos encoders de la familia mencionados en los datos de velocidad de la model card.

| Modelo | Parametros | Contexto | Exactitud (MNLI de la muestra) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| NexteraBERTv2-extratiny-mnli-gguf (Q4_K_M) | 19,6 M | no disponible | 78,40 | cc-by-sa-4.0 | GGUF, solo runtime NexteraBERTv2.cpp |
| NexteraBERTv2-extratiny-mnli-gguf (Q8_0) | 19,6 M | no disponible | 78,80 | cc-by-sa-4.0 | GGUF, solo runtime NexteraBERTv2.cpp |
| NexteraBERTv2-extratiny-mnli (base, sin cuantizar) | 19,6 M | no disponible | 78,80 (fp32) | cc-by-sa-4.0 | Hugging Face, formato PyTorch |
| NexteraBERTv2 small / base encoders (en) | no disponible | no disponible | no disponible | no disponible | mencionados solo en los datos de velocidad |

## Limitaciones y advertencias

- Solo ingles: el campo de idiomas declara unicamente `en`.
- No funciona con llama.cpp: la arquitectura NexteraBERTv2 no es conocida por `llama-server` ni `llama-embedding`, por lo que no se puede cargar en el ecosistema habitual de Ollama, llama.cpp ni derivados.
- Dependencia de un runtime propio y poco extendido (NexteraBERTv2.cpp), con 404 descargas en el Hub, lo que limita el soporte comunitario y el mantenimiento.
- Licencia CC BY-SA 4.0: obliga a atribucion y a compartir las obras derivadas bajo la misma licencia, lo que puede restringir su uso comercial en productos propietarios. La card remite a la del modelo base para el motivo de la licencia.
- Riesgo de sesgo y alucinacion propio de un encoder pequeno entrenado con datos no documentados; la informacion sobre el dataset no esta disponible.
- Exactitud baja en terminos absolutos (78,80 en fp32 sobre los 500 ejemplos medidos), lejos de clasificadores modernos de mayor tamano; la metrica no esta especificada en detalle mas alla de la muestra de validacion.
- Q4_K_M pierde 0,4 puntos de exactitud y reduce la concordancia al 97,60 frente a fp32; Q5_K_M pierde concordancia (99,40) y Q6_K gana 0,20 puntos, lo que indica variabilidad en la medicion.
- La ejecucion de los tipos cuantizados en el runtime C++ cuantiza tambien las activaciones a 8 bits, un modo distinto al de los resultados de exactitud publicados (que fueron obtenidos des-cuantizando en PyTorch).
- La model card no documenta longitud de contexto, hiperparametros del encoder ni el procedimiento de cuantizacion en detalle; cualquier despliegue en produccion debe validar el comportamiento con datos propios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RikkaBotan/NexteraBERTv2-extratiny-mnli-gguf
- Modelo base: https://huggingface.co/RikkaBotan/NexteraBERTv2-extratiny-mnli
- Runtime C++: https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- Grafica de velocidad: https://github.com/Rikka-Botan/NexteraBERTv2.cpp/raw/main/assets/speed.png
- Perfil del autor en X (Twitter): https://twitter.com/peony__snow
- Logo del autor: https://huggingface.co/RikkaBotan/NexteraBERT-Mezzoforte-220M-en/resolve/main/assets/RikkaBotan_Logo.png
