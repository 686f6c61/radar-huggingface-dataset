# pinkpink96/Qwen4-35B-A3B-MTP-DFlash2-GGUF

## Resumen

Repositorio de modelos borrador (*draft models*) en formato GGUF para decodificación especulativa sobre Qwen4-35B-A3B, un modelo MoE de 35.000 millones de parámetros totales y 3.000 millones activos. Lo publica el usuario pinkpink96 y contiene dos familias de borradores: el bloque de predicción multi-token (MTP) propio del checkpoint de Qwen y el borrador DFlash2 de RadixArk, un modelo independiente de 395 millones de parámetros entrenado específicamente para anticipar tokens del modelo grande.

Ninguno de los ficheros es un modelo conversacional: el borrador propone los siguientes tokens y Qwen4-35B-A3B los verifica uno a uno, de modo que el efecto es sobre la velocidad de generación, no sobre el conocimiento del modelo. La relevancia práctica es que permite acelerar la inferencia en llama.cpp y Citron sin reentrenar ni modificar los pesos principales.

El repositorio ocupa 5,0 GB y ofrece cinco ficheros con cuantizaciones Q4_K, Q8_0 y BF16, con hashes SHA-256 publicados y recetas reproducibles de conversión y cuantización mediante `convert_hf_to_gguf.py` y `llama-quantize`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Borrador de decodificación especulativa: bloque MTP (capa adicional que lee el estado oculto del tronco) o drafter DFlash2 independiente con tablas selectoras |
| Parámetros totales | 395.158.784 (metadatos del Hub, corresponden al drafter DFlash2); el bloque MTP no declara recuento |
| Parámetros activos | No aplica a los borradores; el modelo base Qwen4-35B-A3B es MoE con 3B activos |
| Longitud de contexto | No disponible (depende del modelo base; en las pruebas se usó una ventana de 262.144 tokens) |
| Tipos de cuantización | Q4_K, Q4_K_M, Q8_0, BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

Ficheros incluidos:

| Fichero | Tamaño | Contenido |
|---|---:|---|
| `mtp-Qwen4-35B-A3B-Q4_K.gguf` | 1,21 GB | Bloque MTP propio del modelo, mayoritariamente Q4_K |
| `mtp-Qwen4-35B-A3B-Q8_0.gguf` | 2,01 GB | El mismo bloque MTP en Q8_0 |
| `Qwen4-35B-A3B-DFlash2-Q4_K_M.gguf` | 424 MB | Drafter DFlash2 en Q4_K_M, tablas selectoras en BF16 |
| `Qwen4-35B-A3B-DFlash2-Q8_0.gguf` | 551 MB | Drafter DFlash2 en Q8_0, tablas selectoras en BF16 |
| `Qwen4-35B-A3B-DFlash2-BF16.gguf` | 801 MB | Drafter DFlash2 sin cuantizar, base para otras cuantizaciones |

## Arquitectura y entrenamiento

El bloque MTP de Qwen4-35B-A3B es una capa adicional que lee el estado oculto del tronco y predice tokens varios pasos por delante. Los ficheros `mtp-*` contienen únicamente ese bloque: 32 tensores (`blk.40.*` más las matrices de embedding y salida que utiliza), exportados el 13 de diciembre de 2026 desde el checkpoint actualizado por el equipo de Qwen el 7 de diciembre de 2026. Los pesos principales del modelo no cambiaron en esa actualización.

El drafter DFlash2 es un modelo separado de 395 millones de parámetros, entrenado por RadixArk para proponer tokens a Qwen4-35B-A3B y no incluido en el checkpoint de Qwen. Sus ficheros BF16 y Q4_K_M se generaron el 15 de diciembre de 2026 desde los safetensors de RadixArk (revisión `162f0a55`). Los 81 tensores del BF16 son idénticos bit a bit a los de la conversión BF16 de gufo-org; los ficheros solo difieren en metadatos. El Q8_0 es anterior y se cuantizó desde el fichero de gufo-org.

Detalles técnicos de la conversión: en el commit `7258196bf` de llama.cpp el conversor necesitó dos cambios para este checkpoint (el manejador del tokenizador Qwen4 falla al prestarse a la conversión de un drafter, y no escribe `dflash.target_feature`, con valor `hc_mixed` para Qwen4, que Citron comprueba). En las cuantizaciones Q4_K_M y Q8_0 del drafter las tres tablas selectoras se mantienen en BF16 porque Citron solo las lee en ese formato; sin `--tensor-type 'selector_.*=bf16'`, `llama-quantize` las cuantiza junto al resto. El soporte `draft-dflash2` en llama.cpp es reciente: existe desde el commit `7258196bf` (5 de diciembre de 2026) y no en builds de octubre de 2026.

## Capacidades

- Generación especulativa de tokens para acelerar la decodificación de Qwen4-35B-A3B en llama.cpp y Citron.
- Dos mecanismos alternativos: bloque MTP nativo del checkpoint y drafter DFlash2 externo.
- Compatibilidad con decodificación greedy y con generación con razonamiento (prosa con reasoning).
- Funcionamiento con contextos largos: las pruebas incluyen documentos de 49.000 tokens con una ventana configurada de 262.144 tokens.
- Selección de tipo de borrador mediante `--spec-type draft-mtp` o `--spec-type draft-dflash2` en `llama-server`.
- Integración con Citron mediante el argumento `--draft`.
- No es un modelo conversacional: no genera respuestas por sí mismo ni tiene capacidades de tool calling, visión, audio o multilingüismo propias.

## Casos de uso

