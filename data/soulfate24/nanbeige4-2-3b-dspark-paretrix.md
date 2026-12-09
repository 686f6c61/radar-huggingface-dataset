# Soulfate24/Nanbeige4.2-3B-DSpark-Paretrix

## Resumen

Nanbeige4.2-3B-DSpark-Paretrix es una familia de cuantizaciones GGUF del modelo Nanbeige4.2-3B, publicada por el usuario Soulfate24 bajo el paraguas de su suite Paretrix. No se trata de un modelo entrenado desde cero, sino de un conjunto de pesos comprimidos del modelo base Nanbeige/Nanbeige4.2-3B, acompañados de una versión cuantizada del módulo de decodificación especulativa DSpark del mismo autor original. El objetivo es ofrecer variantes con distintos compromisos entre tamaño en disco y fidelidad respecto a los logits en BF16, de modo que el usuario pueda elegir el punto de la frontera de Pareto que mejor se ajuste a su presupuesto de VRAM.

El modelo base declarado tiene 3B parámetros nominales, aunque el recuento real de safetensors del repositorio asciende a 4.169.800.704 parámetros. La arquitectura concreta del transformer subyacente no se detalla en la información disponible; la model card se centra en el proceso de cuantización y en las métricas de degradación, no en la arquitectura del modelo original. Los idiomas soportados declarados son inglés y chino.

La relevancia actual del repositorio reside en su enfoque de cuantización híbrida guiada por mediciones: en lugar de aplicar un único ancho de bits a toda la red, Paretrix mueve cada clase de tensor de forma aislada, mide el impacto sobre los logits y resuelve un problema de mochila para planificar cada escalón de calidad. El resultado son variantes que, según las métricas del autor, dominan a las cuantizaciones estándar de llama.cpp en la relación tamaño/fidelidad, e incluyen un draft de decodificación especulativa que acelera la inferencia entre 1,98x y 2,63x según el tipo de KV cache.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles no disponibles); el repositorio contiene cuantizaciones GGUF del modelo base Nanbeige4.2-3B |
| Parametros totales | 4.169.800.704 (segun safetensors del repo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; los benchmarks se miden con prefijo de 16.000 tokens y `-c 16384` |
| Tipos de cuantizacion | GGUF híbridas Paretrix: Fidelity-48pc, Precision-42pc, Quality-36pc, Compact-33pc, Mini-30pc, Nano-27pc, Pico-24pc, Femto-21pc; ademas de referencias stock Q8_0, Q6_K-imx, Q5_K_M-imx, IQ4_XS-imx, IQ3_M-imx |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); el repo tambien declara libreria transformers y un tamano total de 70,4 GB |

## Arquitectura y entrenamiento

El repositorio no entrena un modelo nuevo: parte de Nanbeige4.2-3B y de su modulo draft DSpark, y produce cuantizaciones GGUF mediante la suite Paretrix. El metodo descrito es empírico y activation-aware: alrededor de cuatro bases (Q8_0, Q6_K-imx, IQ4_XS-imx y Q4_K-pure), cada clase de tensor se mueve de forma aislada a cada tipo de cuantización y se mide contra los logits en BF16. Con esas celdas de medición, un problema de mochila exacto planifica cada escalón, y un duelo en el régimen de veredicto (contexto 4096, según el badge de la suite) decide si el plan sustituye al campeón anterior. El conocimiento medido en un modelo se hereda al siguiente de la misma familia.

