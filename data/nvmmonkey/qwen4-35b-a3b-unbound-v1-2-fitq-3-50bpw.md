# nvmmonkey/Qwen4-35B-A3B-Unbound-v1.2-FITQ-3.50bpw

## Resumen

Qwen4-35B-A3B-Unbound-v1.2-FITQ-3.50bpw es una cuantización de terceros del modelo nokeepai/Qwen4-35B-A3B-Unbound v1.2 (commit `912ff25d`), que a su vez deriva del Qwen/Qwen4-35B-A3B original. El autor de esta conversión es el usuario de Hugging Face nvmmonkey, y no se trata de un lanzamiento oficial ni de Qwen ni de nokeepai. El objetivo declarado es que el modelo quepa y funcione en una única GPU de 24 GB (clase RTX 3090) mediante el runtime TensorFold combinado con decodificación especulativa DFlash2.

El modelo base es un transformer de tipo mezcla de expertos (MoE) con 35 000 millones de parámetros totales y 3 000 millones activos por token, según la nomenclatura «35B-A3B». Esta conversión aplica cuantización FITQ (un esquema de cuantización post-entrenamiento con asignación de bits por tensor) a una media de 3,50 bits por peso en el tronco, con una tabla PLE de n-gramas re-cuantizada a int8row o a IQ4_NL-C según la carpeta.

