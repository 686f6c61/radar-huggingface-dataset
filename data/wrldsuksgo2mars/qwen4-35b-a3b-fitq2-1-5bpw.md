# wrldsuksgo2mars/Qwen4-35B-A3B-FITQ2-1.5bpw

## Resumen

Qwen4-35B-A3B-FITQ2-1.5bpw es una cuantizacion extrema del modelo multimodal Qwen4-35B-A3B de Qwen, publicada por el usuario wrldsuksgo2mars. Se trata de una variante de mezcla de expertos (MoE) con 35.000 millones de parametros nominales y 3.000 millones activos, cuyos expertos enrutados han sido comprimidos con el esquema FITQ 2.0 hasta una media exacta de 1,500000 bits por peso (bpw). El nucleo denso y la cabeza de salida se codifican en un unico bloque `fq6`, mientras que la torre de vision, los embeddings, los routers, las normas y las tablas PLE se conservan tal cual en el modelo fuente.

El modelo resuelve un problema muy concreto: reducir el peso en disco de un MoE multimodal de 35B a unos 31,06 GB (9 ficheros safetensors) mediante codigos empaquetados en `fq1p25`, `fq1p75` y `fq2` para las 31.488 matrices de expertos enrutados, manteniendo la estructura de safetensors y un manifiesto `fitq_manifest.json`. Es relevante ahora porque explora el limite practico de la cuantizacion sub-2-bit en arquitecturas MoE con vision, aunque su utilidad real queda condicionada por el soporte experimental del motor.

La advertencia principal es que este repositorio no se puede cargar con Transformers, vLLM ni otros runtimes convencionales: requiere el loader FITQ 2.0 de CuteAFD, y el propio motor no puede servir todavia los codigos por debajo de 2 bits (`fq1p25` y `fq1p75`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) con torre de vision y capa MTP; 40 capas de expertos enrutados mas la capa MTP |
| Parametros totales | 23.822.233.313 (metadatos del Hub); el nombre comercial indica 35B-A3B |
| Parametros activos | 3.000 millones (segun el nombre del modelo base; no disponible en detalle) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FITQ 2.0: expertos enrutados en `fq1p25` (19.207 matrices), `fq1p75` (5.355) y `fq2` (6.926), media 1,500000 bpw; nucleo denso y `lm_head` en `fq6`; resto de tensores sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (la del modelo base Qwen4-35B-A3B) |
| Formato de pesos | safetensors empaquetados (9 ficheros, 31,06 GB) con `fitq_manifest.json` y `cuteafd.json`; indice `model.safetensors.index.json` |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal con 40 capas de expertos enrutados (256 expertos por capa, con matrices gate, up y down) mas una capa MTP (multi-token prediction), una torre de vision y un nucleo denso de 260 matrices lineales. La cuantizacion FITQ 2.0 se aplica solo a los expertos enrutados y al nucleo denso; las 996 tensores pequenos (embeddings, routers, normas, torre de vision) y las 128 tablas PLE se mantienen en el formato original. Cada matriz cuantizada lleva signos de entrada (±1), escalas de fila en FP32 y una rotacion de ancho 128.

El proceso de codificacion se realizo con la herramienta MCQ de cuteafd (commit `d04f8c68`) y el encoder FITQ 2.0 de tpurtell/GPTQModel (commit `bc982122`), en una unica pasada que genero cuatro variantes hermanas. La asignacion de codigos por matriz se hizo mediante una busqueda exacta por capa que minimiza el error predicho por el hessiano, usando constantes de distorsion medidas con beam 1024 sobre tiles gaussianos (MSE normalizado: `fq1p25` 0,1935; `fq1p75` 0,1015; `fq2` 0,0695). La calibracion uso el dataset `wrldsuksgo2mars/agentic-quant-panel-v3` (commit `e3ac6ee6`): 1.426 registros agenticos (1.135.459 tokens), 250 registros del paquete estandar (512.000 tokens) y 12 documentos largos completos (251.341 tokens), en total 1.898.800 tokens, con activaciones del modelo original. El contrato de covarianza es `fp32-products-k128-fp64-sum-fp32-storage-v1`.

## Capacidades

- Generacion de texto y razonamiento segun las capacidades del modelo base Qwen4-35B-A3B (no detalladas en la ficha).
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), con torre de vision conservada sin cuantizar.
- Mezcla de expertos con 256 expertos por capa en 40 capas mas la capa MTP.
- Capacidad de prediccion multi-token (MTP) heredada del modelo base.
- El resto de capacidades (tool calling, agentes, multilingue, modo thinking) no estan documentadas en la informacion disponible y dependen del modelo base.

## Casos de uso

