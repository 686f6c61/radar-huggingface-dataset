# Xylolabs/Qwen3-4B-Instruct-2507-NVFP4

## Resumen

Qwen3-4B-Instruct-2507-NVFP4 es una version cuantizada en NVFP4 del modelo Qwen/Qwen3-4B-Instruct-2507, publicada por Xylolabs. Se trata de un checkpoint de generacion de texto de 4.000 millones de parametros (segun la nomenclatura del modelo base) convertido a precision FP4 E2M1 con agrupacion de 16 elementos y esquema W4A16 (pesos en 4 bits, activaciones en 16 bits), generado con ModelOpt y una combinacion de OBS/GPTQ aplicada a las 36 capas del decodificador. Las embeddings, las normalizaciones y la cabeza de salida (`lm_head`) se mantienen en BF16.

El modelo resuelve el problema de desplegar un LLM de 4B en GPUs con soporte nativo de FP4 (arquitecturas Blackwell, como H100/H200 en el caso de las mediciones del autor, o GPUs de consumo compatibles) reduciendo el peso del repositorio a 2,8 GB sin degradar de forma apreciable la distribucion de salida respecto al modelo BF16. Segun la model card, la divergencia KL media frente a BF16 es de 0,0239 en WikiText-2, 0,0590 en chat y 0,0219 en texto reservado, con una tasa de coincidencia top-1 superior al 92 % en los tres conjuntos.

Es relevante ahora porque permite ejecutar un modelo instructivo de la familia Qwen3 con ventana de contexto larga en entornos donde la VRAM es limitada, manteniendo la licencia Apache 2.0 del modelo original y la compatibilidad con `transformers` y `text-generation-inference`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), 36 capas de decodificador |
| Parametros totales | 4B (segun nomenclatura del modelo base; recuento no verificado en la ficha) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | NVFP4 (FP4 E2M1, group-16, W4A16); embeddings, norms y `lm_head` en BF16 |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 2,8 GB) |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion del modelo base Qwen/Qwen3-4B-Instruct-2507 (revision `cdbee75f17c01a7cc42f958dc650907174af0554`). La cuantizacion se aplica a las 36 capas del decodificador mediante OBS/GPTQ con pesos FP4 E2M1 agrupados en bloques de 16 y activaciones en 16 bits (W4A16). Las capas de embedding, las normalizaciones y la proyeccion `lm_head` permanecen en BF16 para preservar la fidelidad de la salida. El proceso se realiza con ModelOpt de NVIDIA.

No se dispone de informacion sobre el entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) en la documentacion proporcionada. Tampoco se describen innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal en la model card de esta cuantizacion.

## Capacidades

- Generacion de texto conversacional en un solo turno y multi-turno (etiqueta `conversational`).
- Razonamiento y respuesta a instrucciones propias de la familia Qwen3-Instruct.
- Generacion de codigo y matematicas (capacidades heredadas del modelo base Qwen3-4B-Instruct-2507).
- Compatibilidad con `transformers` y `text-generation-inference` (tags de la ficha).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles (idiomas no listados).
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Asistente conversacional en produccion con presupuesto de VRAM reducido: al ocupar 2,8 GB en disco y requerir menos memoria que el checkpoint BF16, puede desplegarse en GPUs con soporte FP4 para atender conversaciones multi-turno con baja latencia.
- Generacion de codigo en pipelines de integracion: el modelo hereda las capacidades de codigo de Qwen3-4B-Instruct-2507 y puede integrarse via `text-generation-inference` o `transformers` en flujos de autocompletado y revision.
- Clasificacion y extraccion de informacion estructurada: uso como modelo de extraccion en tareas de procesamiento de documentos donde se prioriza el coste por token sobre el rendimiento maximo.
- Prototipado rapido de aplicaciones de IA generativa: el tamano reducido del repositorio (2,8 GB) y la licencia Apache 2.0 facilitan pruebas locales y despliegues en entornos de desarrollo.
- Evaluacion comparativa de cuantizaciones: sirve como referencia para medir el impacto de NVFP4 frente a BF16 en tareas de chat y generacion, dado que el autor publica metricas KL y top-1.
- Servicio de atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno en entornos con recursos limitados, siempre que la longitud de contexto del modelo base sea suficiente (dato no disponible en esta ficha).

## Benchmarks y rendimiento

El autor publica metricas de fidelidad frente al modelo BF16 medidas en NVIDIA H200 con PyTorch y `transformers 5.27.0` (W4A16):

| Metrica | Valor |
|---|---|
| Tamano del checkpoint | 2,822 GB |
| WikiText-2 KL | 0,023873 |
| WikiText-2 top-1 | 93,13 % |
| Chat KL | 0,058978 |
| Chat top-1 | 92,36 % |
| Held-out KL | 0,021945 |
| Held-out top-1 | 94,06 % |
| Answer check | 31/33 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el checkpoint pesa 2,822 GB en disco, a lo que hay que sumar el espacio de activaciones y KV cache en BF16/FP16.
- GPU recomendadas: NVIDIA H200 (usada por el autor para las mediciones), GPUs con soporte nativo de FP4 (arquitectura Blackwell) y, en general, cualquier GPU con soporte de cuantizacion W4A16 en el runtime elegido.
- Cabe en GPU de consumo: no disponible en la informacion proporcionada; depende del soporte de FP4 del runtime y de la GPU concreta.
- Opciones de despliegue: `transformers`, `text-generation-inference` (tags de la ficha), `vllm` (referenciado en la model card mediante el enlace a vllm-project/vllm).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-Instruct-2507-NVFP4 | 4B | no disponible | NVFP4 (safetensors) | apache-2.0 | Cuantizacion W4A16 del modelo base, 2,822 GB |
| Qwen/Qwen3-4B-Instruct-2507 | 4B | no disponible | BF16 (safetensors) | apache-2.0 | Modelo base sin cuantizar |
| Otras cuantizaciones de Qwen3-4B (GGUF, AWQ, GPTQ) | 4B | no disponible | GGUF / AWQ / GPTQ | apache-2.0 (heredada) | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de datos de rendimiento de modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion NVFP4 introduce una divergencia medible frente a BF16 (KL de hasta 0,059 en chat), lo que puede afectar a tareas sensibles a la precision.
- Requiere GPUs y runtimes con soporte de FP4 E2M1 y W4A16; no es portable a hardware sin esa capacidad sin reconvertir los pesos.
- Los idiomas soportados no estan documentados en esta ficha; no se garantiza cobertura multilingue.
- La longitud de contexto no se especifica en la informacion proporcionada.
- Riesgo de alucinacion: inherente a los modelos de 4B; no se han publicado evaluaciones especificas de factualidad.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero el modelo deriva de Qwen3-4B-Instruct-2507 y conviene revisar la model card del modelo base para condiciones adicionales.
- El recuento de parametros de la ficha de Hugging Face no esta verificado; no debe inferirse el tamano de pesos ni la VRAM a partir de el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-4b-instruct-2507-nvfp4/
- Repositorio vLLM: https://github.com/vllm-project/vllm
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
