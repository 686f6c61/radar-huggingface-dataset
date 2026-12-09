# RTorney/Inkling-2-Mini-Tarkh-Mobile

## Resumen

Inkling-2-Mini-Tarkh-Mobile es una distribucion cuantizada en formato GGUF del modelo base `thinkingmachines/Inkling-2-Mini`, publicada por el desarrollador independiente RTorney como parte del ecosistema Tarkh (runtime `quanta_core` v1.3.0). No se trata de un modelo entrenado desde cero, sino de una adaptacion orientada a inferencia en dispositivos moviles Android (ARM64), Raspberry Pi 5, Apple Silicon y GPU de escritorio, con variantes que van desde los 3,17 GiB hasta los 7,26 GiB segun el nivel de poda de expertos y la cuantizacion aplicada.

El modelo base cuenta con 26.070.390.272 parametros (unos 26.000 millones) y arquitectura de mezcla de expertos (MoE), segun los metadatos de safetensors. La distribucion de RTorney aplica tecnicas de poda selectiva de expertos (reduccion de 128 a 48 expertos en las variantes compactas, con K=4 de activacion) combinadas con cuantizacion agresiva Q2/Q4 y decodificacion especulativa mediante cabezas EAGLE-3 y adaptadores LoRA de autospeculacion, con el objetivo de mantener contexto de hasta 128K tokens en telefonos de 6 a 16 GB de RAM sin volcar KV cache a disco.

Su relevancia actual radica en que demuestra un pipeline completo de despliegue de un MoE de 26B en hardware movil de consumo, con metricas verificadas de throughput (hasta 37,1 tok/s en Galaxy S24 Ultra a contexto corto) y aceptacion de decodificacion especulativa del 89,5-92,6 % en matematicas y codigo. La licencia Apache 2.0 facilita su reutilizacion comercial, aunque las condiciones del modelo base deben verificarse por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), segun modelo base; runtime `quanta_core` con decodificacion especulativa EAGLE-3 y LoRA autospeculativa |
| Parametros totales | 26.070.390.272 (modelo base) |
| Parametros activos | no disponible (variantes con K=4 y K=6 de activacion sobre 48 o 128 expertos) |
| Longitud de contexto | 128K tokens (131.072), con KV cache Q4_0 residente en RAM y 0 MiB de volcado a disco |
| Tipos de cuantizacion | Q2 (PureQ2, AllQ2Core), Q4_0 (KV cache y cabezas), Q8_0 (pack de autospeculacion), formato GGUF con imatrix |
| Idiomas soportados | en, fr, de, es, zh, multilingual |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (variantes Turbo, Mobile, Prism-Max); packs `.bin` EAGLE-3 y `.pack` LoRA autospeculativa |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos de aproximadamente 26.000 millones de parametros. Las variantes publicadas por RTorney aplican poda estructurada de expertos: las versiones Turbo y Mobile reducen de 128 a 48 expertos (62,5 % de poda) con activacion K=4, mientras que Prism-Max conserva los 128 expertos originales con K=6 (y opcion K=8). La cuantizacion se realiza con matrices de importancia (imatrix) y combina Q2 puro o mixto con Q4_0 para el KV cache y las cabezas especulativas.

Sobre el entrenamiento original (numero de tokens, composicion del dataset, uso de RLHF o DPO) no se proporciona informacion en la documentacion disponible; corresponde al modelo base de thinkingmachines. La innovacion tecnica de esta distribucion reside en el runtime: decodificacion especulativa EAGLE-3 con cabezas emparejadas de 27,3 MiB y ventana Hot-16k, bloqueo de RAM no paginable via Vulkan KGSL (`--vk-lock`), y en v1.3.0 un modo de autospeculacion LoRA de una sola pasada (`--self-spec-lora`) convertido desde el adaptador `tarat122/inkling-selfspec-p1-draft`, con rollback bit-exacto del KV cache en ventana deslizante (SWA).

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 128K tokens.
- Razonamiento y resolucion de problemas matematicos (usado como banco de pruebas de la autospeculacion LoRA, con 89,5 % de aceptacion).
- Generacion de codigo (92,6 % de aceptacion en el conjunto de prueba de codigo del pack autospeculativo).
- Soporte multilingue en ingles, frances, aleman, espanol, chino y otros idiomas.
- Inferencia en dispositivo con decodificacion especulativa EAGLE-3 y autospeculacion LoRA opt-in.
- Compatibilidad con endpoints (tag `endpoints_compatible`) para servir via API HTTP local (`--server`).
- Modo servidor de computo en tres variantes (USB-C, Wi-Fi, Bluetooth) segun la documentacion del proyecto Tarkh.
- No se documentan capacidades de vision, audio ni tool calling en la informacion disponible.

