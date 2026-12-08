# RTorney/Qwen4-35B-A3B-Tarkh-Mobile-GGUF

## Resumen

Qwen4-35B-A3B-Tarkh-Mobile-GGUF es una distribucion cuantizada y adaptada del modelo base Qwen/Qwen4-35B-A3B, publicada por el desarrollador independiente RTorney bajo el proyecto Tarkh. Su objetivo no es ofrecer una version mas del modelo original, sino hacerlo ejecutable de forma nativa en telefonos Android de gama alta con 12-16 GB de RAM, mediante una combinacion de cuantizacion agresiva por bloques, poda selectiva de expertos y un motor de inferencia propio (quanta_core v1.3.0) basado en llama.cpp con backend Vulkan.

El modelo base es un transformer hibrido con mezcla de expertos (MoE) de 35B parametros nominales (39.401.452.672 parametros reales en safetensors) que integra Gated DeltaNet, decodificacion especulativa multi-token nativa (MTP, denominada DFlash2 por el autor) y capacidad de vision. El repositorio ofrece multiples variantes GGUF con distintos niveles de poda de expertos (0%, 50% y 62,5%) y cuantizaciones Q2/Q4, acompanadas de drafters MTP y proyectores multimodales para vision.

La relevancia actual del proyecto reside en su propuesta de ejecucion local en dispositivo movil: el autor reporta ejecutar la variante completa sin poda (256E, 15,42 GiB en disco) en un Samsung Galaxy S24 Ultra con 12 GB de RAM, con un consumo activo de 6,06 GiB y cero swap, gracias a un mecanismo de bloqueo de RAM UMA sobre Vulkan KGSL. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido MoE con Gated DeltaNet, MTP nativo (DFlash2) y vision |
| Parametros totales | 39.401.452.672 (modelo base); 35B nominales (A3B) |
| Parametros activos | 3B (segun denominacion A3B del modelo base) |
| Longitud de contexto | 16K-64K con QSA Exact Top-K (segun model card); 64K reportado en variante 96E-BF16 |
| Tipos de cuantizacion | Q2, Q4Core, Q4XS, SymQ2, Q4K, Q8_0, BF16 (segun variante) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con drafter MTP y proyector multimodal separados |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura hibrida que combina capas de atencion con Gated DeltaNet (un mecanismo de estado recurrente lineal) y mezcla de expertos, con 3B parametros activos por token sobre un total de 35B nominales. Incluye decodificacion especulativa multi-token nativa (MTP), que el autor denomina DFlash2, y un proyector multimodal para entrada de imagenes. La model card no detalla la composicion del dataset de entrenamiento, el numero de tokens ni si hubo fases de RLHF o DPO; esa informacion corresponde al modelo base original y no se reproduce en este repositorio.

