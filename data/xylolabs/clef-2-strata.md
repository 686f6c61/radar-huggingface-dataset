# Xylolabs/clef-2-Strata

## Resumen

clef-2-Strata es una distribucion cuantizada en formato `.strata` v1.2 del modelo Cloudflare/clef-2, un modelo multimodal de tipo image-text-to-text con arquitectura MoE (etiquetado como `qwen4_moe` en los metadatos del Hub) y 20.480.395.008 parametros totales. La publica Xylolabs, que mantiene el modelo base en BF16 para la cabeza de decision (`joint_head.safetensors`) y el sidecar de vision (`clef-2-Vision.strata`), mientras cuantiza el resto del cuerpo en tres niveles de calidad: Ultra (28,08 GB), Balanced (22,63 GB) y Compact (11,49 GB).

El modelo esta pensado como "decision model": segun la model card, la evaluacion de fidelidad se hace decodificando cada fichero `.strata` contra la `JointSchemaHead` original de Cloudflare en BF16 y midiendo acuerdo en preguntas de eleccion, noul y score. Es relevante ahora porque ofrece una via de despliegue con un rango de 2,4x en huella de disco (de 28,08 GB a 11,49 GB) manteniendo el 100% de acuerdo en la cabeza de decision en los tiers Ultra y Balanced, con divergencia KL media de 0,047604 y 0,066263 respectivamente frente al BF16 de referencia.

