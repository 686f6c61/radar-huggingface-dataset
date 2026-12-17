# Soulfate24/Nanbeige4.2-3B-DSpark-Paretrix

## Resumen

Nanbeige4.2-3B-DSpark-Paretrix es un repositorio de cuantizaciones GGUF del modelo base Nanbeige/Nanbeige4.3-3B, publicado por el usuario Soulfate24 bajo el marco Paretrix Quantization Suite. No es un modelo entrenado desde cero, sino un conjunto de pesos cuantizados con una metodología de asignación de bits por clase de tensor, orientada a maximizar la calidad por byte en despliegues locales con llama.cpp. El repositorio incluye además una cuantización del módulo de decodificación especulativa DFlash2, pensada para acelerar la inferencia del modelo objetivo.

El modelo base es un transformer de 3B de parámetros (los metadatos del Hub reportan 4.169.800.704 parámetros de pesos completos) con soporte para inglés y chino, licencia Apache 2.0 y capacidad declarada para uso en agentes. La propuesta de Paretrix es relevante porque sustituye la cuantización uniforme (un único tipo de cuantización para toda la red) por una planificación empírica por clase de tensor, medida contra los logits BF16, lo que permite obtener niveles de perplejidad y divergencia KL competitivos con menos memoria de GPU que los formatos estándar.

El repositorio ocupa 92,7 GB y contiene múltiples "rungs" (niveles) de cuantización desde Q8_0 hasta IQ2_M, cada uno con métricas de PPL, KLD, RMS Δp y top-p medidos en `wiki.test.raw` con contexto 4096×8. La rung recomendada es Quality-36pc, con 2552 MiB en GPU y 91,2% de top-p.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Nanbeige4.3-3B; la model card menciona 22 capas ejecutadas dos veces en un bucle) |
| Parametros totales | 4.169.800.704 (metadatos del Hub); el nombre del modelo indica 3B |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible de forma explícita; los benchmarks se midieron con contexto 4096×8 y en la prueba de decodificación especulativa se usó `-c 16384` |
| Tipos de cuantizacion | Q8_0, Q6_K-imx, Q5_K_M-imx, IQ4_XS-imx, IQ3_M-imx, IQ2_M-imx (stock) y rungs Paretrix: Fidelity-48pc, Precision-42pc, Quality-36pc, Compact-33pc, Mini-30pc, Nano-27pc, Pico-24pc |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); también etiquetado como transformers |

## Arquitectura y entrenamiento

El modelo base Nanbeige4.3-3B es un transformer de aproximadamente 3B de parámetros. La model card de esta cuantización no describe el entrenamiento del modelo base (datos, número de tokens, composición del dataset, RLHF/DPO), por lo que esa información no está disponible en el material proporcionado. La única referencia arquitectónica concreta es que el modelo "loopea" sus 22 capas ejecutándolas dos veces, con una caché KV por pasada.

La innovación principal de este repositorio es el método de cuantización Paretrix. En lugar de aplicar un único tipo de cuantización a toda la red, se parte de cuatro bases (Q8_0, Q6_K-imx, IQ4_XS-imx y Q4_K-pure), se mueve cada clase de tensor de forma individual a cada tipo y se mide su efecto contra los logits BF16. Con esas mediciones, un algoritmo de mochila (knapsack) planifica cada rung y un "duelo" en el régimen de veredicto decide si el plan sustituye al campeón. El resultado son niveles como Quality-36pc (2552 MiB en GPU, PPL 52,5141, KLD 0,0806, top-p 91,2%) o Compact-33pc (2345 MiB, PPL 52,0400, KLD 0,1100).

El repositorio incluye también una cuantización Paretrix-Balanced del módulo draft oficial DFlash2, usado para decodificación especulativa. Con el objetivo en Quality-36pc y el draft en KV q8_0, se reporta 86,2 t/s (×2,70 de aceleración) en una RTX 4060 de 8 GB con prefijo de 16.000 tokens y `--spec-draft-n-max 5`. La model card advierte de que la caché KV debe ser q8_0: un KV q5_1 duplica el KLD de una rung (Precision-42pc pasa de 0,0655 a 0,1263) y además es más lenta.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Uso declarado como modelo para agentes (etiqueta `agent`).
- Compatible con endpoints y con el pipeline `text-generation` de transformers.
- Inferencia en llama.cpp con decodificación especulativa mediante el draft DFlash2.
- Cuantización híbrida por clase de tensor (Paretrix) con múltiples niveles de compromiso memoria/calidad.
- No se documentan en el material disponible capacidades de visión, audio, tool calling explícito ni modo de razonamiento extendido.

