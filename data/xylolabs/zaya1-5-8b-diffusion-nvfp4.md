# Xylolabs/ZAYA1.5-8B-Diffusion-NVFP4

## Resumen

ZAYA1.5-8B-Diffusion-NVFP4 es una version cuantizada en NVFP4 del modelo Zyphra/ZAYA1.5-8B-Diffusion, publicada por Xylolabs. Se trata de un checkpoint de generacion de texto con arquitectura de mezcla de expertos (MoE) y atencion de tipo CCA, destilado a 4 bits en formato NVFP4 mediante `compressed-tensors`. El modelo base pertenece a la familia ZAYA 1.5 de Zyphra, orientada a tareas de conversacion y generacion de texto.

La relevancia de esta version radica en su reduccion de huella de memoria: los pesos ocupan 8,79 GB repartidos en dos shards mas un fichero `draft-heads.safetensors` de 1,34 GB, frente al checkpoint BF16 original. Esto permite ejecutar un modelo de 8.000 millones de parametros en hardware con VRAM limitada, como una NVIDIA DGX Spark o una GPU de consumo, manteniendo una fidelidad alta respecto al original segun las metricas de divergencia KL publicadas por el autor.

El modelo se distribuye bajo licencia Apache 2.0, es compatible con vLLM y con llama.cpp a traves de los GGUF publicados por el mismo autor, y admite una ventana de contexto maxima de 32.768 tokens en la configuracion de despliegue documentada. Su proposito principal es ofrecer una alternativa de inferencia eficiente en memoria para aplicaciones conversacionales y de generacion de texto en entornos donde el modelo BF16 no cabe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion CCA y cabezas de borrador (draft heads) para decodificacion especulativa |
| Parametros totales | No disponible (el alcance del recuento de parametros no esta verificado; no debe inferirse el tamano de pesos ni la VRAM a partir de el) |
| Parametros activos | No disponible |
| Longitud de contexto | 32.768 tokens (valor configurado en el ejemplo de despliegue con vLLM) |
| Tipos de cuantizacion | NVFP4 (FP4 por grupos de 16 en expertos MoE enrutados); atencion CCA, routers, escalas residuales y embeddings con pesos atados permanecen en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (dos shards del modelo mas `draft-heads.safetensors`), `compressed-tensors` con esquema `nvfp4-pack-quantized`; GGUF disponible en repositorio separado |

## Arquitectura y entrenamiento

El modelo base ZYPHRA/ZAYA1.5-8B-Diffusion emplea una arquitectura de mezcla de expertos (MoE) con atencion CCA (Cross-Causal Attention, segun la nomenclatura del autor) y un mecanismo de "draft heads" almacenado en un fichero separado de 1,34 GB. Esta combinacion sugiere un diseno orientado a decodificacion especulativa o generacion paralela, aunque la model card no detalla el mecanismo exacto. La cuantizacion de Xylolabs aplica FP4 por grupos de 16 a los expertos MoE enrutados, mientras que los componentes sensibles a la precision (atencion CCA, routers, escalas residuales y embeddings atados) se mantienen en BF16 para preservar la fidelidad numerica.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO u otras fases de alineacion. La model card tampoco documenta innovaciones tecnicas adicionales mas alla de la propia cuantizacion NVFP4. La revision upstream utilizada como base es `78515d40` del repositorio Zyphra/ZAYA1.5-8B-Diffusion. La cuantizacion fue realizada por Xylolabs y se distribuye con un aviso de licencia y un fichero NOTICE adicionales.

## Capacidades

