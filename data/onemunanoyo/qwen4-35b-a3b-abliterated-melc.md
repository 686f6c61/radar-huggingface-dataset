# onemunanoyo/Qwen4-35B-A3B-Abliterated-MelC

## Resumen

Qwen4-35B-A3B-Abliterated-MelC es un paquete de pesos cuantizados en formato Melc-L, publicado por el usuario onemunanoyo, que parte del modelo Qwen4-35B-A3B de Qwen. El paquete combina una version "abliterated" (pesos editados para eliminar direcciones de rechazo) del modelo base con el formato de empaquetado Melc-L de Sync-Strata, que separa trunk, expertos, componentes PLE, MTP, tokenizer y proyector de vision en ficheros distintos.

El modelo conserva la arquitectura MoE del Qwen4-35B-A3B original, con 35.000 millones de parametros totales y 3.000 millones activos por token (segun el nombre del ID). La edicion de pesos afecta a las capas 10-39, concretamente a las proyecciones de salida de atencion o SSM, las down projections de expertos compartidos y las down projections de 7.680 expertos enrutados. La cuantizacion es `q4_lite`, orientada a ejecucion local con el motor Melc de Sync-Strata.

Es relevante porque ofrece una via para ejecutar un MoE de 35B con 3B activos en GPUs de consumo mediante el formato Melc-L y cuantizacion q4_lite, aunque con soporte de runtime muy limitado (solo Sync-Strata 0.2.0 con CUDA 13 esta testeado) y sin datos publicos de benchmarks ni de idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (segun nombre del modelo base Qwen4-35B-A3B, con proyecciones de atencion o SSM en capas 10-39) |
| Parametros totales | 35.000 millones (segun ID del modelo; metadatos del Hub reportan 2.825.352.320 parametros en pesos completos, dato que no coincide y por tanto no disponible fiablemente) |
| Parametros activos | 3.000 millones (segun el sufijo A3B del nombre) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `q4_lite` (formato propietario de Melc-L); shards PLE en UD-Q4_K_XL (GGUF); modelo base abliterated tambien distribuido en GGUF |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Melc-L multi-fichero (experts.v2.bin, dense.bin, trunk GGUF, PLE GGUF, mmproj GGUF, MTP bin); no es un unico GGUF ejecutable |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen4-35B-A3B: un transformer con mezcla de expertos (MoE) de 35B parametros totales y 3B activos. La model card indica que el paquete Melc-L se compone de trunk, expertos enrutados, expertos compartidos, componente PLE, componente MTP, tokenizer y proyector de vision, lo que confirma que el modelo base es multimodal (image-text-to-text segun los tags).

La edicion "abliterated" se aplico sobre las capas 10-39 (indexado desde cero, inclusive): proyecciones de salida de atencion o SSM, down projections de expertos compartidos y down projections de 7.680 expertos enrutados. La model card indica que el peso aplicado "Not recorded" (no registrado). Las escalas de cuantizacion originales y el resto de pesos no se tocaron. El paquete reutiliza los ficheros originales de PLE, MTP, tokenizer y proyector de vision provenientes de Melc-shared y del GGUF de unsloth. No se documentan datos de entrenamiento, numero de tokens, composicion del dataset ni uso de RLHF/DPO para la parte de abliteration.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation, tag conversational).
- Razonamiento y generacion de codigo heredados del modelo base Qwen4-35B-A3B (no documentado en la model card).
- Capacidad de entrada de imagen declarada por los tags image-text-to-text y la presencia del proyector de vision `mmproj-Qwen4-35B-A3B-BF16.gguf`, aunque la model card indica que la entrada de imagen no ha sido testeada.
- Componente MTP (multi-token prediction) incluido como fichero `experts.bin` y `dense.bin` originales.
- Cuantizacion q4_lite para inferencia local con el motor Melc.
- Compatibilidad con endpoints (tag `endpoints_compatible`), aunque el runtime testado es unicamente Sync-Strata.
- No se documenta soporte de tool calling, function calling ni uso agente en la informacion disponible.

## Casos de uso

- Inferencia local en estacion de trabajo Linux con GPU NVIDIA: usando Sync-Strata 0.2.0 con CUDA 13 y el motor Melc en `q4_lite`, descargando el paquete completo (~28,8 GB) y lanzando el modelo con `Start-Melc.sh`. Es el unico escenario validado por el autor.
- Experimentacion con modelos "abliterated": investigadores que quieran comparar el comportamiento del Qwen4-35B-A3B con y sin la edicion de pesos en las capas 10-39, usando el paquete y el patch branch de 528 MB sobre una instalacion Melc-L existente.
- Aplicacion de chat conversacional autoalojada: el paquete incluye tokenizer y catalogo de chat y se puede servir mediante Sync-Strata en un entorno controlado, siempre que se acepte la restriccion de runtime unico.
- Sustitucion ligera en memoria de un MoE de 35B para pruebas de concepto: al tener 3B parametros activos y cuantizacion q4_lite, permite acercarse a un presupuesto de VRAM menor que un modelo denso equivalente, aunque no hay cifras publicadas de VRAM.
- Estudio de tecnicas de cuantizacion Melc-L: el paquete separa experts, trunk, dense y MTP, lo que permite analizar el impacto de la cuantizacion q4_lite en cada componente de forma independiente.
- Base para derivados en Sync-Strata: desarrolladores del ecosistema Melc-L que necesiten un punto de partida abliterated con checksums y manifest completos para reproducibilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a `EVALUATION.md` para tablas completas, pero los valores no aparecen en el material proporcionado.

