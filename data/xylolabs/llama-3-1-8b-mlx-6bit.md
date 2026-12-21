# Xylolabs/Llama-3.1-8B-MLX-6bit

## Resumen

Llama-3.1-8B-MLX-6bit es una version cuantizada a 6 bits del modelo meta-llama/Llama-3.1-8B, publicada por Xylolabs con el formato MLX, el framework de Apple Silicon para inferencia y entrenamiento de modelos de lenguaje. El modelo base, desarrollado por Meta, es un transformer autorregresivo de 8.000 millones de parametros con una ventana de contexto de 128.000 tokens, entrenado sobre mas de 15 billones de tokens y alineado mediante SFT y RLHF.

La relevancia de esta ficha reside en que se trata de una cuantizacion de 6 bits orientada a ejecucion local en hardware Apple (chips M1, M2, M3, M4 y superiores), lo que reduce el peso del modelo a 6,90 GB frente a los aproximadamente 16 GB del checkpoint BF16 original. Segun la model card, la cuantizacion 6-bit mantiene una divergencia KL de 0,002927 en WikiText-2 y un acuerdo top-1 del 97,12% frente a la referencia BF16, lo que la situa en un punto de compromiso interesante entre calidad y huella de memoria.

El modelo se distribuye bajo la Llama 3.1 Community License y esta pensado para generacion de texto y conversacion multilingue en local, sin necesidad de GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autorregresivo con Grouped-Query Attention (GQA) |
| Parametros totales | 8B (modelo base Llama 3.1 8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128.000 tokens |
| Tipos de cuantizacion | 6 bits (MLX); el autor publica tambien variantes de 3, 4 y 8 bits |
| Idiomas soportados | Ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | safetensors (formato MLX) |
| Tamano del repo | 6,9 GB |
| Libreria | mlx |
| Modelo base | meta-llama/Llama-3.1-8B |
| Fecha de publicacion de pesos | 2026-12-06 (segun la model card) |

## Arquitectura y entrenamiento

El modelo base Llama 3.1 8B es un transformer autorregresivo con Grouped-Query Attention, disenado para mejorar la escalabilidad de la inferencia. Fue entrenado por Meta sobre una mezcla nueva de datos publicos en linea que supera los 15 billones de tokens, con una fecha de corte de conocimiento en diciembre de 2023. Las versiones instruction-tuned emplean supervised fine-tuning (SFT) y reinforcement learning with human feedback (RLHF) para alinear el comportamiento con preferencias humanas de utilidad y seguridad.

Esta release concreta de Xylolabs no reentrena el modelo: convierte y cuantiza los pesos originales de meta-llama/Llama-3.1-8B (commit d04e592bb4f6) al formato MLX con precision de 6 bits. La model card reporta metricas de fidelidad frente a la referencia BF16 (KL divergence y acuerdo top-1 en WikiText-2, conjunto de chat y conjunto held-out), lo que permite evaluar el impacto de la cuantizacion. No se documentan innovaciones de arquitectura adicionales ni cambios en el proceso de entrenamiento respecto al modelo original.

## Capacidades

- Generacion de texto y conversacion multilingue en ocho idiomas (ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes).
- Razonamiento y respuesta a instrucciones, al ser la variante instruction-tuned del modelo base.
- Generacion de codigo, ya que el modelo base se entrena sobre texto multilingue y codigo.
- Ventana de contexto de 128.000 tokens, adecuada para tareas de contexto largo.
- Soporte de tool calling y function calling heredado de Llama 3.1 (documentado en el modelo base de Meta).
- Capacidades de agente y razonamiento multi-paso, segun las capacidades del modelo base.
- Ejecucion local en Apple Silicon mediante MLX, sin dependencia de CUDA.
- No dispone de capacidades de vision, audio ni modo de razonamiento extendido (thinking).

## Casos de uso

- Asistente conversacional local en macOS: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a sus 128.000 tokens de ventana, ejecutandose integramente en un Mac con chip Apple Silicon mediante mlx_lm.
- Generacion de codigo en el editor: al soportar tool calling y estar orientado a texto y codigo, puede integrarse en extensiones de editor o pipelines de CI/CD para autocompletado, generacion de tests o revision de cambios.
- Procesamiento de documentos extensos: la ventana de 128.000 tokens permite resumir, extraer informacion o responder preguntas sobre contratos, informes o articulos largos sin trocear el contenido.
- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo y responder en varios idiomas, desplegado en local para evitar enviar datos sensibles a la nube.
- Prototipado de agentes: con soporte de tool calling y razonamiento multi-paso, sirve para construir agentes que consulten APIs o ejecuten acciones encadenadas en entornos de desarrollo.
- Traduccion y generacion multilingue: al cubrir ocho idiomas, es util para traduccion, reescritura o generacion de contenido en espanol, frances, aleman, italiano, portugues, hindi y tailandes.
- Inferencia offline en portatiles: al ocupar 6,90 GB en disco y caber en la memoria unificada de un Mac, permite trabajar sin conexion en entornos con requisitos de privacidad.

## Benchmarks y rendimiento

La model card reporta metricas de fidelidad de la cuantizacion frente a la referencia BF16 (no benchmarks de tareas como MMLU o HumanEval):

| Variante | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 6-bit | 6,90 GB | 0,002927 | 97,12% | 0,001657 | 97,94% | 0,002140 | 97,20% | 6/7 |
| Xylolabs MLX 8-bit | 8,54 GB | 0,000621 | 98,10% | 0,000415 | 98,69% | 0,000571 | 98,10% | no disponible |
| Xylolabs MLX 4-bit | 4,64 GB | 0,038611 | 90,68% | 0,024559 | 92,86% | 0,027745 | 90,04% | no disponible |
| Xylolabs MLX 3-bit | 4,164 GB | 0,129544 | 85,14% | 0,075244 | 88,33% | 0,102968 | 83,92% | 6/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: el repo ocupa 6,9 GB en disco; en ejecucion hay que anadir la memoria del contexto KV, que crece con la longitud de contexto (hasta 128.000 tokens). En la practica se recomienda al menos 8-12 GB de memoria unificada para contextos moderados.
- GPU recomendadas: el formato MLX esta disenado para Apple Silicon (chips M1, M2, M3, M4 y superiores). No esta pensado para GPU NVIDIA ni CUDA.
- Cabe en hardware de consumo: si, en Macs con chip Apple Silicon y memoria unificada suficiente (8 GB o mas, recomendable 16 GB para contextos largos).
- Opciones de despliegue: mlx_lm (libreria oficial de MLX), con el comando `mlx_lm.generate --model Xylolabs/Llama-3.1-8B-MLX-6bit --prompt "Hello"`. No es compatible directamente con vLLM, llama.cpp, Ollama ni TGI, que esperan formatos GGUF o safetensors estandar.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato |
|---|---|---|---|---|---|
| Xylolabs Llama-3.1-8B-MLX-6bit | 8B | 128k | 6 bits | Llama 3.1 Community | MLX safetensors |
| Xylolabs Llama-3.1-8B-MLX-8bit | 8B | 128k | 8 bits | Llama 3.1 Community | MLX safetensors |
| Xylolabs Llama-3.1-8B-MLX-4bit | 8B | 128k | 4 bits | Llama 3.1 Community | MLX safetensors |
| meta-llama/Llama-3.1-8B (BF16) | 8B | 128k | sin cuantizar | Llama 3.1 Community | safetensors |

La variante de 6 bits ofrece un equilibrio entre la de 4 bits (4,64 GB, top-1 90,68%) y la de 8 bits (8,54 GB, top-1 98,10%), con un top-1 de 97,12% y un tamano de 6,90 GB. Frente al checkpoint BF16 original, reduce aproximadamente a la mitad el peso en disco a costa de una divergencia KL pequena.

## Limitaciones y advertencias

- La cuantizacion a 6 bits introduce perdida de calidad frente a BF16 (KL de 0,002927 en WikiText-2 y acuerdo top-1 del 97,12%), por lo que en tareas sensibles a precision conviene evaluar la variante de 8 bits.
- Riesgo de alucinacion inherente a los modelos de lenguaje de 8B; no se documentan mecanismos adicionales de mitigacion en esta release.
- El modelo esta limitado a texto y codigo; no soporta vision ni audio.
- La licencia Llama 3.1 Community License impone restricciones de uso comercial y una politica de uso aceptable (USE_POLICY.md); es necesario revisar sus terminos antes de desplegar en produccion.
- El formato MLX limita el despliegue a hardware Apple Silicon; no es portable a GPU NVIDIA ni a servidores CUDA sin reconversion.
- La fecha de corte de conocimiento del modelo base es diciembre de 2023, por lo que no conoce eventos posteriores.
- El modelo es estatico y no se actualiza con feedback de la comunidad.
- La model card no documenta sesgos especificos ni evaluaciones de seguridad propias de esta cuantizacion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.1-8B-MLX-6bit
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B
- Variante 8-bit: https://huggingface.co/Xylolabs/Llama-3.1-8B-MLX-8bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Llama-3.1-8B-MLX-4bit
- Variante 3-bit: https://huggingface.co/Xylolabs/Llama-3.1-8B-MLX-3bit
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/llama-3.1-8b-mlx-6bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio del proyecto: https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia Llama 3.1: https://github.com/meta-llama/llama-models/blob/main/models/llama3_1/LICENSE
- Recetas Llama: https://github.com/meta-llama/llama-recipes
- Repositorio Llama 3: https://github.com/meta-llama/llama3
