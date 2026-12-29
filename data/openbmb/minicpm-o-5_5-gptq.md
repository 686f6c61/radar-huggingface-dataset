# openbmb/MiniCPM-o-5_5-GPTQ

## Resumen

MiniCPM-o 5.5 es un modelo omni-modal de tipo agente desarrollado por OpenBMB (grupo ModelBest) que se presenta como el primer modelo de agente omni-modal nativo full-duplex: escucha, ve y habla mientras razona y ejecuta acciones. Se construye sobre una arquitectura MoE de 35B parametros totales y aproximadamente 3B activos (35B-A3B), e integra comprension de video, audio y lenguaje, generacion de voz y tool calling en una unica linea temporal mediante multiplexacion por division temporal (OmniAgent-Flow).

Esta ficha corresponde a la version cuantizada GPTQ (W4A16, formato compressed-tensors generado con llm-compressor) del modelo base `openbmb/MiniCPM-o-5_5`, publicada el 28 de diciembre de 2026. La cuantizacion reduce el peso en disco del repositorio a 24,1 GB frente a los pesos BF16 originales, manteniendo las capacidades omni-modales y el soporte de agentes. Es relevante ahora porque el modelo declara SOTA entre modelos omni-modales de menos de 100B parametros en los benchmarks de interaccion full-duplex (76,6 en Omni-StreamingEval, 86,4 en FDB v1.5 y 60,0 en FDB v3) y porque la version GPTQ facilita su despliegue en hardware con VRAM limitada.

