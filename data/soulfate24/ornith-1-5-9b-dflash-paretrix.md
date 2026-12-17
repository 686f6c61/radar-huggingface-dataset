# Soulfate24/Ornith-1.5-9B-DFlash-Paretrix

## Resumen

Ornith-1.5-9B-DFlash-Paretrix es un repositorio de cuantizaciones GGUF del modelo base ornith-ai/Ornith-1.5-9B, publicado por el usuario Soulfate24 bajo el paraguas de su suite experimental Paretrix. No se trata de un modelo entrenado desde cero, sino de una coleccion de pesos cuantizados en formato GGUF disenados para ejecutarse en llama.cpp, acompanados de modulos de decodificacion especulativa (un draft DFlash oficial y un draft MTP propio) que aceleran la inferencia.

El modelo base tiene 8.953.803.264 parametros (aproximadamente 9B) y se distribuye con licencia MIT. El repositorio ocupa 333 GB e incluye multiples "rungs" o escalones de cuantizacion (desde Q8_0 de 9086 MiB hasta Femto-21pc de 3804 MiB), cada uno con metricas de perplejidad (PPL), divergencia KL (KLD) y acuerdo top-p medidas de forma empirica. La propuesta de valor es ofrecer una escalera de compromiso tamano-calidad documentada, con un escalon recomendado (Mini-30pc, 5277 MiB) y modulos de speculative decoding que multiplican el throughput en GPUs de consumo.

Es relevante ahora porque combina dos tendencias practicas: la cuantizacion consciente de activaciones con seleccion tipo Pareto para GGUF, y la decodificacion especulativa mediante cabezas MTP y drafts dedicados, que permiten ejecutar un modelo de 9B con contexto largo en una RTX 4060 de 8 GB a velocidades superiores a las de la inferencia autoregresiva clasica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformer; detalles no especificados en la informacion) |
| Parametros totales | 8.953.803.264 (aproximadamente 9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible de forma explicita; los benchmarks de velocidad usan prefijos de 16.000 tokens con `-c 16384` |
| Tipos de cuantizacion | GGUF: Q8_0, Q6_K-imx, Q5_K_M-imx, IQ4_XS-imx, IQ3_M-imx y escalones Paretrix propios (Fidelity-48pc, Precision-42pc, Quality-36pc, Compact-33pc, Mini-30pc, Nano-27pc, Pico-24pc, Femto-21pc); modulos auxiliares en BF16 y Paretrix-Balanced |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp); repositorio etiquetado tambien con transformers |

## Arquitectura y entrenamiento

La informacion disponible corresponde a una cuantizacion, no a un entrenamiento. El modelo base es ornith-ai/Ornith-1.5-9B, con un modelo auxiliar ornith-ai/Ornith-1.5-9B-DFlash que actua como draft para decodificacion especulativa. No se documentan en la model card la arquitectura interna del transformer, el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica del repositorio reside en la metodologia Paretrix: una cuantizacion empirica y consciente de activaciones para modelos GGUF, con escalones planificados de modo que ningun escalon sea dominado estrictamente por otro en el espacio tamano-calidad. Cada escalon reporta PPL, delta de PPL, KLD, RMS delta p y acuerdo top-p, y se marca con estrella cuando cumple la regla de seleccion (KLD inferior a 0,045 y top-p mas cercano al 91,5%). Ademas, se incluye un modulo MTP (multi-token prediction) "lite32K" que recorta la cabeza de vocabulario a los 32.768 tokens mas frecuentes mediante una tabla `d2t`, reduciendo las filas leidas por paso de draft de 248K a 32K.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation, etiqueta conversational).
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base, no detalladas en la informacion.
- Vision: la etiqueta `vision` aparece en los tags del repositorio, aunque no se documenta el soporte en la model card.
- Decodificacion especulativa: soporte de draft DFlash oficial y de MTP propio (fused head y `mtp-lite32K`).
- Multi-token prediction (MTP) como mecanismo de aceleracion.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Soporte de cuantizacion hibrida con imatrix.
- Capacidades multilingues: no disponibles.
- Tool calling y agentes: no documentados explicitamente en la informacion.

