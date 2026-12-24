# Xylolabs/Qwen2.5-7B-Instruct-MLX-8bit

## Resumen

Xylolabs/Qwen2.5-7B-Instruct-MLX-8bit es una cuantizacion de 8 bits en formato MLX del modelo Qwen/Qwen2.5-7B-Instruct (commit `a09a3545`), publicada por Xylolabs para ejecucion local en Apple Silicon. Resuelve el problema de desplegar un modelo de 7 mil millones de parametros en Macs con memoria unificada limitada manteniendo una fidelidad numerica muy alta frente a la referencia BF16, con un tamano de repositorio de 8,1 GB.

El modelo emplea cuantizacion afín de 8 bits con grupo de 64 y normas, escalas y sesgos en BF16. La model card reporta una divergencia KL media de 0,001391 y una coincidencia top-1 del 97,76 % en WikiText-2 frente a la referencia BF16, lo que lo posiciona como una opcion practica para inferencia de Qwen2.5-7B-Instruct en MacBook Air, MacBook Pro, Mac mini y Mac Studio.

La relevancia actual reside en que permite ejecutar un modelo instructivo de 7B con soporte nativo de MLX y una degradacion minima de calidad, disponible bajo licencia Apache 2.0 y listo para usar con `mlx_lm`. La ficha se centra en el artefacto cuantizado; las capacidades heredadas corresponden al modelo base de Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen2), decodificador causal, cuantizado en MLX |
| Parametros totales | 7B en el modelo base Qwen2.5-7B-Instruct (el recuento de parametros del artefacto no esta verificado en la informacion disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 32K segun la tabla de hardware de la model card (8K en configuraciones de 16 GB de memoria unificada) |
| Tipos de cuantizacion | 8 bits afín (grupo g=64), normas/escalas/sesgos en BF16; existe una variante 4-bit del mismo autor |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en formato MLX (libreria `mlx`) |

## Arquitectura y entrenamiento

El artefacto es una cuantizacion post-entrenamiento del modelo Qwen2.5-7B-Instruct original, desarrollado por Qwen. La arquitectura subyacente es un transformer decodificador causal de 7B parametros con atencion por grupos y soporte de contexto largo. Xylolabs aplica cuantizacion afín de 8 bits con grupo de 64, manteniendo normas, escalas y sesgos en BF16 para reducir la deriva numerica.

La documentacion disponible no detalla el dataset de entrenamiento ni procesos de RLHF o DPO del modelo base. Como innovacion destacable del artefacto, la model card compara la cuantizacion 8-bit con una variante 4-bit (OBS) mediante divergencia KL y coincidencia top-1 respecto a la referencia BF16: la version 8-bit logra 0,001391 de KL y 97,76 % top-1 en WikiText-2, y 0,001103 de KL y 98,23 % en texto held-out, frente a 0,036836 / 91,01 % y 0,023599 / 92,93 % de la 4-bit.

## Capacidades

- Generacion de texto multilingue y conversacional, heredadas de Qwen2.5-7B-Instruct (idiomas concretos no disponibles).
- Razonamiento y resolucion de problemas de codigo y matematicas propios del modelo instructivo base (sin cifras verificadas en la informacion disponible).
- Soporte de instrucciones conversacionales y formateo de chat propio de Qwen2.5-Instruct.
- Ejecucion nativa en Apple Silicon mediante MLX, con integracion directa en `mlx_lm`.
- Compatible con el flujo de `mlx_lm.generate` y del Model Zoo de Xylolabs.
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling explicito ni modo de pensamiento para este artefacto.

## Casos de uso

- Asistente local en portatiles Mac: ejecutar Qwen2.5-7B-Instruct en un MacBook Pro con 24 GB de memoria unificada usando `mlx_lm`, con contexto de hasta 32K y fidelidad BF16 del 97,76 % top-1 en WikiText-2.
- Prototipado de aplicaciones conversacionales en Apple Silicon: integracion en scripts Python con `mlx_lm` sin dependencias CUDA, aprovechando que el repositorio ocupa 8,09 GB.
- Generacion de codigo en entornos sin GPU dedicada: usar el modelo en Mac mini o Mac Studio como copiloto de bajo coste energetico.
- Evaluacion de calidad de cuantizaciones: comparar la 8-bit frente a la 4-bit del mismo autor usando los datos de KL y top-1 publicados como referencia.
- Inferencia offline o con requisitos de privacidad: al ejecutarse localmente en memoria unificada, los datos no salen del dispositivo.
- Demos y pruebas academicas en MacBook Air de 16 GB: la model card indica compatibilidad con contexto de 8K en esta configuracion.
- Servicios internos de generacion de texto en macOS: desplegar como backend MLX para tareas de resumen y clasificacion sin infraestructura cloud.

## Benchmarks y rendimiento

Resultados de fidelidad de la cuantizacion frente a la referencia BF16 (datos de la model card):

| Variante | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 8,09 GB | 0,001391 | 97,76 % | 0,001103 | 98,23 % |
| Xylolabs MLX 4-bit (OBS) | 4,39 GB | 0,036836 | 91,01 % | 0,023599 | 92,93 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el modelo cuantizado ocupa 8,09 GB en disco; la model card indica encaje con contexto de 8K en equipos de 16 GB y de 32K en equipos de 24 GB o superiores.
- GPU recomendadas: Apple Silicon (MacBook Air, MacBook Pro, Mac mini, Mac Studio, Mac Studio Ultra). MLX no esta orientado a GPU NVIDIA.
- Cabida en GPU de consumo: no aplica en el sentido CUDA; en Apple Silicon cabe en equipos con 16 GB o mas de memoria unificada.
- Opciones de despliegue: `mlx_lm` (comando `mlx_lm.generate`), Model Zoo de Xylolabs; no es compatible directamente con vLLM, llama.cpp ni Ollama por el formato MLX.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-7B-Instruct-MLX-8bit | 7B (base) | 32K | 8-bit MLX (8,09 GB) | Apache 2.0 | Hugging Face |
| Xylolabs/Qwen2.5-7B-Instruct-MLX-4bit | 7B (base) | 32K | 4-bit OBS MLX (4,39 GB) | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-7B-Instruct | 7B | 32K | BF16 original | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de tareas para comparar rendimiento entre variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; el modelo hereda los del base Qwen2.5-7B-Instruct.
- Riesgo de alucinacion: propio de modelos generativos de 7B; sin datos especificos de este artefacto.
- Limitacion de contexto: la tabla de hardware reduce el contexto a 8K en equipos de 16 GB de memoria unificada; el contexto maximo practico depende de la memoria disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben respetarse las condiciones de atribucion.
- Caveat de produccion: el formato MLX solo funciona en Apple Silicon; no es portable a servidores CUDA sin reconversion. Los datos de fidelidad se basan en KL y top-1, no en evaluaciones de tareas completas.
- Idioma: la informacion no confirma los idiomas soportados del artefacto.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Variante 4-bit: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-MLX-4bit
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/qwen2.5-7b-instruct-mlx-8bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- BENCHMARKS.md: ./BENCHMARKS.md (referenciado en la model card)
