# Xylolabs/Sophon-Realtime-4B-Flash-MLX-4bit

## Resumen

Sophon-Realtime-4B-Flash-MLX-4bit es una cuantizacion en 4 bits para Apple Silicon (formato MLX) del modelo base adventists-ai/Sophon-Realtime-4B-Flash, publicada por Xylolabs. El modelo original es un transformer de tipo Qwen3 con aproximadamente 4.000 millones de parametros, orientado a generacion de texto conversacional, y esta version lo empaqueta en un repositorio de 2,3 GB para su ejecucion local en equipos con chip de Apple mediante la libreria ml-explore/mlx-lm.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 4B en portatiles y equipos de sobremesa con memoria unificada de 16 GB, manteniendo una longitud de contexto de 32K tokens segun la documentacion del autor. La cuantizacion emplea calibracion Hessian OBS con precision mixta (4, 6 y 8 bits) y normas, escalas y sesgos en BF16, lo que reduce el tamano a menos de la mitad respecto a la version de 8 bits del mismo autor.

El modelo se distribuye con licencia Apache 2.0 y esta etiquetado como text-generation y conversational, aunque la informacion disponible no detalla los idiomas soportados ni los datos de entrenamiento del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (derivada del modelo base adventists-ai/Sophon-Realtime-4B-Flash) |
| Parametros totales | No disponible (el nombre del modelo indica 4B; el recuento de parametros del repo no esta verificado) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | 32K tokens (segun la tabla de hardware del autor) |
| Tipos de cuantizacion | 4-bit MLX con precision mixta 4/6/8 bits, calibracion Hessian OBS, affine g=64, normas/escalas/sesgos en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

La arquitectura del modelo base es un transformer de la familia Qwen3, segun la etiqueta `qwen3` del repositorio. Esta version concreta no introduce cambios arquitectonicos: es una cuantizacion post-entrenamiento del checkpoint `adventists-ai/Sophon-Realtime-4B-Flash` (revision `052cb793`), realizada por Xylolabs con su metodo de calibracion Hessian OBS sobre precision mixta 4/6/8 bits y parametros de normalizacion en BF16.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si el modelo base empleo RLHF o DPO. La model card solo documenta el proceso de cuantizacion y las metricas de fidelidad frente a la referencia BF16: divergencia KL media de 0,050297 y acuerdo top-1 del 88,89 % en WikiText-2, y 0,055977 / 89,49 % en prosa reservada. No se mencionan innovaciones como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en ingles y otros idiomas no especificados.
- Razonamiento y respuesta a instrucciones, segun el pipeline `text-generation`.
- Ventana de contexto de 32K tokens, adecuada para conversaciones multi-turno largas.
- No se documenta soporte explicito de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo de pensamiento (etiquetas think), vision ni audio.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede atender conversaciones multi-turno con hasta 32K tokens de contexto ejecutandose en MacBook Air o Mac mini con 16 GB de memoria unificada, sin depender de la nube.
- Prototipado de aplicaciones de chat en Apple Silicon: con `mlx_lm.generate` o `mlx_lm.server` se puede levantar un endpoint local para pruebas de UX antes de desplegar en produccion.
- Generacion de texto en entornos con requisitos de privacidad: al ejecutarse localmente, los datos no salen del dispositivo, lo que encaja en flujos con informacion sensible.
- Evaluacion comparativa de cuantizaciones: la model card publica metricas KL y top-1 frente a BF16, lo que permite usar este checkpoint como referencia para estudiar el impacto de la cuantizacion 4-bit en tareas de generacion.
- Generacion de borradores y resumenes de documentos medianos: los 32K tokens de contexto permiten procesar articulos o informes completos en una sola pasada.
- Integracion en pipelines de generacion offline: el formato MLX y el tamano de 2,3 GB facilitan distribuir el modelo en repositorios internos y ejecutarlo en lotes sobre equipos Apple.

## Benchmarks y rendimiento

La model card solo publica metricas de fidelidad de la cuantizacion frente a la referencia BF16, no benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.).

| Metrica | MLX 4-bit OBS (2,32 GB) | MLX 8-bit (4,27 GB) |
|---|---:|---:|
| WikiText-2 KL | 0,050297 | 0,001425 |
| WikiText-2 top-1 | 88,89 % | 97,81 % |
| Held-out KL | 0,055977 | 0,001437 |
| Held-out top-1 | 89,49 % | 98,25 % |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 2,3 GB de pesos; con overhead de contexto y KV cache, cabe holgadamente en 16 GB de memoria unificada para 32K tokens.
- GPU recomendadas: chips Apple Silicon (M1 en adelante); la model card lista MacBook Air, Mac mini, MacBook Pro, Mac Studio y Mac Studio Ultra con 16, 24, 36, 48, 64, 128 y 256 GB de memoria unificada.
- No es compatible con GPUs NVIDIA/AMD en su formato actual (MLX es especifico de Apple Silicon).
- Opciones de despliegue: `mlx_lm.generate`, `mlx_lm.server` y el resto de utilidades de ml-explore/mlx-lm; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Sophon-Realtime-4B-Flash-MLX-4bit | ~4B (no verificado) | 32K | MLX 4-bit | Apache 2.0 | Cuantizacion 4-bit, 2,32 GB |
| Xylolabs/Sophon-Realtime-4B-Flash-MLX-8bit | ~4B (no verificado) | 32K | MLX 8-bit | Apache 2.0 | Misma base, 4,27 GB, mayor fidelidad (top-1 97,8 %) |
| adventists-ai/Sophon-Realtime-4B-Flash | ~4B (no verificado) | No disponible | BF16 | No disponible | Modelo base sin cuantizar |

No se dispone de datos de benchmarks de tareas para comparar el rendimiento frente a otros modelos de la misma categoria.

## Limitaciones y advertencias

- La cuantizacion 4-bit introduce una perdida medible de fidelidad: acuerdo top-1 del 88,89 % frente al 97,81 % de la version 8-bit en WikiText-2.
- El modelo solo funciona en Apple Silicon con MLX; no es portable a CUDA ni a CPU generica sin reconvertir los pesos.
- No se documentan los idiomas soportados ni el comportamiento multilingue.
- No se documenta soporte de tool calling, agentes ni modo de pensamiento, lo que limita su uso en pipelines agenticos.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base adventists-ai/Sophon-Realtime-4B-Flash, cuya licencia no se detalla en esta ficha.
- El recuento de parametros del repositorio no esta verificado; el tamano "4B" proviene del nombre del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Sophon-Realtime-4B-Flash-MLX-4bit
- Modelo base: https://huggingface.co/adventists-ai/Sophon-Realtime-4B-Flash
- Version 8-bit: https://huggingface.co/Xylolabs/Sophon-Realtime-4B-Flash-MLX-8bit
- Guia de ejecucion: https://modelzoo.xylolabs.com/m/sophon-realtime-4b-flash-mlx-4bit/
- Libreria MLX-LM: https://github.com/ml-explore/mlx-lm
- Repositorio de la herramienta de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
