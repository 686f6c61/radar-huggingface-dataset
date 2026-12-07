# Xylolabs/GLM-4.6V-Flash-Text-GGUF

## Resumen

GLM-4.6V-Flash-Text-GGUF es una cuantizacion en formato GGUF del modelo zai-org/GLM-4.6V-Flash, publicada por Xylolabs. Se trata de una conversion text-only del modelo multimodal original: se han descartado las capacidades de vision y se ha generado un unico fichero de pesos cuantizado en IQ4_XS con importancia matrix (imatrix), pensado para inferencia con llama.cpp. El resultado es un modelo de aproximadamente 9.400 millones de parametros totales que ocupa 5,26 GB en disco.

La relevancia de esta publicacion es practica: permite ejecutar un modelo de la familia GLM-V en hardware de consumo (una RTX 4090 o 3090 con 24 GB) manteniendo una ventana de contexto de 128K tokens, algo poco habitual en modelos de este tamano. El autor documenta la perdida de calidad frente a BF16 mediante divergencia KL y top-1 accuracy, lo que facilita evaluar el compromiso entre tamano y fidelidad.

La licencia es MIT, heredada del modelo base, lo que permite uso comercial sin restricciones adicionales. El modelo esta etiquetado para ingles y coreano, aunque al derivar de un modelo GLM multilingue su cobertura real puede ser mayor; no se documenta oficialmente en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia GLM-4.6V; detalles de capas y atencion no disponibles en la informacion proporcionada) |
| Parametros totales | 9.400.279.040 (9,4 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 128K tokens (segun tabla de hardware de la model card) |
| Tipos de cuantizacion | IQ4_XS con imatrix (unico fichero publicado) |
| Idiomas soportados | en, ko (etiquetados oficialmente); cobertura adicional no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp); fichero `GLM-4.6V-Flash-Text-IQ4_XS-imat.gguf` de 5,262 GB |

## Arquitectura y entrenamiento

El modelo base zai-org/GLM-4.6V-Flash pertenece a la familia GLM-V de Zhipu AI (Z.ai), descrita en el paper arXiv:2507.01006 "GLM-4.5V and GLM-4.1V-Thinking: Towards Versatile Multimodal Reasoning with Scalable Reinforcement Learning". La familia combina un transformer multimodal con entrenamiento mediante aprendizaje por refuerzo escalable para razonamiento. No se dispone en la informacion proporcionada del numero de tokens de entrenamiento, la composicion del dataset ni los detalles de RLHF/DPO del modelo base.

Esta publicacion concreta no entrena ningun modelo: realiza la conversion de pesos a GGUF y su cuantizacion. La innovacion tecnica esta en el proceso de cuantizacion, que combina Full-Hessian Block-OBS con GPTQ intra-bloque y una importance matrix (`GLM-4.6V-Flash-Text.imatrix`, 11,02 MB) para preservar la fidelidad de los pesos. El autor publica actualizaciones periódicas del fichero IQ4_XS mejorando la divergencia KL media (de 0,03715 el 2026-12-06 a 0,04639 el 2026-12-07 en la metrica agregada reportada). Ademas, se ha eliminado la torre de vision del modelo original, por lo que solo procesa texto.

## Capacidades

- Generacion de texto conversacional y de un solo turno.
- Razonamiento de multiples pasos y cadenas de pensamiento (el modelo base GLM-V soporta modo thinking; la model card no detalla si la conversion preserva todas las etiquetas think).
- Generacion de codigo y matematicas (capacidades heredadas del modelo base GLM-4.6V, no verificadas de forma independiente en esta cuantizacion).
- Ventana de contexto de 128K tokens, adecuada para documentos largos y conversaciones multi-turno extensas.
- Soporte multilingue limitado oficialmente a ingles y coreano.
- No soporta vision: la conversion es explicitamente text-only.
- Soporte de tool calling y function calling: no documentado en la model card de esta cuantizacion; depende de la plantilla Jinja del modelo base (se recomienda `--jinja` en llama.cpp).
- Compatible con endpoints (tag `endpoints_compatible`).

## Casos de uso

- Asistente conversacional local: con 5,26 GB de pesos cabe en una RTX 4090 o 3090 y permite desplegar un chatbot privado sin conexion externa, con contexto de 128K para conversaciones largas.
- Procesamiento de documentos extensos: la ventana de 128K permite resumir o extraer informacion de contratos, informes o articulos de decenas de miles de palabras en una sola pasada, en equipos de consumo.
- Generacion de codigo en entornos con GPU unica: el modelo puede integrarse en editores o pipelines locales (por ejemplo, con llama.cpp o servidores compatibles con la API de OpenAI) para autocompletar y explicar codigo sin enviar datos a terceros.
- Razonamiento matematico y analisis paso a paso: util para prototipos de tutoria o verificacion de calculos donde se necesita trazabilidad del razonamiento.
- Despliegue en hardware Apple Silicon: la model card documenta compatibilidad con Mac Studio M5 Max y M5 Ultra con memoria unificada, lo que permite ejecutar el modelo en estaciones de trabajo sin GPU dedicada.
- Fine-tuning o evaluacion de la familia GLM-V: al ser un fichero GGUF ligero, sirve para pruebas rapidas de prompts y comparativas antes de invertir en el modelo completo en BF16.
- Atencion al cliente automatizada en ingles o coreano: con contexto largo y licencia MIT, se puede desplegar en produccion sin coste de licencia, siempre que el caso de uso encaje con los idiomas soportados.

