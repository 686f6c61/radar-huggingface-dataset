# wrldsuksgo2mars/Hy4-flash-FITQ2-4bpw

## Resumen

Hy4-flash-FITQ2-4bpw es una cuantización de precisión mixta del modelo multimodal y MoE Hy4-flash de Tencent, publicada por el usuario wrldsuksgo2mars. La ficha corresponde a un empaquetado comunitario, no oficial, que aplica el formato FITQ 2.0 (desarrollado por Morrow) para reducir el peso del modelo base a una media de 4.01 bits por peso en las matrices codificadas del modelo de lenguaje, con los expertos enrutados en 3.86 bits de media.

El paquete mantiene sin codificar las tablas Engram (126.72 GB en BF16), el drafter DFly y parte de la torre de visión, de modo que el repositorio ocupa 207.83 GB repartidos en 24 archivos safetensors. El modelo base es un MoE con unos 88.101 millones de parámetros totales según los metadatos del Hub, pipeline image-text-to-text y licencia tencent-hy-license.

Su relevancia es limitada pero específica: permite ejecutar una versión de 4 bits de Hy4-flash en hardware profesional moderno (probado en una RTX PRO 6000), aunque exige CuteAFD en una build de la rama `dev`, kernels compilados aparte y no es cargable con Transformers, vLLM ni otros runtimes estándar. Es material de interés para investigadores que ya trabajan con el ecosistema CuteAFD y quieren evaluar la fidelidad de la cuantización frente al original en BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (base Hy4-flash), con torre de visión, drafter DFly y tablas Engram; detalle fino de la arquitectura no disponible |
| Parametros totales | 88.101.903.109 (metadatos del Hub para los pesos completos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FITQ 2.0 con codigos `fq0p75` a `fq5p5` en expertos enrutados (media 3.86 bpp), `fq6` y `plain8` en matrices densas y `lm_head`, embeddings en 8 bits con escala FP16 por fila, BF16 en `q_a_proj`, `kv_a_proj_with_mqa`, proyecciones del indexador comprimido, tablas Engram, drafter y tensores pequeños; media global de 4.01 bpp sobre las matrices codificadas del LM |
| Idiomas soportados | no disponible |
| Licencia | tencent-hy-license (etiqueta `other` en el Hub) |
| Formato de pesos | safetensors (24 archivos, 207.83 GB) |

## Arquitectura y entrenamiento

El modelo base, tencent/Hy4-flash, es un Mixture-of-Experts multimodal (image-text-to-text) con 41,984 matrices de expertos enrutados distribuidas en 41 capas y 512 expertos por capa, donde gate y up se almacenan conjuntamente. Además del LM, el paquete incluye una torre de visión de 441 tensores (162 de ellos recodificados a `fq6`), un drafter DFly para decodificación especulativa y tablas Engram en las capas 1, 11, 21 y 31, almacenadas sin cambios en BF16 y que suman 126.72 GB del total del repositorio.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF, DPO u otras técnicas de alineamiento del modelo base. La aportación técnica de este repositorio es exclusivamente de cuantización: FITQ 2.0 asigna hasta tres códigos por capa de expertos con distintos niveles de bits (desde 0.75 hasta 5.5 bits por peso), y en la configuración evaluada el núcleo codificado se ejecuta en INT8 en prefill y decode, los expertos en INT8 en pasos de prefill por encima de 128 filas y en 16 bits en el resto, con KV cache en INT8.

## Capacidades

- Generación de texto y conversación multi-turno en el modelo de lenguaje base (pipeline `conversational`).
- Procesamiento multimodal de imagen y texto (`image-text-to-text`), con torre de visión incluida, aunque parcialmente recodificada y no utilizada por defecto en CuteAFD.
- Decodificación especulativa mediante el drafter DFly incluido en el paquete.
- Memoria adicional vía tablas Engram en cuatro capas del modelo.
- Soporte de tool calling, agentes, modo de razonamiento o capacidades multilingües: no disponible en la información proporcionada.
- Capacidades de visión, audio o thinking mode específicas: no disponible.

## Casos de uso

- Evaluación de fidelidad de cuantización en investigación: comparar el comportamiento de un MoE multimodal de gran tamaño en 4 bits frente al original BF16 usando el conjunto `cuteafd-fidelity` y la métrica de KL media, en las posiciones de decode y prefill.
- Desarrollo de kernels y runtimes de inferencia: el paquete sirve como caso de prueba para implementar y validar los kernels FITQ 2.0 en CuteAFD, dado que ni Transformers ni vLLM pueden cargarlo.
- Despliegue en estación de trabajo con GPU profesional: con una RTX PRO 6000 (96 GB de VRAM) es viable mantener el modelo en memoria con KV cache INT8, según la única configuración validada por el autor.
- Experimentación con decodificación especulativa: el drafter DFly incluido permite medir la aceleración de decode en un MoE con 512 expertos por capa y 41 capas.
- Benchmarking de precisión mixta por componente: el desglose de codificaciones (expertos, núcleo denso, embeddings, Engram, visión) permite aislar el impacto de cada parte en la calidad final.
- Reproducción de resultados de cuantización: el repositorio documenta recuentos exactos por código (`fq4` × 10,958, `fq4p5` × 11,561, etc.), lo que facilita replicar o comparar esquemas de asignación de bits.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí publica una medición de fidelidad frente al original BF16:

| Metrica | Posiciones | Este paquete (KL media) | EXL3-K4-MC (KL media) | Este paquete (primera opcion igual) | EXL3-K4-MC (primera opcion igual) |
|---|---:|---:|---:|---:|---:|
| Decode | 12,645 | 0.0070 | 0.0090 | 96.3% | 95.8% |
| Prefill | 11,731 | 0.0070 | 0.0088 | 96.8% | 96.2% |

Sobre texto ajeno al modelo (sesiones de agente y salida estructurada), ambos paquetes de 4 bits se alejan mucho más del original: KL media de 0.30 en decode y 0.48 en prefill para este paquete, frente a 0.31 y 0.48 para EXL3-K4-MC. En archivos de código fuente ambos se mantienen en torno a 0.01. La velocidad no está medida.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; el repositorio pesa 207.83 GB en disco y la única configuración validada usa una RTX PRO 6000, con KV cache INT8.
- GPU recomendadas: RTX PRO 6000 (única probada por el autor); otras configuraciones no han pasado las pruebas.
- GPU de consumo: no hay evidencia de que quepa en tarjetas consumer; el tamaño en disco (207.83 GB, de los cuales 126.72 GB son tablas Engram en BF16) lo hace inviable en GPUs de 24-48 GB.
- Opciones de despliegue: exclusivamente CuteAFD en una build posterior a v9.0.0 (rama `dev`) con kernels FITQ 2.0 compilados manualmente según la guía del repo. Transformers, vLLM y otros runtimes no pueden cargar el repositorio.
- Latencia y throughput: no medidos; el autor indica explícitamente que la velocidad aún no se ha evaluado.

## Comparativa con modelos similares

| Modelo | Parametros | Formato / bits | Contexto | Requiere runtime especifico | Licencia |
|---|---|---|---|---|---|
| Hy4-flash-FITQ2-4bpw (este) | 88.101 M totales (metadatos Hub) | FITQ 2.0, 4.01 bpp de media | no disponible | Si, CuteAFD `dev` | tencent-hy-license |
| Hy4-flash-EXL3-K4-MC | no disponible | EXL3 4 bits (nucleo 8 bits, KV FP8) | no disponible | no disponible | tencent-hy-license |
| tencent/Hy4-flash (original) | 88.101 M totales segun metadatos del paquete | BF16 | no disponible | No (runtime estandar) | tencent-hy-license |

No se dispone de datos de modelos comparables fuera de la familia Hy4-flash.

## Limitaciones y advertencias

- No es cargable con Transformers, vLLM ni otros runtimes estándar: solo funciona con CuteAFD en rama `dev`, sin release estable que lo soporte.
- Los kernels necesarios no están en las imágenes regulares de CuteAFD y deben compilarse antes de usar el paquete.
- Solo se ha probado en una RTX PRO 6000; otros layouts de hardware no han pasado las pruebas.
- La velocidad de inferencia no está medida, por lo que no hay garantía de throughput ni latencia en producción.
- CuteAFD no ejecuta dos componentes de este repositorio (usa tablas Engram en FP8 y torre de visión sin codificar de Hy4-flash-EXL3-K4-MC por defecto).
- La decodificación INT8 del núcleo no está aún en la rama `dev`, que decodifica en 16 bits; el rendimiento y el comportamiento pueden variar entre builds.
- Sobre texto ajeno al modelo (agentes, salida estructurada) la deriva respecto al original es notable (KL media 0.30-0.48), muy superior a la observada sobre texto propio.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.
- Idiomas soportados: no disponibles.
- Licencia tencent-hy-license: es necesario revisar sus términos antes de cualquier uso comercial, ya que se etiqueta como `other`.
- El repositorio es un empaquetado comunitario con 0 descargas y 0 likes en el Hub; no cuenta con respaldo oficial de Tencent ni de Morrow.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/wrldsuksgo2mars/Hy4-flash-FITQ2-4bpw
- Modelo base: https://huggingface.co/tencent/Hy4-flash
- Licencia del modelo base: https://huggingface.co/tencent/Hy4-flash/blob/d88c9dfd96ba4f2e6b92adba0b8e8f1c8696f959/LICENSE
- Paquete previo Hy4-flash-EXL3-K4-MC: https://huggingface.co/wrldsuksgo2mars/Hy4-flash-EXL3-K4-MC
- Repositorio CuteAFD: https://github.com/tpurtell/cuteafd
- Guía del modelo en CuteAFD: https://github.com/tpurtell/cuteafd/blob/dev/docs/models/hy4_flash.md#fitq-20-package
- Dataset de fidelidad: https://huggingface.co/datasets/wrldsuksgo2mars/cuteafd-fidelity
- Proyecto FITQ de Morrow: https://github.com/Morrowmake/fitq
