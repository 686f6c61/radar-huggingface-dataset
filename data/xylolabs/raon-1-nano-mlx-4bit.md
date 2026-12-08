# Xylolabs/Raon-1-nano-MLX-4bit

## Resumen

Raon-1-nano MLX 4-bit es una cuantizacion en 4 bits del modelo KRAFTON/Raon-1-nano, realizada por Xylolabs y publicada en formato MLX para su uso con la libreria `mlx-lm` en hardware Apple Silicon. Se trata de un modelo de generacion de texto y conversacion de aproximadamente 3.130 millones de parametros, orientado a los idiomas coreano e ingles, con licencia Apache 2.0. La conversion elimina el bloque MTP (multi-token prediction) del modelo original y comprime los pesos a 4 bits, reduciendo el tamano del repositorio a unos 2,2 GB.

El modelo resuelve el problema de ejecutar un LLM de ~3B en equipos Apple con memoria unificada limitada, manteniendo una fidelidad alta respecto a los pesos BF16 originales. Segun la model card, la cuantizacion 4-bit alcanza un KL de 0,011911 en WikiText-2 y un 93,53% de coincidencia top-1 frente a BF16, con un KL de 0,010451 y 94,06% top-1 en el conjunto held-out. Existe tambien una variante de 8 bits del mismo autor con mayor fidelidad pero mayor tamano (3,4 GB).

La relevancia actual radica en que permite desplegar un modelo conversacional con ventana de contexto de hasta 256K tokens (segun la tabla de hardware de la model card) en un Mac Studio, algo impracticable con los pesos sin cuantizar. El modelo piensa por defecto y admite desactivar ese modo mediante configuracion de la plantilla de chat.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de KRAFTON/Raon-1-nano; bloque MTP eliminado en la conversion MLX) |
| Parametros totales | 3.130.797.136 |
| Parametros activos | no disponible |
| Longitud de contexto | 256K (segun tabla de hardware de la model card) |
| Tipos de cuantizacion | 4-bit (este repo); existe variante 8-bit del mismo autor |
| Idiomas soportados | coreano (ko), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria `mlx`) |

## Arquitectura y entrenamiento

La model card de esta conversion no detalla la arquitectura interna del modelo base ni su proceso de entrenamiento; solo indica que se trata de KRAFTON/Raon-1-nano convertido a MLX para `mlx-lm` y que se ha eliminado el bloque MTP (multi-token prediction) durante la conversion. No se dispone de informacion sobre numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en la informacion proporcionada.

La innovacion tecnica documentada en este repositorio es la propia cuantizacion: Xylolabs publica metricas de divergencia KL y coincidencia top-1 frente a BF16 para validar la perdida de calidad. El modelo conserva el modo de razonamiento ("thinking") del original, activado por defecto, que puede desactivarse pasando `--chat-template-config '{"enable_thinking": false}'`. Los pesos se sirven con `trust-remote-code`, lo que implica cargar codigo Python personalizado (`raon_mlx_model.py`, de KRAFTON) incluido en el repositorio.

## Capacidades