## Casos de uso

- Despliegue local en GPU de consumo: la rung Quality-36pc ocupa 2552 MiB en GPU (3073 MiB de fichero), por lo que cabe en tarjetas de 8 GB como la RTX 4060 utilizada en las mediciones, dejando margen para la caché KV y el draft.
- Decodificación especulativa en producción: emparejando Quality-36pc con el draft DFlash2 cuantizado se obtiene una aceleración de ×2,70 a 86,2 t/s con KV q8_0, útil para servicios de chat de baja latencia en una sola GPU.
- Servidores de chat multilingüe inglés/chino: el modelo soporta ambos idiomas y puede servirse con `llama-server` usando la plantilla de chat incluida en las pruebas del autor.
- Evaluación de metodologías de cuantización: el repositorio publica PPL, ΔPPL, KLD, RMS Δp y top-p para cada rung, lo que permite comparar Paretrix frente a cuantizaciones stock (Q8_0, Q6_K-imx, IQ4_XS-imx, IQ3_M-imx, IQ2_M-imx) en un mismo modelo.
- Escenarios con memoria muy restringida: las rungs Mini-30pc (2179 MiB), Nano-27pc (1968 MiB) y Pico-24pc (1758 MiB) permiten ejecutar el modelo en equipos con menos de 2 GB de VRAM dedicada, a costa de mayor KLD.
- Integración en pipelines de agentes: la etiqueta `agent` y la compatibilidad con endpoints permiten usar el modelo como componente de un flujo agéntico, aunque el material no detalla soporte de function calling.

## Benchmarks y rendimiento

Los datos publicados en la model card son métricas de cuantización (no benchmarks de tareas como MMLU o HumanEval), medidas contra los logits BF16 en `wiki.test.raw`, con caché KV q8_0, contexto 4096×8 y build 13145 de llama.cpp:

| Modelo | GPU MiB | Fichero MiB | PPL | ΔPPL | KLD | RMS Δp | top-p |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 (stock) | 3708 | 4229 | 53,8109 | +2,1497 | 0,0414 | 3,25% | 94,7% |
| Fidelity-48pc | 3301 | 3822 | 53,3886 | +1,7273 | 0,0442 | 3,38% | 93,9% |
| Precision-42pc | 2954 | 3475 | 53,1055 | +1,4442 | 0,0562 | 4,00% | 92,7% |
| Q6_K-imx (stock) | 2863 | 3266 | 53,5718 | +1,9105 | 0,0799 | 4,27% | 92,2% |
| Quality-36pc (recomendada) | 2552 | 3073 | 52,5141 | +0,8528 | 0,0806 | 4,75% | 91,2% |
| Q5_K_M-imx (stock) | 2510 | 2849 | 52,9126 | +1,2514 | 0,1092 | 5,67% | 90,2% |
| Compact-33pc | 2345 | 2866 | 52,0400 | +0,3788 | 0,1100 | 5,87% | 89,4% |
| Mini-30pc | 2179 | 2700 | 52,6273 | +0,9660 | 0,1410 | 6,58% | 87,7% |
| IQ4_XS-imx (stock) | 2005 | 2268 | 53,5575 | +1,8962 | 0,2447 | 9,24% | 83,5% |
| Nano-27pc | 1968 | 2489 | 54,2526 | +2,5914 | 0,1866 | 7,91% | 84,5% |
| IQ3_M-imx (stock) | 1772 | 1985 | 46,0128† | −5,6485 | 0,5251 | 14,57% | 72,7% |
| Pico-24pc | 1758 | 2279 | 53,6768 | +2,0155 | 0,3197 | 11,14% | 77,0% |
| IQ2_M-imx (stock) | 1374 | 1587 | 73,1021 | +21,4409 | 0,9379 | 18,96% | 62,2% |

† El valor de PPL de IQ3_M-imx (stock) aparece marcado con daga en la model card; no se explica el motivo en el texto disponible.

Rendimiento de decodificación especulativa con el draft DFlash2 (objetivo Quality-36pc, draft en Paretrix-Balanced, KV del draft q8_0, RTX 4060 8 GB, prefijo de 16.000 tokens, `--spec-draft-n-max 5`):

| Objetivo | Draft | Módulo | KV q8_0 | KV q5_1 |
|---|---|---:|---:|---:|
| Quality-36pc | DFlash2 oficial | 576 MiB | 86,2 t/s · ×2,70 | 54,0 t/s · ×3,17 |