## Casos de uso

- Asistente conversacional offline en Android: el modelo cabe en telefonos de 8-12 GB con la variante Mobile (3,27 GiB) y mantiene 128K de contexto con KV cache Q4_0 residente, lo que permite conversaciones largas sin conexion ni volcado a disco.
- Autocompletado y generacion de codigo en movilidad: con 92,6 % de aceptacion en el pack autospeculativo de codigo y 37,1 tok/s en S24 Ultra, es viable para edicion asistida en un IDE movil o terminal ARM64.
- Servidor de inferencia local en Raspberry Pi 5 (16 GB): la variante Prism-Max (7,26 GiB, 0 % de poda) ofrece la mejor calidad (KLD 0,098, Top-1 89,6 %) y encaja en el limite de memoria de la Pi 5.
- Procesamiento de documentos largos en edge: el contexto de 128K con 1.269,5 MiB de KV cache permite resumir o extraer informacion de contratos, manuales o transcripciones en un telefono de 12 GB.
- Despliegue en GPU de escritorio para prototipado: en RTX 3090 alcanza 69,9 tok/s (tg128) con la variante Turbo, adecuado para pruebas de pipeline antes de pasar a produccion en servidor.
- Traduccion y asistencia multilingue en dispositivo: el soporte de en, fr, de, es y zh permite aplicaciones de traduccion offline en contextos con conectividad limitada.
- Banco de pruebas de decodificacion especulativa: los packs LoRA autospeculativos y las cabezas EAGLE-3 sirven para investigar aceleracion de inferencia en hardware restringido con metricas reproducibles.

## Benchmarks y rendimiento

Resultados verificados por el autor con `quanta_core` v1.3.0:

| Variante | Tamano | Poda / K | KLD ciego 100ch / Top-1 | S24 Ultra 4K (B=1 / EAGLE-3 / pp256) | S24 Ultra 64K / 128K | RTX 3090 (pp426 / tg128) |
|---|---|---|---|---|---|---|
| Turbo 48E AllQ2Core K4 | 3,17 GiB | 62,5 % (48E, K=4) | 0,597 / 70,9 % | 28,5 / 22,8 / 36,1 tok/s | 16,4 / 19,3 tok/s | 1.411 / 69,9 tok/s |
| Mobile 48E PureQ2 Q4 K4 | 3,27 GiB | 62,5 % (48E, K=4) | 0,483 / 74,1 % | 24,3 / 20,2 / 37,1 tok/s | 14,4 / 16,2 tok/s | 1.411 / 67,8 tok/s |
| Prism-Max K6 | 7,26 GiB | 0 % (128E, K=6) | 0,098 / 89,6 % (K=8: 0,081 / 90,5 %) | excede el limite de 12 GB en Android | solo 16 GB+ | 1.207 / 61,7 tok/s |

