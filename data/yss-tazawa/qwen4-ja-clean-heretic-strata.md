# yss-tazawa/qwen4-ja-clean-heretic-strata

## Resumen

`yss-tazawa/qwen4-ja-clean-heretic-strata` es un paquete de conversion no oficial del modelo Qwen4-35B-A3B en su variante japonesa "ja-clean" derivada a su vez de una version "Uncensored-Heretic" (sin filtros de seguridad reforzados). Lo publica el usuario yss-tazawa y no esta respaldado por Qwen, OS-Software, satost112 ni por el proyecto Strata. Su funcion no es entrenar ni cuantizar un modelo nuevo, sino adaptar los GGUF oficiales de nivel superior (`UD-IQ4_XS` y `GSQ-RCO-IQ3_XXS`) al formato que requiere el motor Qwen4 de Strata (`q4_lite`, version 0.1.79): un fichero `trunk40.gguf` mas un directorio `pack/` con los expertos y las matrices densas.

El modelo subyacente es un transformer de mezcla de expertos (MoE) de la familia Qwen4, con nombre comercial `Qwen4-35B-A3B`, es decir, aproximadamente 35.000 millones de parametros totales y unos 3.000 millones activos por token segun la nomenclatura del autor (dato no verificado en esta ficha). La variante "ja-clean" esta especializada en japones y la rama "Heretic" modifica 44 tensores de proyeccion 2D en las capas 18 a 39 para reducir el rechazo de peticiones sensibles, manteniendo intactos la capa de salida, los expertos enrutados y el modulo MTP.

