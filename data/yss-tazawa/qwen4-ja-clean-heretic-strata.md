# yss-tazawa/qwen4-ja-clean-heretic-strata

## Resumen

`yss-tazawa/qwen4-ja-clean-heretic-strata` es un paquete de conversion no oficial que adapta el modelo Qwen4-35B-A3B en su variante japonesa `ja-clean` (derivada a su vez de la rama `Uncensored-Heretic` de OS-Software) al motor Strata para Qwen4, en su forma `q4_lite` version 0.1.79. El modelo subyacente es un transformer de tipo Mixture-of-Experts (MoE) con 35.037.607.040 parametros totales y aproximadamente 3.000 millones activos por token (denominacion `A3B`), especializado en japones y con la capa de censura parcialmente retirada mediante edicion de tensores.

El repositorio no entrena ni cuantiza el modelo: parte de los GGUF oficiales ya publicados por OS-Software (UD-IQ4_XS y GSQ-RCO-IQ3_XXS) y los reempaqueta con las herramientas `qwen4_split_gguf.py` e `iq_pack.py` en un `trunk40.gguf` mas un directorio `pack/` con `dense.bin` y los expertos en formato nativo. Los bytes de expertos y de PLE no se modifican respecto al original. Es relevante porque demuestra el flujo de despliegue de un MoE de 35B en hardware de consumo (RTX 3060 de 12 GB con 64 GB de RAM) con ventana de contexto de hasta 1.048.576 tokens y decodificacion especulativa por prompt-lookup.

La variante `Heretic` es un derivado de terceros que edita 44 tensores de proyeccion 2D en las capas 18 a 39; la capa de salida, los expertos enrutados y el modulo MTP permanecen intactos respecto al modelo base. El autor no ha realizado evaluaciones de calidad ni de seguridad especificas sobre esa modificacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), variante `qwen4exp` en Strata |
| Parametros totales | 35.037.607.040 |
| Parametros activos | ~3.000 millones (denominacion A3B) |
| Longitud de contexto | Hasta 1.048.576 tokens (perfil 1M) |
| Tipos de cuantizacion | UD-IQ4_XS (4 bits) y GSQ-RCO-IQ3_XXS (3 bits, marcada como rapida) |
| Idiomas soportados | Japones (`ja`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`trunk40.gguf`) + `pack/` (`dense.bin`, expertos) para el motor Strata |
| Tamano del repositorio | 37,7 GB |
| Tamano de IQ4_XS | 18,55 GiB (trunk40) + 17,00 GiB (pack: dense 0,75 GiB + expertos 16,25 GiB) |
| Tamano de IQ3_XXS | 14,02 GiB (trunk40) + 13,02 GiB (pack: dense 1,74 GiB + expertos 11,28 GiB) |
| Modo de pensamiento | Activado (`thinking: on`, `effort: high`) |
| Decodificacion especulativa | Prompt-lookup (`--spec 2`), +20-24 % de velocidad de generacion |
| Pipeline | No disponible |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer MoE con 35.037.607.040 parametros totales y unos 3.000 millones activos por token, con un modulo MTP (multi-token prediction) y una tabla PLE (`per_layer_token_embd`) que en este paquete se carga por separado mediante `--ple-gguf` desde el segundo shard del GGUF oficial. El motor Strata lo trata con la arquitectura `qwen4exp` y soporta cache KV en `int8`, cache de expertos en modo `auto` y cache de conversacion configurable (8.192 MiB en el perfil de ejemplo).

La variante `Heretic` modifica 44 tensores de proyeccion 2D en las capas 18 a 39 del modelo `ja-clean`, que a su vez deriva de `Qwen/Qwen4-35B-A3B`. No se han publicado datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si hubo fases de RLHF, DPO o ajuste por instrucciones en la informacion disponible. Tampoco se documenta el metodo concreto de edicion de tensores empleado para retirar la censura, mas alla de la identificacion de las capas y el numero de tensores afectados. El empaquetado para Strata es una conversion de formato sin recuantizacion: los bytes de expertos y PLE son identicos a los del GGUF de origen.

## Capacidades

- Generacion de texto conversacional en japones, con modo de pensamiento activado por defecto (`thinking: on`, `effort: high`).
- Razonamiento multi-paso, con trazas de razonamiento visibles en la salida cuando el modo thinking esta activo.
- Capacidad de vision opcional: el modelo admite entrada de imagen si se carga el `mmproj-Qwen4-35B-A3B-BF16.gguf` y se arranca `strata-vision.exe` con el flag `--vision`. El encoder de vision (`qwen3vl_merger`) se ejecuta en CPU, no en GPU.
- Contexto largo de hasta 1.048.576 tokens, con cache KV residente de 16.384 tokens y cache de conversacion de 8.192 MiB en el perfil de ejemplo.
- Decodificacion especulativa por prompt-lookup (`--spec 2`), que incrementa la velocidad de generacion entre un 20 y un 24 % sin cambios en la calidad.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: el modo thinking y el contexto de 1M lo permiten, pero no se documenta un protocolo de agentes especifico.
- Capacidades multilingues: limitadas al japones segun el campo `language` del repositorio.
- Variante sin censura parcial: la edicion Heretic retira parte de los filtros de contenido, pero no se han evaluado formalmente sus efectos en calidad ni en seguridad.