La licencia es Apache-2.0, heredada sin cambios del modelo base, lo que permite uso comercial con las obligaciones habituales de atribucion y aviso de modificaciones (el repo incluye un fichero `NOTICE`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (tag `qwen4_moe`), multimodal image-text-to-text |
| Parametros totales | 20.480.395.008 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `.strata` v1.2 en tres tiers (Ultra, Balanced, Compact); sidecars PLE en GGUF Q8_0 y Q4; `joint_head` y vision en BF16/F32 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.strata` (formato propietario de Xylolabs), GGUF (PLE), safetensors (joint_head) |

## Arquitectura y entrenamiento

El modelo base Cloudflare/clef-2 es un transformer disperso (MoE) multimodal que procesa imagen y texto y produce una salida estructurada mediante una cabeza de decision (`JointSchemaHead`). La distribucion de Xylolabs conserva intactos en BF16 los tensores de la cabeza de decision (218,4 MB) y el sidecar de vision (0,89 GB, 333 tensores BF16/F32), y cuantiza el cuerpo principal con su esquema `.strata` v1.2. Ademas incluye un sidecar MTP (`clef-2-MTP.strata`, 362,7 MB), compatible con decodificacion especulativa multi-token, y dos variantes del modulo PLE (probablemente embeddings posicionales o de prompt) en GGUF: Q8_0 (21,76 GB) y Q4 (11,52 GB).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO. La evaluacion publicada por Xylolabs se ejecuto en una NVIDIA H200 con el kernel `strata-q4-lite` y cache KV en FP16, sin NaN en ningun split, comparando contra el BF16 original sobre WikiText-2, chat y texto held-out.

## Capacidades

- Generacion de texto y razonamiento multimodal (entrada de imagen y texto, pipeline `image-text-to-text`).
- Salida estructurada mediante cabeza de decision con esquema (`JointSchemaHead`, `joint_schema_model.py`): preguntas de eleccion, noul y score.
- Decodificacion especulativa multi-token mediante el sidecar MTP incluido.
- Procesamiento de vision con sidecar dedicado en BF16/F32 (333 tensores).
- Soporte multilingue: no disponible en la informacion proporcionada.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.

## Casos de uso

- Clasificacion y enrutado de decisiones estructuradas: usar la `JointSchemaHead` para emitir decisiones tipadas (eleccion entre opciones, noul, score) en lugar de texto libre, con el tier Balanced como punto de equilibrio (100% de acuerdo con BF16 en 49 preguntas de decision y 22,63 GB de peso).
- Despliegue en servidores con VRAM limitada: el tier Compact (11,49 GB) permite servir el modelo en una unica GPU de 24 GB junto con cache KV en FP16, a costa de bajar el Top-1 al 72,32% y el acuerdo de decision al 97,96%.
- Evaluacion comparativa de cuantizaciones: el repo publica KL media, Top-1 y acuerdo de decision por tier, lo que permite elegir el nivel de compresion en funcion del presupuesto de error aceptable en produccion.
- Sistemas de decision multimodal: al conservar la vision en BF16, el modelo puede tomar decisiones sobre pares imagen-texto (por ejemplo, validacion de documentos o control de calidad visual) sin degradar la rama de vision.
- Aceleracion de inferencia con MTP: el sidecar `clef-2-MTP.strata` habilita decodificacion especulativa para reducir latencia en generacion autoregresiva, util en entornos interactivos.
- Investigacion sobre cuantizacion de MoE: la combinacion de tiers `.strata`, sidecars PLE en GGUF Q8_0/Q4 y metricas de divergencia KL sirve como banco de pruebas reproducible para estudiar el impacto de la cuantizacion en modelos dispersos de ~20B parametros.

## Benchmarks y rendimiento

Metricas publicadas por Xylolabs frente al BF16 de Cloudflare/clef-2, medidas en NVIDIA H200 con `strata-q4-lite` y cache KV FP16:

| Tier | Tamano | Mean KL (PLE Q8_0) | Top-1 (PLE Q8_0) | Acuerdo en decision (49 preguntas) | Decision KL |
|---|---:|---:|---:|---:|---:|
| Ultra | 28,08 GB | 0,047604 | 91,05% | 49/49 (100,00%) | 0,000315 |
| Balanced | 22,63 GB | 0,066263 | 89,68% | 49/49 (100,00%) | 0,000669 |
| Compact | 11,49 GB | 0,519630 | 72,32% | 48/49 (97,96%) | 0,009338 |

Los resultados por split y los datos con PLE Q4 estan en `BENCHMARKS.md` del repositorio. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos): ~28,1 GB en Ultra, ~22,6 GB en Balanced y ~11,5 GB en Compact, mas el sidecar de vision (0,89 GB), la cabeza de decision (0,22 GB) y el MTP (0,36 GB).
- Con cache KV en FP16 y overhead de runtime, el tier Compact es el unico que cabe con holgura en una GPU consumer de 24 GB (RTX 4090, RTX 3090); Balanced y Ultra requieren GPUs de datacenter o profesionales de 40-80 GB (A100 40/80 GB, H100, H200, L40S).
- El tier Balanced cabe en una A100 40 GB; el tier Ultra requiere A100 80 GB, H100 o H200.
- Opciones de despliegue: el repo distribuye pesos en `.strata` (formato propio de Xylolabs, requiere su runtime/kernel `strata-q4-lite`) y sidecars PLE en GGUF; no se documenta compatibilidad directa con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. La evaluacion se hizo en H200 con cache KV FP16, pero no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

No se dispone de datos suficientes para comparar con alternativas concretas: la informacion proporcionada no incluye parametros activos, contexto ni benchmarks estandar del modelo base Cloudflare/clef-2, y no se identifican modelos comparables de la misma categoria en los datos disponibles.

| Modelo | Parametros totales | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| clef-2-Strata (Ultra/Balanced/Compact) | 20,48 B | no disponible | Apache-2.0 | Hugging Face (Xylolabs) |
| Cloudflare/clef-2 (BF16) | no disponible | no disponible | Apache-2.0 | Hugging Face (Cloudflare) |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El tier Compact degrada notablemente la fidelidad: KL media de 0,519630 frente a 0,047604 en Ultra, y Top-1 del 72,32% frente al 91,05%. No es recomendable para tareas sensibles a la precision.
- El formato `.strata` v1.2 es propietario de Xylolabs; el despliegue depende de su runtime (`strata-q4-lite`) y no hay evidencia de soporte en ecosistemas estandar como vLLM o llama.cpp.
- Las metricas de fidelidad se midieron sobre WikiText-2, chat y texto held-out, y el acuerdo de decision sobre solo 49 preguntas (20 registros); la muestra es pequena para extrapolar a dominios de produccion.
- No hay informacion sobre sesgos, idiomas soportados, riesgo de alucinacion ni comportamiento en contextos largos.
- La licencia Apache-2.0 permite uso comercial, pero el repo incluye un `NOTICE` de modificaciones que debe conservarse y referenciarse al redistribuir.
- El modelo base esta etiquetado como `decision-model`; su uso fuera del esquema de decision previsto (por ejemplo, generacion libre de texto largo) no esta validado en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/clef-2-Strata
- Modelo base: https://huggingface.co/Cloudflare/clef-2
- Repositorio de assets y kernel de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: `BENCHMARKS.md` en el repositorio de Hugging Face del modelo
- Graficas de fidelidad: https://huggingface.co/Xylolabs/clef-2-Strata/resolve/main/accuracy-mean-kl-dark.png y https://huggingface.co/Xylolabs/clef-2-Strata/resolve/main/accuracy-top1-dark.png
