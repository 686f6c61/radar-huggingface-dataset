# OSMIA1/OPO-IA-Muse-Glimmer-1.5-30B-GGUF

## Resumen

OPO-IA-Muse-Glimmer-1.5-30B-GGUF es una recarga (re-upload) en formato GGUF del modelo Muse Glimmer 1.5-30B de Meta Superintelligence Labs, publicada por el usuario OSMIA1 en Hugging Face. El modelo original es un transformer causal denso de unos 29,6B parametros con un codificador de percepcion visual ViT-G/14 de ~1,8B, disenado para programacion agente y ejecucion local de agentes de IA.

La version GGUF esta orientada a inferencia local con llama.cpp y Unsloth, e incluye cuantizaciones dinamicas (UD-Q4_K_XL, NVFP4) derivadas de los modelos QAT INT4 y NVFP4 de Meta. El modelo anade respecto a la version 1.0 entrada de video y una ventana de contexto de mas de 1M de tokens (1.048.576 tokens segun config.json), lo que permite mantener codigo fuente, logs de tests y resultados de herramientas en la misma conversacion.

Su relevancia actual radica en combinar un tamano (30B) que cabe en GPU de consumo con cuantizacion de 2 a 4 bits, soporte multimodal (texto, imagen y video), tool calling y razonamiento controlable en cuatro niveles (low, medium, high, xhigh), todo bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con codificador de percepcion (ViT-G/14) |
| Parametros totales | ~29,6B (incluye codificador visual); metadatos del Hub: 27.854.794.240 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1.048.576 tokens (1M+) |
| Tipos de cuantizacion | GGUF dinamico Unsloth (2-bit, 3-bit, 4-bit UD-Q4_K_XL, 6-bit, 8-bit) y NVFP4 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repositorio base en safetensors) |

Otros datos tecnicos del modelo base: dimension oculta 6656, 52 capas, patron de atencion [Local, Local, Local, Global] repetido con ventana deslizante de 2048, atencion con compuerta (gated attention), 32 cabezas Q y 2 KV (GQA 16:1), dimension de cabeza 128, FFN SwiGLU con dimension intermedia 19.968, RoPE con theta 500.000 solo en capas locales, vocabulario de 202.048 tokens (200.000 BPE + 2.048 especiales), maximo 4.096 tokens visuales por imagen, corte de conocimiento el 28 de febrero de 2026.

## Arquitectura y entrenamiento

El modelo es un transformer causal denso con un codificador de percepcion visual ViT-G/14 de 50 capas, anchura 1536 y patch size 14, de aproximadamente 1,8B de parametros. La atencion alterna tres capas locales con ventana deslizante de 2048 y una capa global, con atencion con compuerta y GQA 16:1 (32 cabezas Q frente a 2 KV). El codificador posicional RoPE (theta 500.000) se aplica solo en las capas locales, lo que reduce coste computacional en contextos largos.

Los datos de entrenamiento proceden de fuentes publicas y de terceros multimodales, junto con informacion de productos y servicios de Meta, curados y enriquecidos por Meta y sus proveedores. La model card no detalla el numero de tokens de entrenamiento ni si se emplearon tecnicas de RLHF o DPO. Destacan como innovaciones la ventana de contexto de 1M+ tokens, la entrada de video, el razonamiento controlable en cuatro niveles (low, medium, high, xhigh, con xhigh por defecto) y las versiones QAT INT4 y NVFP4 de las que derivan las cuantizaciones GGUF near-lossless de Unsloth.

## Capacidades

- Generacion de texto y razonamiento con trazas de razonamiento controlables en cuatro niveles (low, medium, high, xhigh).
- Programacion agente: trabaja sobre un codebase, escribe correcciones y ejecuta tests (Terminal-Bench 4.1: 34,9 en 1.5 frente a 0,5 en 1.0, segun Meta).
- Tool calling y function calling: planifica tareas, llama herramientas en secuencia y usa sus resultados para decidir el siguiente paso.
- Razonamiento multi-paso y uso en agentes con trazas de razonamiento mas cortas y menos pasos en tareas complejas.
- Entrada multimodal: texto, imagen y video; salida solo de texto. Maximo 4.096 tokens visuales por imagen.
- Contexto largo de 1M+ tokens para mantener codigo, logs y resultados de herramientas en una misma conversacion.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Programacion agente en local: el modelo puede recorrer un repositorio, localizar el fallo, escribir un parche y ejecutar la suite de tests gracias a su contexto de 1M+ tokens y al soporte de tool calling; encaja en equipos que no quieren enviar codigo a la nube.
- Depuracion con grabaciones de pantalla: a partir de una grabacion de video de un bug junto con el codigo, el modelo puede redactar un test que reproduzca el problema, aprovechando la entrada de video y los 4.096 tokens visuales por imagen.
- Asistentes de codigo integrados en IDE: con cuantizacion de 4 bits (17 GB de RAM+VRAM estimados) puede ejecutarse en una estacion de trabajo con GPU de consumo y responder con latencia interactiva.
- Automatizacion de pipelines CI/CD: el modelo puede interpretar logs de tests y resultados de herramientas en conversaciones largas y proponer correcciones o comandos siguientes mediante function calling.
- Analisis de documentacion tecnica y capturas: al aceptar imagen y texto, sirve para extraer informacion de diagramas, capturas de error o documentacion escaneada y responder preguntas sobre ella.
- Agentes de investigacion multi-paso: con razonamiento controlable (nivel high o xhigh) y tool calling secuencial, puede planificar busquedas, ejecutar herramientas y sintetizar resultados en tareas de varios pasos.
- Despliegue en Mac con memoria unificada: las cuantizaciones de 2 a 4 bits (12-17 GB estimados) permiten ejecutar el modelo en equipos Apple Silicon para prototipado y uso personal.

