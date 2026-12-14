# wallawalla47/Qwen4-35B-A3B-NVFP4-Dense8-Infernix

## Resumen

Qwen4-35B-A3B-NVFP4-Dense8-Infernix es un artefacto de inferencia empaquetado por el usuario wallawalla47 para Infernix, un motor de inferencia C++/CUDA desarrollado por el mismo autor. El modelo subyacente es Qwen4-35B-A3B de Qwen, una arquitectura MoE (mixture of experts) con 35.000 millones de parametros totales y 3.000 millones activos por token, cuantizada en NVFP4 por RadixArk y posteriormente reempaquetada por wallawalla47 para que quepa integra en una unica GPU RTX 5090 de 32 GB, incluyendo todos los expertos enrutados residentes en VRAM.

El problema que resuelve este artefacto es el de ejecutar un modelo MoE de 35B con capacidades multimodales (image-text-to-text) en hardware de consumo Blackwell, algo que ni las cuantizaciones estandar ni los motores convencionales permiten de forma directa. Para ello combina la cuantizacion NVFP4 de RadixArk (expertos enrutados a 4 bits `q4_g64_fp16`, proyecciones densas a 8 bits `q8_g32_fp16`), un drafter DFlash2 para decodificacion especulativa, las nuevas cabezas MTP (multi-token prediction) publicadas por Qwen el 2026-12-07, y una tabla n-gram de embeddings por capa (PLE) almacenada en un volumen separado de 20,48 GB que se lee desde disco NVMe.

