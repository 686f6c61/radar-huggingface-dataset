# ProprietaryLegal/DeepSeek-V4.1-Flash-2xDGX-Spark-x86-offload

## Resumen

DeepSeek-V4.1-Flash es un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por DeepSeek. Esta ficha corresponde a la receta de despliegue **DGX sPLIce**, creada por Nick Mermiges (PLI Labs) para servir el modelo en dos NVIDIA DGX Spark (arquitectura GB10) con cooperación de una máquina x86 que actúa como nodo de offload para las tablas Engram y como host de un drafter DSpark ejecutado sobre dos RTX 3090. La página de Hugging Face no distribuye pesos ni código: solo contiene la descripción y configuraciones de ejemplo.

La relevancia de esta receta reside en la técnica de servicio: el modelo se cuantiza a EXL3 con **2,75 bits por peso** (build LegalWeighted) y las tablas Engram (203 GB) se mantienen en la memoria del nodo x86 para enviarse por RDMA, lo que libera VRAM en los Sparks y permite una caché KV de **1.934.490 tokens**. La decodificación especulativa con el drafter en RTX 3090 eleva el rendimiento de generación a 322 tok/s en salida estructurada con cuatro peticiones concurrentes.

Esta build está **retirada** (retired) y se conserva como registro histórico. El autor recomienda su reemplazo, DGX 2X AmPLIfy, para entornos con dos DGX Spark.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE transformer con tablas Engram (según la receta de servicio vLLM) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | 327.680 tokens por petición (límite de servicio); KV cache de 1.934.490 tokens |
| Tipos de cuantización | EXL3 a 2,75 bits por peso (build LegalWeighted) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | EXL3; pesos servidos de 198,8 GB (incluye drafter), tablas Engram de 203 GB en safetensors de DeepSeek |

## Arquitectura y entrenamiento

El modelo base es DeepSeek-V4.1-Flash-1017, un transformer MoE con mecanismo recalibrado de *Engram* (tablas de memoria externa de gran tamaño). La receta DGX sPLIce no modifica el modelo: cambia cómo se sirve. Los pesos se cuantizan a EXL3 a 2,75 bpw con un ajuste "LegalWeighted" y el drafter se ejecuta en una máquina x86 separada con dos RTX 3090 conectadas por NVLink (TP2). Las tablas Engram viven en memoria del nodo x86 y se sirven por RDMA usando la librería *ofl-rdma-transport*; el drafter usa *sampled drafting* (borradores muestreados) para preservar la distribución de salida del modelo base.

No se proporcionan datos del entrenamiento original de DeepSeek-V4.1-Flash (tokens, composición del dataset ni etapa de alineamiento como RLHF o DPO). La ficha del autor indica que los pesos cuantizados coinciden con la distribución original de DeepSeek en el 95,9 % de las posiciones evaluadas, tanto en trazas de tool-calling real como en un panel general.

## Capacidades

- Generación de texto en prosa, código y salida estructurada (JSON).
- Razonamiento multi-turno compatible con vLLM; se ejecutó con modo pensamiento desactivado ("thinking off") en las mediciones de rendimiento.
- Soporte de tool calling y function calling; el autor valida la calidad del quant comparando trayectorias de tool-calling.
- Servicio con hasta 4 peticiones concurrentes y contexto de hasta 327.680 tokens por petición.
- Decodificación especulativa mediante drafter DSpark (TP2 sobre dos RTX 3090).
- Cuantización EXL3 de 2,75 bpw con calibración orientada a \*LegalWeighted\*.

## Casos de uso

