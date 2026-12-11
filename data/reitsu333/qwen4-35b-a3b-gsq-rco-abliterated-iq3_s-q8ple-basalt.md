# reitsu333/Qwen4-35B-A3B-GSQ-RCO-Abliterated-IQ3_S-Q8PLE-Basalt

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por el equipo Qwen (Alibaba). La variante que nos ocupa, publicada por el usuario reitsu333 bajo el identificador `reitsu333/Qwen4-35B-A3B-GSQ-RCO-Abliterated-IQ3_S-Q8PLE-Basalt`, es un empaquetado autocontenido en formato Basalt v2 que combina los pesos cuantizados GSQ-RCO en su nivel de mayor precision (`IQ3_S`) con pesos "abliterated" (es decir, con la direccion de rechazo eliminada mediante intervencion sobre las activaciones), una tabla de embeddings n-gram por capa (PLE) en `Q8_0` y proyectores de vision en BF16.

El modelo base cuenta con 35.000 millones de parametros totales, de los cuales aproximadamente 3.000 millones se activan por token (top-8 sobre 256 expertos enrutados por capa, a lo largo de 40 capas). Incorpora atencion hibrida con 10 capas de atencion completa y el resto de atencion lineal QSA, ademas de un cabezal de prediccion multi-token (MTP) y un borrador especulativo DFlash 2. El empaquetado anade soporte de vision (image-text-to-text) mediante un proyector multimodal BF16.