Es relevante ahora porque demuestra la viabilidad de servir un MoE multimodal de esta escala en una sola GPU consumer con decodificacion especulativa que alcanza los 557-657 tok/s con MTP y 926-1.200 tok/s con DFlash2 en pruebas del autor, a costa de depender de un motor no publicado en release para Windows y de un flujo de despliegue muy especifico. El artefacto es trabajo de aficionado, hecho con asistencia de IA, y el propio autor advierte de que puede no estar completo ni ser exacto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4-35B-A3B) con MTP, vision tower multimodal y PLE n-gram |
| Parametros totales | 35.000 millones (aproximado, segun el nombre del modelo base) |
| Parametros activos | 3.000 millones (aproximado, segun el nombre del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4: expertos enrutados `q4_g64_fp16`, proyecciones densas `q8_g32_fp16`, tabla n-gram FP8 (volumen separado); cabezas en 2 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.infernix` propietario (24,02 GB) + `.ngram` (20,48 GB) + `config.json` |
| Tamano del repositorio | 68,6 GB |
| Pipeline | image-text-to-text (multimodal) |
| Libreria requerida | Infernix (build desde GitHub `main`, commit `d592f0fab` o posterior) |
| Modelo base | RadixArk/Qwen4-35B-A3B-NVFP4 |
| Descargas / likes | 393 / 3 |

## Arquitectura y entrenamiento

El modelo subyacente, Qwen4-35B-A3B, es un transformer MoE con 35.000 millones de parametros totales y 3.000 millones activos por token, segun indica el nombre. Incluye un modulo MTP (multi-token prediction) que Qwen republico el 2026-12-07 para mejorar la velocidad de generacion, y una torre de vision que lo habilita para tareas image-text-to-text. Una innovacion destacable es el uso de PLE (per-layer embeddings) que leen de una tabla n-gram de 160.003.584 filas, almacenada fuera del artefacto principal y consultada en bloques aleatorios de 4 KiB desde un volumen NVMe. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

El artefacto de wallawalla47 no reentrena ni modifica los pesos del modelo: reempaqueta la cuantizacion NVFP4 de RadixArk para el motor Infernix. Los expertos enrutados y la tabla n-gram FP8 se conservan bit a bit, mientras que las proyecciones densas que el checkpoint guarda en BF16 se almacenan en 8 bits, lo que constituye la unica perdida adicional de precision respecto a la cuantizacion original. El paquete incluye ademas el drafter DFlash2 de RadixArk, una cabeza de propuesta para `--lm-head-draft`, copias en 2 bits de las cabezas y un sidecar opcional de "refusal-cut" (ablacion de rechazos). La decodificacion especulativa se puede configurar con `--spec mtp`, `--spec auto` (que prioriza DFlash2) o `--spec dflash2`, con `--draft-tokens auto` para el numero de tokens propuestos por ronda.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento y resolucion de problemas (el autor cita pruebas con problemas verbales y ecuaciones cuadraticas).
- Generacion de codigo (el autor cita pruebas con codigo Python).
- Capacidades multimodales image-text-to-text mediante la torre de vision incluida en el artefacto.
- Decodificacion especulativa con MTP (multi-token prediction) y con DFlash2, con aceptacion medida de 3,36-4,96 tokens por ronda con MTP.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking explicito: no disponible en la informacion proporcionada.
- Sidecar opcional de ablacion de rechazos (refusal-cut) para modificar el comportamiento de negativa del modelo.

## Casos de uso

- Inferencia local de un MoE multimodal en una sola RTX 5090: el artefacto esta disenado para que los 35B de parametros (3B activos) quepan en 32 GB de VRAM con todos los expertos residentes, lo que permite desplegar un modelo de esta escala en una estacion de trabajo consumer sin multiples GPU.
- Generacion de codigo asistida de baja latencia: con DFlash2 se miden 926-1.200 tok/s en las pruebas del autor, adecuado para autocompletado o generacion interactiva en IDE donde la latencia por token es critica.
- Razonamiento matematico y problemas verbales: el autor valida el artefacto con problemas verbales y ecuaciones cuadraticas, escenario tipico de asistentes educativos o herramientas de resolucion paso a paso.
- Procesamiento de documentos con imagen y texto: al ser un pipeline image-text-to-text, sirve para tareas de extraccion o descripcion sobre capturas, diagramas o documentos escaneados en local.
- Experimentacion con decodificacion especulativa: el artefacto incluye dos drafters (MTP y DFlash2) y una cabeza de propuesta, lo que lo convierte en banco de pruebas para investigar tecnicas de speculative decoding sobre hardware Blackwell.
- Servicio conversacional en entornos con requisitos de privacidad: al ejecutarse integramente en local sobre una GPU consumer, permite mantener conversaciones multi-turno sin enviar datos a APIs externas, siempre que se asuma la dependencia del motor Infernix.
- Investigacion sobre alineacion y rechazos: el sidecar refusal-cut permite comparar el comportamiento del modelo con y sin ablacion de rechazos en el mismo artefacto.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son mediciones de velocidad de decodificacion del autor (una peticion, greedy, 512 tokens, KV en INT8, RTX 5090, tres prompts cortos ejecutados dos veces cada uno). No hay resultados de MMLU, HumanEval, GSM8K ni similares.

| Metrica | DFlash2 + proposal head (`--spec auto`) | MTP nuevo (2026-12-07) | MTP anterior | Sin especulacion |
|---|---|---|---|---|
| Tokens aceptados por ronda | no disponible | 3,36-4,96 | 2,38-2,87 | no aplica |
| Velocidad de decodificacion (tok/s) | 926-1.200 | 557-657 | 409-457 | 272 |
| Perplejidad (BF16 KV) | 4,7177 | no disponible | no disponible | no disponible |

Comparativa con el artefacto bit-exacto alternativo (Qwen4-35B-A3B-NVFP4-Infernix) en los mismos prompts: 213 tok/s en modo plano frente a 272 de este artefacto, y 835-853 tok/s con drafting en el problema verbal frente a 977-979, con perplejidad practicamente identica (4,7195 frente a 4,7177 en BF16 KV).

## Requisitos de hardware

- VRAM: el artefacto principal ocupa 24,02 GB y esta disenado para caber con todos los expertos residentes en una RTX 5090 de 32 GB; queda margen para KV cache y buffers del motor.
- Almacenamiento: se necesita un volumen NVMe para la tabla n-gram (20,48 GB en FP8 o 34,49 GB en BF16 P12), que Infernix lee en bloques aleatorios de 4 KiB; el autor recomienda explicitamente NVMe. El repositorio completo son 68,6 GB.
- GPU: RTX 5090 (Blackwell) es el objetivo declarado y la unica GPU con mediciones publicadas. Otras GPU Blackwell con suficiente VRAM podrian funcionar, pero no hay datos. GPU Ampere o Ada no soportan NVFP4 de forma nativa.
- GPU consumer: si, en RTX 5090. No se documenta compatibilidad con otras consumer.
- Motor de despliegue: exclusivamente Infernix, compilado desde GitHub `main` en el commit `d592f0fab` o posterior; el adaptador de bucle requiere `7faa18ab7` o posterior. No hay release de Windows que lo ejecute y builds anteriores lo rechazan al no conocer `Qwen4MoeForCausalLM`. No hay soporte de vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: 557-657 tok/s con MTP y 926-1.200 tok/s con DFlash2 en las condiciones medidas por el autor; 272 tok/s sin especulacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Velocidad medida | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-NVFP4-Dense8-Infernix (este) | 35B totales / 3B activos | no disponible | NVFP4 + densas 8-bit, formato `.infernix` | 272 tok/s plano; 557-657 MTP; 926-1.200 DFlash2 | Apache 2.0 | Solo motor Infernix (build desde `main`) |
| Qwen4-35B-A3B-NVFP4-Infernix (bit-exacto) | 35B totales / 3B activos | no disponible | NVFP4 bit-exacto, formato `.infernix` | 213 tok/s plano; 835-853 DFlash2 | Apache 2.0 | Solo motor Infernix |
| RadixArk/Qwen4-35B-A3B-NVFP4 (base de la cuantizacion) | 35B totales / 3B activos | no disponible | NVFP4 | no disponible | Apache 2.0 (heredada) | Hub de Hugging Face, motor no especificado |
| Qwen/Qwen4-35B-A3B (original BF16) | 35B totales / 3B activos | no disponible | BF16 | no disponible | Apache 2.0 | Hub de Hugging Face, motores estandar |

No se dispone de datos de benchmarks de calidad ni de contexto para establecer una comparativa de rendimiento frente a modelos de otras familias con el mismo tamano.

## Limitaciones y advertencias

- El propio autor declara que el artefacto, la receta de conversion, el motor y buena parte de la model card fueron hechos con IA (mayoritariamente Claude Opus 5.5), y que es trabajo de aficion que probablemente no este completo ni sea exacto.
- Dependencia critica de un motor no publicado: no hay release de Windows que ejecute el artefacto y es necesario compilar Infernix desde GitHub `main`; builds anteriores lo rechazan en el arranque.
- El formato `.infernix` es propietario y no es compatible con vLLM, llama.cpp, Ollama, TGI ni transformers, lo que limita la portabilidad y el soporte de la comunidad.
- La tabla n-gram PLE es un volumen separado de 20,48 GB que debe residir en NVMe; sin ella el modelo no funciona correctamente, y el rendimiento depende de la velocidad de acceso aleatorio a disco.
- Solo hay mediciones en RTX 5090 con KV en INT8 y prompts cortos; no hay datos de contexto largo, concurrencia ni cargas de produccion.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni longitud de contexto, lo que impide evaluar su idoneidad en dominios sensibles.
- El sidecar refusal-cut modifica el comportamiento de rechazo del modelo; su uso en produccion puede tener implicaciones de seguridad y de cumplimiento que deben evaluarse.
- La licencia Apache 2.0 permite uso comercial, pero el artefacto incorpora pesos derivados de Qwen4-35B-A3B y de la cuantizacion de RadixArk; conviene verificar las condiciones del modelo base y del checkpoint intermedio antes de un despliegue comercial.
- La cuantizacion de las proyecciones densas a 8 bits introduce una perdida de precision adicional respecto al checkpoint de RadixArk (perplejidad 4,7177 frente a 4,7195 del artefacto bit-exacto, diferencia minima pero no nula).

## Enlaces

- Artefacto en Hugging Face: https://huggingface.co/wallawalla47/Qwen4-35B-A3B-NVFP4-Dense8-Infernix
- Modelo base de la cuantizacion: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Artefacto bit-exacto alternativo: https://huggingface.co/Wallawalla47/Qwen4-35B-A3B-NVFP4-Infernix
- Tabla n-gram BF16 P12: https://huggingface.co/Wallawalla47/Qwen4-35B-A3B-NVFP4-Infernix/blob/main/Qwen4-35B-A3B-BF16-P12.ngram
- Motor Infernix: https://github.com/Wallawalla47/Infernix
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