## Benchmarks y rendimiento

Los unicos datos publicados corresponden a la fidelidad de la cuantizacion frente a BF16, no a benchmarks de capacidad (MMLU, HumanEval, GSM8K, etc.). No se han publicado resultados de benchmarks de capacidad en la informacion disponible.

| Metrica | IQ4_XS-imat (5,262 GB) |
|---|---|
| WikiText-2 KL | 0,019683 |
| WikiText-2 top-1 | 93,534 % |
| Held-out KL | 0,073105 |
| Held-out top-1 | 92,078 % |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,3 GB solo para los pesos; con cache KV para 128K de contexto se necesita bastante mas, por lo que la model card recomienda 24 GB o mas para aprovechar la ventana completa.
- GPU recomendadas: RTX 4090, RTX 3090 (24 GB), RTX 5090 (32 GB), RTX 6000 Ada (48 GB), H100 (80 GB), B200 (192 GB), B300 (288 GB).
- Cabe en GPU de consumo: si, en RTX 4090 y RTX 3090 con 24 GB, segun la tabla del autor; tambien en configuraciones con 2 x 24 GB.
- Memoria unificada: Mac Studio M5 Max y M5 Ultra, DGX Spark (128 GB unificados).
- Opciones de despliegue: llama.cpp (build concreto enlazado en la model card, commit cd959bae99ff4bed22bef2604f45241c09bbb8c8 o superior); ejecucion con `llama-cli -m GLM-4.6V-Flash-Text-IQ4_XS-imat.gguf --jinja`. Otros runners compatibles con GGUF (Ollama, LM Studio, servidores con API OpenAI) no se mencionan explicitamente pero deberian funcionar si soportan la arquitectura GLM4.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos comparativos de rendimiento frente a otros modelos en la informacion proporcionada. A continuacion se comparan caracteristicas objetivas con alternativas plausibles de tamano similar, marcando los datos no verificados.

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato |
|---|---|---|---|---|---|
| GLM-4.6V-Flash-Text-GGUF (esta ficha) | 9,4 B | 128K | IQ4_XS-imat (5,26 GB) | MIT | GGUF |
| Modelo base zai-org/GLM-4.6V-Flash | no disponible | no disponible | BF16 (pesos completos) | MIT | safetensors |
| Alternativas de ~8-9 B (p. ej. Llama 3.1 8B, Qwen2.5 7B) | 7-9 B | 32K-128K | multiples GGUF | licencias variables | GGUF |

La comparativa de rendimiento real entre estos modelos no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo text-only: la torre de vision del GLM-4.6V original ha sido eliminada; no procesa imagenes.
- Idiomas oficiales limitados a ingles y coreano; el rendimiento en castellano no esta documentado y puede degradarse.
- La cuantizacion IQ4_XS introduce perdida de calidad medible (KL en held-out de 0,073 y top-1 de 92,078 % frente a BF16); para tareas sensibles conviene validar contra el modelo completo.
- Riesgo de alucinacion inherente a los modelos generativos; no se documentan mitigaciones especificas en esta conversion.
- Sesgos: no se documentan evaluaciones de sesgo en la model card.
- La plantilla de chat requiere `--jinja` en llama.cpp; sin ella el formato de conversacion puede romperse.
- El uso de contexto de 128K en GPUs de 24 GB requiere cuantizar la cache KV; la model card asume 24 GB como suficiente pero no detalla la configuracion exacta.
- Licencia MIT permite uso comercial, pero el autor de la cuantizacion no ofrece garantias sobre el modelo base; conviene revisar la licencia del modelo original zai-org/GLM-4.6V-Flash.
- El fichero se ha actualizado varias veces (2026-12-05 a 2026-12-07); verificar el hash del fichero descargado si se necesita reproducibilidad.

## Enlaces

- Repositorio Hugging Face de esta cuantizacion: https://huggingface.co/Xylolabs/GLM-4.6V-Flash-Text-GGUF
- Modelo base: https://huggingface.co/zai-org/GLM-4.6V-Flash
- Paper de la familia GLM-V: https://arxiv.org/abs/2507.01006
- Build de llama.cpp recomendado: https://github.com/ggml-org/llama.cpp/tree/cd959bae99ff4bed22bef2604f45241c09bbb8c8
- Repositorio del autor (Xylolabs): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks de cuantizacion del autor: https://huggingface.co/Xylolabs/GLM-4.6V-Flash-Text-GGUF/blob/main/BENCHMARKS.md