## Casos de uso

- Atencion al cliente en japones: el modelo gestiona conversaciones multi-turno con hasta 1.048.576 tokens de contexto, lo que permite mantener el historial completo de una sesion larga y documentacion de producto en el mismo prompt sin truncar.
- Procesamiento de documentos largos en japones: con 1M de tokens de ventana y prefill de 1.635-1.659 tok/s, es viable resumir, extraer entidades o responder preguntas sobre contratos, informes o expedientes extensos en una sola pasada.
- Generacion de codigo y asistencia tecnica en japones: el modo thinking y el contexto largo permiten razonar sobre repositorios completos; la decodificacion especulativa acelera la generacion iterativa en entornos de desarrollo.
- Analisis de imagenes con texto en japones: activando el encoder de vision (`strata-vision.exe` con `--vision` y el `mmproj` BF16), el modelo puede describir capturas, diagramas o documentos escaneados y responder preguntas sobre ellos.
- Despliegue en estacion de trabajo con GPU de consumo: con 12 GB de VRAM (RTX 3060) y 64 GB de RAM, el perfil 1M permite servir el modelo en local para prototipado, investigacion o uso personal sin depender de la nube.
- Evaluacion de modelos sin censura en investigacion: la variante Heretic permite estudiar el comportamiento de un MoE de 35B tras editar tensores de proyeccion en capas intermedias, comparando con la version `ja-clean` estandar del mismo autor.
- Generacion de texto creativo en japones: la combinacion de modo thinking, sampling recomendado (temperature 0.7, top_p 0.8, top_k 20, presence_penalty 0.7) y ausencia parcial de filtros la hace adecuada para ficcion o guiones, con la advertencia de que no hay evaluacion de seguridad publicada.
- Integracion via API HTTP: el servidor Strata expone un endpoint compatible (`endpoints_compatible` en los tags) en el puerto configurado (18080 en el ejemplo), lo que permite integrarlo en pipelines existentes.

## Benchmarks y rendimiento

Mediciones realizadas por el autor en RTX 3060 12 GB, RAM 64 GB e Intel i9-9900K, con perfil 1M, 159.913 tokens de entrada, 4.000 tokens de salida, sampling 0.7 / 0.8 / 20, modo thinking `high` y motor 0.1.79 (antes de introducir `presence_penalty`):

| Cuantizacion | Prefill (tok/s) | Decode (tok/s) | Observaciones |
|---|---:|---:|---|
| UD-IQ4_XS (4 bits) | 1.635,1 | 78,1 | A 160k tokens: 2 incumplimientos de formato estricto (parentesis de ancho completo) |
| GSQ-RCO-IQ3_XXS (3 bits) | 1.659,5 | 94,3 | A 160k tokens: 3 incumplimientos de formato estricto (en razonamiento); generacion 20,7 % mas rapida que 4 bits |

