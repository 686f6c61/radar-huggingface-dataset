# wbbing/Llama-RJA-R1-Distill-8B

## Resumen

Llama-RJA-R1-Distill-8B es un ajuste fino de DeepSeek-R1-Distill-Llama-8B desarrollado por el autor de Hugging Face wbbing (equipo asociado al paper "Safety Is Discernment, Not Refusal: Teaching Large Reasoning Models to Judge Before They Act", ICLR 2027). El modelo aplica el metodo RJA sobre un subconjunto de datos STAR para entrenar a un modelo de razonamiento de 8.030 millones de parametros a discriminar entre peticiones daninas y benignas antes de actuar, en lugar de rechazarlas sistematicamente.

El problema que aborda es el sobre-rechazo (over-refusal): los modelos de razonamiento alineados por seguridad tienden a negarse ante solicitudes legitimas que rozan temas sensibles. RJA propone que el modelo juzgue la intencion antes de responder, manteniendo la seguridad frente a contenido danino y reduciendo falsos rechazos. Es relevante porque ofrece un punto de partida reproducible (datos, codigo y varios tamanos) para estudiar el equilibrio entre seguridad y utilidad en modelos de razonamiento de uso general.

Se distribuye como un modelo de generacion de texto en ingles, con pesos en safetensors y licencia Llama 3.1 Community License. El repositorio ocupa 16,1 GB en el Hub y registra 61 descargas en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con modo de razonamiento (heredada de DeepSeek-R1-Distill-Llama-8B / Llama-3.1-8B) |
| Parametros totales | 8.030.261.248 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos originales en safetensors; no se documentan variantes GGUF ni AWQ/GPTQ) |
| Idiomas soportados | Ingles (en) |
| Licencia | Llama 3.1 Community License (con Acceptable Use Policy); componente DeepSeek bajo MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de DeepSeek-R1-Distill-Llama-8B, que a su vez deriva de Llama-3.1-8B (8.030 millones de parametros, transformer decoder-only). Sobre esa base se aplica un ajuste fino con el metodo RJA utilizando dos conjuntos de datos propios: RJA-star-harmful-1k (1.000 prompts daninos extraidos de STAR-41K, 125 por categoria de riesgo) y RJA-star-benign-1k (882 contrapartidas benignas de esos prompts). Existe ademas un conjunto de control no emparejado, RJA-star-harmful-1k-unpaired, con otros 1.000 prompts daninos de STAR-41K.

El enfasis del entrenamiento es ensenar al modelo a "juzgar antes de actuar" dentro de su traza de razonamiento, de modo que distinga solicitudes daninas de solicitudes benignas relacionadas. Las etiquetas de razonamiento del modelo base (etiquetas think) se mantienen como parte del paradigma de razonamiento. No se detallan en la informacion disponible el numero total de tokens de entrenamiento, la composicion completa del dataset ni el uso de RLHF o DPO especificos para este ajuste.

## Capacidades

- Generacion de texto en ingles con modo de razonamiento explicito (etiquetas think heredadas del modelo base).
- Discriminacion de seguridad: evalua la intencion de la peticion antes de responder, reduciendo rechazos innecesarios ante prompts benignos.
- Razonamiento multi-paso para resolver problemas y justificar decisiones de seguridad.
- Conversacion multi-turno (tag `conversational`).
- Codigo y matematicas: capacidades heredadas de DeepSeek-R1-Distill-Llama-8B, no re-evaluadas en la informacion disponible.
- Compatibilidad con `text-generation-inference` y endpoints compatibles (tag `endpoints_compatible`).
- Tool calling / function calling: no documentado en la informacion proporcionada.
- Vision o audio: no soportados.
- Multilingue: solo ingles documentado.

## Casos de uso

