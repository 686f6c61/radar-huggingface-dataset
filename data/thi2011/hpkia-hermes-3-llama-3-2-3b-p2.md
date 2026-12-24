# Thi2011/HPKIA-Hermes-3-Llama-3.2-3B-p2

## Resumen

HPKIA-Hermes-3-Llama-3.2-3B-p2 es una version comprimida del modelo NousResearch/Hermes-3-Llama-3.2-3B, publicada por el usuario Thi2011 dentro del ecosistema HPKIA v2.0. No se trata de un modelo nuevo ni de un ajuste fino adicional: es el mismo checkpoint de 3B parametros de arquitectura Llama reformateado en un contenedor binario propio (`.hpkia v2.0`) que emplea cuantizacion asimetrica mediante RVQ (residual vector quantization) sobre una transformada de Hadamard FWHT128, junto con un runtime especifico acelerado con Triton.

El problema que aborda es el del despliegue de modelos de 3B en GPU de consumo con 8 GB de VRAM, ofreciendo un perfil de compresion `p2` (atencion en FP8 y FFN con RVQ G=4, L=2) empaquetado desde el GGUF Q8_0 del modelo original. El resultado es un unico fichero binario de 2.139,87 MB, sin pickle y listo para `mmap`, con metricas reportadas de 10,3 s de carga y 57,7-58,7 tok/s en una RTX 5060 de 8 GB bajo Windows WDDM con `max_seq=8192`.

