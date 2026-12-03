# Soulfate24/Spark-X2.5-4B-Paretrix

## Resumen

Spark-X2.5-4B-Paretrix es una familia de cuantizaciones GGUF del modelo XHToken/Spark-X2.6-4B, publicada por el usuario Soulfate24 bajo la suite Paretrix. No se trata de un modelo entrenado desde cero, sino de un trabajo de compresión empírica y consciente de la activación sobre un transformer de 4.112.079.360 parámetros (aproximadamente 4,1 mil millones), orientado a generación de texto y a flujos agénticos. El autor lo describe como un modelo "agent" con soporte para llama.cpp y decodificación especulativa mediante borradores DSpark.

La relevancia del artefacto no está en la arquitectura base, sino en la metodología de cuantización: Paretrix mueve cada clase de tensor a distintos tipos de cuantización, mide el impacto frente a los logits en BF16 y planifica cada nivel ("rung") mediante una mochila exacta, buscando el punto de Pareto en el que no existe un mejor compromiso tamaño/calidad entre las opciones medidas. El resultado son 11 niveles con nombres propios (Fidelity-48pc, Precision-42pc, Quality-36pc, Compact-33pc, Mini-30pc, Nano-27pc, Pico-24pc, Femto-21pc, entre otros), cada uno con métricas de PPL, KLD, RMS Δp y top-p reportadas por el autor.

El paquete incluye además borradores de decodificación especulativa (draft oficial, `draft-32K` y `draft-lite`) que aceleran la inferencia sobre el objetivo Compact-33pc, con incrementos medidos de entre ×1,70 y ×2,38 sobre una RTX 4060 de 8 GB. La licencia es Apache 2.0 y el repositorio ocupa 89,7 GB, aunque cada nivel individual pesa entre 1,7 y 3,8 GiB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Spark-X2.6); no se detalla en la informacion disponible |
| Parametros totales | 4.112.079.360 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; los benchmarks se miden a 4096 tokens y las pruebas de draft usan prefijos de 16.000 tokens (`-c 16384`) |
| Tipos de cuantizacion | GGUF híbridos por clase de tensor: niveles Paretrix Fidelity-48pc, Precision-42pc, Quality-36pc, Compact-33pc, Mini-30pc, Nano-27pc, Pico-24pc, Femto-21pc; bases Q8_0, Q6_K-imx, IQ4_XS-imx, Q4_K-pure; referencias stock Q8_0, Q6_K-imx, Q5_K_M-imx, IQ4_XS-imx, IQ3_M-imx |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp / gguf-py); el modelo base se distribuye en transformers/safetensors |
| Tamano del repositorio | 89,7 GB (conjunto completo de niveles y drafts) |
| Tamano por nivel | de 1747 MiB (Femto-21pc) a 4172 MiB (Q8_0 stock) |
| Modelo base | XHToken/Spark-X2.6-4B y XHToken/Spark-X2.6-4B-DSpark-GGUF |
| Libreria | transformers (metadatos); inferencia via llama.cpp |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base Spark-X2.6-4B: no se detalla si es un transformer denso, un MoE o un híbrido, ni se especifican el número de capas, la dimensión oculta o el mecanismo de atención. Lo que sí se documenta es el proceso de cuantización, que constituye el núcleo técnico de esta publicación. Paretrix parte de cuatro bases (Q8_0, Q6_K-imx, IQ4_XS-imx y Q4_K-pure), desplaza cada clase de tensor de forma aislada a cada tipo de cuantización y mide la respuesta del modelo contra los logits en BF16. Con esas celdas de medida, una mochila exacta planifica cada nivel y un duelo en el régimen de veredicto (contexto 4096, ejecución ×8) decide si el plan sustituye al campeón vigente. El autor indica que lo medido en un modelo se hereda al siguiente modelo de la misma familia.

