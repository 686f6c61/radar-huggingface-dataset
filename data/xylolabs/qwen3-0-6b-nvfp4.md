# Xylolabs/Qwen3-0.6B-NVFP4

## Resumen

Xylolabs/Qwen3-0.6B-NVFP4 es una cuantizacion en formato NVFP4 del modelo Qwen/Qwen3-0.6B, desarrollada por Xylolabs. Se trata de una version comprimida de pesos en FP4 (formato E2M1 con grupos de 16 elementos y esquema W4A16) generada mediante ModelOpt y tecnicas OBS/GPTQ aplicadas a las 28 capas del decoder, mientras que los embeddings, las normas y la cabeza de salida (`lm_head`) permanecen en BF16. El modelo base Qwen3-0.6B es un transformer de 0,6 mil millones de parametros orientado a generacion de texto y conversacion.

La relevancia de esta ficha radica en que ofrece una alternativa de bajo peso (0,559 GB en disco, 0,6 GB de repositorio) para desplegar un modelo conversacional en entornos con memoria limitada, manteniendo una fidelidad medida frente al modelo BF16 original: KL de 0,076 en WikiText-2 con un 86,28% de coincidencia top-1, y KL de 0,087 en chat con un 87,39% de top-1. La licencia Apache 2.0 y la compatibilidad con `transformers` y TGI facilitan su integracion en pipelines existentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen3-0.6B), cuantizado en NVFP4 |
| Parametros totales | 0,6 mil millones (modelo base Qwen3-0.6B; recuento no verificado) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | NVFP4 (ModelOpt, group-16 FP4 E2M1, W4A16); embeddings, norms y lm_head en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del checkpoint Qwen/Qwen3-0.6B (revision `c1899de289a04d12100db370d81485cdf75e47ca`). La cuantizacion se aplica a las 28 capas del decoder mediante OBS/GPTQ con el formato NVFP4 de ModelOpt: pesos en FP4 E2M1 con agrupacion de 16 elementos y activaciones en 16 bits (W4A16). Los embeddings, las capas de normalizacion y `lm_head` se mantienen en BF16 para preservar la precision en las partes sensibles del modelo.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base utilizo RLHF o DPO. La model card solo documenta el proceso de cuantizacion y las metricas de fidelidad frente al modelo BF16, medidas en NVIDIA H200 con PyTorch y `transformers 5.27.0`.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento y respuesta a instrucciones heredados del modelo base Qwen3-0.6B.
- Compatibilidad con `transformers`, `text-generation-inference` (TGI) y endpoints compatibles.
- Cuantizacion NVFP4 que reduce el tamano de pesos a 0,559 GB, adecuada para entornos con VRAM limitada.
- No se documentan capacidades de vision, audio, tool calling ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Prototipado rapido de asistentes conversacionales: el modelo puede gestionar dialogos multi-turno en entornos de desarrollo con GPU de gama media o consumer, gracias a su tamano de 0,559 GB en NVFP4.
- Despliegue en edge o dispositivos con memoria limitada: la cuantizacion W4A16 reduce el espacio de pesos frente al BF16, lo que permite ejecutar el modelo en GPUs con poca VRAM.
- Generacion de texto en pipelines de bajo coste: integrable via `transformers` o TGI para tareas de completado, resumen o clasificacion ligera donde no se requiere un modelo de mayor escala.
- Evaluacion de tecnicas de cuantizacion: el repositorio incluye metricas de KL y top-1 frente al BF16, util como referencia para comparar metodos de cuantizacion NVFP4.
- Servicio de chat en entornos de investigacion: con licencia Apache 2.0 y pesos en safetensors, es adecuado para experimentacion academica y pruebas de concepto.
- Backend de generacion en aplicaciones con requisitos de latencia moderados: al ser un modelo de 0,6B, el coste computacional por token es bajo en comparacion con modelos de mayor tamano.

## Benchmarks y rendimiento

La model card reporta metricas de fidelidad frente al modelo BF16, medidas en NVIDIA H200 (PyTorch, `transformers 5.27.0`, W4A16):

| Quant | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 | 0,559 GB | 0,075963 | 86,28% | 0,086962 | 87,39% | 0,088289 | 85,75% | 25/40 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6 GB para los pesos en NVFP4, mas overhead de activaciones y KV cache (no cuantificado en la informacion disponible).
- GPU recomendadas: NVIDIA H200 para las mediciones reportadas; al tratarse de un modelo de 0,6B, deberia caber en GPUs consumer como RTX 3060, RTX 4060 o superiores, aunque no se documentan pruebas en estas.
- Cabe en GPU consumer: si, previsiblemente, dado el tamano de pesos de 0,559 GB, aunque no hay datos confirmados en la model card.
- Opciones de despliegue: `transformers`, `text-generation-inference` (TGI), vLLM (referenciado en la model card) y endpoints compatibles.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-0.6B-NVFP4 | 0,6B | No disponible | NVFP4 (W4A16) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-0.6B (BF16) | 0,6B | No disponible | BF16 | Apache 2.0 | Hugging Face |
| Otros modelos de ~0,6B | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita al modelo base BF16 del que deriva, ya que no se dispone de datos de otros modelos cuantizados comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; el modelo hereda los sesgos del checkpoint Qwen3-0.6B original.
- Riesgo de alucinacion: presente, como en cualquier modelo de 0,6B; la cuantizacion introduce una divergencia adicional frente al BF16 (KL de 0,076-0,088).
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan disponibles en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se debe conservar el aviso de licencia y el NOTICE del repositorio.
- Caveat para produccion: la cuantizacion NVFP4 requiere soporte hardware/software especifico (ModelOpt, W4A16); verificar compatibilidad con la GPU y el runtime antes de desplegar. El recuento de parametros no esta verificado.
- La fidelidad medida (86,28% top-1 en WikiText-2, 25/40 en answer check) implica que no todas las respuestas coinciden con el modelo BF16, lo que puede afectar a tareas sensibles a la precision.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-0.6B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-0.6b-nvfp4/
- vLLM: https://github.com/vllm-project/vllm
- Repositorio Tensix BFP GPTQ (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
