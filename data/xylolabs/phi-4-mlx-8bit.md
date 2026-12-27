# Xylolabs/phi-4-MLX-8bit

## Resumen

phi-4-MLX-8bit es una cuantizacion a 8 bits en formato MLX del modelo microsoft/phi-4, publicada por Xylolabs (la fuente indica el commit `2db69c1c` del modelo base). El modelo base phi-4 es un transformador denso de aproximadamente 14 700 millones de parametros (el dato de parametros del repositorio no esta verificado y no debe inferirse del tamano de los pesos). Esta version esta pensada para ejecutarse en Apple Silicon mediante la libreria MLX, ofreciendo una perdida de precision muy baja frente a la referencia en BF16.

La ficha del autor reporta una cuantizacion afin de 8 bits con grupo 64 y normas, escalas y sesgos en BF16, con un tamano de pesos de 15,58 GB. El contexto nativo de phi-4 es de 16 000 tokens, aunque las tablas de hardware del autor indican una ventana operativa maxima de 32K en funcion de la memoria unificada disponible.

Su relevancia actual radica en que permite desplegar un modelo de gama 14B conversacional y orientado a razonamiento directamente en portatiles y equipos de escritorio Mac, sin GPU dedicada, manteniendo una divergencia frente al modelo original en BF16 extremadamente baja (KL de 0,000678 en WikiText-2 y 97,91 % de acuerdo top-1). La licencia MIT facilita el uso comercial. El repositorio lleva 317 descargas en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (etiqueta `phi3` en Hugging Face; hereda la arquitectura de microsoft/phi-4) |
| Parametros totales | No verificado en la ficha (modelo base phi-4 de aproximadamente 14,7B); el dato del recuento de parametros no esta confirmado |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 16K nativo en phi-4; el autor tabula hasta 8K con 24 GB y 32K a partir de 36 GB de memoria unificada |
| Tipos de cuantizacion | 8 bits afin, grupo de 64, con normas, escalas y sesgos en BF16 (existe tambien una variante MLX 4-bit OBS de Xylolabs) |
| Idiomas soportados | No disponible en la ficha del repositorio (la model card no especifica idiomas) |
| Licencia | MIT |
| Formato de pesos | Safetensors en formato MLX (`library_name: mlx`), repositorio de 15,6 GB |

## Arquitectura y entrenamiento

Esta publicacion no es un modelo entrenado desde cero, sino una cuantizacion del modelo microsoft/phi-4 realizada con MLX. La arquitectura subyacente es un transformador denso de aproximadamente 14,7B parametros, etiquetado en Hugging Face como `phi3`, con atencion completa estandar y contexto nativo de 16K tokens.

El procedimiento de cuantizacion aplicado es un esquema afin de 8 bits con granularidad de grupo 64, manteniendo las normas, escalas y sesgos en BF16. El autor publica una comparativa de fidelidad frente a la referencia BF16 en WikiText-2 y en prosa reservada (held-out), lo que permite cuantificar la degradacion introducida por la cuantizacion. Existe una variante alternativa publicada por el mismo autor con cuantizacion de 4 bits mediante estimacion OBS (Optimal Brain Surgeon), que reduce el peso a 8,57 GB a costa de una mayor divergencia. No hay informacion en la ficha sobre datos de entrenamiento, composicion del dataset ni tecnicas de RLHF o DPO del modelo base.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del modelo base phi-4.
- Razonamiento y resolucion de problemas matematicos (capacidad conocida del modelo base phi-4, sin datos de eval especificos en esta ficha).
- Generacion y comprension de codigo (capacidad del modelo base, sin eval publicado en esta ficha).
- Formato conversacional: la ficha lo etiqueta como `conversational` y `text-generation`.
- Ejecucion local en Apple Silicon con MLX (`mlx_lm.generate --model Xylolabs/phi-4-MLX-8bit --prompt "Hello"`).
- Soporte en el ecosistema `ml-explore/mlx-lm`.
- No se documentan en la ficha capacidades de vision, audio, tool calling, ni modo de razonamiento explicito (etiquetas think).

## Casos de uso

- Asistente local en Mac: generar respuestas conversacionales con `mlx_lm.generate` o con la API de MLX-LM, aprovechando los 16K tokens de contexto y sin enviar datos a la nube.
- Resumen y analisis de documentos de hasta ~12-15K tokens en un MacBook Pro de 36 GB o superior, con buena fidelidad respecto al BF16 original.
- Generacion y revision de codigo en local para desarrolladores que quieran una alternativa sin coste de API, aprovechando el rendimiento del modelo base phi-4 en tareas de programacion.
- Prototipado rapido de aplicaciones LLM en Python con MLX-LM: carga directa del repositorio con `mlx_lm.generate` o `mlx_lm.server` para construir una API compatible con OpenAI.
- Despliegue en equipos Mac Studio de 64-128 GB como servidor de inferencia interno para equipos pequenos (hasta 32K de contexto segun la tabla del autor).
- Investigacion en cuantizacion: el repositorio publica KL y acuerdo top-1 frente a BF16, por lo que sirve como punto de comparacion base para evaluar tecnicas de cuantizacion en MLX (8-bit affine frente a 4-bit OBS).
- Chatbot conversacional offline en una Mac Mini de 24 GB, limitado a ventanas de ~8K tokens segun la tabla de memoria del autor.