La contribucion tecnica del repositorio Tarkh es la capa de adaptacion para movil: cuantizacion por bloques con esquemas propios (Q4Core, SymQ2, PerBlockPV), poda de expertos con criterios BalREAP (variantes de 96E y 128E sobre los 256E originales), y un drafter MTP ultracompacto de 245,7 MiB que el autor reporta como bit-exacto (100% de coincidencia) y que acelera la generacion entre un 7,9% y un 221% segun la tarea. El motor de inferencia (quanta_core v1.3.0) implementa bloqueo de RAM UMA sobre Vulkan KGSL, streaming LRU desde almacenamiento UFS 4.0 y decodificacion especulativa con aceptacion verificada.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto extendido (16K-64K mediante QSA Exact Top-K).
- Razonamiento y generacion de codigo, con modo de edicion de codigo acelerado por decodificacion especulativa (15,08 tok/s reportados en S24 Ultra).
- Vision: comprension de imagenes en dispositivo mediante proyector multimodal Q8_0 o BF16 (toggle de un toque en la app Tarkh).
- Tool calling nativo: soporte de tool_calls en formato OpenAI, integrable en pipelines compatibles con endpoints.
- Decodificacion especulativa MTP con drafters companeros (SymQ2, Q4K, Q40All) para acelerar la inferencia.
- Ejecucion en ARM64 Android via Vulkan, con puente de computo en tres modos (USB-C, Wi-Fi, Bluetooth) hacia un equipo externo.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente conversacional offline en telefono: la variante 256E sin poda permite mantener conversaciones multi-turno con contexto de hasta 64K tokens directamente en un Galaxy S24 Ultra con 12 GB de RAM, sin conexion a red ni servicios en la nube.
- Edicion de codigo en movil: el drafter SymQ2 acelera la edicion de codigo a 15,08 tok/s con 71,9% de aceptacion bit-exacta, adecuado para revisar y modificar fragmentos en un IDE movil o terminal SSH.
- Analisis de imagenes en dispositivo: con el proyector multimodal Q8_0 (586 MiB), el modelo puede describir capturas, leer documentos fotografiados o interpretar diagramas sin enviar datos a terceros.
- Agente local con tool calling: el soporte nativo de tool_calls en formato OpenAI permite construir agentes que invoquen APIs locales o funciones del telefono en flujos de varios pasos.
- Servidor de computo por puente USB-C o Wi-Fi: el modo bridge de la app Tarkh permite descargar la inferencia a un equipo con GPU cuando el telefono actua como cliente ligero.
- Prototipado y evaluacion de modelos MoE en hardware limitado: las variantes podadas (96E, 128E) permiten estudiar el impacto de la poda de expertos en calidad (PPL de 9,71 a 12,78 segun variante) sobre hardware de consumo.
- Inferencia en GPU de 8-16 GB: la variante 128E-Q2-PV (11,92 GiB en disco, 6,54 GiB activos) reporta 132,6 tok/s y 4.546 tok/s en pp2048 sobre una RTX 3090, util para despliegues de escritorio con llama.cpp.

## Benchmarks y rendimiento

Los datos disponibles son mediciones del autor sobre su propio motor y variantes cuantizadas, no resultados estandarizados de benchmarks academicos (MMLU, HumanEval, GSM8K). Se presentan tal cual, con la advertencia de que no son comparables directamente con evaluaciones de terceros.

| Variante | Disco / RAM activa | Poda | Calidad (PPL / KLD) | Velocidad reportada |
|---|---|---|---|---|
| 256E-Unpruned-v2 | 15,42 / 6,06 GiB | 0% | 8,9/10 live | 10,91 tok/s Python; 15,08 tok/s edicion (S24 Ultra) |
| 96E-BF16-BalREAP | 10,10 / 4,54 GiB | 62,5% | PPL EN 12,29 / ML-6 15,31 | 18,8-20,9 tok/s B=1; 15,0 tok/s a 64K |
| 96E-Turbo | 10,10 / 4,74 GiB | 62,5% | PPL 12,78 / KLD 0,850 | 21,3 tok/s B=1; 58,0 tok/s pp256 |
| 128E-Turbo | 11,16 / 5,80 GiB | 50% | PPL 11,25 / KLD 0,689 | no disponible |
| 128E-Q2-PV | 11,92 / 6,54 GiB | 50% | PPL 10,91 / KLD 0,651 | 132,6 tok/s (168,0 con MTP); 4.546 tok/s pp2048 en RTX 3090 |
| 256E-Q2-PV | 21,63 / 10,90 GiB | 0% | PPL 9,71 / KLD 0,472 | no disponible |

Drafters MTP: el SymQ2 (245,7 MiB) reporta 10,91 tok/s en Python (+7,9% sobre sin drafter) y 15,08 tok/s en edicion de codigo (2,21x, 71,9% de aceptacion). El Q4K (464,2 MiB) supera a EAGLE-3 en un 42-51% en Python y codigo movil, y logra 1,92x en CPU de escritorio. El Q4_0/Q8_0 alcanza 168,0 tok/s con 79,6% de aceptacion en RTX 3090.