## Casos de uso

- Inferencia local en GPU de consumo: el escalon Mini-30pc (5277 MiB) o Compact-33pc (5766 MiB) permite ejecutar un modelo de 9B en tarjetas de 8 GB como la RTX 4060, con la decodificacion especulativa DFlash o MTP elevando el throughput a 79,9-101 t/s segun configuracion.
- Servidores de bajo coste con llama.cpp: el despliegue mediante `llama-server` con draft DFlash (`--spec-type draft-dflash`) o MTP (`--spec-type draft-mtp`) ofrece una via reproducible para servir el modelo con aceleracion en hardware modesto.
- Aplicaciones con contexto largo y presupuesto de VRAM ajustado: la combinacion de KV cache `q5_1` y draft cache `q8_0` en la version MTP maximiza la ventana de contexto disponible con velocidad igual o superior bajo carga.
- Experimentacion en cuantizacion: investigadores interesados en metodos de cuantizacion consciente de activaciones pueden usar la escalera Paretrix como referencia empirica de compromisos tamano-calidad con metricas KLD y top-p documentadas.
- Prototipado de pipelines de speculative decoding: el modulo `mtp-lite32K` (1072 MiB, aproximadamente 280 MiB de VRAM con el embedding en memoria host) sirve como caso de estudio de recorte de cabeza de vocabulario para acelerar drafts.
- Evaluacion comparativa de cuantizaciones: la tabla de escalones con PPL y KLD permite seleccionar el nivel de fidelidad adecuado para tareas sensibles (Fidelity-48pc) o maximizar ahorro de memoria (Femto-21pc, 3804 MiB).
- Integracion en entornos con requisitos de licencia permisiva: la licencia MIT del modelo base facilita su uso en productos comerciales, siempre que se respeten las condiciones de la licencia.

## Benchmarks y rendimiento

La model card no incluye benchmarks estandar (MMLU, HumanEval, GSM8K). Los datos disponibles son metricas de cuantizacion y de velocidad de decodificacion especulativa:

| Escalon | MiB | PPL | ΔPPL | KLD | RMS Δp | top-p |
|---|---:|---:|---:|---:|---:|---:|
| Q8_0 (stock) | 9086 | 8.9612 | +0.0426 | 0.0109 | 2.77% | 97.8% |
| Fidelity-48pc | 8212 | 8.9772 | +0.0585 | 0.0115 | 2.67% | 97.4% |
| Precision-42pc | 7224 | 9.0196 | +0.1010 | 0.0151 | 3.23% | 96.4% |
| Q6_K-imx (stock) | 7018 | 8.6603 | −0.2584 | 0.0271 | 4.02% | 95.6% |
| Quality-36pc | 6255 | 8.8420 | −0.0766 | 0.0252 | 3.76% | 95.0% |
| Q5_K_M-imx (stock) | 6194 | 8.7361 | −0.1825 | 0.0308 | 4.00% | 94.7% |
| Compact-33pc | 5766 | 8.7798 | −0.1389 | 0.0348 | 4.85% | 93.5% |
| Mini-30pc (recomendado) | 5277 | 8.8869 | −0.0318 | 0.0464 | 5.45% | 92.1% |
| IQ4_XS-imx (stock) | 5016 | 9.2510 | +0.3324 | 0.0705 | 6.74% | 91.0% |
| Nano-27pc | 4793 | 8.9736 | +0.0549 | 0.0606 | 6.47% | 90.6% |
| Pico-24pc | 4306 | 8.6405 | −0.2782 | 0.1213 | 8.76% | 86.9% |
| IQ3_M-imx (stock) | 4262 | 8.9775 | +0.0588 | 0.1724 | 10.73% | 84.9% |
| Femto-21pc | 3804 | 9.1593 | +0.2406 | 0.1809 | 10.99% | 82.9% |

Rendimiento de decodificacion especulativa (RTX 4060 8 GB, build 13024, prefijo de 16.000 tokens, `-c 16384`, plantilla de chat activa):