- Generacion de texto y conversacion multi-turno en coreano e ingles.
- Modo de razonamiento (thinking) activado por defecto, desactivable por configuracion de plantilla de chat.
- Ejecucion local en Apple Silicon mediante `mlx-lm` (`mlx_lm.generate` y `mlx_lm.chat`).
- Soporte de contexto largo de hasta 256K tokens segun la tabla de hardware del autor.
- Compatibilidad con el ecosistema MLX (version probada: `mlx==0.32.4`, `mlx-lm==0.32.2`, `transformers==5.20.2`).
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponible en la informacion proporcionada.
- Capacidades de agente o multi-step reasoning mas alla del modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede gestionar dialogos multi-turno en coreano e ingles ejecutandose integramente en memoria unificada de un Mac Studio, sin depender de la nube, gracias a sus 2,18 GB en 4 bits.
- Procesamiento de documentos largos: con una ventana de hasta 256K tokens, resulta adecuado para resumir o extraer informacion de contratos, informes o transcripciones extensas en una sola pasada.
- Prototipado rapido de aplicaciones LLM en Apple Silicon: los comandos `mlx_lm.generate` y `mlx_lm.chat` permiten validar prompts y plantillas de chat sin infraestructura GPU dedicada.
- Traduccion y asistencia bilingue coreano-ingles: el modelo esta entrenado explicitamente para ambos idiomas, por lo que sirve para tareas de traduccion, correccion y redaccion entre ellos.
- Razonamiento asistido con modo thinking: para problemas que requieren pasos intermedios (analisis, planificacion, matematicas basicas) se puede dejar el modo de razonamiento activo; para respuestas rapidas, desactivarlo.
- Evaluacion de cuantizaciones: las metricas KL y top-1 publicadas permiten usar este repo como referencia para comparar el impacto de la cuantizacion 4-bit frente a 8-bit o BF16 en pipelines propios.
- Despliegue en entornos con restricciones de memoria: al ocupar 2,18 GB, cabe en equipos Apple con 16-32 GB de memoria unificada, lo que facilita demos y pruebas en portatiles.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de cuantizacion (KL y top-1 frente a BF16), no benchmarks de tareas estandar como MMLU o HumanEval.

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 2,18 GB | 0,011911 | 93,53% | 0,025136 | 92,88% | 0,010451 | 94,06% |
| Xylolabs MLX 8-bit | 3,355587 GB | 0,001343 | 97,137% | 0,001630 | 97,745% | 0,001125 | 97,431% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 2,18 GB de pesos en 4 bits; con overhead de contexto y runtime, se recomienda al menos 16 GB de memoria unificada para uso conversacional comodo.
- Hardware objetivo: Apple Silicon con MLX. La model card lista Mac Studio M5 Max y M5 Ultra con 36 GB a 512 GB de memoria unificada, todos apuntando a la variante de 8 bits para contexto de 256K.
- GPU NVIDIA: no soportado por esta conversion (formato MLX); para CUDA habria que usar los pesos originales de KRAFTON u otra cuantizacion (GGUF, etc.).
- Cabe en consumer hardware Apple: si, en cualquier Mac con chip de la serie M y memoria unificada suficiente; el limite practico lo marca el contexto, no los pesos.
- Opciones de despliegue: `mlx-lm` (CLI `mlx_lm.generate` y `mlx_lm.chat`, o API Python). Requiere `--trust-remote-code`.
- Versiones probadas: `mlx==0.32.4`, `mlx-lm==0.32.2`, `transformers==5.20.2`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Fidelidad vs BF16 |
|---|---:|---|---|---|---|
| Xylolabs/Raon-1-nano-MLX-4bit (este) | 3,13B | 256K | MLX, Apple Silicon | Apache 2.0 | KL 0,0119 (WikiText-2), 93,53% top-1 |
| Xylolabs/Raon-1-nano-MLX-8bit | 3,13B | 256K | MLX, Apple Silicon | Apache 2.0 | KL 0,001343 (WikiText-2), 97,137% top-1 |
| KRAFTON/Raon-1-nano (BF16) | 3,13B | no disponible | safetensors, GPU/CPU | Apache 2.0 | referencia (BF16) |

La comparativa con modelos de otros autores no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Solo cubre coreano e ingles de forma declarada; el rendimiento en castellano no esta documentado y probablemente sea inferior.
- La cuantizacion 4-bit introduce degradacion medible: 93,53% de coincidencia top-1 en WikiText-2 y 92,88% en el conjunto de chat frente a BF16. Para tareas sensibles a la precision, la variante 8-bit es preferible.
- El bloque MTP se ha eliminado en la conversion, por lo que no se dispone de decodificacion multi-token especulativa en este repo.
- Requiere `--trust-remote-code`, lo que implica ejecutar codigo Python incluido en el repositorio; conviene auditar `raon_mlx_model.py` antes de usarlo en produccion.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; es un riesgo inherente a modelos de ~3B.
- Sesgos conocidos: no documentados en la model card.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben conservarse los avisos de KRAFTON en `NOTICE` y `LICENSES/`.
- Limitado a hardware Apple Silicon con MLX; no es portable directamente a CUDA, vLLM, TGI ni llama.cpp.
- El contexto de 256K solo se documenta para la variante de 8 bits en la tabla de hardware; el comportamiento del 4-bit a contextos maximos no esta verificado en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Raon-1-nano-MLX-4bit
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-nano
- Variante 8-bit: https://huggingface.co/Xylolabs/Raon-1-nano-MLX-8bit
- Benchmarks completos: https://huggingface.co/Xylolabs/Raon-1-nano-MLX-4bit/blob/main/BENCHMARKS.md
- Repositorio de herramientas de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- MLX: https://github.com/ml-explore/mlx
