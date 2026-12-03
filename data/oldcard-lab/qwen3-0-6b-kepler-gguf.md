# oldcard-lab/Qwen3-0.6B-Kepler-GGUF

## Resumen

Qwen3-0.6B-Kepler-GGUF es una redistribucion cuantizada del modelo Qwen3-0.6B de Alibaba Qwen, publicada por oldcard-lab. No se trata de un modelo nuevo ni de un fine-tuning: el autor ha recuantizado el GGUF Q8_0 original de Qwen a formatos Q4_K_M y Q5_K_M para poder ejercitar los kernels de generacion Kepler en su suite de pruebas sobre GPUs antiguas con CUDA 10.2. El modelo base es un transformer denso de 596.049.920 parametros (aproximadamente 0,6 mil millones), disenado para generacion de texto conversacional y razonamiento ligero.

La relevancia de esta publicacion es fundamentalmente de infraestructura, no de calidad de modelo. El objetivo declarado es validar que una implementacion de llama.cpp compilada para CUDA 10.2 (el repositorio llama-cuda102 de oldcard-lab) puede ejecutar generacion correctamente en tarjetas graficas legacy como la GTX 650 Ti de 1 GB y la GTX 680 de 2 GB, tanto en Linux como en Windows 11. Por tanto, resulta util para desarrolladores que mantienen hardware antiguo o entornos con drivers CUDA fijados y necesitan una referencia reproducible de pesos y comandos de inferencia.

El repositorio ocupa 0,8 GB y contiene dos ficheros GGUF con hashes SHA-256 documentados, lo que facilita la verificacion de integridad en pipelines de CI. La licencia Apache 2.0 del modelo base se conserva en esta redistribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3-0.6B) |
| Parametros totales | 596.049.920 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (la receta de ejemplo usa -c 1024) |
| Tipos de cuantizacion | Q4_K_M (396.704.416 bytes) y Q5_K_M (444.414.624 bytes), derivadas de Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-0.6B, un transformer denso de la familia Qwen3. Esta publicacion no aporta informacion sobre el entrenamiento original: no se detallan el numero de tokens, la composicion del dataset ni si hubo fases de RLHF o DPO. Tampoco se documentan innovaciones arquitectonicas especificas del modelo base en la model card de esta redistribucion.

La aportacion tecnica de oldcard-lab se limita al proceso de cuantizacion: parte del GGUF Q8_0 publicado por Qwen (con hash de commit 1eaf4d9657fe65ad10a51eab76a8db5b363bddaa) y genera dos variantes K-quant. El interes esta en que estas variantes se han validado contra kernels de generacion Kepler compilados para CUDA 10.2, con parametros de ejecucion concretos: `-ngl 99` (todas las capas en GPU), `-fa off` (flash attention desactivada), `-c 1024` de contexto, `-ub 128` de batch de prompt y `--temp 0` para decodificacion determinista en las pruebas.

## Capacidades

- Generacion de texto autoregresiva en formato conversacional, heredada de Qwen3-0.6B.
- Razonamiento basico y respuesta a instrucciones, limitado por el tamano del modelo.
- Generacion de codigo y matematicas sencillas, aunque sin datos de benchmark que lo cuantifiquen en esta publicacion.
- No se documenta soporte de tool calling ni function calling en la informacion proporcionada.
- No se documentan capacidades de agente o razonamiento multi-paso.
- No se documentan capacidades multilingues especificas.
- No se documentan modos especiales (thinking, vision, audio) en esta model card.
- Compatibilidad con endpoints (tag `endpoints_compatible`) para despliegue en infraestructura tipo Hugging Face.

## Casos de uso

- Validacion de kernels CUDA legacy: usar los GGUF Q4_K_M o Q5_K_M como entrada fija y reproducible para comprobar que una build de llama.cpp con CUDA 10.2 genera tokens correctamente en GPUs Kepler. Los hashes SHA-256 permiten fijar la version exacta de los pesos en CI.
- Smoke test en GPUs de 1-2 GB: el comando de ejemplo de la model card esta pensado para una GTX 650 Ti de 1 GB, lo que permite verificar rapidamente que un driver, una build y una tarjeta funcionan juntos antes de escalar a modelos mayores.
- Pruebas de regresion multiplataforma: el autor reporta que el modelo pasa la puerta de release completa en Linux y Windows 11 sobre GTX 680, de modo que sirve como caso de prueba comun entre ambos sistemas operativos.
- Referencia de cuantizacion: util para comparar el comportamiento de Q4_K_M frente a Q5_K_M derivadas del mismo Q8_0, aislando el efecto de la cuantizacion del resto de variables.
- Entornos con drivers congelados: en despliegues donde no se puede actualizar CUDA por encima de 10.2, este modelo y el repositorio asociado ofrecen una ruta documentada de inferencia en GPU.
- Experimentacion docente o de laboratorio: un modelo de 0,6 mil millones de parametros en 400-450 MB permite montar ejercicios de inferencia local en hardware modesto sin depender de servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card remite a una pagina de resultados del repositorio GitHub (docs/RESULTS.md) que contiene mediciones de ejecucion de los kernels, no evaluaciones de capacidad del modelo. No se reproducen cifras aqui para no inventar datos.