- Generacion de texto autoregresiva en modo conversacional, con soporte para plantillas de chat (`Chat` aparece en las metricas de evaluacion).
- Soporte de parser de razonamiento mediante `--reasoning-parser zaya` en vLLM, lo que indica capacidad de modos de razonamiento extendido con etiquetas think.
- Decodificacion especulativa con `--speculative-config '{"method": "single_forward"}'`, que acelera la generacion aprovechando las draft heads del checkpoint.
- Capacidad de procesar contextos largos de hasta 32.768 tokens.
- Ejecucion en cuantizacion W4A16 (pesos en 4 bits, activaciones en 16 bits) y W4A4 (pesos y activaciones en 4 bits) segun la configuracion de despliegue.
- Compatibilidad con el ecosistema `transformers` y con vLLM (version 0.36.0 documentada).
- Generacion de texto en ingles segun las muestras de evaluacion (WikiText-2, Chat, Held-out), aunque no se especifica oficialmente la lista de idiomas soportados.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contextos de hasta 32.768 tokens, lo que permite mantener el historial completo de la interaccion sin truncar, y su formato NVFP4 reduce el coste de VRAM para servir multiples sesiones concurrentes (hasta 24 secuencias segun la configuracion de ejemplo).
- Asistentes conversacionales en hardware de consumo: con 8,79 GB de pesos en FP4, el modelo cabe en GPUs de consumo con 16-24 GB de VRAM, lo que permite desplegar un asistente local sin depender de infraestructura en la nube.
- Generacion de texto en entornos con VRAM limitada: el formato W4A16 reduce el requisito de memoria aproximadamente a la cuarta parte del checkpoint BF16, adecuado para placas como la DGX Spark con 128 GB compartidos donde se configura un 25 % de utilizacion de memoria.
- Razonamiento con modo extendido: el soporte del parser `zaya` en vLLM indica que el modelo puede emitir cadenas de razonamiento internas, util en tareas de analisis, planificacion o resolucion de problemas que requieren pasos intermedios.
- Despliegue de bajo coste en produccion: la cuantizacion NVFP4 con decodificacion especulativa (`single_forward`) busca mantener throughput alto con menor huella de memoria, adecuado para servicios de generacion de texto con presupuesto de GPU restringido.
- Evaluacion e investigacion en cuantizacion: el modelo incluye metricas de divergencia KL y concordancia top-1 frente al checkpoint BF16, lo que lo convierte en un punto de referencia para estudiar el impacto de NVFP4 en modelos MoE.
- Integracion en pipelines con llama.cpp u Ollama: la disponibilidad de GGUF en un repositorio paralelo facilita el despliegue en entornos que no utilizan vLLM, como estaciones de trabajo o servidores sin GPUs de datacenter.

## Benchmarks y rendimiento

Los unicos datos de rendimiento publicados en la model card son metricas de fidelidad de la cuantizacion frente al checkpoint BF16, medidas sobre WikiText-2, Chat y textos Held-out (posiciones 256..510):

| Build | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Mean KL |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 8,79 GB | 0,063732 | 88,02 % | 0,044575 | 91,56 % | 0,055323 | 88,80 % | 0,054543 |
| Xylolabs NVFP4 (W4A4) | 8,79 GB | 0,141838 | 82,39 % | 0,119266 | 86,25 % | 0,160739 | 81,65 % | 0,140614 |
| RTN NVFP4 mismo tamano (W4A16) | 8,79 GB | 0,110525 | 84,40 % | 0,107922 | 86,85 % | 0,155951 | 81,87 % | 0,124800 |
| RTN NVFP4 mismo tamano (W4A4) | 8,79 GB | 0,189201 | 79,65 % | 0,181218 | 82,91 % | 0,258029 | 77,71 % | 0,209483 |