El paquete incorpora además módulos de decodificación especulativa DSpark. El borrador oficial pesa 415 MiB; `draft-32K` (453 MiB) reutiliza las capas oficiales con su propio readout y amplía la ventana de lectura a 32K; `draft-lite` (209 MiB) es una versión podada y reentrenada. Los borradores se identifican mediante la clave `dflash.backbone = spark2_5` y requieren una build de llama.cpp con soporte de Spark2.5 y DSpark (PR #31372 hasta su integración upstream). No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional en inglés y chino, con plantilla de chat propia aplicada en todas las pruebas del autor.
- Orientación a uso agéntico: el tag `agent` y la integración con llama.cpp apuntan a flujos de múltiples pasos.
- Decodificación especulativa con borradores DSpark, que acelera la generación sin cambiar el modelo objetivo.
- Inferencia local en GPU de consumo mediante llama.cpp y formatos GGUF.
- Soporte de cuantización híbrida por clase de tensor, con niveles seleccionables según el presupuesto de memoria.
- No se documentan en la informacion disponible capacidades de visión, audio, tool calling explícito ni modo de razonamiento extendido.

## Casos de uso

- Despliegue local en GPU de consumo: el nivel Compact-33pc (2648 MiB) o Mini-30pc (2425 MiB) permiten ejecutar un modelo de 4,1 mil millones de parámetros en tarjetas de 8 GB como la RTX 4060 empleada en las mediciones del autor, dejando margen para la KV cache.
- Asistentes conversacionales en inglés y chino: el modelo declara soporte para ambos idiomas y una plantilla de chat, lo que lo hace adecuado para bots de atención al usuario en esas dos lenguas.
- Aceleración de inferencia en producción: combinar Compact-33pc con `draft-lite` ofrece ×2,38 de speedup con KV q5_1 según las cifras del autor, útil cuando la latencia por token es el cuello de botella.
- Experimentación con cuantización: los 11 niveles con métricas de PPL, KLD y top-p permiten estudiar la curva calidad/tamaño y elegir el punto de Pareto adecuado para cada presupuesto.
- Pipelines agénticos de bajo coste: el tag `agent` y el soporte en llama.cpp facilitan integrar el modelo en orquestadores de agentes que ejecutan muchos turnos cortos.
- Servidores con presupuesto de VRAM ajustado: el nivel Femto-21pc (1747 MiB) permite desplegar el modelo en entornos con menos de 2 GB de pesos, a costa de un KLD de 0,3634 y un top-p del 74,3 %.
- Evaluación comparativa de cuantizaciones: el conjunto de drafts (oficial, `draft-32K`, `draft-lite`) sirve para medir el impacto de la decodificación especulativa sobre distintas configuraciones de KV cache.

## Benchmarks y rendimiento

Los datos publicados por el autor son métricas de fidelidad de la cuantización, no benchmarks de tareas (MMLU, HumanEval, GSM8K). Se presentan tal cual:

| Modelo | MiB | PPL | ΔPPL | KLD | RMS Δp | top-p |
|---|---:|---:|---:|---:|---:|---:|
| Q8_0 (stock) | 4172 | 14,9008 | +0,1397 | 0,0037 | 1,43 % | 97,7 % |
| Fidelity-48pc | 3770 | 14,8181 | +0,0570 | 0,0067 | 1,97 % | 96,7 % |
| Precision-42pc | 3320 | 14,9739 | +0,2128 | 0,0113 | 2,63 % | 95,9 % |
| Q6_K-imx (stock) | 3223 | 14,8588 | +0,0977 | 0,0147 | 3,07 % | 95,2 % |
| Quality-36pc | 2871 | 15,2463 | +0,4852 | 0,0263 | 4,05 % | 93,2 % |
| Q5_K_M-imx (stock) | 2840 | 15,9322 | +1,1711 | 0,0526 | 5,48 % | 90,5 % |
| Compact-33pc | 2648 | 15,0401 | +0,2790 | 0,0435 | 5,07 % | 91,0 % |
| Mini-30pc | 2425 | 14,9293 | +0,1682 | 0,0742 | 6,54 % | 87,9 % |
| IQ4_XS-imx (stock) | 2266 | 14,9546 | +0,1935 | 0,1194 | 8,15 % | 85,2 % |
| Nano-27pc | 2200 | 15,2016 | +0,4405 | 0,0995 | 7,60 % | 86,0 % |
| Pico-24pc | 1976 | 14,9354 | +0,1743 | 0,2012 | 11,02 % | 80,2 % |
| IQ3_M-imx (stock) | 1949 | 19,8151 | +5,0540 | 0,4533 | 16,82 % | 72,3 % |
| Femto-21pc | 1747 | 15,4887 | +0,7276 | 0,3634 | 14,64 % | 74,3 % |

Rendimiento de los borradores especulativos sobre Compact-33pc:

| Objetivo | Borrador | Modulo | KV q8_0 | KV q5_1 |
|---|---|---:|---:|---:|
| Compact-33pc | oficial | 415 MiB | 100,6 t/s · ×1,81 | 100,7 t/s · ×2,23 |
| Compact-33pc | `draft-32K` | 453 MiB | 108,5 t/s · ×1,85 | 95,2 t/s · ×2,12 |
| Compact-33pc | `draft-lite` | 209 MiB | 100,5 t/s · ×1,70 | 107,9 t/s · ×2,38 |

Mediciones realizadas en una RTX 4060 de 8 GB, build 12868 (b12868 fusionada con PR #31372), prefijo de 16.000 tokens (`-c 16384`), plantilla de chat activa y `--spec-draft-n-max 5`.

## Requisitos de hardware

- VRAM estimada para los pesos: entre 1,75 GB (Femto-21pc) y 4,17 GB (Q8_0 stock), según el nivel elegido.
- A la VRAM de pesos hay que sumar la KV cache; las pruebas del autor usan KV q8_0 y q5_1, lo que reduce ese coste.
- Cabe en GPU de consumo: el autor valida el conjunto sobre una RTX 4060 de 8 GB, incluyendo Compact-33pc y los borradores.
- GPU recomendadas: RTX 4060 8 GB como mínimo validado; no se documentan pruebas en A100, H100 ni otras tarjetas de datacenter.
- Despliegue: llama.cpp y gguf-py son las vías soportadas; los borradores requieren una build con soporte de Spark2.5 y DSpark (PR #31372 hasta su integración upstream). No se mencionan vLLM, TGI ni Ollama.
- Throughput medido: entre 95,2 y 108,5 t/s con decodificación especulativa sobre Compact-33pc; el autor no publica la velocidad del objetivo sin borrador en t/s absolutos, solo los factores de aceleración.
- Latencia: no disponible de forma desagregada.

## Comparativa con modelos similares

La informacion disponible no incluye comparaciones con otros modelos de la misma categoría. La model card solo compara los niveles Paretrix entre sí y frente a las cuantizaciones stock del mismo modelo base. Como referencia interna:

| Nivel | MiB | KLD | top-p | Relación con stock |
|---|---:|---:|---:|---|
| Compact-33pc | 2648 | 0,0435 | 91,0 % | Mejor que Q5_K_M-imx (2840 MiB, KLD 0,0526) |
| Mini-30pc | 2425 | 0,0742 | 87,9 % | Mejor que IQ4_XS-imx (2266 MiB, KLD 0,1194) |
| Nano-27pc | 2200 | 0,0995 | 86,0 % | Mejor que IQ4_XS-imx en KLD con menos tamaño |
| Femto-21pc | 1747 | 0,3634 | 74,3 % | Mejor que IQ3_M-imx (1949 MiB, KLD 0,4533) |

Comparativa con modelos de otros autores: no disponible.

## Limitaciones y advertencias

- No es un modelo nuevo: es una recuantización de XHToken/Spark-X2.6-4B; las capacidades y sesgos del modelo base se heredan sin cambios.
- La model card no documenta sesgos, datos de entrenamiento ni evaluaciones de seguridad; no hay base para afirmar que el modelo sea seguro en producción.
- Riesgo de alucinación no cuantificado: no se publican evaluaciones de veracidad ni de tareas de razonamiento.
- Idiomas limitados a inglés y chino; no se declara soporte de castellano.
- Los benchmarks publicados son métricas de fidelidad de cuantización (PPL, KLD), no de rendimiento en tareas; no permiten comparar con otros modelos en MMLU, HumanEval o GSM8K.
- Los borradores DSpark requieren una build específica de llama.cpp (PR #31372); en builds anteriores la clave `dflash.backbone` se ignora y los archivos re-subidos el 2026-12-01 corrigen un fallo previo que detenía el servidor por `blk.0.attn_q_norm.weight` no encontrado.
- Las cifras de velocidad proceden de una única configuración (RTX 4060 8 GB, prefijo de 16.000 tokens, `--spec-draft-n-max 5`) y no son extrapolables sin validación.
- El repositorio completo ocupa 89,7 GB; conviene descargar solo el nivel y el borrador necesarios.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte; la responsabilidad de validación recae en el integrador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Soulfate24/Spark-X2.5-4B-Paretrix
- Suite de cuantización Paretrix: https://huggingface.co/Soulfate24/Paretrix_Quantization_Suite
- Modelo base: https://huggingface.co/XHToken/Spark-X2.6-4B
- Borradores DSpark del modelo base: https://huggingface.co/XHToken/Spark-X2.6-4B-DSpark-GGUF
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Pull request de soporte Spark2.5/DSpark: PR #31372 de llama.cpp (referenciada en la model card; no se proporciona URL directa)