- **Servicio con contexto muy largo**: atención al cliente documental, análisis de expedientes o RAG masivo, aprovechando los 327.680 tokens por petición y la caché KV de 1,93 M tokens.
- **Automatización de flujos jurídicos con tool calling**: trámites o consultas sobre bases documentales con salida estructurada, donde el modelo emite JSON verificable; el autor reporta 322 tok/s en salida estructurada con 4 peticiones.
- **Generación de código en pipelines internos**: 192 tok/s en carga de código en 4 peticiones concurrentes, adecuado para entornos CPD en los que no se puede salir a la nube.
- **Despliegue soberano en hardware propio**: dos DGX Spark + un worker x86 con RTX 3090, sin dependencia de proveedores externos; útil para despachos y entidades legales con requisitos de residencia de datos.
- **Evaluación comparativa de cuantizaciones**: la receta permite comparar EXL3 2,75 bpw contra el modelo original de DeepSeek; los 95,9 % de coincidencia publicados sirven como referencia de regresión.
- **Investigación sobre offload heterogéneo**: combinación de GPU, RDMA y memoria del host; los repositorios asociados permiten reproducir y extender la arquitectura.
- **Desarrollo con decodificación especulativa**: el drafter DSpark en dos RTX 3090 permite estudiar el impacto del *sampled drafting* sin modificar la distribución del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible. El autor publica mediciones de servicio y de coincidencia con el modelo original.

| Métrica de servicio (medida 2026-10-31) | 1 petición | 4 concurrentes |
|---|---:|---:|
| Salida estructurada (tok/s) | 138 | 322 |
| Código (tok/s) | 110,5 | 192 |
| Prosa (tok/s) | 66,0 | 130,1 |
| Lector de prompt (4K–256K) | 2.606–2.827 tok/s | — |
| Primer token en prompt de 256K | 100,4 s | — |

- Condiciones: temperatura 0, razonamiento off, 400 tokens por respuesta, mediana de 3 repeticiones (2 para 64K y 128K; 1 para 256K); reloj de 2.300 MHz en ambos Sparks; commit `ebc29ed8`.
- Fidelidad frente al modelo original de DeepSeek: 95,9 % de coincidencia en el siguiente token en trazas de tool-call y 95,9 % en el panel general.

## Requisitos de hardware

- **Mínimo funcional (sin nodo x86)**: dos DGX Spark; la caché KV se reduce y se pierde el drafter.
- **Configuración completa**: dos DGX Spark + un nodo x86 con aproximadamente 190 GiB de RAM para las tablas Engram + una o dos RTX 3090 + enlace RDMA a cada Spark.
- **Drafter en producción**: dos RTX 3090 unidas por NVLink en modo tensor paralelo (TP2).
- **Pesos**: 198,8 GB en disco para modelo + drafter; 203 GB para las tablas Engram.
- **Cuantización**: EXL3 2,75 bpw; no se han documentado otras cuantizaciones en la ficha.
- **Despliegue**: vLLM con imagen `ghcr.io/henryous/deepseek-v41-1017-dgx-spark:v5`; el autor publica el script `sparkbench.py` y el fichero de configuración launcher `sparkDash`.
- **Latencia**: primer token de 100,4 s para prompt de 256K; lectura de prompt de 4K a 256K en 2,6–2,8k tok/s.
- **Límites del entorno**: como máximo 4 peticiones simultáneas; sin la máquina x86 el servicio pierde las drafts y lee las tablas Engram desde los discos de los Sparks (más lento).

## Comparativa con modelos similares

No se identifican en la información disponible modelos comparables que sirvan la misma variante DeepSeek-V4.1-Flash con el mismo esquema de offload, por lo que no se ofrece tabla comparativa. La página incluye una comparativa de benchmarks con builds de terceros (con resultados tanto favorables como desfavorables) alojada en el repositorio de GitHub del autor.

## Limitaciones y advertencias

- **Build retirada**: el autor la marca como retirada; recomienda DGX 2X AmPLIfy para entornos nuevos.
- **No distribuye pesos**: la página de Hugging Face solo contiene texto y configuraciones; los pesos se sirven desde otra página.
- **Instalación manual**: el proceso de instalación no es de un solo comando; requiere tres máquinas, RDMA funcional y dos RTX 3090 para el drafter.
- **Concurrencia limitada**: 4 peticiones simultáneas como máximo; el contexto por petición se limita a 327.680 tokens.
- **Caché persistente no incluida**: la recarga de prefijos largos desde disco solo está documentada con mediaciones y no se distribuye en este release.
- **Degradación sin x86**: si la máquina x86 cae, la generación se sirve sin drafts y con Engram desde disco; el rendimiento baja.
- **Calidad de la cuantización**: 95,9 % de coincidencia con el original implica un 4,1 % de divergencia en la predicción del siguiente token; no se han publicado evaluaciones estándar que permitan medir el impacto real en tareas finales.
- **Idiomas no declarados**: la página no especifica idiomas soportados; no asumir cobertura multilingüe a partir de la ficha.
- **Licencia**: los pesos y artefactos se publican bajo Apache 2.0, pero este hecho no sustituye advertencias sobre uso legal o profesional específicas del modelo base, que no figuran en la información disponible.