Tras introducir `presence_penalty 0.7`, el autor reporta 0 incumplimientos de formato estricto y 0 variaciones de notacion en 20 salidas con UD-IQ4_XS y 40 salidas con GSQ-RCO-IQ3_XXS. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM recomendada: 12 GB (medido en RTX 3060 12 GB). El autor indica que 8 GB no esta verificado.
- RAM recomendada: 64 GB. Con el perfil 1M, la cache KV ocupa aproximadamente 10,3 GiB de RAM fijada (pinned) y la tabla PLE consume RAM adicional.
- GPU recomendadas: RTX 3060 12 GB como minimo verificado; no se han probado A100, H100 ni otras GPU de datacenter en la informacion disponible.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas de VRAM, siempre que se acompanen de 64 GB de RAM del sistema.
- Opciones de despliegue: exclusivamente el motor Strata (control 0.1.82 y motor Qwen4 0.1.79), con `strata.exe` para texto y `strata-vision.exe` para vision. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Sistema operativo: Windows 11 (entorno medido); Linux es posible si el motor Qwen4 de Strata esta disponible.
- Latencia y throughput: prefill de 1.635-1.659 tok/s y decode de 78,1 tok/s (4 bits) o 94,3 tok/s (3 bits) con 160k tokens de entrada. La decodificacion especulativa anade un 20-24 % de velocidad de generacion.
- Almacenamiento: 37,7 GB para el repositorio completo; aproximadamente 35,5 GiB para la variante IQ4_XS y 27,0 GiB para IQ3_XXS, mas el segundo shard del GGUF oficial para PLE y el `mmproj` BF16 si se usa vision.
- Configuracion del perfil 1M: `--expert-cache auto`, `--prefill 4096`, `--vram-reserve-mib 512`, `--kv int8`, `--max-context 1048576`, `--spec 2`, `--kv-resident 16384`, `--conversation-cache-mib 8192`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato / motor | Notas |
|---|---|---|---|---|---|---|
| `yss-tazawa/qwen4-ja-clean-heretic-strata` | 35,0B totales / ~3B activos (MoE) | 1.048.576 | Japones | Apache-2.0 | GGUF + pack para Strata | Derivado Heretic sin censura parcial; conversion no oficial |
| `yss-tazawa/qwen4-ja-clean-strata` | 35,0B totales / ~3B activos (MoE) | 1.048.576 | Japones | Apache-2.0 | GGUF + pack para Strata | Misma conversion pero sobre la version `ja-clean` estandar, sin edicion Heretic |
| `OS-Software/Qwen4-35B-A3B-ja-clean-Uncensored-Heretic-GGUF` | 35,0B totales / ~3B activos (MoE) | No disponible | Japones | Apache-2.0 | GGUF multi-shard | Fuente oficial del GGUF del que parte este paquete; requiere conversion para Strata |
| `satost112/Qwen4-35B-A3B-ja-clean` | 35,0B totales / ~3B activos (MoE) | No disponible | Japones | Apache-2.0 | No disponible | Modelo base `ja-clean` antes de la edicion Heretic |
| `Qwen/Qwen4-35B-A3B` | 35,0B totales / ~3B activos (MoE) | No disponible | No disponible | Apache-2.0 | No disponible | Modelo original de Qwen |

Las diferencias entre estas variantes son de ajuste fino en japones (`ja-clean`), retirada parcial de censura (`Heretic`) y empaquetado para el motor Strata. No se han publicado comparativas de rendimiento entre ellas en la informacion disponible, salvo las mediciones de velocidad de este paquete.

## Limitaciones y advertencias

- Paquete no oficial: no esta respaldado por OS-Software, Skillbridge / satost112, Qwen ni Strata. El autor lo declara explicitamente.
- Variante sin censura parcial: la edicion Heretic retira parte de los filtros de contenido en 44 tensores de proyeccion de las capas 18 a 39. El autor no ha evaluado la calidad ni la seguridad del resultado; el uso es bajo responsabilidad del usuario.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad o de tasa de alucinacion. En las pruebas del autor se observaron incumplimientos de formato estricto a 160k tokens (2 con 4 bits, 3 con 3 bits) antes de aplicar `presence_penalty`.
- Idioma: el modelo esta orientado exclusivamente al japones segun el campo `language`. No hay informacion sobre su rendimiento en castellano u otros idiomas.
- Contexto: el perfil de 1M tokens consume aproximadamente 10,3 GiB de RAM fijada solo para la cache KV, mas la tabla PLE. En equipos con menos de 64 GB de RAM el contexto efectivo sera menor.
- Dependencia de componentes externos: el paquete no incluye la tabla PLE (`per_layer_token_embd`), que debe cargarse con `--ple-gguf` desde el segundo shard del GGUF oficial de OS-Software, ni el `mmproj` BF16 para vision. Sin ellos, el arranque o las peticiones de imagen fallan.
- Compatibilidad restringida: solo funciona con el motor Strata (control 0.1.82, motor Qwen4 0.1.79). No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Cuantizaciones limitadas: solo se ofrecen UD-IQ4_XS y GSQ-RCO-IQ3_XXS. No hay versiones BF16, Q8 ni Q5 en este repositorio.
- Licencia Apache-2.0: permite uso comercial, pero al tratarse de un derivado de terceros con edicion de seguridad, conviene revisar el `NOTICE.txt` del repositorio y las condiciones de los modelos base antes de desplegarlo en produccion.
- Sin datos de benchmarks estandar: no hay resultados de MMLU, HumanEval, GSM8K ni similares, por lo que no es posible comparar su calidad con otras alternativas a partir de la informacion disponible.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion ni de mantenimiento continuado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/yss-tazawa/qwen4-ja-clean-heretic-strata
- Repositorio GitHub con scripts y documentacion: https://github.com/yss-tazawa/qwen4-ja-clean-strata
- Variante `ja-clean` estandar para Strata: https://huggingface.co/yss-tazawa/qwen4-ja-clean-strata
- GGUF oficial de origen (OS-Software): https://huggingface.co/OS-Software/Qwen4-35B-A3B-ja-clean-Uncensored-Heretic-GGUF
- Modelo base `ja-clean`: https://huggingface.co/satost112/Qwen4-35B-A3B-ja-clean
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
