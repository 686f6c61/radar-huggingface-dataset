# Xylolabs/Pine-1-Preview-Tenstorrent-Tensix

## Resumen

Pine-1-Preview-Tenstorrent-Tensix es la distribucion empaquetada para hardware Tenstorrent del modelo multimodal Pine-1-Preview, desarrollado por Xylolabs. No se trata de un modelo nuevo, sino de una conversion de los pesos originales a un formato propietario de tiles block-floating-point (`tensix-bfp-tiles` v1) optimizado para aceleradores Tensix mediante la libreria TT-NN y el stack `tt-metal`. El objetivo es permitir la inferencia del modelo completo directamente sobre hardware Tenstorrent, evitando la conversion en tiempo de ejecucion.

El modelo subyacente, Pine-1-Preview, es un Mixture-of-Experts multimodal de 35.000 millones de parametros totales con 3.000 millones activos por token, mas una tabla de embeddings n-gram de 20.000 millones. Deriva de `Qwen/Qwen4-35B-A3B` mediante ajuste fino orientado a razonamiento, codigo y uso de herramientas en coreano e ingles, manteniendo intacto el codificador visual. La arquitectura combina capas Gated DeltaNet con atencion dispersa en un esquema hibrido de 40 capas.

La relevancia de esta publicacion es fundamentalmente de infraestructura: demuestra un pipeline de cuantizacion post-entrenamiento (GPTQ con Full-Hessian OBS, busqueda de exponentes y descenso por coordenadas) que produce checkpoints empaquetados con cero errores de ida y vuelta en la rejilla de tiles, en dos variantes de 4 y 8 bits. El repositorio ocupa 145,2 GB e incluye unicamente los pesos empaquetados, no los safetensors originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida (Gated DeltaNet + atencion dispersa) + codificador visual + MTP nativo |
| Parametros totales | 35B (+ 20B de embedding n-gram) |
| Parametros activos | 3B por token (8 expertos enrutados + 1 compartido) |
| Longitud de contexto | 1.048.576 posiciones maximas |
| Tipos de cuantizacion | `bfloat8_b` (bfp8-packed) y `bfloat4_b`/`bfloat8_b` mixto (bfp4-packed) |
| Idiomas soportados | Coreano e ingles (objetivo del ajuste fino); no disponible el resto |
| Licencia | Apache-2.0 |
| Formato de pesos | Tiles TT-NN empaquetados (`tensix_pack.json`, `quant4.json`); convertible a safetensors BF16 |

Especificaciones adicionales del modelo base: 40 capas (10 bloques de 3 Gated DeltaNet + 1 atencion dispersa), dimension oculta 2.048, 32 cabezas V / 16 QK en DeltaNet (dim 128), 16 Q / 2 KV en atencion dispersa (dim 256), 256 expertos enrutados de dimension 512, vocabulario de 248.320 tokens con LM head no atada.

## Arquitectura y entrenamiento

La arquitectura es un transformer hibrido con mezcla de expertos. Cada bloque de cuatro capas intercala tres capas Gated DeltaNet (un mecanismo de estado recurrente lineal) con una capa de atencion dispersa, lo que reduce el coste computacional en contextos largos frente a atencion densa pura. El componente MoE activa 8 de los 256 expertos enrutados mas un experto compartido por token, dando los 3B de parametros activos. El modelo incorpora ademas una cabeza nativa de prediccion multi-token (MTP) de 31 tensores, que puede usarse para decodificacion especulativa, y una tabla PLE de embeddings n-gram de 20B en la capa 2.

El ajuste fino parte de `Qwen/Qwen4-35B-A3B` (revision `bd1102e0ff9f1270dd4465a753223bed6655dea4`) y se orienta a coreano e ingles para razonamiento, codigo y uso de herramientas, conservando el codificador visual. La model card no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si se emplearon RLHF o DPO. La innovacion tecnica de esta publicacion concreta es el pipeline de cuantizacion: calibracion con Full-Hessian OBS, busqueda de exponentes y descenso por coordenadas sobre matrices alineadas a tiles de 32x32, con verificacion bit-exacta de la rejilla.

## Capacidades

- Generacion de texto y razonamiento multi-paso en coreano e ingles.
- Generacion de codigo y tareas de programacion.
- Comprension de imagen y texto (pipeline `image-text-to-text`) mediante el codificador visual intacto.
- Prediccion multi-token nativa (cabeza MTP) para decodificacion especulativa.
- Uso de herramientas y function calling (declarado en el ajuste fino del modelo base).
- Capacidad de contexto muy largo, hasta 1.048.576 posiciones.
- Modo de razonamiento con etiquetas think (segun el modelo base Qwen4).
- No se documentan capacidades de audio en la informacion disponible.

## Casos de uso

