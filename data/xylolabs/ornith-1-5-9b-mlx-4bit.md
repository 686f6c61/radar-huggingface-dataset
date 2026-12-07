# Xylolabs/Ornith-1.5-9B-MLX-4bit

## Resumen

Ornith-1.5-9B-MLX-4bit es una cuantizacion de 4 bits en formato MLX del modelo ornith-ai/Ornith-1.5-9B, desarrollada por Xylolabs para su ejecucion en Apple Silicon. El modelo base pertenece a la familia Qwen3.5 segun las etiquetas del repositorio, cuenta con 8.953.803.264 parametros (aproximadamente 9B) y esta orientado a generacion de texto y conversacion. La cuantizacion emplea calibracion Hessian OBS con precision mixta (4, 6 y 8 bits) y mantiene las normas, escalas y sesgos en BF16.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 9B en equipos con memoria unificada de 16 GB, algo impensable con los pesos originales en BF16. El repositorio ocupa 5,2 GB y la model card documenta una ventana de contexto de 32K en todos los perfiles de hardware listados. La licencia MIT del modelo base facilita su uso comercial, aunque conviene verificar las condiciones del modelo original.

Se trata de una publicacion reciente (diciembre de 2026) con muy poca traccion: 66 descargas y 0 likes en el momento de la consulta. La informacion disponible se limita practicamente a los datos de cuantizacion y hardware; no hay detalles publicados sobre arquitectura interna, datos de entrenamiento ni benchmarks de capacidades del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia qwen3_5, segun tags del repo); detalles internos no disponibles |
| Parametros totales | 8.953.803.264 (aproximadamente 9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32K (segun tabla de hardware de la model card) |
| Tipos de cuantizacion | 4 bits con mezcla 4/6/8 bits (afin affine g=64), normas/escalas/sesgos en BF16; existe variante 8 bits del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors en formato MLX (libreria mlx) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base. Las etiquetas del repositorio indican la familia qwen3_5, lo que sugiere una arquitectura transformer derivada de la linea Qwen, pero no se confirman detalles como atencion, capas ni uso de mezcla de expertos. Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

La innovacion tecnica documentada corresponde al proceso de cuantizacion: calibracion Hessian OBS con precision mixta (4, 6 y 8 bits) y evaluacion de divergencia KL en BF16 frente al modelo de referencia. El autor publica metricas de fidelidad de la cuantizacion (KL y acuerdo top-1) sobre WikiText-2 y prosa reservada, lo que permite estimar la perdida de calidad respecto al original.

## Capacidades

- Generacion de texto y conversacion: el pipeline declarado es text-generation con etiqueta conversational.
- Contexto de 32K tokens segun la tabla de hardware de la model card.
- Capacidades especificas de razonamiento, codigo, matematicas o vision: no disponibles en la informacion proporcionada.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (el campo de idiomas no esta relleno).
- Modo thinking u otras capacidades especiales: no disponibles.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede gestionar conversaciones multi-turno con hasta 32K tokens de contexto en equipos con 16 GB de memoria unificada, lo que permite desplegar un chatbot privado sin conexion a servicios en la nube.
- Generacion de texto en portatiles Apple Silicon: con 5,14 GB de pesos, cabe en un MacBook Air de 16 GB y permite redactar, resumir y reescribir documentos en local con latencia aceptable para uso interactivo.
- Prototipado rapido de aplicaciones LLM: la integracion con mlx_lm permite lanzar inferencia con un solo comando, adecuado para validar prompts y flujos antes de migrar a infraestructura mayor.
- Procesamiento por lotes de documentos en estaciones Mac: la ventana de 32K permite resumir informes o extraer informacion de contratos largos en un Mac Studio sin GPU dedicada.
- Educacion e investigacion: sirve como banco de pruebas para estudiar el impacto de la cuantizacion 4 bits en la calidad de salida, gracias a las metricas KL y top-1 publicadas frente al BF16.
- Evaluacion comparativa de cuantizaciones: el autor publica una variante 8 bits emparejada, lo que permite comparar fidelidad y coste de memoria en el mismo hardware para decidir el compromiso adecuado.
- Desarrollo offline en entornos con restricciones de privacidad: al ejecutarse integramente en local, es apto para prototipos donde los datos no pueden salir del dispositivo.

## Benchmarks y rendimiento

La model card solo publica metricas de fidelidad de cuantizacion frente al modelo BF16 de referencia, no benchmarks de capacidades (MMLU, HumanEval, GSM8K, etc.).

| Variante | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| MLX 4-bit OBS (mezcla 4/6/8 bits) | 5,14 GB | 0,051593 | 90,69% | 0,045836 | 90,97% |
| MLX 8-bit | 9,51 GB | 0,005070 | 97,54% | 0,001602 | 97,77% |

No se han publicado resultados de benchmarks de capacidades en la informacion disponible.

## Requisitos de hardware

- Memoria unificada minima: 16 GB para la variante 4 bits (MacBook Air o Mac mini), con contexto de 32K.
- Perfiles validados por el autor: 16, 24, 36, 48, 64, 128 y 256 GB de memoria unificada, todos con contexto de 32K.
- GPU dedicadas (A100, H100, RTX 4090): no aplica; el formato MLX esta orientado a Apple Silicon y no se documenta soporte CUDA.
- Cabe en GPU de consumo: si, en equipos Apple con memoria unificada de 16 GB o superior; no se indica soporte para GPUs NVIDIA de consumo.
- Opciones de despliegue: mlx_lm (comando `mlx_lm.generate`); no se documentan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Ornith-1.5-9B-MLX-4bit | 8,95B | 32K | MLX safetensors 4 bits | MIT | Objeto de esta ficha; 5,14 GB |
| Ornith-1.5-9B-MLX-8bit | 8,95B | 32K | MLX safetensors 8 bits | MIT | Misma familia, 9,51 GB, mayor fidelidad (top-1 97,5%) |
| ornith-ai/Ornith-1.5-9B | 8,95B | no disponible | BF16 | MIT | Modelo base sin cuantizar; referencia de calidad |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Perdida de fidelidad por cuantizacion: el acuerdo top-1 frente al BF16 es del 90,69% en WikiText-2 y del 90,97% en prosa reservada, con divergencia KL de 0,0516 y 0,0458 respectivamente; para tareas sensibles a la precision conviene valorar la variante 8 bits.
- Sesgos conocidos: no documentados en la informacion disponible.
- Riesgo de alucinacion: no cuantificado; el modelo base no publica evaluaciones de veracidad.
- Limitaciones de contexto o idioma: el contexto se declara en 32K, pero no se especifica el rendimiento en contextos largos; los idiomas soportados no estan indicados.
- Restricciones de licencia: MIT, lo que permite uso comercial, pero conviene verificar las condiciones del modelo base ornith-ai/Ornith-1.5-9B.
- Compatibilidad: el formato MLX solo funciona en Apple Silicon; no es portable a CUDA ni a CPU generica sin conversion.
- Madurez: repositorio con 66 descargas y 0 likes, publicado en diciembre de 2026; no hay evidencia de uso en produccion ni validacion independiente.
- Ausencia de benchmarks de capacidades: no se puede evaluar el rendimiento en tareas como razonamiento, codigo o matematicas a partir de la informacion publicada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Ornith-1.5-9B-MLX-4bit
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Variante 8 bits: https://huggingface.co/Xylolabs/Ornith-1.5-9B-MLX-8bit
- BENCHMARKS.md del repositorio: https://huggingface.co/Xylolabs/Ornith-1.5-9B-MLX-4bit/blob/main/BENCHMARKS.md
- Repositorio de la herramienta de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
