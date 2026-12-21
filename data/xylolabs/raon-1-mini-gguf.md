# Xylolabs/Raon-1-mini-GGUF

## Resumen

Raon-1-mini-GGUF es la version cuantizada en formato GGUF de Raon-1-mini, un modelo de lenguaje de arquitectura MoE (Mixture of Experts) desarrollado originalmente por KRAFTON. Esta publicacion, mantenida por Xylolabs, convierte los pesos del modelo base a GGUF y ofrece un abanico de cuantizaciones (desde Q2_K hasta Q8_0) para su ejecucion con llama.cpp y llama-server, con soporte de decodificacion especulativa mediante un drafter DFlash2.

El modelo esta orientado a generacion de texto conversacional y soporta coreano e ingles. Su relevancia radica en que permite desplegar un MoE de gran tamano en hardware de consumo o semipro (desde 24 GB de VRAM con Q4_K_S) manteniendo una fidelidad medida en terminos de divergencia KL y acuerdo top-1 frente a los pesos MXFP8 de referencia.

La ficha se centra en las caracteristicas de la version GGUF: cuantizaciones disponibles, requisitos de memoria, precision de cada nivel de cuantizacion y el flujo de ejecucion recomendado por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), transformer |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 256K (segun cuantizacion y memoria; 64K en 24-32 GB, 256K en 48 GB) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M, Q2_K |
| Idiomas soportados | coreano (ko), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |
| Modelo base | KRAFTON/Raon-1-mini |
| Tamano del repositorio | 162.7 GB |
| Sidecar de calibracion | Raon-1-mini.imatrix (164.21 MB) |
| Drafter especulativo | Raon-1-mini-dflash2-Q8_0.gguf (DFlash2) |

## Arquitectura y entrenamiento

Raon-1-mini es un modelo de arquitectura MoE (Mixture of Experts) de tipo transformer, segun las etiquetas del repositorio. Esta version GGUF es una conversion y cuantizacion de los pesos publicados por KRAFTON en KRAFTON/Raon-1-mini, que a su vez fueron cuantizados desde pesos BF16 propios a MXFP8. La model card indica que la divergencia KL de esta version GGUF se mide contra los pesos MXFP8 de referencia deconvolucionados a BF16, de modo que la KL reportada incluye la diferencia introducida por la propia cuantizacion MXFP8 del modelo base.

La innovacion tecnica destacable de esta publicacion es el soporte de decodificacion especulativa mediante un drafter DFlash2 (Raon-1-mini-dflash2-Q8_0.gguf) que se usa como modelo borrador junto al objetivo Q8_0, con parametros `--spec-type draft-dflash`, `--spec-draft-n-max 7` y muestreo probabilistico. Tambien se distribuye un archivo de calibracion (imatrix) para las cuantizaciones IQ. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en coreano e ingles.
- Razonamiento y generacion de codigo: no documentado explicitamente en la model card, pero es un modelo de texto generalista.
- Soporte de tool calling / function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado en la informacion disponible.
- Capacidades multilingues limitadas a coreano e ingles.
- Decodificacion especulativa con drafter DFlash2 para acelerar la inferencia.
- Contexto extenso: hasta 256K tokens en configuraciones con 48 GB de memoria.
- Ejecucion via llama.cpp con soporte de plantilla Jinja (`--jinja`).

## Casos de uso