Aceptacion de la autospeculacion LoRA (`inkling-selfspec-p1`): 89,5 % (136/152) en matematicas, 92,6 % (125/135) en codigo, 83,5 % en Galaxy S24 Ultra, con rollback bit-exacto. Aceleracion de 1,8-2,0x en backends GPU. Carga en frio de 0,22-0,32 s con `majflt = 0` a 128K en S24 Ultra de 12 GB.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 3,17-3,27 GiB para variantes Turbo y Mobile; 7,26 GiB para Prism-Max; KV cache Q4_0 de 1.269,5 MiB a 128K.
- Telefonos Android: 6-12 GB de RAM para Turbo, 8-12 GB para Mobile, 16 GB+ para Prism-Max (las variantes compactas dejan 4,97-5,18 GiB libres en un S24 Ultra de 12 GB).
- SBC: Raspberry Pi 5 con 16 GB para Prism-Max.
- GPU de escritorio: RTX 3090 verificada (1.411 tok/s en prefill, 61,7-69,9 tok/s en generacion); A100/H100 no documentadas.
- Cabe en GPU de consumo: si, en RTX 3090 y previsiblemente en RTX 4090; las variantes compactas caben en GPUs con 8 GB o menos.
- Opciones de despliegue: runtime propietario `quanta_core` / Tarkh v1.3.0 (APK Android), con modo servidor HTTP local; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 36,1-37,1 tok/s en S24 Ultra a 4K; 16,2-19,3 tok/s a 64K/128K; 61,7-69,9 tok/s en RTX 3090; carga en frio de 0,22-0,32 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-Tarkh-Mobile (este) | 26B (MoE, podado a 48E) | 128K | Apache 2.0 | GGUF en HF, runtime Tarkh | Optimizado para movil ARM64 con EAGLE-3 y LoRA autospeculativa |
| MiniCPM5-15B-A2.5B-Tarkh-Mobile-GGUF | 15B (2,5B activos) | no disponible | no disponible | GGUF en HF (mismo autor) | Alternativa mas ligera del mismo hub Tarkh |
| Qwen4-35B-A3B-Tarkh-Mobile-GGUF | 35B (3B activos) | no disponible | no disponible | GGUF en HF (mismo autor) | Mayor capacidad, mayor huella de memoria |
| thinkingmachines/Inkling-2-Mini (base) | 26B | no disponible | Apache 2.0 | Pesos safetensors en HF | Sin poda ni cuantizacion movil; requiere runtime estandar |

No se dispone de datos de benchmarks comparativos con modelos de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- La poda de expertos (62,5 % en Turbo y Mobile) degrada la calidad de forma medible: KLD sube de 0,098 (Prism-Max) a 0,483-0,597 y el Top-1 cae de 89,6 % a 70,9-74,1 %.
- La cuantizacion Q2 agresiva puede introducir artefactos en tareas de razonamiento complejo o generacion de codigo largo; se recomienda validar en el dominio de uso.
- Riesgo de alucinacion inherente al modelo base; no se documentan evaluaciones de factualidad.
- El runtime `quanta_core` / Tarkh es propietario y especifico del autor; no hay soporte documentado para vLLM, llama.cpp, Ollama o TGI, lo que limita la portabilidad.
- La autospeculacion LoRA esta desactivada por defecto en builds moviles 128E por penalizacion de ancho de banda; su beneficio se concentra en backends GPU.
- La licencia Apache 2.0 se aplica a esta distribucion, pero deben verificarse las condiciones del modelo base `thinkingmachines/Inkling-2-Mini` para uso comercial.
- El soporte de espanol figura en los idiomas, pero no se aportan evaluaciones especificas de calidad en castellano.
- Las metricas de rendimiento proceden del propio autor y no han sido replicadas de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/RTorney/Inkling-2-Mini-Tarkh-Mobile
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio Tarkh: https://github.com/RubenTorney/tarkh
- Release v1.3.0 (APK): https://github.com/RubenTorney/tarkh/releases/latest
- Guia de la app: https://github.com/RubenTorney/tarkh/blob/main/docs/APP-GUIDE.md
- Servidor de computo USB/Wi-Fi/BT: https://github.com/RubenTorney/tarkh/blob/main/docs/USB-COMPUTE-SERVER.md
- Adaptador de autospeculacion: https://huggingface.co/tarat122/inkling-selfspec-p1-draft
- Writeup de autospeculacion: https://huggingface.co/spaces/tarat122/inkling-selfspec
- MiniCPM5-15B-A2.5B Tarkh Mobile: https://huggingface.co/RTorney/MiniCPM5-15B-A2.5B-Tarkh-Mobile-GGUF
- Qwen4-35B-A3B Tarkh Mobile: https://huggingface.co/RTorney/Qwen4-35B-A3B-Tarkh-Mobile-GGUF
