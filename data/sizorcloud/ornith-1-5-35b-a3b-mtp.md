# SizorCloud/Ornith-1.5-35B-A3B-MTP

## Resumen

Ornith-1.5-35B-A3B-MTP es un repositorio de cabezas MTP (multi-token prediction) extraidas para servir como modelo borrador en decodificacion especulativa sobre el modelo Ornith-1.5-35B-A3B, un fine-tune de Qwen/Qwen3.6-35B-A3B. No es un modelo generativo completo: contiene unicamente el bloque `blk.40.*` (20 tensores, `nextn_predict_layers 1`) que un motor de inferencia puede cargar como cabeza externa para acelerar la decodificacion sin alterar el texto generado, ya que el motor verifica cada token aceptado.

El problema que resuelve es concreto: el bloque MTP incluido en el checkpoint original de Ornith parece no estar entrenado (todas las normas en 1.0, frente a 0.4 / 3.1 de una cabeza Qwen3.6 entrenada) y en pruebas sobre una RTX 3090 acepto 0 de 22 borradores. Ademas, las conversiones a GGUF probadas descartaron el bloque por completo. Este repositorio ofrece dos cabezas funcionales para cubrir ese hueco en despliegues GGUF sin bloque MTP propio.

El autor es SizorCloud y la licencia declarada es Apache-2.0, si bien los pesos proceden de Qwen3.6-35B-A3B (Apache-2.0) y de Ornith-1.5-35B-A3B (MIT). El repositorio ocupa 1,3 GB y acumula 182 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Bloque MTP (`blk.40.*`, 20 tensores) para decodificacion especulativa; `block_count` 41, `nextn_predict_layers` 1 |
| Parametros totales | 844.640.768 (suma de los tensores del repositorio, no del modelo base) |
| Parametros activos | no disponible (el modelo base es MoE, pero este repo solo contiene la cabeza) |
| Longitud de contexto | no disponible (depende del modelo base y del motor) |
| Tipos de cuantizacion | Q8_0 y Q4_K_M (las dos cabezas publicadas) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (pesos subyacentes: Apache-2.0 y MIT) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El repositorio no entrena nada: extrae byte a byte bloques MTP ya publicados. La primera cabeza, `mtp-Qwen3.6-35B-A3B-Q8_0.gguf` (767.933.856 bytes, SHA-256 `fa23ced0...f6785`), proviene del bloque MTP entrenado de Qwen3.6-35B-A3B tomado de `Qwen3.6-35B-A3B-UD-Q6_K_XL.gguf` de Unsloth. La segunda, `mtp-Ornith-1.5-35B-A3B-Q4_K_M-extracted.gguf` (557.647.936 bytes, SHA-256 `e83f267a...41cc`), se extrajo con `tools/extract_mtp.py` del bloque `blk.40.*` de una conversion Q4_K_M de Ornith-1.5-35B realizada por terceros a partir de `ornith-ai/Ornith-1.5-35B-A3B`.

Ambas cabezas mantienen la estructura que espera un motor con soporte de bloque MTP externo: todos los tensores empiezan por `blk.<n_layers>.` y el bloque declara 41 capas con una capa de prediccion nextn. La innovacion es operativa, no arquitectonica: recuperar la decodificacion especulativa en GGUF cuando la conversion ha perdido el bloque o este no esta entrenado. El autor advierte que, si el fichero `mtp-Ornith-1.5-35B-A3B-Q8_0.gguf` publicado en `AtomicChat/Ornith-1.5-35B-A3B-GGUF` coincide con el modelo, conviene usarlo primero.

## Capacidades

- Decodificacion especulativa: actua como modelo borrador y el motor verifica cada token aceptado, por lo que el texto generado no cambia.
- Compatibilidad con motores que aceptan cabeza MTP externa mediante `--mtp 2 --mtp-gguf <fichero>`.
- Integracion con Strata, con la salvedad de fijar `"presence_penalty": 0.0` en `sampling` (el valor por defecto 1.5 desactiva los borradores: `drafts accepted 0 of 0`).
- Dos variantes de precision para ajustar tamano y tasa de aceptacion (Q8_0 y Q4_K_M).
- No incluye generacion de texto, razonamiento, codigo, vision, tool calling ni capacidades multilingues propias: esas capacidades residen en el modelo base.
- No soporta agentes ni multi-step reasoning por si mismo; solo acelera el decoding del modelo que lo acompaña.

## Casos de uso

- Acelerar inferencia GGUF de Ornith-1.5-35B-A3B en produccion: cargar la cabeza Q4_K_M extraida con `--mtp 2 --mtp-gguf` eleva el decoding de 49,7 a 67,9 tok/s en RTX 3090, una mejora del 37 % sin cambiar el texto.
- Despliegue en GPU de consumo: en una RTX 3090 con cuantizacion Q6_K del modelo base y esta cabeza se obtienen 67,9 tok/s, adecuado para asistentes interactivos en local.
- Recuperar decodificacion especulativa tras una conversion a GGUF: cuando el conversor ha descartado el bloque MTP, esta cabeza externa restaura la funcionalidad sin reconvertir el modelo.
- Sustituir una cabeza MTP no entrenada: el bloque original de Ornith aceptaba 0 de 22 borradores; la cabeza Q8_0 de Qwen3.6 acepta el 59 % y la Q4_K_M extraida el 94 %.
- Servir con Strata: configurar `presence_penalty` a 0.0 y la cabeza externa para obtener aceleracion en el servidor; requiere una build que conozca `--mtp-gguf` (upstream 0.2.x solo lee el bloque del propio fichero del modelo).
- Evaluacion comparativa de cabezas MTP: el repositorio incluye metricas reproducibles (prompt de 2.739 tokens, 120 generados, temperatura 0) utiles para medir tasas de aceptacion en distintos hardwares.

