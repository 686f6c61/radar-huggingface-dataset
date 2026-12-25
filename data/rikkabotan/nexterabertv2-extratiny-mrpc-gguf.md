# RikkaBotan/NexteraBERTv2-extratiny-mrpc-gguf

## Resumen
NexteraBERTv2-extratiny-mrpc-gguf es la version cuantizada en formato GGUF del modelo RikkaBotan/NexteraBERTv2-extratiny-mrpc, un encoder afinado para clasificacion de secuencias por pares (tarea MRPC) en ingles. Lo publica RikkaBotan, investigador independiente japones, y esta pensado para ejecutarse en CPU mediante el runtime C++ NexteraBERTv2.cpp, sin necesidad de PyTorch. Con 19.558.420 parametros y un repositorio de 0,2 GB, el modelo es una opcion extremadamente ligera para clasificacion de texto en entornos con recursos limitados.

La relevancia de este lanzamiento es practica: el autor proporciona seis archivos GGUF (de F32 a Q4_K_M) que incluyen pesos, hiperparametros, tokenizador y cabeza de clasificacion en un unico contenedor, de modo que basta descargar un archivo para hacer inferencia. El runtime C++ logra una velocidad entre 2,3 y 5,0 veces superior a la del modelo PyTorch fp32 en CPU para una secuencia, y entre 2,0 y 3,5 veces para lotes de 8, con perdidas de precision de 0,4 y 1,3 puntos en Q8_0 y Q4_K_M respectivamente.

Un punto clave para el desarrollador es que estos GGUF no son compatibles con llama.cpp pese a usar su formato de contenedor: la arquitectura no esta reconocida por herramientas como llama-server o llama-embedding, y hay que usar el runtime propria de NexteraBERTv2.cpp (CLI o binding de Python). La licencia MIT permite uso comercial sin restricciones relevantes.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (NexteraBERTv2), fine-tuned para clasificacion de secuencias |
| Parametros totales | 19.558.420 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (pesos, hiperparametros, tokenizador y cabeza incluidas en el archivo) |

## Arquitectura y entrenamiento
Se trata de un encoder de la familia NexteraBERTv2, derivada del modelo RikkaBotan/NexteraBERTv2-extratiny-mrpc, un clasificador de secuencias afinado para MRPC. El modelo original esta entrenado y evaluado en ingles, y la version publicada minifica los pesos a formatos ggml (los mismos que usa llama.cpp) mediante la herramienta NexteraBERTv2.cpp. La cuantizacion solo afecta a los pesos bidimensionales de las capas lineales y a la matriz de embeddings; las normalizaciones, los kernels de convolucion, los sesgos y otros tensores pequenos permanecen en float de 32 bits.

Los archivos K-type (Q6_K, Q5_K_M, Q4_K_M) requieren filas con un numero de pesos multiplo de 256, aplicandose la regla de llama.cpp de usar el tipo uniforme mas cercano en las filas restantes. No se ha documentado el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF o DPO en la informacion disponible. El runtime C++ aplica ademas cuantizacion a 8 bits sobre las activaciones para los tipos cuantizados, lo que explica las ligeras variaciones de metrica frente al modelo fp32.

## Capacidades
- Clasificacion de pares de frases (segun la tarea MRPC) y clasificacion de texto de una o dos secuencias.
- Inferencia en CPU pura sin dependencias de PyTorch, mediante el runtime C++ del proyecto o su binding de Python.
- Carga autocontenida: cada archivo GGUF incluye pesos, hiperparametros, tokenizador y cabeza de la modelo.
- Uso en entornos de bajos recursos: los archivos van desde 15,5 MiB (Q4_K_M) hasta 78,0 MiB (F32).
- Ejecucion en int8: todos los tipos cuantizados comparten el mismo kernel int8.
- No dispone de generacion de texto, tool calling, agentes, razonamiento multi-paso ni capacidades de vision o audio.
- Soporte limitado al idioma ingles.
- No se documentan capacidades adicionales como modo de pensamiento o multilingue.

## Casos de uso
- Clasificacion de pares de frases en tareas de similitud textual (el fine-tuning original es MRPC): el modelo recibe dos fragmentos de texto y devuelve logits, util para filtros de duplicados, deteccion de parafrasis o analisis de coherencia entre titulares y cuerpo de articulo.
- Preprocesado en pipelines de busqueda y recuperacion: generar una puntuacion de similitud a bajo coste en CPU para reordenar candidatos antes de etapas mas caras, aprovechando la latencia reducida del kernel int8.
- Moderacion o clasificacion binaria de texto en servicios con restricciones de memoria, donde un modelo de 20M de parametros corre en nodos sin GPU.
- Clasificacion en tiempo real dentro de sistemas empotrados o dispositivos de escasa capacidad, usando los 15,5 MiB del archivo Q4_K_M como huella en disco.
- Pipeline de evaluacion de calidad de datasets: entrenar o validar clasificadores ligeros de relacion entre textos con el modelo como backbone, sin necesidad de infraestructura de GPU.
- Integracion en herramientas de procesamiento de lenguaje en C++ o Python que necesiten una dependencia minima y desplegable en un solo archivo, por ejemplo en scripts de limpieza o enriquecimiento de datos.

## Benchmarks y rendimiento
Los resultados documentados en la model card corresponden a la fidelidad tras cuantizacion frente al modelo PyTorch fp32, evaluados sobre 408 ejemplos de validacion con posiciones enmascaradas para un encoder. La metrica F1 y la concordancia estan multiplicadas por 100.