| Objetivo | Draft | Modulo | KV | Velocidad |
|---|---|---|---:|---|
| Ornith-1.5-9B Nano-27pc | DFlash oficial | 858 MiB | q8_0 | 101,0 t/s · ×2,19 |
| Ornith-1.5-9B Nano-27pc | DFlash oficial | 858 MiB | q5_1 | 98,5 t/s · ×2,60 |
| Ornith-1.5-9B Quality-36pc | MTP fused head | 171 MiB | q8_0 | 62,8 t/s · ×1,70 |
| Ornith-1.5-9B Quality-36pc | mtp-lite32K | 1072 MiB | q8_0 | 79,9 t/s · ×2,15 |

## Requisitos de hardware

- VRAM estimada para inferencia: desde aproximadamente 3,8 GB (Femto-21pc) hasta 9,1 GB (Q8_0), segun el escalon elegido; el recomendado Mini-30pc ocupa 5277 MiB.
- GPU recomendadas: RTX 4060 8 GB validada en los benchmarks del autor; tarjetas con 8-16 GB son adecuadas para los escalones medios; GPU de datacenter (A100, H100) no se mencionan en la informacion.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB con los escalones Mini-30pc o inferiores; el draft DFlash anade 858 MiB y el `mtp-lite32K` aproximadamente 280 MiB de VRAM (con el embedding de 796 MiB en memoria host).
- Opciones de despliegue: llama.cpp (`llama-server`), con soporte de `--spec-type draft-dflash` y `--spec-type draft-mtp`; el repositorio esta etiquetado como compatible con transformers y endpoints.
- Latencia y throughput estimados: hasta 101 t/s con DFlash y KV q8_0 (factor ×2,19) y 79,9 t/s con `mtp-lite32K` (factor ×2,15) en RTX 4060 8 GB con prefijo de 16.000 tokens.
- Build de llama.cpp requerido: b13024 o posterior para las mediciones; b13009 o posterior para `mtp-lite32K`; builds anteriores a b13009 deben usar la version MTP (`mtp/`).

## Comparativa con modelos similares

No se dispone de datos comparativos con otros modelos de la misma categoria en la informacion proporcionada. La model card solo compara los escalones de cuantizacion entre si y frente a cuantizaciones stock (Q8_0, Q6_K-imx, Q5_K_M-imx, IQ4_XS-imx, IQ3_M-imx) del mismo modelo base.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Ornith-1.5-9B-DFlash-Paretrix | 8,95B | no disponible | MIT | GGUF |
| Alternativas de ~9B | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion; al heredarse del modelo base, no se especifican sesgos ni evaluaciones de seguridad.
- Riesgo de alucinacion: no evaluado en la model card; los escalones de cuantizacion agresiva (Femto-21pc, Pico-24pc) presentan KLD elevada (0,18 y 0,12) y acuerdo top-p reducido (82,9% y 86,9%), lo que puede degradar la fidelidad de la generacion.
- Limitaciones de contexto o idioma: el contexto maximo no se declara de forma explicita; los idiomas soportados figuran como no disponibles.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial; se referencia la licencia del modelo base en el repositorio ornith-ai/Ornith-1.5-9B.
- Caveats para produccion: el repositorio ocupa 333 GB, por lo que conviene descargar solo el escalon y el draft necesarios; el modulo MTP debe ejecutarse sin draft DFlash o DSpark simultaneo; `mtp-lite32K` requiere llama.cpp b13009 o posterior; las metricas de velocidad se midieron en una unica GPU (RTX 4060 8 GB) y con una configuracion concreta, por lo que no son extrapolables sin validacion.
- El modelo es una cuantizacion de terceros (Soulfate24), no una publicacion oficial de ornith-ai; la calidad final depende del modelo base y del metodo Paretrix.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Soulfate24/Ornith-1.5-9B-DFlash-Paretrix
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Draft DFlash oficial: https://huggingface.co/ornith-ai/Ornith-1.5-9B-DFlash
- Licencia del modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B/blob/main/LICENSE
- Suite Paretrix: https://huggingface.co/Soulfate24/Paretrix_Quantization_Suite
- llama.cpp: https://github.com/ggml-org/llama.cpp