## Benchmarks y rendimiento

| Benchmark | Muse Glimmer 1.5-30B | Muse Glimmer 1.0-30B |
|---|---|---|
| Terminal-Bench 4.1 | 34,9 | 0,5 |

Datos reportados por Meta en la model card. No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar.

## Requisitos de hardware

- VRAM/RAM estimada (Unsloth Dynamic GGUF, chats cortos, sumando RAM y VRAM o memoria unificada en Mac): 2-bit 12-14 GB; 3-bit 14-15 GB; 4-bit 17 GB; 6-bit 20-22 GB; 8-bit 34 GB.
- Cabe en GPU de consumo: si, con cuantizacion de 2 a 4 bits en tarjetas de 16-24 GB (por ejemplo RTX 4090 o RTX 5090). La model card cita 200-300 tokens/s con UD-Q4_K_XL en una RTX 5090 mediante Unsloth Desktop.
- GPU recomendadas: RTX 5090 o RTX 4090 para cuantizaciones de 4 bits; A100/H100 para 8 bits o contexto muy largo.
- Opciones de despliegue: llama.cpp, Unsloth Desktop, Unsloth Dynamic v3.1 GGUFs; el repositorio base es compatible con transformers y endpoints.
- Latencia y throughput: 200-300 tokens/s en RTX 5090 con UD-Q4_K_XL (dato de la model card); no hay mas cifras disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse Glimmer 1.5-30B (este, GGUF) | ~29,6B | 1M+ | Texto, imagen, video | Apache 2.0 | Hugging Face (GGUF y safetensors) |
| Muse Glimmer 1.0-30B | ~30B | No disponible | Texto e imagen | Apache 2.0 | Hugging Face |
| Alternativas de ~30B denso con vision | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparativa con datos en la informacion disponible es frente a Muse Glimmer 1.0: mismo tamano, pero 1.5 anade video, contexto de 1M+ tokens y mejora Terminal-Bench 4.1 de 0,5 a 34,9. No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; el entrenamiento incluye datos de productos y servicios de Meta, lo que puede introducir sesgos de dominio.
- Riesgo de alucinacion: no se documenta en la model card; como todo modelo generativo, requiere verificacion en tareas de codigo y agentes.
- Idiomas soportados: no disponibles; no se puede confirmar el rendimiento multilingue.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base de Meta y de los datos de entrenamiento.
- Es una recarga de terceros (OSMIA1) del GGUF de Unsloth; la integridad y actualizacion dependen del repositorio de origen.
- El contexto de 1M+ tokens tiene coste computacional alto; las estimaciones de RAM/VRAM de la model card son para chats cortos y no para contexto maximo.
- El razonamiento por defecto es xhigh, lo que puede aumentar latencia y consumo de tokens si no se ajusta el nivel.
- El corte de conocimiento es el 28 de febrero de 2026; informacion posterior no esta incluida.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/OSMIA1/OPO-IA-Muse-Glimmer-1.5-30B-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- GGUF de Unsloth: https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-GGUF
- Guia de Unsloth: https://unsloth.ai/docs/models/muse-glimmer
- Unsloth Dynamic v3.1 GGUFs: https://unsloth.ai/docs/basics/dynamic-3.0-ggufs
- Unsloth Desktop: https://unsloth.ai/docs/desktop
- Repositorio Unsloth: https://github.com/unslothai/unsloth
- Paper del codificador de percepcion: https://arxiv.org/abs/2504.13181
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Discord del autor: https://discord.gg/hKrYsatX9X