| Tipo de archivo | F1 | Concordancia con fp32 | Coseno con fp32 |
|---|---:|---:|---:|
| PyTorch fp32 | 91,23 | - | - |
| F32 | 91,23 | 100,00 | 1,0000 |
| F16 | 91,23 | 100,00 | 1,0000 |
| Q8_0 | 91,23 | 100,00 | 0,9995 |
| Q6_K | 91,58 | 99,51 | 0,9926 |
| Q5_K_M | 91,42 | 98,77 | 0,9809 |
| Q4_K_M | 91,80 | 97,79 | 0,9572 |

En terminos de velocidad, la model card indica que, en un Core Ultra 7 265K con 18 hilos, Q4_K_M en el runtime C++ es entre 2,3 y 5,0 veces mas rapido que el modelo PyTorch fp32 para una secuencia, y entre 2,0 y 3,5 veces para un lote de 8. Todos los tipos cuantizados corren a la misma velocidad al compartir kernel int8. No se ofrecen resultados en benchmarks estandar de la tarea (por ejemplo, MMLU, HumanEval o GSM8K), que no son aplicables a un encoder de clasificacion de esta escala.

## Requisitos de hardware
- VRAM: no requiere GPU; el repositorio completo ocupa 0,2 GB y el archivo individual pesa entre 15,5 MiB (Q4_K_M) y 78,0 MiB (F32).
- GPU recomendadas: no aplica; el modelo esta disenado para ejecucion en CPU con el runtime C++.
- Cabe en cualquier equipo con CPU, incluidas maquinas sin GPU dedicada; su tamano es compatible con portatiles, mini PC y dispositivos empotrados.
- Opciones de despliegue: runtime C++ NexteraBERTv2.cpp (CLI `nexterabertv2-cli` o binding de Python `nexterabertv2_cpp`), o carga descomprimida en el modelo PyTorch mediante `python/nexterabert_v2_gguf.py`. No es compatible con llama.cpp, llama-server, llama-embedding, vLLM ni Ollama.
- Latencia y throughput: segun la model card, en un Core Ultra 7 265K con 18 hilos, Q4_K_M es 2,3x-5,0x mas rapido que PyTorch fp32 para una secuencia y 2,0x-3,5x para un lote de 8; no se detalgan cifras absolutas en milisegundos en la informacion disponible.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NexteraBERTv2-extratiny-mrpc-gguf | 19.558.420 | no disponible | Clasificacion MRPC en ingles, GGUF int8 en CPU | MIT | Hugging Face (GGUF), runtime propio C++ |
| RikkaBotan/NexteraBERTv2-extratiny-mrpc | 19.558.420 | no disponible | Clasificacion MRPC en ingles (modelo original PyTorch) | MIT | Hugging Face |
| BERT-tiny (2M) o DistilBERT-base | 2M / 66M | 512 | Encoder generalista, requiere fine-tuning | Apache-2.0 (BERT) | Hugging Face, llama.cpp/transformers |
| MiniLM-L6-H384 (22M) | 22.7M | 512 | Encoder generalista para clasificacion y similitud | MIT | Hugging Face, amplia comunidad de herramientas |

La comparativa con modelos de la misma categoria muestra que el GGUF de NexteraBERTv2 destaca por su fidelidad tras cuantizacion y su runtime C++ sin PyTorch, si bien carece del ecosistema general de transformers y de la compatibilidad con llama.cpp que si tienen modelos como MiniLM o DistilBERT.

## Limitaciones y advertencias
- No es compatible con llama.cpp pese a usar formato GGUF: llama-server y llama-embedding no reconocen la arquitectura y el modelo solo se carga en el runtime de NexteraBERTv2.cpp.
- Solo soporta ingles; no se han validado usos en otros idiomas.
- El modelo esta especializado en clasificacion de secuencias (MRPC); no genera texto ni resuelve tareas de razonamiento, codigo o agentes.
- No se documenta la longitud maxima de contexto en la informacion disponible, por lo que los textos largos requieren pruebas propias.
- Al ser un modelo de 20M de parametros, la capacidad de generalizacion es limitada frente a encoders mayores; la calidad fuera de la tarea de fine-tuning (MRPC) no esta avalada por datos.
- Riesgo de alucinacion o predicciones erroneas en textos fuera de dominio: los resultados F1 de 91,23 se obtienen en 408 ejemplos de validacion del dataset MRPC, no en datos generales.
- La cuantizacion Q4_K_M reduce la concordancia con fp32 al 97,79%; en aplicaciones sensibles a la precision conviene usar Q8_0 o F16, con ligeras penalizaciones de tamano.
- Licencia MIT: permite uso comercial y modificacion sin restricciones de copyleft, pero conserva la obligacion de incluir el aviso de copyright y la licencia en las redistribuciones.
- No se documentan sesgos conocidos ni evaluaciones de seguridad; en produccion se recomienda auditar el comportamiento sobre los dominios concretos de aplicacion.

## Enlaces
- Hugging Face del modelo: https://huggingface.co/RikkaBotan/NexteraBERTv2-extratiny-mrpc-gguf
- Modelo base: https://huggingface.co/RikkaBotan/NexteraBERTv2-extratiny-mrpc
- Repositorio del runtime NexteraBERTv2.cpp: https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- Imagen de latencia: https://github.com/Rikka-Botan/NexteraBERTv2.cpp/raw/main/assets/speed.png
- Perfil del autor en X (Twitter): https://twitter.com/peony__snow
- Modelo relacionado del autor: https://huggingface.co/RikkaBotan/NexteraBERT-Mezzoforte-220M-en