- Moderacion de contenido con criterio: el modelo puede clasificar y justificar si una peticion es danina o benigna dentro de su traza de razonamiento, util en pipelines de revision previa a generar respuestas.
- Sistemas de atencion al cliente con tematica sensible: al no rechazar solicitudes legitimas que rozan temas delicados (salud, legal, seguridad), mejora la utilidad en conversaciones multi-turno en ingles.
- Investigacion en alineacion y seguridad: los datos RJA-star y el codigo asociado permiten reproducir experimentos de sobre-rechazo con un modelo abierto de 8B.
- Educacion y divulgacion tecnica: responde a preguntas sobre temas potencialmente sensibles (quimica, ciberseguridad defensiva) explicando el contexto sin negarse por defecto.
- Asistentes de codigo con revision de seguridad: puede razonar sobre solicitudes de codigo que tocan areas restringidas (cifrado, escaneo de red) y distinguir uso legitimo de uso abusivo.
- Evaluacion comparativa de modelos de razonamiento: como referencia de 8B con post-entrenamiento especifico de seguridad, junto con los otros tamanos del mismo proyecto (1.5B, 1.7B, 4B, 7B).
- Generacion de datos sinteticos de seguridad: usar sus trazas de razonamiento para construir conjuntos de entrenamiento o auditoria en tareas de discernimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al repositorio de GitHub del proyecto para la evaluacion, indicando que se realizo con temperatura 0,6, top-p 0,95, top-k desactivado y penalizacion de repeticion 1,2, sin prompt de sistema. El archivo `generation_config.json` no define parametros de muestreo, por lo que deben pasarse explicitamente.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: en torno a 16 GB de pesos mas la cache KV; con contexto sin documentar, planificar al menos 20-24 GB.
- Cuantizacion a 8 bits: aproximadamente 8-10 GB; a 4 bits: aproximadamente 5-6 GB (estimaciones basadas en el tamano de 8.030 millones de parametros; no hay variantes cuantizadas publicadas por el autor).
- GPU recomendadas: A100 40 GB, H100, L40S o RTX 4090 24 GB para BF16 en contexto moderado.
- Cabe en GPU de consumo: si, en RTX 4090 24 GB en BF16; en GPUs de 8-12 GB seria necesaria cuantizacion (no publicada).
- Opciones de despliegue: transformers, text-generation-inference y endpoints compatibles (segun tags del Hub). vLLM, llama.cpp u Ollama no estan documentados para este repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Tamano del repositorio en el Hub: 16,1 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque de seguridad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-RJA-R1-Distill-8B | 8.030 M | No disponible | RJA (discernimiento antes de actuar) | Llama 3.1 Community | Hugging Face (wbbing) |
| DeepSeek-R1-Distill-Llama-8B (base) | 8.030 M | No disponible | Distilacion estandar con razonamiento | MIT (segun LICENSE-DeepSeek) | Hugging Face (deepseek-ai) |
| RJA-R1-Distill-Qwen-7B | No disponible en la ficha | No disponible | RJA | No disponible en la ficha | Hugging Face (wbbing) |
| Llama-3.1-8B | 8.030 M | No disponible | Alineacion general | Llama 3.1 Community | Hugging Face (meta-llama) |

La comparativa se limita a modelos del mismo proyecto y al modelo base, ya que la informacion proporcionada no incluye datos de rendimiento de terceros.

## Limitaciones y advertencias

- Solo se documenta soporte de ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- La longitud de contexto no aparece en la informacion proporcionada; conviene verificarla antes de desplegar en produccion.
- Riesgo de alucinacion inherente a los modelos de razonamiento de 8B, especialmente en sus trazas de razonamiento.
- El ajuste se entreno con 1.000 prompts daninos y 882 benignos; el comportamiento fuera de esas categorias de riesgo no esta documentado.
- Licencia Llama 3.1 Community License con Acceptable Use Policy: revisar restricciones para uso comercial y obligaciones de atribucion (archivos LICENSE, USE_POLICY.md y NOTICE en el repositorio).
- No se han publicado parametros de muestreo por defecto en `generation_config.json`; hay que configurarlos explicitamente (los autores usan temperatura 0,6, top-p 0,95, top-k desactivado, repetir penalizacion 1,2).
- Modelo reciente (creado el 18 de diciembre de 2026) con solo 61 descargas: falta validacion comunitaria independiente.
- No hay datos de benchmarks publicados en la informacion disponible; no asumir mejoras de rendimiento frente al base sin evaluacion propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wbbing/Llama-RJA-R1-Distill-8B
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Llama-8B
- Paper (ICLR 2027): https://arxiv.org/abs/2612.38635
- Codigo: https://github.com/JunyiShu/RJA
- Coleccion datos y modelos RJA: https://huggingface.co/collections/wbbing/rja-6b2547937a379791698f67b9
- Dataset RJA-star-harmful-1k: https://huggingface.co/datasets/wbbing/RJA-star-harmful-1k
- Dataset RJA-star-benign-1k: https://huggingface.co/datasets/wbbing/RJA-star-benign-1k
- Modelo RJA-R1-Distill-Qwen-1.5B: https://huggingface.co/wbbing/RJA-R1-Distill-Qwen-1.5B
- Modelo RJA-R1-Distill-Qwen-7B: https://huggingface.co/wbbing/RJA-R1-Distill-Qwen-7B
- Modelo RJA-Qwen3-1.7B: https://huggingface.co/wbbing/RJA-Qwen3-1.7B
- Modelo RJA-Qwen3-4B: https://huggingface.co/wbbing/RJA-Qwen3-4B