La combinacion de licencia Apache 2.0, soporte Day-0 en vLLM, vLLM-Omni, SGLang-Omni, llama.cpp y llama.cpp-omni, y optimizaciones de ejecucion local (Lookahead Expert Scheduling 2.0, con reduccion de memoria del 82% hasta 7,58 GiB) lo convierten en una opcion practica para agentes de voz y video en tiempo real, incluso en dispositivos como un iPad M4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (35B-A3B) omni-modal con modulos de vision, audio y voz; cuantizacion GPTQ W4A16 con compressed-tensors |
| Parametros totales | 35B (segun model card) |
| Parametros activos | Aproximadamente 3B (arquitectura 35B-A3B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GPTQ W4A16 (compressed-tensors, llm-compressor); pesos BF16 originales en el repo base |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (formato transformers con custom_code) |

## Arquitectura y entrenamiento

El modelo se basa en una arquitectura Mixture of Experts de 35B parametros totales con aproximadamente 3B activos por token, disenada para procesar de forma conjunta video, audio y texto con generacion de voz. Sobre esa base se anaden modulos omni-modales para entrada de vision y audio y salida de voz, y el conjunto opera bajo un esquema full-duplex en el que la entrada continua (video y audio en directo) y la salida (voz, texto, tool calls) comparten una linea temporal mediante multiplexacion por division temporal, bautizado como OmniAgent-Flow. Esto permite que el modelo empiece a actuar mientras el usuario sigue hablando y que se reoriente si es interrumpido.

La innovacion tecnica destacada es Lookahead Expert Scheduling 2.0 (LES 2.0), que extiende la planificacion anticipada de expertos del decodificado al prefill, y que junto con optimizaciones on-device reduce la huella de memoria de 42,4 a 7,58 GiB (82%) y la latencia P95 de decision por fotograma de 2,28 s a 0,88 s. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO, por lo que esos datos no estan disponibles. La cuantizacion GPTQ W4A16 se genero con llm-compressor sobre los pesos BF16 de MiniCPM-o 5.5.

## Capacidades

- Comprension omni-modal: procesa video, audio y texto de forma conjunta y genera respuestas de voz, texto o interfaces.
- Interaccion full-duplex nativa: escucha y ve mientras habla, razona y ejecuta acciones; admite interrupciones y redirecciones en tiempo real.
- Tool calling / function calling nativo en modo full-duplex, integrado en la misma linea temporal que la conversacion.
- Modo agente multi-paso (OmniAgent-Flow): puede iniciar acciones antes de que el usuario termine de hablar y seguir conversando mientras las herramientas se ejecutan.
- Razonamiento y comprension vision-lenguaje heredados de MiniCPM-V 4.7.
- Generacion de voz y comprension de audio (segun las secciones de evaluacion de la model card).
- Configuracion personalizable del comportamiento full-duplex mediante DuFlex (que observar, cuando hablar o actuar en silencio, que herramientas usar y como presentar resultados).
- Integracion con Codex y Claude Code a traves de CPM-o Desktop para tareas en segundo plano durante la interaccion en vivo.
- Soporte multilingue: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente por voz en tiempo real: el modelo mantiene una conversacion full-duplex, puede interrumpirse y retomarse, y ejecuta tool calls (consultas a CRM, cambios de pedido) mientras sigue hablando; su arquitectura MoE 35B-A3B limita el coste de inferencia a unos 3B parametros activos por token.
- Asistente de videollamadas con accion: con entrada de video y audio en directo, el modelo observa la pantalla compartida, transcribe y resume, y lanza acciones (crear tareas, enviar correos) mediante tool calling integrado en la misma linea temporal.
- Agente de escritorio en segundo plano: mediante CPM-o Desktop y la integracion con Codex y Claude Code, el modelo atiende al usuario en vivo mientras delega tareas de programacion en segundo plano.
- Accesibilidad y compania conversacional: generacion de voz y comprension de audio permiten interfaces habladas naturales con interrupciones, adecuadas para usuarios con discapacidad visual o motriz.
- Analisis de video en directo para supervision industrial: el modelo procesa fotogramas y audio, decide acciones y notifica por voz o interfaz; LES 2.0 reduce la latencia P95 de decision por fotograma a 0,88 s.
- Recepcion y asistencia en quioscos o dispositivos locales: la version optimizada cabe en un iPad M4 con 7,58 GiB de memoria, lo que permite despliegues on-device sin nube para privacidad de datos.
- Evaluacion de calidad de audio y transcripcion en pipelines: el modelo puede actuar como extractor de caracteristicas (pipeline `feature-extraction`) y componente de un pipeline multimodal mas amplio con vLLM-Omni o SGLang-Omni.

## Benchmarks y rendimiento

La model card proporciona solo resultados de interaccion full-duplex en la informacion textual disponible; el resto de tablas de evaluacion (vision-lenguaje, lenguaje, omni-modal y audio) se publican como imagenes sin cifras transcritas.

| Benchmark | MiniCPM-o 5.5-GPTQ | Doubao-Seed-Realtime-1.0 | GPT-Live-1 | Gemini 4 Live |
|---|---|---|---|---|
| Omni-StreamingEval | 76,6 | 61,5 | no disponible | no disponible |
| FDB v1.5 | 86,4 | no disponible | 80,1 | no disponible |
| FDB v3 | 60,0 | no disponible | no disponible | 59,0 |

La model card afirma SOTA entre modelos omni-modales de menos de 100B parametros en estos benchmarks de interaccion full-duplex. No se han publicado en la informacion disponible cifras de MMLU, HumanEval, GSM8K ni de otros benchmarks estandar de lenguaje o vision. Los datos corresponden al modelo base BF16; no hay datos especificos de la version GPTQ.

## Requisitos de hardware

- El repositorio cuantizado ocupa 24,1 GB, lo que orienta el requisito de memoria hacia una GPU con 24 GB de VRAM o mas para cargar los pesos completos en una sola tarjeta; no se proporciona una estimacion oficial de VRAM de inferencia.
- GPU recomendadas: no disponible de forma explicita. Por el tamano, una RTX 4090 (24 GB) o una L40S/A100 40 GB son las opciones plausibles para carga completa; para despliegues con mayor concurrencia, H100.
- Si cabe en consumer GPU: el repo de 24,1 GB es compatible con GPUs consumer de 24 GB, aunque con margen ajustado para la cache KV y los modulos de vision y audio; no hay datos oficiales que lo confirmen.
- El modelo base declara optimizaciones on-device que reducen la memoria a 7,58 GiB y soporte en un iPad M4 con LES 2.0.
- Opciones de despliegue: vLLM, vLLM-Omni, SGLang-Omni, llama.cpp y llama.cpp-omni (soporte Day-0); tambien Huawei Ascend, Intel, MetaX, Houmo AI y FlagOS (FlagRelease). Para el formato GPTQ/compressed-tensors con libreria transformers, el despliegue indicado es transformers con vLLM.
- Latencia y throughput: no disponibles de forma generalizada; el unico dato oficial es la latencia P95 de decision por fotograma de 0,88 s en M4 iPad con LES 2.0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmarks full-duplex | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM-o 5.5 (GPTQ) | 35B-A3B MoE | no disponible | Omni-StreamingEval 76,6; FDB v1.5 86,4; FDB v3 60,0 | Apache 2.0 | Hugging Face, vLLM, llama.cpp |
| Doubao-Seed-Realtime-1.0 | no disponible | no disponible | Omni-StreamingEval 61,5 | no disponible (propietario) | API comercial |
| GPT-Live-1 | no disponible | no disponible | FDB v1.5 80,1 | no disponible (propietario) | API comercial |
| Gemini 4 Live | no disponible | no disponible | FDB v3 59,0 | no disponible (propietario) | API comercial |

Los tres modelos de comparacion son propietarios y solo se dispone de sus cifras en un unico benchmark cada uno, por lo que la comparativa es parcial. MiniCPM-o 5.5 es el unico de la tabla con licencia Apache 2.0 y despliegue local completo.

## Limitaciones y advertencias

- No hay informacion sobre sesgos conocidos en la model card; al ser un modelo multimodal con voz, es previsible que herede sesgos de los datos de entrenamiento, pero no estan documentados.
- Riesgo de alucinacion: no cuantificado; como modelo de lenguaje con salida de voz y tool calling, requiere validacion de acciones y resultados de herramientas en produccion.
- No se especifica la longitud de contexto ni los idiomas soportados, lo que impide planificar su uso en documentos largos o en idiomas concretos con garantias.
- La version GPTQ puede degradar ligeramente la calidad respecto a los pesos BF16; no hay comparativa numerica publicada de GPTQ frente a BF16.
- La licencia Apache 2.0 permite uso comercial; no obstante, el modelo usa `custom_code` y depende de paquetes especificos (transformers, compressed-tensors) cuya compatibilidad debe verificarse en el entorno de despliegue.
- Las capacidades full-duplex dependen de infraestructura de streaming (vLLM-Omni, SGLang-Omni o llama.cpp-omni) y de la configuracion de linea temporal; un despliegue sin esos componentes no conserva la interactividad nativa.
- Los resultados de evaluacion publicados provienen del modelo base BF16; la version cuantizada no tiene cifras propias.

## Enlaces

- Repositorio Hugging Face de esta version: https://huggingface.co/openbmb/MiniCPM-o-5_5-GPTQ
- Modelo base BF16: https://huggingface.co/openbmb/MiniCPM-o-5_5
- Repositorio GitHub: https://github.com/OpenBMB/MiniCPM-o
- Documentacion de DuFlex: https://github.com/OpenBMB/MiniCPM-o/blob/main/docs/DuFlex_en.md
- CPM-o Desktop: https://github.com/OpenBMB/CPM-o-Desktop
- Blog oficial: https://openbmb-dev.modelbest.co/en/model/minicpm-o-5-5
- Playground (global): https://platform.modelbest.ai/playground/duplex
- Playground (CN): https://platform.modelbest.cn/playground/duplex
- Guia de API (global): https://platform.modelbest.ai/console/docs/api/o5_5
- Guia de API (CN): https://platform.modelbest.cn/console/docs/api/o5_5
- Articulos citados por la model card: arXiv:2604.27393 y arXiv:2408.01800