Su relevancia practica es acotada pero concreta: permite ejecutar un MoE de ~35B en cuantizaciones de 3 y 4 bits sobre un equipo de consumo (RTX 3060 de 12 GB y 64 GB de RAM) con un contexto declarado de hasta 1.048.576 tokens, y ofrece mediciones reales de prefill y decodificacion. La advertencia principal es que el autor lo restringe explicitamente a investigacion de seguridad, alineacion y red teaming, y desaconseja su uso en servicios publicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia Qwen4, perfil `qwen4exp` en Strata); incluye modulo MTP y tablas PLE |
| Parametros totales | ~35B segun la nomenclatura `Qwen4-35B-A3B` del nombre del modelo (no verificado en la informacion disponible) |
| Parametros activos | ~3B segun la nomenclatura `A3B` (no verificado en la informacion disponible) |
| Longitud de contexto | Hasta 1.048.576 tokens en el perfil de ejemplo (`--max-context 1048576`); KV en int8 y 16.384 tokens residentes |
| Tipos de cuantizacion | UD-IQ4_XS (4 bits) y GSQ-RCO-IQ3_XXS (3 bits, marcada como "rapida") |
| Idiomas soportados | Japones (`ja`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF en formato Strata: `trunk40.gguf` + `pack/` (`dense.bin`, expertos), `expert-profile.bin`, `ple.gguf`; tokenizador en `pack/tokenizer/` (vocab.json, merges.txt, tokenizer.json, token_type.json, chat_template.jinja) |

Tamanos por cuantizacion:

| Carpeta | Cuantizacion | `trunk40.gguf` | `pack/` (dense + expertos) |
|---|---|---:|---:|
| `IQ4_XS/` | UD-IQ4_XS (4 bits) | 18,55 GiB (19.922.402.432 B) | 17,00 GiB (0,75 GiB dense + 16,25 GiB expertos) |
| `IQ3_XXS/` | GSQ-RCO-IQ3_XXS (3 bits) | 14,02 GiB (15.051.128.128 B) | 13,02 GiB (1,74 GiB dense + 11,28 GiB expertos) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos de la serie Qwen4 (`Qwen/Qwen4-35B-A3B`), con enrutado disperso de expertos por token, un modulo MTP (multi-token prediction) y tablas PLE (probablemente "per-layer embeddings", segun la nomenclatura del paquete) que se distribuyen en un segundo fichero GGUF. El motor Strata identifica la arquitectura como `qwen4exp` y trabaja con un perfil `q4_lite` de control 0.1.82 y motor 0.1.79.

El paquete no contiene entrenamiento propio: la cuantizacion se realiza aguas arriba y aqui solo se aplica una conversion de contenedor con `tools/qwen4_split_gguf.py` y `tools/iq_pack.py`, de modo que los bytes de expertos y PLE permanecen inalterados. La rama "Heretic", heredada de `OS-Software/Qwen4-35B-A3B-ja-clean-Uncensored-Heretic`, edita 44 tensores de proyeccion 2D en las capas 18 a 39; la capa de salida, los expertos enrutados y el MTP no se tocan. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO, ni sobre la tecnica concreta de edicion de pesos.

En el plano de inferencia, las innovaciones relevantes son del runtime: decodificacion especulativa por *prompt-lookup* (`--spec 2`, que segun el autor aumenta la velocidad de generacion entre un 20 % y un 24 % sin degradar la calidad), cache de expertos en modo `auto`, KV cache cuantizada en int8 con 16.384 tokens residentes, cache de conversacion de 8192 MiB y un modo de vision servido por un proceso separado (`strata-vision.exe`) que ejecuta el encoder en CPU.

## Capacidades

- Generacion de texto en japones, con modo de razonamiento activado por defecto (`thinking: on`, `effort: high`).
- Razonamiento multi-paso y respuestas largas: las pruebas del autor usan entradas de 159.913 tokens y salidas de 4.000 tokens con razonamiento activo.
- Contexto muy largo: perfil de ejemplo configurado para 1.048.576 tokens con KV en int8.
- Entrada de imagenes opcional mediante el encoder de vision (torre `qwen3vl_merger`), que requiere el fichero `mmproj-Qwen4-35B-A3B-BF16.gguf` no incluido en el repositorio.
- Decodificacion especulativa por prompt-lookup para acelerar la generacion.
- Soporte de plantilla de chat (`chat_template.jinja`) y tokenizador completo en `pack/tokenizer/`.
- Comportamiento "uncensored": la edicion Heretic reduce los rechazos, lo que constituye una capacidad deliberada del modelo pero tambien su principal riesgo.
- No se documenta soporte de tool calling, function calling ni de agentes multi-paso en la informacion disponible.

## Casos de uso

- Investigacion de seguridad y red teaming: el autor indica explicitamente este uso. La rama Heretic permite estudiar como se comporta un MoE japones cuando se relajan los filtros de rechazo, comparando sus salidas con la version estandar `yss-tazawa/qwen4-ja-clean-strata` bajo el mismo sampling.
- Investigacion de alineacion y evaluacion de jailbreaks: el paquete sirve como sujeto de prueba controlado, ya que la edicion se limita a 44 tensores identificados en las capas 18 a 39 y el resto del modelo es identico al original, lo que permite atribuir cambios de comportamiento a esa intervencion concreta.
- Procesamiento de documentos japoneses de gran volumen: con 1.048.576 tokens de contexto y KV en int8, el modelo puede ingerir contratos, manuales o expedientes completos en japones y responder preguntas sobre ellos sin troceado previo.
- Analisis de imagenes en japonen: activando `--vision` con el `mmproj` BF16, el modelo procesa capturas, formularios escaneados o graficos y genera descripciones o extracciones en japones; el encoder corre en CPU, por lo que no compite por VRAM con el modelo principal.
- Despliegue local en estacion de trabajo con GPU de consumo: el autor midio 1.635-1.660 tok/s de prefill y 78-94 tok/s de decodificacion en una RTX 3060 de 12 GB con 64 GB de RAM, cifras suficientes para uso interactivo individual con prompts de cientos de miles de tokens.
- Generacion asistida por lotes en japones: la variante de 3 bits GSQ-RCO-IQ3_XXS alcanza 94,3 tok/s de decodificacion, un 20,7 % mas que la de 4 bits, lo que la hace preferible cuando el objetivo es throughput y no fidelidad maxima.
- Evaluacion comparativa de cuantizaciones: el paquete incluye dos cuantizaciones con sumas SHA-256 y un perfil de expertos, lo que permite reproducir experimentos de calidad frente a velocidad de forma controlada.

## Benchmarks y rendimiento

Mediciones del autor en RTX 3060 12 GB, RAM 64 GB, i9-9900K, perfil de 1M, 159.913 tokens de entrada y 4.000 de salida, sampling 0,7 / 0,8 / 20, razonamiento en nivel alto, motor 0.1.79 (antes de introducir `presence_penalty`):

| Cuantizacion | Prefill (tok/s) | Decodificacion (tok/s) | Observaciones |
|---|---:|---:|---|
| UD-IQ4_XS (4 bits) | 1.635,1 | 78,1 | 2 fallos de "strict content" a 160k (tras parentesis de ancho completo) |
| GSQ-RCO-IQ3_XXS (3 bits) | 1.659,5 | 94,3 | 3 fallos de "strict" en el razonamiento; generacion un 20,7 % mas rapida |

Tras aplicar `presence_penalty` 0,7, el autor reporta 0 fallos de "strict content" y 0 de variacion de notacion en 20 salidas de UD-IQ4_XS y 40 salidas de GSQ-RCO-IQ3_XXS (60 salidas en total). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM recomendada: 12 GB (medido en RTX 3060 12 GB). Con 8 GB (RTX 2070 SUPER) el modelo arranca y las mediciones cortas y de 8k funcionan, pero el prefill cae drasticamente.
- RAM: 64 GB recomendados; el perfil de 1M reserva unos 10,3 GiB de KV en RAM fijada (pinned) y las tablas PLE ocupan RAM adicional.
- Tamanos en disco: unos 35,55 GiB para `IQ4_XS` (trunk mas pack) y unos 27,04 GiB para `IQ3_XXS`, mas `ple.gguf`, `expert-profile.bin` y el resto de ficheros auxiliares; el repositorio completo ocupa 49,2 GB.
- GPU compatibles: el autor solo documenta RTX 3060 12 GB y RTX 2070 SUPER 8 GB. No hay datos para A100, H100 ni otras GPU de datacenter.
- Opciones de despliegue: exclusivamente el runtime Strata (control 0.1.82 y motor Qwen4 0.1.79, con `strata.exe` y `strata-vision.exe`), documentado en Windows 11 y potencialmente en Linux si el motor esta disponible. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, dado que el formato `trunk40.gguf` + `pack/` es especifico de Strata.
- Latencia y throughput: prefill de 1.635-1.660 tok/s y decodificacion de 78,1-94,3 tok/s en el hardware citado. El modo vision ejecuta el encoder en CPU y no consume VRAM.
- Ajustes relevantes del perfil: `--expert-cache auto`, `--prefill 4096`, `--vram-reserve-mib 512`, `--kv int8`, `--max-context 1048576`, `--spec 2`, `--kv-resident 16384`, `--conversation-cache-mib 8192`, `drafting off`, `gpu 0`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `yss-tazawa/qwen4-ja-clean-heretic-strata` (este) | ~35B totales / ~3B activos (no verificado) | Hasta 1.048.576 tokens | 78,1-94,3 tok/s decode; 1.635-1.660 tok/s prefill (RTX 3060 12 GB) | Apache-2.0 | Paquete Strata no oficial, 3.420 descargas |
| `yss-tazawa/qwen4-ja-clean-strata` | Igual que el base | No disponible | No disponible | Apache-2.0 | Version estandar recomendada por el autor para uso normal |
| `OS-Software/Qwen4-35B-A3B-ja-clean-Uncensored-Heretic-GGUF` | ~35B totales / ~3B activos (no verificado) | No disponible | No disponible | Apache-2.0 | GGUF oficial de nivel superior, sin conversion a Strata |
| `Qwen/Qwen4-35B-A3B` | ~35B totales / ~3B activos (no verificado) | No disponible | No disponible | Apache-2.0 | Modelo original de Qwen, sin especializacion en japones ni edicion Heretic |

Las cifras de parametros y contexto de los modelos comparables no aparecen en la informacion proporcionada y se marcan como no disponibles. La diferencia funcional de este paquete frente a los tres anteriores es el formato de contenedor para el motor Strata y la disponibilidad de dos cuantizaciones con mediciones publicadas.

## Limitaciones y advertencias

- Restriccion de uso explicita del autor: el paquete se destina a investigacion y experimentacion (seguridad, alineacion, red teaming) y no debe emplearse en servicios publicos ni en operaciones orientadas a usuario final.
- La rama Heretic relaja los limites de salida respecto a la version estandar, por lo que puede generar contenido danoso, incorrecto o sesgado. El autor recomienda usar `yss-tazawa/qwen4-ja-clean-strata` para propositos normales.
- Paquete no oficial: no cuenta con el respaldo de Qwen, OS-Software, satost112 ni Strata. Se distribuye sin garantia y sin responsabilidad de los autores.
- La licencia Apache-2.0 se hereda del modelo base, pero la edicion Heretic puede afectar a la idoneidad del modelo para determinados usos comerciales sujetos a politicas de contenido; conviene revisar `NOTICE.txt` en el repositorio.
- Idioma: solo japones (`ja`). No hay datos sobre el comportamiento en castellano u otros idiomas.
- Contexto: aunque el perfil admite 1.048.576 tokens, las mediciones publicadas solo llegan a 159.913 tokens de entrada, y a esa longitud aparecieron fallos de formato ("strict content") en ambas cuantizaciones.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad o de tasas de alucinacion; el autor recomienda verificar siempre las salidas.
- Requisitos de memoria elevados para el contexto maximo: 64 GB de RAM y 12 GB de VRAM; con 8 GB de VRAM el prefill se degrada notablemente.
- Dependencia fuerte del runtime: el formato `trunk40.gguf` + `pack/` solo es utilizable con Strata 0.1.82 y motor Qwen4 0.1.79; no hay portabilidad documentada a otros motores.
- La entrada de imagenes requiere descargar aparte `mmproj-Qwen4-35B-A3B-BF16.gguf`; sin el, las peticiones con imagen devuelven error 400.
- Los datos de parametros totales y activos proceden de la nomenclatura del nombre del modelo y no estan verificados en la informacion disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/yss-tazawa/qwen4-ja-clean-heretic-strata
- Version estandar (recomendada por el autor): https://huggingface.co/yss-tazawa/qwen4-ja-clean-strata
- Repositorio GitHub con scripts y benchmarks: https://github.com/yss-tazawa/qwen4-ja-clean-strata
- GGUF de nivel superior (Heretic): https://huggingface.co/OS-Software/Qwen4-35B-A3B-ja-clean-Uncensored-Heretic-GGUF
- Modelo base japones: https://huggingface.co/satost112/Qwen4-35B-A3B-ja-clean
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