## Requisitos de hardware

- VRAM estimada: el tamano completo del paquete es de ~28,8 GB (29,3 GB de repo), con experts.v2.bin de 11,25 GiB, PLE de 10,73 GiB, trunk de 2,39 GiB y el resto de componentes menores. La model card advierte explicitamente que esos tamanos no son requisitos de RAM ni de VRAM.
- GPU recomendadas: no disponibles. El unico entorno validado es CUDA 13 con Sync-Strata 0.2.0; no se especifica modelo de GPU.
- GPU de consumo: no disponible. El autor no confirma compatibilidad con GPUs consumer.
- AMD/ROCm: requiere un motor `q4_lite` HIP/ROCm compatible con la GPU detectada; la inferencia en AMD no ha sido testeada.
- Opciones de despliegue: Sync-Strata 0.2.0 con motor Melc (`q4_lite`) para texto en Linux (CUDA 13). Windows GUI mediante `Start-Melc.bat`. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Abliterated-MelC | 35B / 3B activos | no disponible | Sync-Strata 0.2.0 (CUDA 13) | Apache-2.0 | Hugging Face (revision del paquete) |
| Qwen/Qwen4-35B-A3B | 35B / 3B activos | no disponible | ecosistema Qwen estandar | Apache-2.0 | Hugging Face |
| onemunanoyo/Qwen4-35B-A3B-Abliterated-GGUF | 35B / 3B activos | no disponible | llama.cpp y compatibles GGUF (segun autoria, no confirmado) | Apache-2.0 | Hugging Face |
| sync-strata/Melc-L | 35B / 3B activos | no disponible | Sync-Strata(Melc) | Apache-2.0 | Hugging Face |

La diferencia principal frente al Qwen4-35B-A3B original y al GGUF abliterated es el empaquetado Melc-L multi-fichero y el motor Melc, con menor ecosistema de despliegue pero potencialmente optimizado para q4_lite. No hay datos de rendimiento comparativo en la informacion disponible.

## Limitaciones y advertencias

- Sesgos: la abliteration elimina direcciones de rechazo, lo que puede aumentar la generacion de contenido no filtrado; no se documenta evaluacion de seguridad ni de sesgos.
- Alucinacion: no hay datos de evaluacion; el modelo parte de un MoE de 35B y no se aporta informacion sobre fiabilidad factual.
- Limitaciones de contexto e idioma: no se documenta longitud de contexto ni idiomas soportados.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el runtime Melc y Sync-Strata tienen su propia licencia y condiciones no detalladas en esta model card.
- Runtime unico: solo Sync-Strata 0.2.0 con CUDA 13 ha sido testeado para texto; no funciona como GGUF independiente. El trunk editado no arranca por si solo y requiere el pack correspondiente.
- Compatibilidad de revision: hay que mantener `melc-l-sb/` y `melc-shared/` juntos en un directorio separado y usar ficheros de la misma revision.
- Concurrencia: es necesario detener completamente otras instancias de Sync-Strata (incluido el motor) antes de lanzar este modelo.
- Vision: aunque se incluye el proyector de vision, la entrada de imagen no ha sido testeada.
- AMD/ROCm: la inferencia en AMD no esta testeada.
- Peso de la edicion no registrado: la model card indica "Not recorded" para el peso de la abliteration, lo que dificulta reproducir la edicion.
- Discrepancia de metadatos: el Hub reporta 2.825.352.320 parametros totales, frente a los 35B que indica el nombre del modelo. No hay explicacion publicada.

## Enlaces

- Hugging Face: https://huggingface.co/onemunanoyo/Qwen4-35B-A3B-Abliterated-MelC
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pack original Melc-L: https://huggingface.co/sync-strata/Melc-L
- Componentes compartidos Melc-shared: https://huggingface.co/hiru2005/Melc-shared
- GGUF de referencia: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Fuente de pesos editados: https://huggingface.co/onemunanoyo/Qwen4-35B-A3B-Abliterated-GGUF
- Repositorio Sync-Strata: https://github.com/hiruhiru2005/sync-strata
- Apoyo en Ko-fi: https://ko-fi.com/onemunanoyo
- Ficheros del paquete: `USAGE.md`, `EVALUATION.md`, `SHA256SUMS`, `MANIFEST.json`, `LICENSE`, `README.JA.md` en el repositorio del modelo.