## Requisitos de hardware

- VRAM estimada: el fichero Q4_K_M ocupa 396.704.416 bytes (unos 378 MiB) y el Q5_K_M 444.414.624 bytes (unos 424 MiB); a ello hay que sumar la memoria del contexto y de las estructuras de inferencia, por lo que encaja en GPUs de 1 GB con contexto reducido.
- GPUs validadas por el autor: GTX 650 Ti (1 GB) y GTX 680 (2 GB), ambas con CUDA 10.2, en Linux y Windows 11.
- Cabe en GPUs de consumo antiguas y en cualquier GPU moderna con holgura; tambien puede ejecutarse en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp (build especifica del repositorio oldcard-lab/llama-cuda102); no se documentan otras opciones como vLLM, TGI u Ollama en la informacion proporcionada.
- Parametros de ejecucion de referencia: `-ngl 99 -fa off -c 1024 -ub 128 --temp 0`.
- Latencia y throughput: no disponibles en la informacion proporcionada; las cifras estan en la pagina de resultados del repositorio enlazado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| oldcard-lab/Qwen3-0.6B-Kepler-GGUF | 596 M | no disponible | GGUF Q4_K_M / Q5_K_M | Apache 2.0 | Redistribucion para pruebas en CUDA 10.2 |
| Qwen/Qwen3-0.6B | 596 M | no disponible | safetensors | Apache 2.0 | Modelo base original |
| Qwen/Qwen3-0.6B-GGUF | 596 M | no disponible | GGUF (incluye Q8_0) | Apache 2.0 | GGUF oficial del que deriva esta recuantizacion |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada, ya que solo cambia el formato y el nivel de cuantizacion, no los pesos entrenados.

## Limitaciones y advertencias

- No es un modelo nuevo: cualquier limitacion de calidad, sesgo o alucinacion de Qwen3-0.6B se hereda integramente.
- Con 0,6 mil millones de parametros, la capacidad de razonamiento, codigo y conocimiento factual es limitada; no es adecuado para tareas de produccion que exijan precision alta.
- La cuantizacion a Q4_K_M y Q5_K_M introduce perdida adicional respecto al Q8_0 original; el autor no publica una evaluacion de esa degradacion.
- La model card no documenta sesgos conocidos, idiomas soportados ni comportamiento multilingue.
- El contexto de ejemplo es de 1024 tokens; no se confirma cual es la ventana maxima real en esta build.
- El soporte esta atado a una build concreta de llama.cpp para CUDA 10.2; no se garantiza compatibilidad con versiones actuales de llama.cpp ni con otros runtimes.
- Aunque la licencia es Apache 2.0 y permite uso comercial, el proposito declarado es de pruebas de infraestructura, no de despliegue de producto.
- No hay informacion sobre tool calling ni integracion con frameworks de agentes; no debe asumirse su disponibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oldcard-lab/Qwen3-0.6B-Kepler-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- GGUF oficial de Qwen (Q8_0 de origen): https://huggingface.co/Qwen/Qwen3-0.6B-GGUF/blob/1eaf4d9657fe65ad10a51eab76a8db5b363bddaa/Qwen3-0.6B-Q8_0.gguf
- Repositorio de build y pruebas: https://github.com/oldcard-lab/llama-cuda102
- Resultados de benchmark del autor: https://github.com/oldcard-lab/llama-cuda102/blob/main/docs/RESULTS.md
- Perfiles de memoria para Windows: https://github.com/oldcard-lab/llama-cuda102/blob/main/docs/WINDOWS-PROFILES.md
- Resultados en GTX 680 (Linux): https://github.com/oldcard-lab/llama-cuda102/blob/main/docs/RESULTS.md#geforce-gtx-680-on-linux-2026-12-02
- Resultados en GTX 680 (Windows 11): https://github.com/oldcard-lab/llama-cuda102/blob/main/docs/RESULTS.md#geforce-gtx-680-on-windows-11-2026-12-02