## Enlaces

- [Página de model card (esta build)](https://huggingface.co/ProprietaryLegal/DeepSeek-V4.1-Flash-2xDGX-Spark-x86-offload)
- [Repositorio en GitHub (DGX sPLIce)](https://github.com/ProprietaryLegal/DGX-sPLIce-DeepSeek-V4.1-Flash-2xDGX-Spark-2xRTX3090-drafter-x86-offload)
- [Guía de instalación](https://github.com/ProprietaryLegal/DGX-sPLIce-DeepSeek-V4.1-Flash-2xDGX-Spark-2xRTX3090-drafter-x86-offload/blob/main/docs/install.md)
- [Tablas de medición](https://github.com/ProprietaryLegal/DGX-sPLIce-DeepSeek-V4.1-Flash-2xDGX-Spark-2xRTX3090-drafter-x86-offload/blob/main/docs/measurements.md)
- [Comparativa de builds](https://github.com/ProprietaryLegal/DGX-sPLIce-DeepSeek-V4.1-Flash-2xDGX-Spark-2xRTX3090-drafter-x86-offload/blob/main/docs/comparison.md)
- [Script sparkbench.py](https://github.com/ProprietaryLegal/DGX-sPLIce-DeepSeek-V4.1-Flash-2xDGX-Spark-2xRTX3090-drafter-x86-offload/blob/main/tools/sparkbench.py)
- [Pesos cuantizados (EXL3, 198,8 GB)](https://huggingface.co/ProprietaryLegal/DeepSeek-V4.1-Flash-1017-EXL3-2.75bpw-LegalWeighted-DGX-Spark)
- [Modelo base DeepSeek-V4.1-Flash-1017 (tablas Engram, ficheros 47 y 48)](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017)
- [Reemplazo para dos DGX Spark (DGX 2X AmPLIfy, Hugging Face)](https://huggingface.co/ProprietaryLegal/DGX-2X-AmPLIfy-DeepSeek-V4.1-Flash-1214-EXL3-2xDGX-Spark-TP2)
- [Reemplazo en GitHub](https://github.com/ProprietaryLegal/DGX-2X-AmPLIfy-DeepSeek-V4.1-Flash-1214-EXL3-2xDGX-Spark-TP2)
- [Componente dsv41-remote-engram-rdma](https://huggingface.co/ProprietaryLegal/dsv41-remote-engram-rdma)
- [Componente ofl-rdma-transport](https://huggingface.co/ProprietaryLegal/ofl-rdma-transport)
- [Componente dsv41-remote-dspark-drafter-3090](https://huggingface.co/ProprietaryLegal/dsv41-remote-dspark-drafter-3090)
- [Componente dsv41-dspark-drafter-tp2-nvlink](https://huggingface.co/ProprietaryLegal/dsv41-dspark-drafter-tp2-nvlink)
- [Componente dsv41-async-hostflag-handoff](https://huggingface.co/ProprietaryLegal/dsv41-async-hostflag-handoff)
- [Componente dsv41-sampled-drafting](https://huggingface.co/ProprietaryLegal/dsv41-sampled-drafting)
- [Componente dsv41-kv-page-packing-1m](https://huggingface.co/ProprietaryLegal/dsv41-kv-page-packing-1m)
- [Componente dsv41-native-1017-drafter-sm86](https://huggingface.co/ProprietaryLegal/dsv41-native-1017-drafter-sm86)
- [PLI Labs](https://proprietarylegal.ai/labs.html)
- [Proprietary Legal](https://proprietarylegal.ai)
- Imagen de servicio: `ghcr.io/henryous/deepseek-v41-1017-dgx-spark:v5`
