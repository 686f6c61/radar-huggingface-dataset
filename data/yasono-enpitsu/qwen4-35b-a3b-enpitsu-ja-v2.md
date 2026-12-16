# yasono-enpitsu/Qwen4-35B-A3B-Enpitsu-JA-v2

## Resumen

Qwen4-35B-A3B-Enpitsu-JA v2.1 es una derivacion no oficial de Qwen/Qwen4-35B-A3B (Alibaba Cloud) orientada a mejorar la calidad de las respuestas en japones y a reducir la tasa de rechazos. Su autor es yasono-enpitsu, y la publica en Hugging Face bajo licencia Apache 2.0. El modelo parte de Qwen4-35B-A3B-Unbound v1.4 de nokeep, un ajuste previo que reduce las negativas del modelo original, y sobre el que Enpitsu aplica una correccion especifica para japonés.

La arquitectura subyacente es un modelo Mixture-of-Experts (MoE) de 35B parametros totales con aproximadamente 3B activos por token (de ahi el sufijo A3B), lo que explica que el repo ocupe 132,6 GB en pesos completos (56.376.690.560 parametros segun metadatos del Hub) mientras la inferencia cuantizada cabe en una GPU de consumo. El modelo se distribuye en cuatro formatos: GGUF Q4_K_M (24,0 GB), Basalt NVFP4 (34,4 GB), FP8 y BF16 en safetensors, lo que cubre desde llama.cpp hasta vLLM o SGLang.

Su relevancia actual radica en que resuelve un problema concreto detectado en el modelo base: la mezcla de ingles y chino dentro de respuestas en japonés. Segun las mediciones del autor, v2.1 reduce esa contaminacion de 14/40 a 6/40 casos y mejora la precision en respuestas cortas y en reformulaciones condicionadas. Es, en resumen, un modelo especializado para despliegues en japonés que necesitan alta disponibilidad y bajo rechazo, con soporte de vision y tool calling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), base Qwen4-35B-A3B |
| Parametros totales | 56.376.690.560 (segun metadatos del Hub; nombre comercial 35B) |
| Parametros activos | Aproximadamente 3B (sufijo A3B); cifra exacta no disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M, Basalt NVFP4, FP8 (safetensors), BF16 (safetensors) |
| Idiomas soportados | Japones (ja), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF, Basalt (NVFP4), safetensors (FP8 y BF16) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE de Qwen4-35B-A3B: un transformer con capa de mezcla de expertos que activa solo una fraccion de los parametros en cada token, lo que permite un modelo de ~56B parametros totales con coste de inferencia cercano al de un modelo de ~3B activos. La informacion proporcionada no detalla el numero de capas, dimensiones ocultas, numero de expertos ni el regimen de atencion; esos datos deben consultarse en la model card de Qwen/Qwen4-35B-A3B.

El proceso de ajuste de Enpitsu-JA es de tipo post-entrenamiento sobre el modelo Unbound v1.4 de nokeep. Las modificaciones documentadas son: (1) actualizacion de la base a Unbound v1.4, (2) aplicacion directa de un parche de una columna para japonés con escala 1.15 sobre la capa de salida en BF16, y (3) reconstruccion de los cuatro formatos (GGUF, Basalt NVFP4, FP8 y BF16) con ese parche ya integrado. El autor no documenta el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO en esta fase; si se sabe que el modelo base Unbound incorpora ajustes propios de nokeep orientados a reducir rechazos. Se incluye un archivo `mmproj-BF16.gguf` para el codificador de vision, lo que confirma que la variante GGUF mantiene capacidades multimodales.

## Capacidades