La relevancia de esta publicacion radica en que permite ejecutar un MoE de 35B en hardware de consumo Blackwell (RTX 50-series, sm_120) con decodificacion especulativa dual conmutable y lectura directa de la tabla PLE desde NVMe, reduciendo el requisito de VRAM a costa de un formato propietario y una dependencia estricta del runtime Basalt. La licencia Apache 2.0 facilita su uso comercial, aunque la naturaleza "abliterated" de los pesos introduce consideraciones de seguridad que deben evaluarse antes de desplegarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido con atencion QSA (lineal) y atencion completa; cabezal MTP; vision projector |
| Parametros totales | 35.000 millones (aproximado, segun nombre del modelo) |
| Parametros activos | ~3.000 millones por token (top-8 de 256 expertos enrutados, 40 capas) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `IQ3_S`, `IQ3_XXS`, `IQ2_S`, `IQ2_XS`, `IQ2_XXS`, `IQ1_M` (expertos); `Q8_0` (PLE y atencion QSA); `Q2_0` (expertos MTP); BF16 (proyector de vision, routers, normas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (Basalt v2, 19 secciones verificadas por SHA-256); 41.863.166.822 B (38,99 GiB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con 40 capas, 256 expertos enrutados por capa y enrutamiento top-8, lo que resulta en aproximadamente 3.000 millones de parametros activos por token. La atencion es hibrida: 10 capas utilizan atencion completa (QSA) y el resto atencion lineal, lo que reduce el coste computacional en contextos largos. Incluye un cabezal MTP (multi-token prediction) que actua como borrador especulativo nativo, y un proyector de vision `qwen3vl_merger` en BF16 para entrada de imagen y video.

El empaquetado Basalt realiza varias transformaciones sobre el GGUF original GSQ-RCO: cuantiza en memoria 20 tensores `attn_k`/`attn_v` de BF16 a `Q8_0` con redondeo de referencia de ggml (`d = amax / 127` en FP16, codigos simetricos de 8 bits); elimina el `blk.40` (`nextn_predict_layers = 1`, cuantizado en `Q4_K`) mediante `qwen4exp.drop_nextn()` para dejar el cuerpo principal limpio en 40 capas; reconstruye los 31 tensores `mtp.*` directamente desde los BF16 oficiales de `Qwen/Qwen4-35B-A3B` (commit `c93e56b8`, actualizacion del 7 de diciembre de 2026), incluyendo las 6 matrices de hiperconexion MTP en `mtp/dense` y `hc8`; y anade el borrador DFlash 2 con `target_layers = [19, 23, 27, 31, 35]` y 81 tensores. La tabla PLE se mantiene en `Q8_0` (20,27 GiB, 160.003.584 x 128) en lugar de `IQ4_NL` para maxima calidad. No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens, ni si hubo RLHF o DPO en la model card proporcionada.

## Capacidades

- Generacion de texto y razonamiento multi-paso con modo de pensamiento (etiquetas think) segun el protocolo de chat nativo `qwen4`.
- Generacion de codigo y matematicas, heredadas del modelo base Qwen4.
- Vision e imagen-a-texto: entrada de imagenes y video mediante el proyector BF16 `vision/mmproj` y `vision/text_vocab`, con `--vision dynamic`.
- Decodificacion especulativa dual conmutable: `--drafter mtp` (cabezal MTP oficial) o `--drafter dflash2` (borrador de bloques DFlash 2).
- Soporte de tool calling y function calling a traves del protocolo de chat Qwen4 (no se detalla en la model card, pero es herencia del modelo base).
- Capacidades de agente y razonamiento multi-paso (heredadas del modelo base; no se detallan explicitamente).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Pesos "abliterated": se ha eliminado la direccion de rechazo, lo que altera el comportamiento de seguridad respecto al modelo original.

## Casos de uso

- **Asistente multimodal en local para estaciones de trabajo Blackwell**: el empaquetado permite ejecutar un MoE de 35B con vision en una RTX 50-series (sm_120) o GB10/N1X (sm_121) con CUDA 13, leyendo la tabla PLE de 20,27 GiB directamente desde NVMe con `--ple-io direct`, lo que evita cargar 20 GiB adicionales en RAM.
- **Generacion de codigo con decodificacion especulativa**: usar `--drafter dflash2` o `--drafter mtp` para acelerar la generacion de parches y completados en pipelines de CI/CD, aprovechando los 3B parametros activos por token para mantener latencia baja.
- **Analisis de documentos con imagenes**: el proyector de vision BF16 permite procesar capturas, diagramas y PDFs renderizados junto con texto, util para extraccion de informacion en entornos con requisitos de privacidad (todo el procesamiento es local).
- **Investigacion sobre seguridad y alineamiento**: los pesos abliterated son utiles para estudiar como la intervencion sobre la direccion de rechazo afecta a la utilidad, la toxicidad y la robustez frente a jailbreaks, comparando con el modelo base no modificado.
- **Prototipado de agentes con tool calling**: el protocolo de chat `qwen4` y el soporte de function calling permiten construir agentes que consultan APIs y ejecutan acciones multi-paso en un solo modelo con vision.
- **Despliegue en hardware de consumo de gama alta**: con 38,99 GiB de empaquetado y ~3B parametros activos, es viable en una unica GPU Blackwell con suficiente VRAM, a diferencia de MoE densos de 35B que requeririan multiples GPUs.
- **Evaluacion de formatos Basalt frente a GGUF/llama.cpp**: util para equipos que comparan runtimes propietarios con el ecosistema estandar en terminos de throughput, latencia y fidelidad de cuantizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada**: el empaquetado ocupa 38,99 GiB en disco; la seccion `experts` son 12.512 MiB, `gguf` 23.591,84 MiB (incluyendo 20,27 GiB de PLE), `dense` 1.742,23 MiB, `hc8` 359,76 MiB, `mtp` ~282 MiB, `dflash2` 524,02 MiB y `vision` 871,44 MiB. Con `--ple-io direct` la tabla PLE se lee de NVMe sin cargarse en RAM; con `--ple-io ram` se requieren ~20,3 GiB adicionales de RAM del sistema.
- **GPU recomendadas**: NVIDIA Blackwell `sm_120` (RTX 50-series) o GB10/N1X `sm_121`, con CUDA 13. El runtime Basalt no soporta arquitecturas anteriores segun la model card.
- **Consumer GPU**: si, en RTX 50-series con VRAM suficiente; el requisito exacto de VRAM no se detalla en la informacion proporcionada.
- **Opciones de despliegue**: exclusivamente Basalt v2 (runtime propietario, repositorio `jesdga95/basalt`). No hay soporte para vLLM, llama.cpp, Ollama ni TGI con este formato.
- **Latencia y throughput**: no disponibles. La decodificacion especulativa dual (MTP o DFlash 2) esta disenada para reducir la latencia, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B (este empaquetado) | 35B | ~3B | no disponible | Apache 2.0 | `.basalt` | Basalt v2, solo Blackwell |
| Qwen4-35B-A3B (base oficial) | 35B | ~3B | no disponible | Apache 2.0 | safetensors / GGUF | Hugging Face, amplio soporte |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B | ~3B | no disponible | Apache 2.0 | GGUF | llama.cpp y derivados |
| onemunanoyo/Qwen4-35B-A3B-GSQ-RCO-Abliterated-GGUF | 35B | ~3B | no disponible | Apache 2.0 | GGUF | llama.cpp y derivados |

La principal diferencia frente a las alternativas GGUF es el formato Basalt, que anade decodificacion especulativa dual, PLE en `Q8_0` y vision, pero restringe el hardware a Blackwell y el runtime a Basalt. Los pesos abliterated solo estan disponibles en este empaquetado y en el GGUF de onemunanoyo.

## Limitaciones y advertencias

- **Restriccion de hardware estricta**: requiere GPU NVIDIA Blackwell (`sm_120` o `sm_121`) con CUDA 13. No funciona en Ampere, Ada Lovelace ni arquitecturas anteriores.
- **Runtime propietario**: el formato `.basalt` solo se sirve con el runtime Basalt v2; no hay integracion con vLLM, llama.cpp, Ollama ni TGI, lo que limita la portabilidad y el soporte de la comunidad.
- **Pesos abliterated**: la eliminacion de la direccion de rechazo reduce las salvaguardas del modelo base. Puede generar contenido que el modelo original rechazaria; no es adecuado para produccion orientada al publico sin filtros adicionales.
- **Riesgo de alucinacion**: herencia del modelo base; no se aportan evaluaciones de fidelidad en la model card.
- **Idiomas**: no se especifican los idiomas soportados; se asume herencia del modelo Qwen4 base, pero no esta confirmado.
- **Contexto**: la longitud de contexto no se indica en la informacion proporcionada; no debe asumirse un valor concreto.
- **Licencia**: Apache 2.0 permite uso comercial, pero el autor del empaquetado no ofrece garantias sobre los pesos abliterated ni sobre la calidad de la cuantizacion mixta por tensor.
- **Verificacion de integridad**: las 19 secciones pasan `ModelFile.verify()` con SHA-256, pero el empaquetado depende de scripts de conversion incluidos en `scripts/` cuya reproducibilidad no se ha validado de forma independiente.
- **PLE en `Q8_0`**: consume 20,27 GiB; con `--ple-io direct` requiere NVMe con latencia suficiente para no degradar el throughput.

## Enlaces

- Hugging Face: https://huggingface.co/reitsu333/Qwen4-35B-A3B-GSQ-RCO-Abliterated-IQ3_S-Q8PLE-Basalt
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF GSQ-RCO: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- GGUF abliterated: https://huggingface.co/onemunanoyo/Qwen4-35B-A3B-GSQ-RCO-Abliterated-GGUF
- Borrador DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Empaquetado Basalt de referencia: https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt
- Runtime Basalt: https://github.com/jesdga95/basalt