Las métricas publicadas para cada escalón son perplejidad (PPL), delta de PPL, divergencia KL, RMS de la diferencia de probabilidades y top-p agreement. Los valores se comparan contra las cuantizaciones estándar de llama.cpp con imatrix. El draft DSpark se cuantiza también con el esquema Paretrix-Balanced y se mide con KV cache q8_0 y q5_1, con `--spec-draft-n-max 5`, sobre una RTX 4060 de 8 GB y el build 13024 de llama.cpp (fusionado con la PR #31372). No se proporcionan datos sobre el dataset de entrenamiento original del modelo base, número de tokens, ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional en inglés y chino, según los idiomas declarados.
- Decodificación especulativa mediante el draft DSpark, con aceleraciones medidas de 1,98x (KV q8_0) y 2,63x (KV q5_1) frente al modelo objetivo solo.
- Ejecución en llama.cpp mediante `llama-server` con los flags `--spec-type draft-dspark` y `--spec-draft-n-max`.
- Compatibilidad declarada con endpoints (`endpoints_compatible` en los tags del repo).
- Cuantizaciones con distintos niveles de fidelidad, desde 4229 MiB (Q8_0 stock) hasta 1769 MiB (Femto-21pc), lo que permite ajustar el modelo a distintos presupuestos de memoria.
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Despliegue en GPU de consumo con VRAM limitada: las variantes Compact-33pc (2685 MiB), Mini-30pc (2456 MiB) y Nano-27pc (2231 MiB) permiten ejecutar el modelo en tarjetas de 8 GB o menos, dejando espacio para el draft y la KV cache.
- Inferencia de baja latencia en local: combinar Precision-42pc con el draft DSpark cuantizado ofrece hasta 2,63x de aceleración con KV q5_1, adecuado para asistentes interactivos en una RTX 4060.
- Servicio conversacional en inglés y chino: el modelo cubre ambos idiomas y puede desplegarse con `llama-server` para atender chat multi-turno con contexto de hasta 16.384 tokens en las pruebas del autor.
- Evaluación de técnicas de cuantización: investigadores que comparen esquemas de compresión pueden usar los escalones Paretrix como referencia medida frente a Q8_0, Q6_K-imx, IQ4_XS-imx e IQ3_M-imx.
- Prototipado de decodificación especulativa: el par objetivo + draft DSpark sirve para validar pipelines de speculative decoding en llama.cpp con métricas de speedup publicadas.
- Distribución de modelos en entornos con almacenamiento reducido: el repo incluye variantes desde 1769 MiB, útiles para imágenes de contenedor o dispositivos con disco limitado, manteniendo la licencia Apache 2.0 para uso comercial.

## Benchmarks y rendimiento

Métricas de cuantización publicadas por el autor (PPL, delta de PPL, KLD, RMS de diferencia de probabilidades y top-p agreement):

| Modelo | MiB | PPL | ΔPPL | KLD | RMS Δp | top-p |
|---|---:|---:|---:|---:|---:|---:|
| Q8_0 (stock) | 4229 | 31,6031 | +1,6930 | 0,0154 | 3,13% | 95,5% |
| Fidelity-48pc | 3822 | 31,6890 | +1,7788 | 0,0206 | 3,36% | 94,6% |
| Precision-42pc | 3364 | 31,7653 | +1,8552 | 0,0360 | 4,57% | 92,3% |
| Q6_K-imx (stock) | 3266 | 31,9481 | +2,0380 | 0,0451 | 4,86% | 92,1% |
| Quality-36pc | 2911 | 31,6094 | +1,6992 | 0,0579 | 5,56% | 89,8% |
| Q5_K_M-imx (stock) | 2849 | 32,1203 | +2,2101 | 0,0719 | 5,98% | 89,3% |
| Compact-33pc | 2685 | 32,0544 | +2,1443 | 0,0796 | 6,44% | 88,3% |
| Mini-30pc | 2456 | 32,1541 | +2,2440 | 0,1209 | 7,81% | 85,7% |
| IQ4_XS-imx (stock) | 2268 | 32,6725 | +2,7624 | 0,1971 | 9,76% | 82,2% |
| Nano-27pc | 2231 | 33,0817 | +3,1716 | 0,1746 | 9,42% | 82,7% |
| Pico-24pc | 2004 | 34,8452 | +4,9350 | 0,2915 | 11,87% | 76,4% |
| IQ3_M-imx (stock) | 1985 | 33,2823 | +3,3722 | 0,4923 | 15,06% | 71,5% |
| Femto-21pc | 1769 | 33,8955 | +3,9854 | 0,5085 | 15,42% | 68,6% |

Rendimiento del draft DSpark (objetivo Precision-42pc, draft Paretrix-Balanced, build 13024, prefijo de 16.000 tokens, RTX 4060 8 GB):

| Draft | Modulo | KV q8_0 | KV q5_1 |
|---|---:|---:|---:|
| official draft | 560 MiB | 46,0 t/s · x1,98 | 44,0 t/s · x2,63 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: desde ~1,7 GB (Femto-21pc) hasta ~4,2 GB (Q8_0 stock) solo para los pesos; añadir el draft DSpark (~560 MiB) y la KV cache.
- GPU recomendadas: RTX 4060 de 8 GB validada por el autor para el par Precision-42pc + draft; cualquier GPU con al menos 6-8 GB para los escalones pequeños.
- Cabe en GPU de consumo: sí, todas las variantes Paretrix caben en tarjetas de 8 GB; las variantes Mini-30pc, Nano-27pc, Pico-24pc y Femto-21pc dejan margen amplio.
- Opciones de despliegue: llama.cpp (`llama-server`) con soporte de decodificación especulativa DSpark; el repo declara compatibilidad con endpoints.
- Rendimiento medido: 46,0 t/s con KV q8_0 y 44,0 t/s con KV q5_1 frente al objetivo solo, con speedups de 1,98x y 2,63x respectivamente, sobre RTX 4060 8 GB y `--spec-draft-n-max 5`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Nanbeige4.2-3B (base) | ~4,17B | no disponible | safetensors | apache-2.0 | Modelo original sin cuantizar |
| Nanbeige4.2-3B-DSpark | no disponible | no disponible | no disponible | apache-2.0 | Draft oficial de decodificación especulativa |
| Este repo (Paretrix) | ~4,17B | no disponible | GGUF | apache-2.0 | Cuantizaciones híbridas medidas contra logits BF16 |
| Cuantizaciones stock llama.cpp | ~4,17B | no disponible | GGUF | apache-2.0 | Q8_0, Q6_K-imx, Q5_K_M-imx, IQ4_XS-imx, IQ3_M-imx |

No se dispone de datos de benchmarks de tareas que permitan comparar con modelos de la misma categoría (otros modelos de ~3-4B como Qwen, Llama o Phi); la comparación disponible se limita a las cuantizaciones stock del mismo modelo base.

## Limitaciones y advertencias

- El repositorio es una colección de cuantizaciones, no un modelo entrenado: hereda los sesgos, alucinaciones y limitaciones del modelo base Nanbeige4.2-3B.
- Solo se declaran inglés y chino; el rendimiento en castellano no está documentado y probablemente sea limitado.
- Los benchmarks de cuantización se midieron en un régimen de contexto 4096 y con un prefijo de 16.000 tokens en las pruebas de velocidad; el comportamiento a contextos mucho mayores no está validado.
- Las métricas de PPL y KLD son del autor y no han sido replicadas de forma independiente en la información disponible.
- El tamaño del repo (70,4 GB) incluye todas las variantes; descargar solo el archivo GGUF necesario.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base Nanbeige4.2-3B y del draft DSpark, que el repo declara como apache-2.0.
- El soporte de decodificación especulativa requiere un build de llama.cpp con la PR #31372 fusionada (build 13024); versiones anteriores no funcionarán con `--spec-type draft-dspark`.
- No se documentan capacidades de tool calling ni de agentes; no asumir su disponibilidad en producción sin validación.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Soulfate24/Nanbeige4.2-3B-DSpark-Paretrix
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.2-3B
- Draft DSpark oficial: https://huggingface.co/Nanbeige/Nanbeige4.2-3B-DSpark
- Suite de cuantización Paretrix: https://huggingface.co/Soulfate24/Paretrix_Quantization_Suite
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