- Atencion al cliente en coreano e ingles: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 64K o 256K tokens, lo que permite mantener historiales largos y documentacion de referencia en la ventana de contexto.
- Generacion de texto en produccion con llama-server: al ser compatible con el endpoint de llama.cpp y con la etiqueta `endpoints_compatible`, puede desplegarse como servicio HTTP detras de una API compatible con OpenAI.
- Despliegue en hardware de consumo: con la cuantizacion Q4_K_S (18.7 GB) cabe en una GPU de 24 GB (por ejemplo, RTX 4090) y ofrece 64K de contexto, lo que lo hace apto para prototipado y entornos de desarrollo locales.
- Aceleracion de inferencia con decodificacion especulativa: el drafter DFlash2 permite reducir la latencia en escenarios interactivos donde el objetivo Q8_0 se ejecuta en 48 GB de VRAM.
- Procesamiento de documentos largos en coreano: el contexto de 256K tokens en Q8_0 permite resumir o extraer informacion de documentos extensos sin trocear.
- Evaluacion comparativa de cuantizaciones: la tabla de KL y top-1 publicada permite elegir el nivel de cuantizacion segun el compromiso entre memoria y fidelidad para un caso de uso concreto.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de cuantizacion (KL y acuerdo top-1) frente a los pesos MXFP8 deconvolucionados a BF16, medidas sobre WikiText-2 (40 chunks de 512 tokens), Chat (20 chunks) y Held-out (20 chunks).

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 | 30.69 GB | 0.005885 | 96.87% | 0.002753 | 97.90% | 0.002143 | 97.63% |
| Q6_K | 25.84 GB | 0.011122 | 95.37% | 0.004970 | 96.51% | 0.004166 | 96.25% |
| Q5_K_M | 22.18 GB | 0.020981 | 93.98% | 0.007163 | 95.96% | 0.006581 | 95.77% |
| Q4_K_M | 19.69 GB | 0.041563 | 91.79% | 0.013269 | 94.67% | 0.013405 | 93.86% |
| Q4_K_S | 18.68 GB | 0.042889 | 91.99% | 0.013977 | 94.77% | 0.013805 | 94.16% |
| IQ4_XS | 16.21 GB | 0.068845 | 89.61% | 0.022003 | 93.08% | 0.023784 | 92.20% |
| Q3_K_M | 15.34 GB | 0.119215 | 86.88% | 0.033337 | 92.12% | 0.041540 | 89.77% |
| Q2_K | 13.14 GB | 0.279278 | 79.29% | 0.087519 | 86.59% | 0.122242 | 82.98% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun la model card):
  - 24 GB: Q4_K_S (18.7 GB) con 64K de contexto.
  - 32 GB: Q6_K (25.8 GB) con 64K de contexto.
  - 48 GB: Q8_0 (30.7 GB) con 256K de contexto.
- Cuantizaciones mas pequenas: Q2_K (13.14 GB), Q3_K_M (15.34 GB) e IQ4_XS (16.21 GB) permiten ejecucion en GPUs de 16 GB, con la perdida de fidelidad reflejada en la tabla.
- GPU recomendadas: no se especifican modelos concretos en la model card; por memoria, Q4_K_S encaja en RTX 4090 (24 GB), Q6_K en GPUs de 32 GB (por ejemplo, A100 40 GB o RTX 5090), y Q8_0 en GPUs de 48 GB o superiores (A100 80 GB, H100).
- Cabe en consumer GPU: si, en RTX 4090 (24 GB) con Q4_K_S y 64K de contexto.
- Opciones de despliegue: llama.cpp y llama-server; se requiere el fork de KRAFTON de llama.cpp, rama `raon-1-mini`, commit `e1647091f3f53c63c184c536d7b33b5958e60225` o posterior.
- Latencia y throughput: no disponibles; la model card recomienda decodificacion especulativa con DFlash2 para reducir latencia, pero no publica cifras.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. La model card menciona archivos rivales en `BENCHMARKS.md`, pero no se incluyen sus cifras en el material disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Raon-1-mini-GGUF (Xylolabs) | no disponible (MoE) | hasta 256K | Apache 2.0 | GGUF en Hugging Face |
| Raon-1-mini (KRAFTON) | no disponible (MoE) | no disponible | Apache 2.0 | pesos MXFP8 en Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible.
- Riesgo de alucinacion: no cuantificado; como modelo de texto generalista, previsiblemente presente.
- Limitaciones de idioma: solo coreano e ingles; no hay soporte declarado de castellano ni de otros idiomas.
- Restricciones de licencia: Apache 2.0, permite uso comercial con atribucion y aviso de licencia; el archivo LICENSE se incluye en el repositorio.
- Dependencia de un fork especifico de llama.cpp (rama `raon-1-mini` de KRAFTON, commit `e1647091...` o posterior); el llama.cpp estandar puede no cargar el modelo correctamente.
- La divergencia KL reportada incluye la diferencia entre BF16 y MXFP8 del modelo base, por lo que no mide exclusivamente el error de la cuantizacion GGUF.
- Las cuantizaciones Q2_K y Q3_K_M muestran perdidas notables de fidelidad (top-1 por debajo del 87% en WikiText-2); no se recomiendan para produccion sensible a calidad.
- El repositorio ocupa 162.7 GB, lo que requiere espacio en disco considerable para alojar todas las cuantizaciones.
- El recuento de parametros no esta verificado; no se debe inferir tamano de pesos ni VRAM a partir de el.
- No se documentan capacidades de tool calling, agentes ni vision; no asumir su soporte en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Raon-1-mini-GGUF
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-mini
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/raon-1-mini-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio de Xylolabs (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- Archivo de benchmarks: https://huggingface.co/Xylolabs/Raon-1-mini-GGUF/blob/main/BENCHMARKS.md