## Requisitos de hardware

- Movil: 12-16 GB de RAM para la variante 256E completa (6,06 GiB activos con bloqueo UMA); 12 GB para las variantes 96E y 128E (4,54-5,80 GiB activos). Requiere Android con Vulkan y almacenamiento UFS 4.0 para el streaming LRU.
- GPU de consumo: 8 GB de VRAM para la variante 128E-Q2-PV (6,54 GiB activos); 12-16 GB de VRAM o Apple Silicon para la 256E-Q2-PV (10,90 GiB activos).
- GPU de datacenter: no se especifican requisitos para A100 o H100; el autor reporta mediciones en RTX 3090.
- Despliegue: llama.cpp (backend principal), app Tarkh v1.3.0 para Android (APK), y modo puente USB-C/Wi-Fi/Bluetooth. No se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Throughput: 132,6 tok/s (168,0 con MTP) y 4.546 tok/s en pp2048 sobre RTX 3090 con la variante 128E-Q2-PV; 18,8-21,3 tok/s en S24 Ultra segun variante.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B (3B activos) | no disponible | Apache 2.0 | Hugging Face | Modelo original sin adaptacion movil |
| Qwen4-35B-A3B-Tarkh (este) | 35B (3B activos) | 16K-64K | Apache 2.0 | Hugging Face + APK | Variantes podadas y cuantizadas para movil |
| MiniCPM5-15B-A2.5B-Tarkh | 15B (2,5B activos) | no disponible | no disponible | Hugging Face | Alternativa mas ligera del mismo autor, 0% poda |
| Inkling-2-Mini-Tarkh | no disponible | 128K | no disponible | Hugging Face | Alternativa con contexto de 128K del mismo autor |

La comparacion con modelos de otras familias (Llama, Mistral, Gemma) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Los benchmarks de calidad son mediciones internas del autor (PPL, KLD, puntuacion live sobre 10), no evaluaciones estandarizadas; no deben compararse con resultados de MMLU o HumanEval de terceros.
- La poda de expertos degrada la calidad de forma medible: la PPL sube de 9,71 (0% poda) a 12,78 (62,5% poda), y el KLD de 0,472 a 0,850.
- Las cifras de velocidad dependen del dispositivo concreto (S24 Ultra, RTX 3090) y del motor quanta_core v1.3.0; no se garantizan en otros telefonos ni versiones de llama.cpp.
- El bloqueo de RAM UMA (--vk-lock) es especifico de Vulkan KGSL en Android; su comportamiento en otros SoC no esta documentado.
- No se dispone de informacion sobre sesgos, tasas de alucinacion ni cobertura idiomatica del modelo base en este repositorio.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en produccion ni sobre la estabilidad del motor propio.
- El repositorio ocupa 92,4 GB; descargar todas las variantes requiere espacio considerable y las variantes no podadas pueden no caber en dispositivos de 8 GB.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/RTorney/Qwen4-35B-A3B-Tarkh-Mobile-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio GitHub del proyecto Tarkh: https://github.com/RubenTorney/tarkh
- Ultima release de la app Tarkh (APK): https://github.com/RubenTorney/tarkh/releases/latest
- Guia de configuracion de la app: https://github.com/RubenTorney/tarkh/blob/main/docs/APP-GUIDE.md
- Documentacion del puente de computo USB-C / Wi-Fi / Bluetooth: https://github.com/RubenTorney/tarkh/blob/main/docs/USB-COMPUTE-SERVER.md
- Modelo hermano MiniCPM5-15B-A2.5B-Tarkh: https://huggingface.co/RTorney/MiniCPM5-15B-A2.5B-Tarkh-Mobile-GGUF
- Modelo hermano Inkling-2-Mini-Tarkh: https://huggingface.co/RTorney/Inkling-2-Mini-Tarkh-Mobile