- Investigacion en cuantizacion sub-2-bit de MoE: el paquete permite estudiar el impacto de codigos `fq1p25`, `fq1p75` y `fq2` sobre matrices de expertos, comparando el error NMSE medido en filas de calibracion retenidas (medias 0,034, 0,035 y 0,037 respectivamente).
- Desarrollo del motor CuteAFD: sirve como banco de pruebas para implementar y validar el loader FITQ 2.0 y el soporte de decodificacion por debajo de 2 bits, que el motor aun no puede servir.
- Experimentos de asignacion de bits por capa: el manifiesto `fitq_manifest.json` y `per-module-errors.csv` permiten analizar la distribucion de codigos por matriz y el error por modulo en un MoE de 40 capas.
- Evaluacion de pipelines multimodales en entornos de memoria restringida: al conservar la torre de vision y reducir los expertos a 1,5 bpw, el paquete ocupa 31,06 GB frente al modelo BF16 completo, aunque la carga exige el loader especifico.
- Reproduccion de encodings: el contrato de covarianza y los commits documentados permiten reproducir la codificacion con MCQ y GPTQModel sobre el dataset de calibracion agentico.
- Comparativa entre variantes hermanas: junto con las versiones de 0,75 bpw, K0.5 y K1.25 del mismo encode, permite estudiar la curva calidad-tamano en un mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta errores de reconstruccion (NMSE) en filas de calibracion retenidas de 12 matrices de expertos muestreadas (gate, up y down de un experto en las capas 0, 1 y 3, y la capa MTP), decodificadas desde los bytes del paquete:

| Codigo | NMSE medio | Peor caso | Umbral de control |
|---|---|---|---|
| `fq1p25` | 0,034 | 0,053 | 0,23 |
| `fq1p75` | 0,035 (una matriz) | no disponible | 0,12 |
| `fq2` | 0,037 | 0,055 | 0,08 |
| `fq6` (nucleo) | no disponible | 0,000129 (`lm_head`) | 0,001 |

Menor es mejor; los umbrales detectan un encode roto y no son objetivos de calidad. La fidelidad del motor no esta medida.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el paquete pesa 31,06 GB en disco y el motor no puede servir los codigos `fq1p25` ni `fq1p75`, por lo que no hay cifra de VRAM operativa.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: unicamente el loader FITQ 2.0 de CuteAFD (libreria `cuteafd`, repositorio github.com/tpurtell/cuteafd). Transformers, vLLM y otros runtimes no pueden cargar este repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-FITQ2-1.5bpw | 23,8B en metadatos Hub (nombre 35B-A3B) | no disponible | FITQ 2.0 a 1,5 bpw | Apache 2.0 | Solo con CuteAFD |
| Qwen4-35B-A3B-FITQ2-0.75bpw | mismo base | no disponible | FITQ 2.0 a 0,75 bpw | Apache 2.0 | Solo con CuteAFD |
| Qwen4-35B-A3B-FITQ2-K0.5 | mismo base | no disponible | FITQ 2.0, variante K0.5 | Apache 2.0 | Solo con CuteAFD |
| Qwen4-35B-A3B-FITQ2-K1.25 | mismo base | no disponible | FITQ 2.0, variante K1.25 | Apache 2.0 | Solo con CuteAFD |
| Qwen4-35B-A3B (base) | 35B-A3B | no disponible | BF16 | Apache 2.0 | Transformers y runtimes habituales |

No hay datos de rendimiento comparativo entre estas variantes en la informacion disponible.

## Limitaciones y advertencias

- El repositorio no es cargable con Transformers, vLLM ni otros runtimes: exige el loader FITQ 2.0 de CuteAFD.
- El motor de CuteAFD no puede servir todavia los codigos por debajo de 2 bits (`fq1p25` y `fq1p75`), que constituyen la mayor parte de las matrices de expertos; la fidelidad del motor no esta medida.
- No hay benchmarks de calidad del modelo cuantizado; solo errores NMSE de reconstruccion sobre matrices muestreadas.
- Los umbrales de error reportados son controles de encode, no objetivos de calidad.
- Riesgo de degradacion por cuantizacion extrema a 1,5 bpw en expertos enrutados: no cuantificado.
- Sesgos conocidos: no disponibles (dependen del modelo base).
- Longitud de contexto e idiomas soportados: no disponibles en la informacion proporcionada.
- Licencia Apache 2.0 heredada del modelo base; el repositorio solo cambia la codificacion de pesos, pero conviene verificar los terminos del modelo base para uso comercial.
- Descargas y likes registrados: 0; el modelo es muy reciente (creado el 2026-12-21) y no tiene validacion de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/wrldsuksgo2mars/Qwen4-35B-A3B-FITQ2-1.5bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/c93e56b88723044caa5fb44d752795e41f7a0cc8/LICENSE
- Dataset de calibracion: https://huggingface.co/datasets/wrldsuksgo2mars/agentic-quant-panel-v3
- Motor CuteAFD: https://github.com/tpurtell/cuteafd
- Encoder FITQ 2.0 (GPTQModel): https://github.com/tpurtell/GPTQModel
- Variante hermana 0,75 bpw: https://huggingface.co/wrldsuksgo2mars/Qwen4-35B-A3B-FITQ2-0.75bpw
- Variante hermana K0.5: https://huggingface.co/wrldsuksgo2mars/Qwen4-35B-A3B-FITQ2-K0.5
- Variante hermana K1.25: https://huggingface.co/wrldsuksgo2mars/Qwen4-35B-A3B-FITQ2-K1.25