## Benchmarks y rendimiento

Medido con `Ornith-1.5-35B-A3B-AD-Q6_K.gguf` (repack sin cabeza), RTX 3090, prompt de 2.739 tokens, 120 generados, `--mtp 2`, temperatura 0:

| Cabeza | Borradores aceptados | Decoding |
|---|---|---|
| ninguna | 0 | 49,7 tok/s |
| `mtp-Qwen3.6-35B-A3B-Q8_0.gguf` | 65 de 110 (59 %) | 58,3 tok/s |
| `mtp-Ornith-1.5-35B-A3B-Q4_K_M-extracted.gguf` | 79 de 84 (94 %) | 67,9 tok/s |

En una prueba anterior, con contexto de 4K y otro prompt, la cabeza Qwen3.6 acepto 30 de 38 borradores (79 %) a 45,3 tok/s, frente a 23,9 tok/s con el bloque sin entrenar de Ornith.

## Requisitos de hardware

- VRAM adicional para la cabeza: aproximadamente 0,56 GB en Q4_K_M y 0,77 GB en Q8_0, sumados a la del modelo base.
- GPU probada: RTX 3090 (24 GB), suficiente para el modelo base en Q6_K mas la cabeza.
- GPU recomendadas: RTX 3090/4090 para despliegue en consumo; A100 o H100 para servicio concurrente con el modelo base en mayor precision.
- Cabe en GPU de consumo: si, siempre que el modelo base GGUF quepa junto con la cabeza (el repack Q6_K mas 0,56 GB es viable en 24 GB).
- Opciones de despliegue: motores que soporten bloque MTP externo (`--mtp-gguf`), como Strata con una build que lo reconozca; upstream 0.2.x no admite cabeza externa. No hay soporte documentado para vLLM, TGI o llama.cpp estandar en esta ficha.
- Latencia y throughput: 67,9 tok/s con la cabeza Q4_K_M frente a 49,7 tok/s sin cabeza en RTX 3090; 58,3 tok/s con la Q8_0.

## Comparativa con modelos similares

| Cabeza | Origen | Tamano | Aceptacion medida | Decoding (RTX 3090) | Licencia |
|---|---|---|---|---|---|
| `mtp-Ornith-1.5-35B-A3B-Q4_K_M-extracted.gguf` | bloque `blk.40.*` de Ornith-1.5-35B Q4_K_M | 557.647.936 bytes | 79 de 84 (94 %) | 67,9 tok/s | Apache-2.0 / MIT |
| `mtp-Qwen3.6-35B-A3B-Q8_0.gguf` | bloque MTP de Qwen3.6-35B-A3B (Unsloth) | 767.933.856 bytes | 65 de 110 (59 %) | 58,3 tok/s | Apache-2.0 |
| Bloque MTP propio de Ornith | checkpoint original | no disponible | 0 de 22 | 49,7 tok/s (sin cabeza) | MIT |
| `mtp-Ornith-1.5-35B-A3B-Q8_0.gguf` (AtomicChat) | conversion de terceros | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo autonomo: sin el modelo base Ornith-1.5-35B-A3B no genera texto.
- Requiere un motor con soporte de cabeza MTP externa; upstream 0.2.x solo lee el bloque del fichero del modelo.
- En Strata, el `presence_penalty` por defecto de 1.5 desactiva silenciosamente los borradores; hay que fijarlo a 0.0.
- Las tasas de aceptacion dependen del prompt, el contexto y la cuantizacion; las cifras de 94 % y 59 % corresponden a un unico benchmark reproducible, no a un rendimiento universal.
- La cabeza Q4_K_M procede de una conversion de terceros de Ornith-1.5-35B, no del checkpoint oficial; puede haber diferencias respecto al original.
- Los pesos pertenecen a Qwen y Ornith; este repositorio solo extrae bloques byte a byte. Verificar la licencia de cada componente (Apache-2.0 y MIT) antes de uso comercial.
- No se documentan sesgos, riesgos de alucinacion ni cobertura idiomatica propios; dependen integramente del modelo base.
- El repositorio no incluye el modelo base ni los scripts de extraccion en la informacion disponible; `tools/extract_mtp.py` se menciona pero no se detalla su contenido.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SizorCloud/Ornith-1.5-35B-A3B-MTP
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Fine-tune Ornith-1.5-35B-A3B: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- GGUF con posible cabeza MTP alternativa: https://huggingface.co/AtomicChat/Ornith-1.5-35B-A3B-GGUF
- GGUF de Unsloth con bloque MTP de Qwen3.6: https://huggingface.co/unsloth/Qwen3.6-35B-A3B-UD-Q6_K_XL-GGUF (referencia citada en la model card; URL no verificada en la informacion disponible)