Con 16 capas del modelo en GPU y el resto en RAM, el par mantiene ×2,26 (7,55 frente a 3,33 t/s).

## Requisitos de hardware

- VRAM estimada para inferencia: entre 1374 MiB (IQ2_M stock) y 3708 MiB (Q8_0 stock) en GPU con descarga completa; la rung recomendada Quality-36pc requiere 2552 MiB en GPU (3073 MiB de fichero). llama.cpp mantiene el embedding de entrada en CPU, por lo que la VRAM es algo menor que el tamaño del fichero.
- GPU recomendadas: las mediciones del autor se hicieron en una RTX 4060 de 8 GB, donde caben todas las rungs hasta Q8_0 con margen para la caché KV. Para rungs grandes con contexto largo o para mayor throughput, se puede usar cualquier GPU con 8 GB o más; no se publican mediciones en A100, H100 u otras GPUs de datacenter.
- Cabe en GPU de consumo: sí, desde tarjetas de 8 GB (RTX 4060) hasta rungs Pico-24pc que caben en menos de 2 GB.
- Opciones de despliegue: llama.cpp (build 13145 con PR #31372 y PR #31802), `llama-server` con `--spec-type draft-dflash` para decodificación especulativa. El repositorio está etiquetado como compatible con transformers y endpoints, aunque los datos de rendimiento son de llama.cpp.
- Latencia y throughput: 86,2 t/s con decodificación especulativa (×2,70) y KV q8_0 en RTX 4060 8 GB; 54,0 t/s con KV q5_1 (×3,17). Con 16 capas en GPU y el resto en RAM, 7,55 t/s frente a 3,33 t/s del objetivo solo. No se reporta throughput sin draft.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. La comparativa más directa disponible es interna al propio repositorio, entre las rungs Paretrix y las cuantizaciones stock del mismo modelo base:

| Alternativa | GPU MiB | KLD | top-p | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Q8_0 (stock) | 3708 | 0,0414 | 94,7% | Apache 2.0 | En este repositorio |
| Quality-36pc (Paretrix) | 2552 | 0,0806 | 91,2% | Apache 2.0 | En este repositorio |
| IQ4_XS-imx (stock) | 2005 | 0,2447 | 83,5% | Apache 2.0 | En este repositorio |
| IQ2_M-imx (stock) | 1374 | 0,9379 | 62,2% | Apache 2.0 | En este repositorio |

La model card señala que el Q8_0 de este modelo ya lee 0,0414 KLD frente a una mediana de catálogo de 0,003, y que la divergencia adicional reside en las colas de las distribuciones; cada rung la arrastra, y la rung recomendada se lee restando 0,0384 al KLD de cada rung (el exceso sobre la mediana).

## Limitaciones y advertencias

- El repositorio es una cuantización, no un modelo nuevo: hereda todos los sesgos y limitaciones del modelo base Nanbeige4.3-3B, que no se documentan en el material disponible.
- Riesgo de alucinación: no se han publicado evaluaciones de fiabilidad factual ni de tasas de alucinación.
- Idiomas: solo inglés y chino; no hay soporte declarado de español ni de otros idiomas.
- La rung IQ3_M-imx (stock) muestra una PPL anómala de 46,0128 marcada con daga, inferior a la del resto de rungs; la model card no explica el motivo, por lo que no debe interpretarse como una mejora real sin verificación.
- La cuantización IQ2_M-imx (stock) degrada gravemente la calidad (PPL 73,1021, ΔPPL +21,4409, KLD 0,9379, top-p 62,2%); no es adecuada para producción.
- La caché KV debe ser q8_0: usar q5_1 duplica el KLD de una rung (Precision-42pc pasa de 0,0655 a 0,1263) y además reduce la velocidad.
- El modelo base ejecuta sus 22 capas dos veces (arquitectura con bucle), lo que duplica el coste de caché KV por pasada y condiciona los requisitos de memoria con contexto largo.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Nanbeige4.3-3B, que no se detallan en el material proporcionado.
- El repositorio ocupa 92,7 GB; descargar todas las rungs no es necesario, basta con la rung deseada y el draft.
- No se han publicado benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Soulfate24/Nanbeige4.2-3B-DSpark-Paretrix
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Draft DFlash2: https://huggingface.co/Nanbeige/Nanbeige4.3-3B-Dflash2
- Paretrix Quantization Suite: https://huggingface.co/Soulfate24/Paretrix_Quantization_Suite
- llama.cpp: https://github.com/ggml-org/llama.cpp