La configuracion W4A16 de Xylolabs obtiene la menor divergencia KL media (0,054543) y la mayor concordancia top-1 (88,80 % de media), superando a las cuantizaciones RTN de referencia. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 13 GB para un contexto completo de 32.768 tokens en la configuracion W4A16 documentada. Los pesos ocupan 8,79 GB (dos shards) mas 1,34 GB de `draft-heads.safetensors`.
- GPU de datacenter recomendada: NVIDIA DGX Spark con vLLM 0.36.0, configurando `--gpu-memory-utilization 0.25` (un cuarto de los 128 GB compartidos). En GPUs mas pequenas este valor debe aumentarse.
- GPUs de consumo: con 8,79 GB de pesos y unos 13 GB para contexto completo, el modelo es desplegable en GPUs de consumo con 16 GB o 24 GB de VRAM (por ejemplo, RTX 4080, RTX 4090), siempre que se ajuste la utilizacion de memoria.
- Opciones de despliegue: vLLM (con `--reasoning-parser zaya` y `--speculative-config single_forward`), llama.cpp mediante el repositorio GGUF de Xylolabs, y el ecosistema `transformers` (formato `compressed-tensors`).
- Latencia y throughput: no se publican cifras concretas de latencia ni de tokens por segundo. La configuracion de ejemplo permite hasta 24 secuencias concurrentes (`--max-num-seqs 24`) con 32.768 tokens de contexto maximo.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables de la misma categoria en la informacion proporcionada. Las unicas comparaciones publicadas son frente a las cuantizaciones RTN de referencia del mismo checkpoint base, resumidas a continuacion:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento (Mean KL) |
|---|---|---|---|---|---|
| Xylolabs ZAYA1.5-8B-Diffusion-NVFP4 (W4A16) | No disponible | 32.768 | Apache 2.0 | Hugging Face | 0,054543 |
| RTN NVFP4 mismo tamano (W4A16) | No disponible | No disponible | No disponible | No disponible | 0,124800 |
| RTN NVFP4 mismo tamano (W4A4) | No disponible | No disponible | No disponible | No disponible | 0,209483 |

No se han identificado en la informacion disponible alternativas de la misma categoria (mismo tamano o misma tarea) para comparar parametros, contexto, rendimiento, licencia y disponibilidad.

## Limitaciones y advertencias

- No se dispone de informacion sobre sesgos del modelo base ni sobre sesgos introducidos por la cuantizacion.
- Riesgo de alucinacion: inherente a los modelos de generacion de texto; no se han publicado evaluaciones especificas de factibilidad o tasas de alucinacion para esta version cuantizada.
- Idiomas: la lista oficial de idiomas soportados no esta disponible; las metricas publicadas se basan en textos en ingles (WikiText-2, Chat, Held-out).
- Contexto: la ventana maxima documentada es de 32.768 tokens y depende de la configuracion de despliegue (`--max-model-len`); contextos mayores no estan garantizados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben revisarse el fichero LICENSE y el fichero NOTICE del repositorio por las modificaciones introducidas por Xylolabs.
- Caveat de cuantizacion: la precision degrada significativamente en modo W4A4 (Mean KL 0,140614 frente a 0,054543 en W4A16); para produccion se recomienda W4A16 salvo que el ahorro de memoria compense la perdida de fidelidad.
- El recuento de parametros no esta verificado y no debe usarse para inferir tamano de pesos ni VRAM; los datos de peso (8,79 GB) y de memoria (13 GB para contexto completo) provienen de la model card del autor.
- El fichero `draft-heads.safetensors` mantiene cabezas auxiliares en BF16, lo que aumenta la huella total respecto a un checkpoint puramente FP4.
- La configuracion de despliegue documentada se ha probado con vLLM 0.36.0 sobre DGX Spark; otras combinaciones de hardware y versiones no estan verificadas en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/ZAYA1.5-8B-Diffusion-NVFP4
- Modelo base: https://huggingface.co/Zyphra/ZAYA1.5-8B-Diffusion
- Revision upstream: https://huggingface.co/Zyphra/ZAYA1.5-8B-Diffusion/tree/78515d407392a24f39c3791254ec3e149de85153
- GGUF: https://huggingface.co/Xylolabs/ZAYA1.5-8B-Diffusion-GGUF
- Guia de despliegue Model Zoo: https://modelzoo.xylolabs.com/m/zaya1.5-8b-diffusion-nvfp4/
- Repositorio vLLM: https://github.com/vllm-project/vllm
- Documentacion de benchmarks: BENCHMARKS.md (en el repositorio del modelo)
- Datos de precision: accuracy-by-size.csv (en el repositorio del modelo)
- Repositorio de herramientas de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
