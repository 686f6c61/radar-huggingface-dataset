# zackfairsldrfrst/ckpt-k5

## Resumen

ckpt-k5 es una cuantizacion GPTQ de 4 bits del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario zackfairsldrfrst en Hugging Face. Se trata de un checkpoint derivado que hereda la arquitectura del modelo base de Qwen (etiquetado como qwen4_exp, es decir, una variante experimental de la familia Qwen4) y lo comprime a 4 bits mediante GPTQ para reducir el espacio en disco y los requisitos de memoria en inferencia. El repositorio ocupa 66,9 GB y contiene pesos en formato safetensors.

El dato de parametros reportado en safetensors es de 56.823.261.843 (unos 56,8 mil millones), lo que resulta llamativo frente al nombre del modelo base (35B-A3B), que sugiere 35 mil millones totales con 3 mil millones activos en un esquema Mixture of Experts. Esta discrepancia no se aclara en la informacion disponible y conviene verificarla antes de planificar el despliegue. El acceso es restringido (gated): es necesario aceptar las condiciones en Hugging Face para descargar los pesos.

La relevancia de esta ficha es limitada pero practica: se trata de un checkpoint comunitario sin descargas ni likes en el momento de la consulta, sin model card publica con detalles de entrenamiento ni benchmarks. Sirve como ejemplo de cuantizacion GPTQ de un modelo Qwen4 experimental y como punto de partida para quien necesite ejecutar el modelo base con menor huella de memoria, asumiendo los riesgos de un artefacto no validado por el equipo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen4 (variante experimental qwen4_exp); detalles exactos no disponibles |
| Parametros totales | 56.823.261.843 (segun safetensors); el nombre del modelo base indica 35B-A3B, discrepancia no aclarada |
| Parametros activos | 3B segun el nombre del modelo base (35B-A3B); no confirmado en la informacion disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits GPTQ (unica variante publicada en este repo) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 66,9 GB) |

## Arquitectura y entrenamiento

La informacion disponible no incluye model card tecnica del checkpoint. Por las etiquetas y el nombre del modelo base (Qwen/Qwen4-35B-A3B) se infiere una arquitectura transformer con Mixture of Experts, con 35 mil millones de parametros totales y 3 mil millones activos por token, aunque el recuento real de safetensors (56,8 mil millones) contradice esa cifra y no puede resolverse con los datos proporcionados. La etiqueta qwen4_exp sugiere que el modelo base pertenece a una linea experimental de Qwen4, no a una version estable.

El proceso de entrenamiento del modelo base (numero de tokens, composicion del dataset, fases de RLHF o DPO) no esta documentado en la informacion disponible. Respecto a este checkpoint concreto, solo se sabe que aplica cuantizacion GPTQ de 4 bits sobre los pesos del modelo base, una tecnica de cuantizacion post-entrenamiento que reduce la precision de los pesos por grupos de columnas y requiere calibracion con datos representativos. No se indica el dataset de calibracion, el tamano de grupo (group size) ni si se uso act-order o desc_act, parametros que afectan directamente a la calidad de la cuantizacion.

## Capacidades

- Generacion de texto y razonamiento: heredadas del modelo base Qwen4, sin validacion independiente en este checkpoint.
- Codigo y matematicas: presumiblemente soportadas por la familia Qwen, pero no verificadas en la informacion disponible.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles; la model card no lista idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.
- Al ser una cuantizacion de 4 bits, cabe esperar una degradacion leve en tareas de razonamiento y generacion larga respecto al modelo base, pero no hay datos que lo cuantifiquen.

## Casos de uso

- Despliegue en hardware con memoria limitada: la cuantizacion GPTQ de 4 bits reduce el peso de los pesos a aproximadamente la mitad o menos respecto a FP16, lo que permite servir el modelo en GPUs de 48-80 GB en lugar de requerir multiples aceleradores. Es el caso de uso principal de este checkpoint.
- Experimentacion con la familia Qwen4: util para investigadores que quieran probar un modelo Qwen4 experimental sin descargar los pesos completos en precision alta, aceptando que el acceso es gated.
- Evaluacion de la calidad de cuantizacion: comparar salidas de este checkpoint frente al modelo base en tareas de generacion y codigo permite medir la perdida introducida por GPTQ 4 bits en esta arquitectura concreta.
- Prototipado de asistentes conversacionales: si el modelo base conserva ventana de contexto amplia (no confirmada), podria usarse para conversaciones multi-turno en entornos de desarrollo, con la cautela de que no hay benchmarks publicados.
- Generacion de codigo en pipelines internos: si el modelo base mantiene las capacidades de codigo de Qwen, este checkpoint podria integrarse en herramientas de autocompletado o revision, siempre tras validar la calidad de la cuantizacion.
- Fine-tuning ligero sobre la base cuantizada: aunque GPTQ no es ideal para reentrenamiento completo, puede servir para adaptaciones con LoRA sobre capas no cuantizadas, si el tooling lo soporta (no documentado en el repo).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos de 4 bits y 56,8 mil millones de parametros, los pesos ocupan aproximadamente 28-30 GB; anadiendo cache KV y overhead del runtime, se recomienda un minimo de 40-48 GB de VRAM. Si el recuento real fuese de 35 mil millones, la huella bajaría a unos 18-20 GB de pesos.
- GPUs recomendadas: A100 80 GB, H100 80 GB o A6000 48 GB para servir con comodidad; en el escenario de 35B, una RTX 4090 de 24 GB podria ser ajustada pero viable con contexto corto.
- Cabe en GPU de consumo: probablemente si el modelo es realmente 35B en 4 bits (RTX 4090 24 GB, con contexto reducido); para 56,8B en 4 bits, no cabe en 24 GB sin offloading.
- Opciones de despliegue: al ser GPTQ, los runtimes habituales son vLLM, Text Generation Inference (TGI) y AutoGPTQ/ExLlama; llama.cpp y Ollama requeririan conversion a GGUF, no incluida en el repo.
- Latencia y throughput: no disponibles; dependen del hardware, del backend y de la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ckpt-k5 (este) | 56,8B (safetensors) / 35B-A3B segun nombre | no disponible | Apache 2.0 | Gated en HF, 0 descargas |
| Qwen/Qwen4-35B-A3B (base) | 35B totales, 3B activos | no disponible | Apache 2.0 (presumible) | Repo oficial de Qwen |
| Otras cuantizaciones GPTQ del mismo base | 35B-A3B | no disponible | Apache 2.0 | Depende del publicador |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Checkpoint comunitario sin model card tecnica: no hay documentacion sobre dataset de calibracion, group size ni hiperparametros de GPTQ, lo que impide evaluar la fidelidad de la cuantizacion.
- Discrepancia de parametros: el recuento de safetensors (56,8B) no coincide con el nombre del modelo base (35B-A3B); verificar antes de dimensionar hardware.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face; no es descarga directa.
- Sin benchmarks ni evaluaciones publicadas: no hay evidencia de calidad en MMLU, HumanEval, GSM8K ni tareas multilingues.
- Riesgo de alucinacion y sesgos: inherentes al modelo base y no documentados para este checkpoint; la cuantizacion de 4 bits puede ampliar la degradacion en tareas de razonamiento largo.
- Idiomas no declarados: no se puede garantizar soporte multilingue mas alla del comportamiento del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero al ser un derivado de un modelo experimental de Qwen conviene revisar los terminos del modelo base antes de produccion.
- Modelo experimental (qwen4_exp): no es una version estable de la familia Qwen4; no recomendado como dependencia critica sin validacion propia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/zackfairsldrfrst/ckpt-k5
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