- Generacion de texto conversacional en japonés e ingles, con enfasis en reducir la mezcla de idiomas dentro de respuestas en japonés.
- Razonamiento y respuestas de formato corto (segun el autor, 18/20 aciertos en preguntas de respuesta corta y formato en v2.1).
- Reformulacion condicionada: el autor reporta 6/6 en tareas de parafraseo con condiciones preservadas, frente a 2/6 en v2.0.
- Soporte de tool calling / function calling: el autor confirma que la propuesta de llamadas a herramientas funciona en Basalt 0.7.3 sobre RTX 5090.
- Capacidad de vision: el repo incluye `mmproj-BF16.gguf` para entrada de imagenes, y el autor confirma entrada de imagenes en la variante Basalt.
- Modo conversacional multi-turno (etiqueta `conversational` en el Hub).
- Comportamiento "uncensored": el modelo rechaza menos que el original, segun la propia model card.
- Capacidad multilingue limitada a japones e ingles; no se declara soporte de otros idiomas.

## Casos de uso

- Atencion al cliente en japonés: el modelo esta ajustado para evitar mezclar ingles o chino en respuestas japonesas, lo que lo hace adecuado para chatbots de soporte en mercados nipones donde la pureza del idioma es un requisito de calidad. El soporte multi-turno y la ventana de contexto (no disponible en la informacion) permiten conversaciones encadenadas.
- Generacion de codigo asistida con tool calling: al soportar function calling, puede integrarse en pipelines de CI/CD o en asistentes de IDE para sugerir cambios, invocar herramientas de lint o ejecutar tests, con la ventaja de que el modelo es ligero en activacion (A3B) y puede servirse en una RTX 5090.
- Analisis de imagenes con descripcion en japonés: la inclusion de `mmproj-BF16.gguf` permite entrada de imagenes; un caso realista es la clasificacion o descripcion automatica de documentos escaneados en japonés en un flujo de digitalizacion.
- Agentes multi-paso en japones: la combinacion de tool calling, razonamiento y baja tasa de rechazo lo hace util para agentes que deben encadenar llamadas a APIs (reservas, consultas a bases de datos) sin que el modelo se niegue a ejecutar acciones legitimes.
- Generacion de contenido editorial en japonés: para redaccion de resumenes, reescritura con restricciones de formato o adaptacion de tono, donde las metricas del autor muestran mejoria en reformulacion condicionada (6/6).
- Evaluacion y prototipado de modelos en japones: investigadores que necesitan un modelo de referencia con licencia Apache 2.0 y pesos abiertos para comparar tecnicas de ajuste linguistico o de reduccion de rechazos.
- Despliegue en local con llama.cpp u Ollama: la variante GGUF Q4_K_M (24,0 GB) permite ejecutar el modelo en estaciones de trabajo con GPU de 24-32 GB, util para entornos con requisitos de privacidad donde no se puede enviar datos a la nube.

## Benchmarks y rendimiento

El autor publica unicamente una evaluacion propia, no estandarizada, sobre 20 preguntas en japones repetidas dos veces, ejecutada en RTX 5090 con llama.cpp y GGUF Q4_K_M. No hay resultados de MMLU, HumanEval, GSM8K ni otros benchmarks publicos en la informacion disponible.