Es relevante ahora porque permite ejecutar un modelo MoE de 35B en hardware de consumo de gama alta, un escenario que normalmente exige GPUs de 40-80 GB en BF16. El coste es una pérdida de calidad medible (KL medio de 0,054 frente al BF16) y una dependencia fuerte de parches de runtime específicos del autor, lo que limita su portabilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), derivada de Qwen4-35B-A3B |
| Parametros totales | 35 000 millones (aproximado, segun nomenclatura 35B) |
| Parametros activos | 3 000 millones (aproximado, segun nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FITQ a 3,50 bpw promedio en el tronco; tabla PLE en int8row (19,4 GiB) o IQ4_NL-C (10,7 GiB) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `model.fitq` (formato propietario de TensorFold), no safetensors ni GGUF |
| Tamano del repo | 65,7 GB (incluye ambas carpetas: `model.fitq` de 37,5 GB y `iq4nlc/model.fitq` de 28,2 GB) |
| Cabecera MTP | Omitida en esta conversion |
| Drafter (no incluido) | Morrowmake/Qwen4-35B-A3B-DFlash2-FITQ-8.00bpw-Morrowmake |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer de mezcla de expertos con 35B parámetros totales y 3B activos, heredada del Qwen4-35B-A3B original. El modelo base nokeepai/Qwen4-35B-A3B-Unbound es una variante afinada del Qwen4 original; no se dispone de detalles sobre su dataset de ajuste ni sobre si empleó RLHF o DPO. La model card de esta cuantización no aporta información sobre tokens de entrenamiento ni composición del corpus.

La conversión FITQ se realizó con el conversor open source Morrowmake/fitq (commit `0652918`) en modo «quality max»: Hessianos H_out de dos lados y esfuerzo de búsqueda duplicado, usando el texto de calibración incluido en fitq. La asignación de bits se obtuvo interpolando entre los mapas publicados de 3,20 y 5,00 bpw, elevando cada tensor desde su anchura de 3,20 hacia la de 5,00 hasta que la media del tronco alcanza 3,50 bpw; no se realizó un escaneo de sensibilidad propio. La carpeta `iq4nlc/` contiene los mismos pesos pero con la tabla PLE re-cuantizada a IQ4_NL (bloque 32, codebook de llama.cpp) tras un volteo de signo aleatorio por fila y una rotación de Hadamard de 128 puntos, con la inversa aplicada por fila consultada. La cabecera MTP se omitió deliberadamente.

## Capacidades

- Generación de texto en inglés y otros idiomas (heredadas del modelo base; la lista concreta de idiomas no está disponible en la información proporcionada).
- Razonamiento y matemáticas: capacidades propias del Qwen4-35B-A3B base, no documentadas específicamente en esta cuantización.
- Generación de código: el modelo base está orientado a tareas de código, aunque esta conversión no aporta evaluaciones propias.
- Tool calling / function calling: no documentado en esta cuantización; depende de las capacidades del modelo base.
- Soporte de agentes y razonamiento multi-paso: no documentado en esta cuantización.
- Decodificación especulativa: compatible con el drafter DFlash2 de Morrowmake (no incluido en el repo), que acelera la generación.
- Modo thinking: no documentado en la información disponible.
- Vision y audio: no disponible.

## Casos de uso

- Inferencia local en una RTX 3090: el objetivo declarado del autor es ejecutar un MoE de 35B en una GPU de 24 GB usando TensorFold + DFlash2, con la carpeta `iq4nlc/` (28,2 GB) como opción más ligera para liberar memoria de la tabla PLE.
- Prototipado e investigación en hardware de consumo: permite experimentar con un modelo de 35B sin acceso a A100/H100, a cambio de asumir la pérdida de calidad de la cuantización (KL medio 0,054).
- Evaluación de esquemas de cuantización: útil para comparar FITQ a 3,50 bpw frente a alternativas como GGUF Q4_K_M o AWQ, midiendo el impacto en perplejidad y KL sobre tareas concretas.
- Generación de texto asistida por decodificación especulativa: combinado con el drafter DFlash2 de 8,00 bpw, se puede medir la ganancia de throughput en una sola GPU.
- Despliegue en entornos con presupuesto de VRAM ajustado: la variante int8row (37,5 GB en disco, 19,4 GiB de tabla en RAM del host) permite mantener la tabla PLE fuera de la VRAM, liberando espacio para caché KV.
- Reproducción de experimentos de cuantización: los archivos `eval.json` y `model.fitq.sha256` permiten verificar integridad y reproducir las métricas de calidad reportadas.

## Benchmarks y rendimiento

La model card no incluye benchmarks estándar (MMLU, HumanEval, GSM8K, etc.). Solo reporta métricas de calidad de la cuantización:

| Medicion | Resultado |
|---|---|
| `fitq eval` held-out, `model.fitq` vs BF16 v1.2: KL medio / p99 KL | 0,054 / 0,66 |
| Tabla IQ4_NL-C vs int8row (3,20 bpw, 9.088 posiciones teacher-forced: wikitext-2, chat, code) | PPL +0,08 %, KL 0,035, top-1 94,4 % |
| IQ4_NL sin rotación (referencia) | PPL +0,50 %, KL 0,041 |

No se han publicado resultados de benchmarks de tareas en la información disponible. La velocidad de decodificación no se midió por separado; el autor estima que lee aproximadamente un 8 % más de bytes de pesos por token que el archivo de 3,20 bpw, por lo que espera una decodificación unos pocos por ciento más lenta y unos 1,2 GiB menos de espacio para caché KV. Las cifras medidas del hermano de 3,20 bpw están en su repositorio correspondiente.

## Requisitos de hardware

- VRAM estimada: pensado para una GPU de 24 GB (RTX 3090). La carpeta `iq4nlc/` ocupa 28,2 GB en disco y la tabla PLE IQ4_NL-C pesa 10,7 GiB; la carpeta principal ocupa 37,5 GB con tabla int8row de 19,4 GiB en RAM del host.
- GPU recomendadas: RTX 3090 (objetivo declarado). No se documentan otras GPU compatibles.
- Cabe en GPU de consumo: sí, en RTX 3090 de 24 GB, siempre que se use el runtime TensorFold con los parches específicos.
- Opciones de despliegue: exclusivamente TensorFold con los parches Qwen4 FITQ de Morrowmake (receta enlazada en la model card). La carpeta `iq4nlc/` requiere además un build de TensorFold con el parche de tabla local descrito en el issue #2 del repositorio de Morrowmake; no carga con la receta estándar. No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no medidos para esta conversión. Se espera una decodificación ligeramente más lenta que la variante de 3,20 bpw.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato / runtime |
|---|---|---|---|---|---|
| Este modelo (FITQ 3,50 bpw) | 35B totales / 3B activos | no disponible | FITQ 3,50 bpw | Apache-2.0 | `model.fitq` / TensorFold |
| nvmmonkey/Qwen4-35B-A3B-Unbound-v1.2-FITQ-3,20bpw | 35B totales / 3B activos | no disponible | FITQ 3,20 bpw | Apache-2.0 | `model.fitq` / TensorFold |
| nokeepai/Qwen4-35B-A3B-Unbound (BF16) | 35B totales / 3B activos | no disponible | BF16 | Apache-2.0 | safetensors (presumible) |
| Morrowmake/Qwen4-35B-A3B-DFlash2-FITQ-8,00bpw-Morrowmake | 35B totales / 3B activos (drafter) | no disponible | FITQ 8,00 bpw | no disponible | `model.fitq` / TensorFold |

No se dispone de datos de rendimiento comparativo entre estas variantes más allá de las métricas de KL y PPL reportadas frente al BF16.

## Limitaciones y advertencias

- No es un lanzamiento oficial: ni Qwen ni nokeepai han publicado esta conversión; el autor es un tercero (nvmmonkey).
- Dependencia de parches de runtime: la carpeta principal requiere los parches Qwen4 FITQ de Morrowmake; la carpeta `iq4nlc/` requiere además un parche de tabla local no incluido en la receta estándar, por lo que no carga con builds estándar de TensorFold.
- Formato no estándar: `model.fitq` no es safetensors ni GGUF, lo que impide usarlo con vLLM, llama.cpp, Ollama o TGI.
- Pérdida de calidad medible: KL medio de 0,054 y p99 de 0,66 frente al BF16; la tabla IQ4_NL-C añade un +0,08 % de perplejidad.
- Asignación de bits sin escaneo propio: el mapa se interpoló entre los publicados por Morrowmake, sin análisis de sensibilidad específico, por lo que la asignación puede no ser óptima para todas las capas.
- Cabecera MTP omitida: no se puede usar multi-token prediction con esta conversión.
- Sesgos y alucinaciones: no documentados específicamente en esta cuantización; se heredan los del modelo base.
- Idiomas y contexto: no disponibles en la información proporcionada.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar el `NOTICE` del modelo base incluido en el repo.
- Tamaño del repo: 65,7 GB en total, con dos carpetas que duplican los pesos; hay que descargar solo la variante necesaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nvmmonkey/Qwen4-35B-A3B-Unbound-v1.2-FITQ-3.50bpw
- Modelo base: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Conversor FITQ: https://github.com/Morrowmake/fitq
- Receta TensorFold para Qwen4 en RTX 3090: https://github.com/Morrowmake/Qwen4-35B-A3B-RTX-3090-TensorFold
- Issue del parche de tabla local: https://github.com/Morrowmake/Qwen4-35B-A3B-RTX-3090-TensorFold/issues/2
- Drafter DFlash2: https://huggingface.co/Morrowmake/Qwen4-35B-A3B-DFlash2-FITQ-8.00bpw-Morrowmake
- Variante de 3,20 bpw: https://huggingface.co/nvmmonkey/Qwen4-35B-A3B-Unbound-v1.2-FITQ-3.20bpw
