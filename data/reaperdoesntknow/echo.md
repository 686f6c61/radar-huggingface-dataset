# reaperdoesntknow/echo

## Resumen

echo es un checkpoint de lenguaje de la familia TAMELM publicado por el usuario reaperdoesntknow en Hugging Face. Se presenta explicitamente como un modelo de concepto e investigacion, no como un modelo listo para produccion: la propia model card advierte que los nombres de arquitectura y los campos de configuracion describen la implementacion, no una capacidad de razonamiento demostrada ni resultados de benchmarks. El repositorio incluye pesos, configuracion, tokenizer y codigo de modelado propio (`modeling_tamelm.py`), por lo que requiere ejecucion con codigo remoto.

La arquitectura declarada es `tamelm_two_axis`, con 12 capas, dimension de embedding de 1024, 16 cabezas de query y 4 de key/value, y un componente de mezcla de expertos con 4 expertos y top-k 2. Incorpora ademas un mecanismo de "depth attention" con 16 slots y 8 cabezas sobre una dimension de 768. El modelo tiene 707.140.400 parametros totales segun los safetensors del repositorio, con un tamano de repo de 14,1 GB, coherente con pesos en float32.

Su relevancia es acotada y de caracter exploratorio: interesa a quien investigue variantes arquitectonicas con attention enrutada, attention de profundidad y MoE sin descarte (dropless), no a quien busque un modelo desplegable. No hay datos publicados de entrenamiento, evaluacion ni licencia, lo que limita cualquier uso mas alla del estudio del codigo y los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TAMELM (`tamelm_two_axis`): routed attention, depth attention y dropless MoE |
| Parametros totales | 707.140.400 |
| Parametros activos | no disponible (MoE con 4 expertos y top-k 2; el numero de parametros activos no se publica) |
| Longitud de contexto | 1024 tokens (maximo configurado) |
| Tipos de cuantizacion | no disponible (pesos publicados en float32; no se documentan variantes GGUF, AWQ ni GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | no disponible (no se declara licencia en el repositorio) |
| Formato de pesos | safetensors, con codigo de modelado propio en Python (`modeling_tamelm.py`) |

Otros parametros de configuracion publicados: 12 capas, dimension de embedding 1024, 16 cabezas de query, 4 cabezas de key/value, 4 expertos con top-k 2, dimension oculta de experto 4096, modo de profundidad `attention` con dimension 768, 8 cabezas de profundidad y 16 slots, backend de attention `flex`, backend de expertos `grouped`, vocabulario de 49152 tokens, dtype configurado float32, version de Transformers registrada 5.5.0 y `use_cache` a `false`.

## Arquitectura y entrenamiento

El modelo es un transformer causal con dos ejes de atencion: la atencion secuencial habitual sobre tokens y una "depth attention" que opera sobre 16 slots con dimension 768 y 8 cabezas, segun los campos de `config.json`. La capa de mezcla de expertos es dropless, con 4 expertos de dimension oculta 4096 y enrutamiento top-k 2, lo que implica que cada token activa dos expertos. El backend de attention seleccionado en esta exportacion es `flex` (FlexAttention de PyTorch), mientras que la exportacion separada Echo_R usa `dense`; la model card aclara que esa diferencia de configuracion no establece linaje de entrenamiento ni equivalencia entre pesos.

La implementacion incluye alternativas densas de referencia y aceleracion opcional mediante CUDA FlexAttention y Triton grouped-GEMM, con compatibilidad dependiente del runtime, el hardware y los paquetes instalados. No se documenta receta de entrenamiento: se desconocen datasets y sus licencias, preprocesado, duracion, numero de tokens, optimizador, hardware y criterios de seleccion de checkpoints. Tampoco se declara si hubo RLHF, DPO u otra fase de alineamiento. La model card indica que no se ha validado una receta de carga y generacion de extremo a extremo para esta ficha.

## Capacidades

- Generacion de texto autoregresiva como tarea declarada en el pipeline (`text-generation`).
- Soporte de cache de clave/valor desactivado en la configuracion publicada (`use_cache: false`), lo que penaliza la generacion en secuencia larga.
- Arquitectura con enrutamiento condicional por token (top-k 2 sobre 4 expertos) y atencion de profundidad, orientada a experimentacion arquitectonica.
- Tool calling / function calling: no disponible.
- Razonamiento multi-paso y uso como agente: no documentado ni evaluado.
- Capacidades multilingues: no disponibles; no se declara lista de idiomas.
- Vision, audio o modo de razonamiento explicito: no disponibles.

## Casos de uso

- Investigacion de arquitecturas MoE: el modelo permite estudiar el comportamiento de un enrutador top-k 2 sobre 4 expertos en un transformer pequeno, inspeccionando la distribucion de carga por experto con el codigo incluido.
- Estudio de attention de profundidad: los 16 slots y 8 cabezas del eje de profundidad permiten experimentar con variantes de atencion sobre representaciones internas, comparando contra el backend denso de Echo_R.
- Pruebas de FlexAttention y Triton grouped-GEMM: sirve como banco de pruebas para validar rutas de aceleracion en CUDA y medir su compatibilidad con distintas versiones de PyTorch y Transformers.
- Reproduccion de configuraciones: al incluir `config.json` y `modeling_tamelm.py`, se puede auditar como se traducen los campos de configuracion a modulos ejecutables y detectar discrepancias.
- Docencia y formacion: util para explicar en un entorno controlado como se compone un transformer con MoE y atencion auxiliar, dado su tamano moderado (707 M de parametros) y su contexto corto de 1024 tokens.
- Evaluacion de riesgos de codigo remoto: permite practicar el analisis de repositorios con `auto_map` y `trust_remote_code` antes de habilitar su ejecucion, revisando que hace `modeling_tamelm.py`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card afirma explicitamente que no se declaran puntuaciones de benchmark, mejoras comparativas ni garantias de preparacion para produccion.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en float32 suman aproximadamente 2,8 GB (707 M de parametros x 4 bytes); el repositorio ocupa 14,1 GB, probablemente por artefactos adicionales u optimizadores, no verificados.
- En float16 o bfloat16, los pesos ocuparian en torno a 1,4 GB, mas overhead de activaciones y del codigo de atencion; no hay cifras oficiales.
- GPU recomendadas: no disponibles. Por tamano, cabria en GPUs de consumo con al menos 8 GB de VRAM, pero la compatibilidad de FlexAttention y Triton grouped-GEMM depende del hardware y de los paquetes instalados, y no se ha validado.
- Despliegue: requiere Transformers con `trust_remote_code=True` y el codigo del repositorio; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y la ausencia de cuantizaciones publicadas lo hace improbable sin conversion manual.
- Latencia y throughput: no disponibles. La desactivacion de cache de clave/valor en la configuracion publicada sugiere un coste de generacion mayor del habitual.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria ni datos de rendimiento que permitan una comparacion fundamentada.

## Limitaciones y advertencias

- Modelo de concepto e investigacion: la model card no afirma capacidad de razonamiento ni rendimiento medido; no debe tratarse como modelo listo para produccion.
- Sin receta de entrenamiento ni evaluacion reproducible: se desconocen datos, licencias de datos, tokens vistos y criterios de seleccion de checkpoint.
- Sin licencia declarada: no se puede asumir uso comercial; hay que confirmar los terminos con el propietario del repositorio antes de redistribuir o desplegar.
- Requiere ejecucion de codigo remoto (`auto_map` a `modeling_tamelm.py`): revisar la implementacion y fijar una revision del repositorio antes de habilitar `trust_remote_code`.
- Contexto maximo de 1024 tokens, insuficiente para la mayoria de casos de uso con documentos largos o conversaciones extensas.
- Cache de clave/valor desactivada en la configuracion publicada, lo que degrada la eficiencia en generacion.
- Riesgo de alucinacion, sesgos y contenido inseguro inherente a los modelos de lenguaje; la model card recomienda evaluar exactitud, sesgo, memorizacion y seguridad antes de usar las salidas en una aplicacion.
- Idiomas soportados no documentados: no se puede garantizar un comportamiento correcto en castellano ni en ninguna otra lengua.
- Sin garantia de inferencia independiente del hardware: la compatibilidad de los backends FlexAttention y Triton grouped-GEMM no esta validada de forma general.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/reaperdoesntknow/echo
- Archivos del repositorio: https://huggingface.co/reaperdoesntknow/echo/tree/main
- Configuracion publicada: https://huggingface.co/reaperdoesntknow/echo/blob/main/config.json
- Implementacion del modelo: https://huggingface.co/reaperdoesntknow/echo/blob/main/modeling_tamelm.py
