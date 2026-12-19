# Thi2011/HPKIA-Mistral-Small-24B-p3c

## Resumen

HPKIA-Mistral-Small-24B-p3c es un cartucho binario cuantizado en formato propietario HPKIA (perfil Precision, `p3c`, con `kd_steps=0`) generado a partir de la version Q8_0 GGUF de Mistral-Small-24B-Instruct-2501, el modelo instructivo de 24B parametros de Mistral AI. El cartucho comprime el GGUF original de 25,1 GB hasta 8,56 GB, lo que permite ejecutar el modelo completo en GPUs de consumo de 12 GB de VRAM con una ventana de contexto de 8192 tokens.

El proyecto lo publica el usuario Thi2011 (repositorio GitHub `thiag02011/HPKIA`) y emplea tecnicas de cuantizacion residual vectorial (RVQ) y transformada rapida de Walsh-Hadamard (FWHT) para reducir el peso de los pesos sin perder fidelidad numerica apreciable (coseno de similitud de 0,999913 en prefill con chunk de 512 tokens). Es relevante porque demuestra que un modelo de 24B puede desplegarse en hardware modesto con perdida de calidad medida y documentada en HumanEval, GSM8K y RULER-8K.

La ficha se basa unicamente en la informacion publicada en la model card y en los metadatos del repositorio de Hugging Face; los datos no presentes se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Mistral-Small-24B-Instruct-2501), con cuantizacion HPKIA (RVQ + FWHT) |
| Parametros totales | 24B (heredados del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens (max_seq=8192 en la validacion) |
| Tipos de cuantizacion | HPKIA perfil Precision (`p3c`), derivado de GGUF Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Cartucho binario HPKIA (`.hpkia`), generado desde GGUF Q8_0 |
| Tamano del cartucho | 8,56 GB (8.559,26 MB) |
| VRAM asignada en inferencia | 10,26 GB (max_seq=8192, KV en BF16) |
| Modelo base | mistralai/Mistral-Small-24B-Instruct-2501 |

## Arquitectura y entrenamiento

El modelo subyacente es Mistral-Small-24B-Instruct-2501, un transformer denso de 24.000 millones de parametros con atencion de ventana deslizante y atencion completa alternada, ajustado para instrucciones. Sobre ese modelo, el autor aplica una cuantizacion HPKIA que combina cuantizacion residual vectorial (RVQ) con la transformada rapida de Walsh-Hadamard (FWHT) para rotar y cuantizar los pesos en bloques. El perfil `p3c` corresponde a "Precision" con `kd_steps=0`, es decir, sin pasos adicionales de destilacion o ajuste tras la cuantizacion.

No se documenta en la model card el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si hubo RLHF o DPO; esos datos deben consultarse en la model card oficial de Mistral-Small-24B-Instruct-2501. La innovacion tecnica destacable es la reduccion de tamano de 25,1 GB a 8,56 GB con una fidelidad numerica medida de 0,999913 de coseno de similitud en prefill (chunk de 512 tokens), lo que sugiere una degradacion minima respecto al Q8_0 original.

## Capacidades

- Generacion de texto en ingles y otros idiomas (los idiomas concretos no estan documentados en la model card; se heredan del modelo base).
- Razonamiento de multiples pasos y resolucion de problemas matematicos (GSM8K 79,00%).
- Generacion de codigo (HumanEval 64,63%).
- Manejo de contexto largo hasta 8192 tokens, con 100% en RULER-8K (multi_key + vvar_track).
- Capacidad de chat e instrucciones heredada de Mistral-Small-24B-Instruct-2501.
- Soporte de tool calling y function calling: no documentado explicitamente en la model card, pero heredado del modelo base Instruct.
- Capacidades de agente: no documentadas en la model card.
- Capacidades multimodales (vision, audio): no disponibles; el modelo es solo texto.

## Casos de uso

- Asistente de programacion en estacion de trabajo local: con 10,26 GB de VRAM asignada y 64,63% en HumanEval, puede ejecutarse en una RTX 3060 12 GB o RTX 4070 12 GB para autocompletado, generacion de funciones y revision de codigo sin depender de la nube.
- Razonamiento matematico en entornos educativos o de investigacion: el 79,00% en GSM8K permite usarlo como tutor o generador de problemas resueltos en local, con coste cero por token.
- Procesamiento de documentos largos: la ventana de 8192 tokens y el 100% en RULER-8K lo hacen adecuado para resumen y extraccion de informacion sobre contratos, informes o articulos de hasta ~6.000 palabras.
- Despliegue en servidores con GPU L4 o T4 de 16 GB: el cartucho cabe integramente con 10,56 GB libres en una L4 de 24 GB, lo que permite servir el modelo en infraestructura cloud de gama media sin escalar a A100/H100.
- Prototipado de agentes conversacionales multi-turno: la ventana de 8192 tokens y el formato instructivo permiten mantener historiales largos en atencion al cliente o asistentes internos.
- Evaluacion comparativa de tecnicas de cuantizacion: el cartucho sirve como referencia reproducible (HumanEval, GSM8K, RULER-8K) para investigadores que comparan RVQ+FWHT frente a GGUF Q4/Q5/Q8 o AWQ/GPTQ.
- Inferencia offline en entornos con requisitos de privacidad: al ejecutarse completamente en local con 8,56 GB de disco, es apto para datos sensibles que no pueden salir de la organizacion.

## Benchmarks y rendimiento

| Benchmark | Resultado | Detalles |
|---|---|---|
| HumanEval | 64,63% | 106 / 164 |
| GSM8K | 79,00% | 79 / 100 |
| RULER-8K | 100,0% | 12 / 12 (multi_key + vvar_track) |
| Prefill (512 tokens, Full) | 484,0 tok/s | TTFT = 1,058 s, Chunk512 CosSim = 0,999913 |
| Decode (2 Triton L4, 8K BF16) | 12,71 tok/s | medido en NVIDIA L4 |

No se han publicado resultados de benchmarks comparativos frente a otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 10,26 GB con max_seq=8192 y KV en BF16 (10.563,12 MB libres en una L4 de 24 GB).
- GPU recomendadas: NVIDIA L4 24 GB (hardware de validacion), RTX 3060 12 GB, RTX 4070 12 GB; cabe integramente en GPUs de 12 GB.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB y RTX 4070 12 GB (con 8.192 tokens de contexto y KV BF16); en GPUs de 8 GB no cabe con esa configuracion.
- Opciones de despliegue: HPKIA v3.2.2 Native (`hpkia.exe` + `hpkia-worker-v3.exe`) o HPKIA v2.0 (`python -m engine.v2_triton chat mistral_small_24b_p3c.hpkia`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill de 484,0 tok/s con TTFT de 1,058 s (512 tokens, Full); decode de 12,71 tok/s en 2 Triton L4 con contexto 8K BF16.
- Almacenamiento: 8,56 GB para el cartucho `.hpkia`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval | GSM8K | Licencia | Formato |
|---|---|---|---|---|---|---|
| HPKIA-Mistral-Small-24B-p3c | 24B | 8192 | 64,63% | 79,00% | Apache 2.0 | Cartucho HPKIA (8,56 GB) |
| Mistral-Small-24B-Instruct-2501 (Q8_0 GGUF) | 24B | 32K (segun model card oficial) | no disponible en esta ficha | no disponible en esta ficha | Apache 2.0 | GGUF Q8_0 (25,1 GB) |
| Mistral-Small-24B-Instruct-2501 (original BF16) | 24B | 32K (segun model card oficial) | no disponible en esta ficha | no disponible en esta ficha | Apache 2.0 | safetensors |
| Alternativas de 24B comparables (p. ej. Qwen2.5-32B-Instruct) | 32B | 128K | no disponible en esta ficha | no disponible en esta ficha | Apache 2.0 | safetensors / GGUF |

Nota: los datos de contexto y benchmarks de las alternativas no estan en la informacion proporcionada; se indican como "no disponible en esta ficha" para no inventar cifras. La comparativa relevante es frente al propio Q8_0 del que deriva: el cartucho HPKIA reduce el tamano un 65,9% (25,1 GB -> 8,56 GB) manteniendo una fidelidad de 0,999913 en prefill.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; se heredan los del modelo base Mistral-Small-24B-Instruct-2501.
- Riesgo de alucinacion: propio de los modelos de 24B en tareas abiertas; los benchmarks publicados (HumanEval, GSM8K, RULER) no miden factualidad.
- Limitaciones de contexto o idioma: la validacion se realizo con max_seq=8192, inferior al contexto nativo del modelo base; los idiomas soportados no estan documentados en la model card.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base y del codigo HPKIA por separado.
- Formato propietario: el cartucho `.hpkia` solo se carga con el runtime HPKIA (v3.2.2 Native o v2.0 Triton); no es compatible con vLLM, llama.cpp, Ollama ni TGI, lo que limita su integracion en pipelines estandar.
- Madurez del proyecto: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el runtime es mantenido por un unico autor; no hay garantia de soporte a largo plazo.
- Perfil `p3c` con `kd_steps=0`: no se aplico destilacion posterior a la cuantizacion, por lo que la calidad depende exclusivamente de la fidelidad numerica del cartucho.
- Rendimiento de decode bajo (12,71 tok/s en L4) en comparacion con modelos servidos en A100/H100; puede no ser adecuado para aplicaciones interactivas con requisitos de baja latencia.
- No se documenta soporte de tool calling ni de modo agente en la model card; debe validarse antes de usarlo en produccion con esas funciones.

## Enlaces

- Hugging Face: https://huggingface.co/Thi2011/HPKIA-Mistral-Small-24B-p3c
- Repositorio oficial HPKIA: https://github.com/thiag02011/HPKIA
- Modelo base: https://huggingface.co/mistralai/Mistral-Small-24B-Instruct-2501
- Model card oficial de Mistral-Small-24B-Instruct-2501: https://huggingface.co/mistralai/Mistral-Small-24B-Instruct-2501/blob/main/README.md