## Benchmarks y rendimiento

El autor solo publica metricas de fidelidad de cuantizacion frente a BF16, no benchmarks academicos (MMLU, HumanEval, GSM8K, etc.).

| Metrica | 8-bit (este modelo) | 4-bit (Xylolabs OBS) |
|---|---:|---:|
| Tamano en disco | 15,58 GB | 8,57 GB |
| WikiText-2 KL (vs BF16) | 0,000678 | 0,0221 |
| WikiText-2 acuerdo top-1 | 97,91 % | 92,37 % |
| Held-out KL (vs BF16) | 0,000487 | 0,0111 |
| Held-out acuerdo top-1 | 98,37 % | 95,12 % |

Para benchmarks de calidad del modelo base (MMLU, HumanEval, GSM8K y similares), consultar la ficha de microsoft/phi-4; no aparecen en la informacion disponible de este repositorio.

## Requisitos de hardware

- Tamano de pesos: 15,58 GB (8-bit affine, g=64, normas y escalas en BF16).
- Tabla de compatibilidad publicada por el autor (memoria unificada / ajuste / contexto):

| Hardware | Memoria unificada | Ajuste | Contexto |
|---|---:|---|---:|
| MacBook Pro / Mac mini | 24 GB | phi-4-MLX-8bit | 8K |
| MacBook Pro | 36 GB | phi-4-MLX-8bit | 32K |
| MacBook Pro / Mac mini | 48 GB | phi-4-MLX-8bit | 32K |
| MacBook Pro / Mac Studio | 64 GB | phi-4-MLX-8bit | 32K |
| Mac Studio | 128 GB | phi-4-MLX-8bit | 32K |
| Mac Studio Ultra | 256 GB | phi-4-MLX-8bit | 32K |

- GPU compatibles: solo Apple Silicon (requiere MLX). No es un formato utilizable directamente en CUDA sin conversion.
- GPU de consumo: si, en cualquier Mac con 24 GB de memoria unificada o mas; con 24 GB solo se puede mantener 8K de contexto.
- Opciones de despliegue: MLX y `ml-explore/mlx-lm` (cliente CLI y posible servidor via la propia libreria). No se anuncia compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / Backend | Licencia | Tamano de pesos |
|---|---|---|---|---|---|
| Xylolabs/phi-4-MLX-8bit (este) | ~14,7B (base phi-4) | 16K nativo (hasta 32K segun memoria) | MLX safetensors | MIT | 15,58 GB |
| Xylolabs/phi-4-MLX-4bit (OBS) | ~14,7B (base phi-4) | igual | MLX safetensors | MIT (segun repo hermano) | 8,57 GB |
| microsoft/phi-4 (BF16 original) | ~14,7B | 16K | safetensors, transformers/vLLM | MIT | no disponible en esta ficha |
| Otros formatos GGUF de phi-4 | ~14,7B | 16K | GGUF / llama.cpp | MIT | no disponible |

La diferencia clave frente a la variante 4-bit es la fidelidad: el 8-bit reduce el KL en WikiText-2 de 0,0221 a 0,000678 y aumenta el acuerdo top-1 de 92,37 % a 97,91 %, a costa de casi duplicar el tamano (15,58 frente a 8,57 GB). Frente al BF16 original, el 8-bit ofrece una huella de pesos practicamente la mitad sin degradacion medible relevante en las metricas publicadas, pero exige hardware Apple Silicon.

## Limitaciones y advertencias

- Solo ejecutable con MLX en Apple Silicon; no hay formatos GGUF, safetensors estandar ni compatibilidad con CUDA/vLLM sin conversion previa.
- El contexto efectivo depende de la memoria unificada: con 24 GB solo se recomienda 8K, no los 16K nativos del modelo base.
- El recuento de parametros del repositorio no esta verificado; no se debe inferir de los 15,6 GB del repo.
- La ficha no documenta los idiomas soportados; el modelo base phi-4 esta orientado principalmente a ingles (dato no confirmado en esta ficha).
- No se documentan capacidades de tool calling, agentes, vision ni modo de razonamiento explicito para esta cuantizacion.
- No se publican evaluaciones academicas (MMLU, HumanEval, GSM8K) en el repositorio; solo metricas de fidelidad frente a BF16, por lo que no hay evidencia propia de calidad downstream.
- Riesgo de alucinacion: inherente al modelo base, no evaluado en esta ficha.
- Licencia MIT heredada del base; sin restricciones comerciales conocidas, pero sin garantias.
- El repositorio tiene 0 likes y 317 descargas, por lo que se trata de un artefacto poco validado por la comunidad.
- Los pesos publicados incluyen el commit del modelo base `2db69c1c`; actualizaciones del base no quedan reflejadas automaticamente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/phi-4-MLX-8bit
- Variante 4-bit del mismo autor: https://huggingface.co/Xylolabs/phi-4-MLX-4bit
- Modelo base: https://huggingface.co/microsoft/phi-4
- Guia de ejecucion en Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/phi-4-mlx-8bit/
- Libreria MLX-LM: https://github.com/ml-explore/mlx-lm
- Documento de benchmarks del autor: ./BENCHMARKS.md (dentro del repositorio)
- Repositorio de utilidades del autor (segunda opcion): https://github.com/XylolabsInc/tensix-bfp-gptq