- Servicio de chat de baja latencia con Qwen4-35B-A3B: arrancar `llama-server` con `-md` apuntando al fichero de borrador y `--spec-type draft-dflash2` para aumentar los tokens por segundo en respuestas cortas de código o prosa.
- Resumen de documentos largos: el drafter MTP mantiene tasas altas de aceptación en entradas de decenas de miles de tokens, útil para pipelines de summarización sobre contratos, informes o documentación técnica.
- Generación de código asistida en IDE: el borrador DFlash2 rinde mejor en peticiones cortas de código con decodificación greedy, escenario típico de autocompletado.
- Despliegue en GPU de consumo: con una tarjeta de 16 GB (por ejemplo Radeon RX 9060 XT) los ficheros Q4 son la opción recomendada y ofrecen la mayor velocidad medida.
- Evaluación comparativa de estrategias de decodificación especulativa: el repositorio permite medir aceptación y throughput de MTP frente a DFlash2 con los mismos pesos y prompt.
- Integración en Citron para experimentación: el fichero Q8_0 de DFlash2 funciona tal cual con Citron publicado, sin recompilar, lo que simplifica pruebas de rendimiento.
- Base para generar cuantizaciones propias: el fichero BF16 de DFlash2 sirve como punto de partida para producir otras cuantizaciones con `llama-quantize` conservando las tablas selectoras en BF16.

## Benchmarks y rendimiento

Mediciones del autor con Citron en una Radeon RX 9060 XT (16 GB), en tokens por segundo, con cuantización de 3 bits del modelo base y contexto de 262.144 tokens. Sin borrador, la misma configuración escribió unos 81 tokens por segundo.

| Petición | DFlash2 Q8_0 | MTP Q4_K |
|---|---:|---:|
| Código corto, greedy | 164 | 135 |
| Prosa corta con razonamiento | 98 | 104 |
| Documento de 49K tokens, resumen | 106 | 136 |

La fila correspondiente a continuación de documento de 49K tokens está truncada en la información disponible. Además, en llama.cpp y con un único prompt de prueba, el 83 % de los tokens propuestos por el bloque MTP actualizado fueron aceptados, frente al 60 % del bloque incluido en una conversión GGUF anterior del modelo; el propio autor advierte de que es un solo prompt y debe leerse como indicación, no como benchmark.

## Requisitos de hardware

- VRAM adicional para el borrador: 424 MB (DFlash2 Q4_K_M), 551 MB (DFlash2 Q8_0), 801 MB (DFlash2 BF16), 1,21 GB (MTP Q4_K) o 2,01 GB (MTP Q8_0), sumados a la memoria del modelo base.
- GPU de referencia en las mediciones: Radeon RX 9060 XT de 16 GB; el autor recomienda empezar por los dos ficheros Q4 porque en esa tarjeta ningún fichero mayor fue más rápido que el Q4 de su clase.
- Cabe en GPU de consumo de 16 GB junto con una cuantización de 3 bits del modelo base.
- Opciones de despliegue: llama.cpp (`llama-server` con `-md` y `--spec-type`) y Citron (`--draft`).
- Compatibilidad de versiones: `draft-dflash2` requiere llama.cpp en el commit `7258196bf` o posterior; Citron publicado acepta el Q8_0 de DFlash2 tal cual, mientras que los otros cuatro ficheros necesitan una build que los soporte (con drafting MTP o con aceptación de drafter Q4_K/BF16).
- Latencia y throughput: ver la tabla de benchmarks; entre 98 y 164 tokens por segundo en la configuración medida, frente a unos 81 sin borrador.

## Comparativa con modelos similares

| Aspecto | Este repositorio (MTP + DFlash2 GGUF) | Bloque MTP en GGUF anteriores | DFlash2 de gufo-org (BF16) |
|---|---|---|---|
| Tipo | Borradores GGUF listos para usar | Bloque MTP de conversiones previas | Conversión BF16 del drafter DFlash2 |
| Tamaño | 424 MB a 2,01 GB según fichero | No disponible | 801 MB (BF16) |
| Aceptación / rendimiento | 83 % de aceptación en un prompt de prueba; hasta 164 tok/s | 60 % de aceptación en el mismo prompt | Tensores idénticos bit a bit al BF16 de este repo |
| Cuantizaciones | Q4_K, Q4_K_M, Q8_0, BF16 | No disponible | Solo BF16 |
| Licencia | Apache 2.0 | No disponible | No disponible |

## Limitaciones y advertencias

- Ninguno de los ficheros es un modelo con el que conversar: sin el modelo base Qwen4-35B-A3B no producen respuestas utilizables.
- El drafter DFlash2 es un modelo independiente: una actualización de Qwen4-35B-A3B no lo actualiza.
- Las mediciones de rendimiento provienen de un único entorno (Radeon RX 9060 XT, Citron, cuantización de 3 bits) y de una sola ejecución por caso; el autor indica que las diferencias pequeñas no son significativas.
- El dato de aceptación del 83 % procede de un solo prompt y no constituye un benchmark.
- El soporte de `draft-dflash2` exige builds recientes de llama.cpp; builds de octubre de 2026 no lo incluyen.
- Citron publicado solo carga el Q8_0 de DFlash2 sin modificaciones; el resto de ficheros requiere compilar una versión compatible.
- Las tablas selectoras deben permanecer en BF16 para Citron; cuantizarlas con el resto rompe la carga.
- La información no especifica idiomas soportados ni sesgos conocidos; deben evaluarse sobre el modelo base.
- Licencia Apache 2.0 en el repositorio; conviene verificar las condiciones de los modelos base y del drafter de RadixArk antes de uso comercial.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/pinkpink96/Qwen4-35B-A3B-MTP-DFlash2-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter DFlash2 de RadixArk: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Conversión BF16 de gufo-org: https://huggingface.co/gufo-org/Qwen4-35B-A3B-DFlash2-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Citron: https://github.com/kazuho/citron