Su relevancia hoy es, por tanto, metodologica mas que de capacidad: demuestra una via alternativa de compresion con runtime propio que no depende de GGUF/llama.cpp ni de safetensors. El repo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que debe tratarse como un artefacto experimental de un solo autor, no como una distribucion consolidada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama (RoPE intercalado, autodeteccion de ChatML) |
| Parametros totales | 3B (heredados de NousResearch/Hermes-3-Llama-3.2-3B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | Hasta 8192 tokens en la configuracion medida (`max_seq=8192`); la ventana nativa del modelo base es 128K segun la documentacion de Llama 3.2, no verificada en este contenedor |
| Tipos de cuantizacion | Perfil `p2`: atencion en FP8, FFN con RVQ asimetrico G=4 L=2, bloques 0 y salida con L=3; empaquetado desde Q8_0 GGUF |
| Idiomas soportados | no disponibles en la model card |
| Licencia | llama3.2 (pesos); el motor HPKIA se distribuye bajo Apache-2.0 |
| Formato de pesos | Contenedor binario propietario `.hpkia v2.0` (`hermes3_llama32_3b_p2.hpkia`, 2.139,87 MB), sin pickle y compatible con `mmap` |

## Arquitectura y entrenamiento

El modelo base es Hermes-3-Llama-3.2-3B, un modelo denso Llama de 3B parametros afinado por NousResearch sobre Llama 3.2 de Meta. La model card de este repositorio no aporta datos de entrenamiento: no se indica numero de tokens, composicion del dataset ni uso de RLHF, DPO u otros esquemas de alineamiento. Tampoco se describen innovaciones en el modelo en si.

Lo que aporta esta ficha como informacion tecnica especifica es la capa de compresion: HPKIA v2.0 aplica una transformada rapida de Walsh-Hadamard (`FWHT128`) para decorrelacionar activaciones y pesos antes de aplicar cuantizacion vectorial residual asimetrica (`RVQ`) en las capas FFN, mientras que la atencion se mantiene en FP8. Los bloques 0 y la capa de salida usan un numero mayor de etapas residuales (L=3) para limitar la perdida de calidad en las capas mas sensibles. El runtime de referencia, denominado Hardware-Aware Triton Runtime, esta implementado en Triton y existe tambien un runtime nativo en Go/CUDA (`hpkia.exe` y `hpkia-worker-v3.exe`) que elimina las dependencias de Python y Triton.

## Capacidades

- Generacion de texto autoregresiva en ingles y otros idiomas heredados del modelo base; el contenedor no documenta la lista concreta de idiomas.
- Razonamiento y matematicas basicas, con el tono de asistente de Hermes-3.
- Generacion de codigo: la model card cita una prueba cualitativa con una solucion correcta en Python (`agrupar_anagramas`).
- Salida estructurada en JSON valido, segun la suite cualitativa reportada por el autor.
- Autodeteccion de formato ChatML y parada limpia en el token EOS `<|im_end|>`.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido en la model card de este repositorio. Tampoco se mencionan etiquetas think.

## Casos de uso

- Prototipado de inferencia en GPU de consumo con 8 GB: el contenedor ocupa 2.139,87 MB y cabe en tarjetas como la RTX 5060 citada, por lo que sirve para experimentar con modelos de 3B en equipos domesticos sin entrar en el ecosistema GGUF.
- Evaluacion de tecnicas de compresion: investigadores que comparan RVQ sobre FWHT128 frente a cuantizacion escalar o GGUF pueden usar este perfil `p2` como punto de referencia reproducible en el motor de referencia.
- Despliegue minimo sin Python: el runtime nativo Go/CUDA (`hpkia.exe` con `hpkia-worker-v3.exe`) permite ejecutar el modelo como proceso aislado en Windows, util para entornos donde no se quiere instalar la pila de PyTorch.
- Generacion de codigo asistida en local: con 57,7-58,7 tok/s de decodificacion y salida JSON valida, el modelo es viable para autocompletado o generacion de scripts en scripts y utilidades internas.
- Clasificacion y extraccion de informacion con salida estructurada: la salida JSON verificada permite usarlo como extractor en pipelines de datos donde el volumen no justifica una API de pago.
- Chat de proposito general con contexto medio: con `max_seq=8192` y KV en BF16, admite conversaciones multi-turno de longitud moderada en un unico fichero mapeado en memoria.
- Tests de integracion de runtimes propios: el comando `engine.v2_triton bench` con pruebas `speed,prefill` sirve para validar rendimiento antes de integrar el motor en un proyecto mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos numericos reportados son de ejecucion en una RTX 5060 de 8 GB con Windows WDDM:

| Metrica | Valor | Entorno |
|---|---|---|
| Tiempo de carga | 10,3 s | RTX 5060 8 GB, Windows WDDM, `max_seq=8192`, KV BF16 |
| Velocidad de decodificacion | 57,7 - 58,7 tok/s | mismo entorno |
| Calidad cualitativa | Codigo Python correcto, JSON valido, parada EOS correcta | suite CLI del autor |
| Tamano del contenedor | 2.139,87 MB | fichero `.hpkia` p2 |

## Requisitos de hardware

- VRAM: aproximadamente 2,1 GB solo para los pesos comprimidos; sumando KV cache en BF16 para 8192 tokens y activaciones, el entorno de prueba cabe en 8 GB.
- GPU recomendadas: RTX 5060 de 8 GB es la unica configuracion validada en la documentacion; por el tamano, deberia caber en cualquier GPU con 8 GB o mas, si bien no hay confirmacion del autor para otras tarjetas.
- Cabe en GPU de consumo: si, al menos en la RTX 5060 de 8 GB mencionada.
- Opciones de despliegue: runtime nativo Go/CUDA (`hpkia.exe` + `hpkia-worker-v3.exe`, v3.x) o toolchain Python/Triton (`engine.v2_triton`). No es compatible con vLLM, llama.cpp, Ollama ni TGI, ya que el formato `.hpkia` es propietario.
- Latencia y throughput: 10,3 s de carga y 57,7-58,7 tok/s de decodificacion en el entorno citado. No hay datos de prefill ni de latencia p50/p99.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HPKIA-Hermes-3-Llama-3.2-3B-p2 | 3B | 8192 medidos | `.hpkia` (RVQ + FWHT128) | llama3.2 (pesos) / Apache-2.0 (motor) | 0 descargas, 0 likes; autor unico |
| NousResearch/Hermes-3-Llama-3.2-3B | 3B | 128K en el modelo base | safetensors / GGUF | llama3.2 | Modelo base oficial, ampliamente distribuido |
| Llama 3.2 3B Instruct (Meta) | 3B | 128K | safetensors / GGUF | llama3.2 | Distribucion oficial |
| GGUF Q8_0 de Hermes-3-Llama-3.2-3B | 3B | 128K (segun runtime) | GGUF | llama3.2 | Compatible con llama.cpp, Ollama y vLLM |

El diferencial frente a las alternativas no es de capacidad sino de formato y runtime: el modelo de 3B es identico, pero este repositorio solo es utilizable con el motor HPKIA.

## Limitaciones y advertencias

- Repositorio con 0 descargas y 0 likes y un solo autor: no hay validacion independiente de las metricas de velocidad ni de la calidad tras la compresion RVQ.
- No se han publicado evaluaciones de perplejidad ni de benchmarks que cuantifiquen la perdida de calidad del perfil `p2` frente al modelo base en FP16 o al GGUF Q8_0.
- La cuantizacion con RVQ en FFN y FP8 en atencion puede degradar tareas sensibles como matematicas o generacion de codigo larga; no hay datos que lo midan.
- El formato `.hpkia` es propietario: no hay soporte en vLLM, llama.cpp, Ollama, TGI ni en el ecosistema transformers, lo que bloquea su integracion en infraestructura estandar.
- La lista de idiomas no esta documentada en la model card; no se puede asumir un buen rendimiento en castellano sin evaluarlo.
- Licencia llama3.2 sobre los pesos: implica la politica de uso aceptable de Llama 3.2, que debe cumplirse en cualquier uso comercial.
- La unica medicion de rendimiento es en Windows con WDDM y en una RTX 5060; el comportamiento en Linux, CUDA con drivers de datacenter o con otras GPU no esta verificado.
- La autodeteccion de ChatML es una funcionalidad del runtime, no del modelo; prompts fuera de ese formato pueden degradar la calidad de la salida.
- El modelo base Hermes-3 no documenta soporte verificado de tool calling en esta ficha, por lo que los flujos de agentes deben validarse antes de usarlos en produccion.
- No hay informacion sobre sesgos del modelo en el repositorio; deben considerarse los sesgos ya conocidos de la familia Llama 3.2.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Thi2011/HPKIA-Hermes-3-Llama-3.2-3B-p2
- Modelo base: https://huggingface.co/NousResearch/Hermes-3-Llama-3.2-3B
- Motor HPKIA (GitHub): https://github.com/thiag02011/HPKIA
- Releases del runtime nativo: https://github.com/thiag02011/HPKIA/releases