| Metrica (evaluacion propia del autor) | v2.0 | v2.1 |
|---|---:|---:|
| Respuestas en japonés con mezcla de ingles o chino | 14/40 | 6/40 |
| Aciertos en respuesta corta y formato | 16/20 | 18/20 |
| Reformulacion preservando condiciones | 2/6 | 6/6 |

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: GGUF Q4_K_M ocupa 24,0 GB de pesos mas 14,1 GB de tablas PLE Q5_0 (archivo obligatorio), por lo que el total en disco es de ~38,1 GB; en VRAM, el modelo cuantizado necesita del orden de 24-30 GB segun el backend y el contexto. La variante Basalt NVFP4 ocupa 34,4 GB. FP8 y BF16 requieren respectivamente ~56 GB y ~112 GB de VRAM aproximados (estimacion a partir del tamano de pesos, no confirmada por el autor).
- GPU recomendadas: RTX 5090 (confirmada por el autor para Basalt 0.7.3 y llama.cpp), GPUs Blackwell en general para NVFP4; para FP8/BF16 se requieren A100/H100 o GPUs de 80 GB.
- Cabe en GPU de consumo: si, en RTX 5090 (32 GB) con GGUF Q4_K_M o Basalt NVFP4; en GPUs de 24 GB puede requerir offload parcial o contextos reducidos, dato no confirmado.
- Opciones de despliegue: llama.cpp (verificado por el autor), Basalt 0.7.3 (verificado por el autor), vLLM y SGLang para FP8/BF16 (soportados segun la tabla de formatos), Transformers para BF16. Ollama no se menciona explicitamente, aunque los GGUF son compatibles en principio.
- Latencia y throughput: no disponible. El autor no publica cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Enpitsu-JA v2.1 | ~56B totales, ~3B activos | No disponible | ja, en | Apache 2.0 | Derivacion con parche japones y menos rechazos |
| Qwen/Qwen4-35B-A3B (base) | 35B (A3B) | No disponible | Multilingue | Apache 2.0 | Modelo original de Alibaba; mayor tasa de rechazo y mezcla de idiomas en japones |
| nokeepai/Qwen4-35B-A3B-Unbound v1.4 | 35B (A3B) | No disponible | Multilingue | Apache 2.0 | Base de Enpitsu; reduce rechazos pero sin parche especifico para japonés |
| LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA | 35B (A3B) | No disponible | Multilingue | No disponible | LoRA de correccion multilingue citada como creditos por el autor |

La comparativa se limita a variantes del mismo modelo base porque no se dispone de datos de benchmarks que permitan contrastar con arquitecturas distintas. En cuanto a disponibilidad, Enpitsu-JA ofrece cuatro formatos (GGUF, Basalt, FP8, BF16), mientras que la informacion de los otros repositorios no detalla sus formatos.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos; al ser una derivacion "uncensored", el modelo puede producir contenido que el original rechazaria, con los riesgos legales y eticos que ello implica.
- Riesgo de alucinacion: la model card advierte explicitamente de que las salidas no deben confiarse y deben verificarse antes de su uso. No hay datos de tasas de alucinacion.
- Limitaciones de contexto e idioma: solo se declaran japones e ingles; el contexto maximo no esta documentado. La mezcla de idiomas en respuestas japonesas no desaparece por completo (6/40 casos en la evaluacion del autor).
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor incluye un NOTICE y un archivo de creditos que deben respetarse; al ser una derivacion no oficial, no cuenta con el aval de Alibaba Cloud ni de nokeep.
- Caveats para produccion: es una modificacion personal no oficial, sin garantias; los archivos GGUF y Basalt llevan la version en el nombre (v2.1) y deben descargarse como conjunto completo desde la misma revision, incluido `mmproj-BF16.gguf`, cuyo contenido cambio respecto a v2.0. El archivo de tablas PLE Q5_0 (14,1 GB) es obligatorio para el GGUF. La evaluacion publicada es propia, con 20 preguntas, y no sustituye a una evaluacion independiente.

## Enlaces

- Repositorio principal (GGUF Q4_K_M + Basalt NVFP4): https://huggingface.co/yasono-enpitsu/Qwen4-35B-A3B-Enpitsu-JA
- Revision v2.1: https://huggingface.co/yasono-enpitsu/Qwen4-35B-A3B-Enpitsu-JA/tree/v2.1
- Revision v2.0 (anterior): https://huggingface.co/yasono-enpitsu/Qwen4-35B-A3B-Enpitsu-JA/tree/v2.0
- Variante FP8: https://huggingface.co/yasono-enpitsu/Qwen4-35B-A3B-Enpitsu-JA-FP8
- Variante BF16: https://huggingface.co/yasono-enpitsu/Qwen4-35B-A3B-Enpitsu-JA-BF16
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Base Unbound v1.4: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound/tree/v1.4
- Unbound GGUF: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-GGUF
- Unbound Basalt: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-Basalt
- LoRA de correccion multilingue (creditos): https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Web del autor de Unbound: https://nokeep.ai