- Despliegue en aceleradores Tenstorrent: cargar `bfp8-packed/` o `bfp4-packed/` con `tensix-runner` para servir el modelo en hardware Tensix sin conversion en tiempo de ejecucion, apropiado para entornos que ya operan con `tt-metal`.
- Razonamiento y codigo en coreano: el ajuste fino bilingue permite asistencia de programacion y explicacion tecnica en coreano con calidad superior a la del modelo base sin ajustar.
- Analisis de documentos con imagen: al conservar el codificador visual, puede procesar capturas, diagramas o formularios junto a texto en un mismo prompt.
- Agentes con tool calling: la ventana de contexto de 1M tokens y el soporte de function calling permiten mantener historiales largos de herramientas y resultados intermedios.
- Inferencia de bajo coste por token: con solo 3B parametros activos, el modelo es adecuado para servicios de alta concurrencia donde el coste computacional por peticion es critico.
- Decodificacion especulativa acelerada: la cabeza MTP nativa permite generar varios tokens por paso y validarlos, reduciendo la latencia en generacion autoregresiva.
- Evaluacion comparativa de cuantizacion: los dos empaquetados (64,4 GB y 80,9 GB) permiten medir el compromiso entre huella de memoria y divergencia KL en un mismo hardware.

## Benchmarks y rendimiento

La model card proporciona metricas de fidelidad de la cuantizacion respecto al modelo BF16 original, no benchmarks de tareas estandar.

| Empaquetado | Tamano (GB) | KL WikiText-2 | Top-1 WikiText-2 | KL Chat | KL held-out | Top-1 held-out | Verificacion |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp8-packed/` | 80,891 | 0,018434 | 94,13% | 0,020351 | 0,017130 | 94,43% | 7/7 |
| `bfp4-packed/` | 64,383 | 0,052709 | 90,01% | 0,059267 | 0,061261 | 90,63% | 7/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: aceleradores Tenstorrent con nucleos Tensix (stack `tt-metal` y `ttnn`). No esta pensado para GPU convencionales en su formato empaquetado.
- Huella en disco/memoria: 64,4 GB (`bfp4-packed`) o 80,9 GB (`bfp8-packed`); el repo completo ocupa 145,2 GB.
- Para ejecutar en GPU o CPU es necesario desempaquetar a BF16 safetensors con `tensix_bfp.packed unpack`, lo que requiere memoria proporcional al modelo de 35B en BF16 (del orden de 70 GB solo para pesos del LM, mas la tabla PLE de 20B).
- Despliegue en Tenstorrent: `tensix-runner`. Despliegue tras desempaquetado: `transformers` y, previsiblemente, stacks compatibles con Qwen4 (vLLM, TGI) aunque no se documentan explicitamente.
- No cabe en GPU de consumo en BF16; las variantes empaquetadas estan disenadas para aceleradores Tensix, no para RTX 4090.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Pine-1-Preview-Tenstorrent-Tensix | 35B (+20B PLE) | 3B | 1.048.576 | Apache-2.0 | Tiles TT-NN |
| Qwen4-35B-A3B (base) | 35B (+20B PLE) | 3B | 1.048.576 | Apache-2.0 (segun base) | safetensors |
| Pine-1-Preview (BF16) | 35B (+20B PLE) | 3B | 1.048.576 | Apache-2.0 | safetensors |

La comparativa con alternativas de otros fabricantes (por ejemplo, modelos MoE de 30-40B con 3B activos) no esta disponible en la informacion proporcionada. La diferencia clave frente al modelo base es exclusivamente el formato de pesos y el publico objetivo (hardware Tensix), no la capacidad del modelo.

## Limitaciones y advertencias

- El repositorio contiene solo pesos empaquetados; no incluye safetensors BF16 listos para `transformers` sin desempaquetar.
- La cuantizacion introduce divergencia: el empaquetado de 4 bits baja el top-1 de acuerdo al 90,01-90,63%, frente al 94,13-94,43% del de 8 bits.
- El ajuste fino esta orientado a coreano e ingles; el rendimiento en castellano u otros idiomas no esta documentado y puede degradarse respecto al modelo base.
- Riesgo de alucinacion inherente a los modelos generativos; no se documentan mitigaciones especificas.
- Sesgos: no se detallan evaluaciones de sesgo ni de seguridad en la model card.
- Dependencia de hardware: el formato esta atado al stack `tt-metal`/`ttnn` y a la version de tiles v1; cambios de version pueden romper la compatibilidad.
- La licencia Apache-2.0 permite uso comercial, pero conviene revisar el fichero `NOTICE` por atribuciones adicionales.
- Los datos de rendimiento en tareas reales (no solo fidelidad de cuantizacion) no estan publicados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Pine-1-Preview-Tenstorrent-Tensix
- Modelo base en Hugging Face: https://huggingface.co/Xylolabs/Pine-1-Preview
- Modelo Qwen4 de referencia: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Herramienta de ejecucion: https://github.com/XylolabsInc/tensix-runner
- Pipeline de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Web de Xylolabs: https://xylolabs.com/en/
- Organizacion en Hugging Face: https://huggingface.co/Xylolabs
- Organizacion en GitHub: https://github.com/XylolabsInc
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
